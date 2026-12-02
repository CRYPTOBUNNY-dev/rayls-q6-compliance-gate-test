# Runs Test A ("two dials") for the CryptoBunny Rail Demo Gate (TEST ONLY).
# Usage: run_test.py local   -> dry run on an in-memory chain (eth-tester), no network
#        run_test.py testnet -> live run on Rayls testnet 7295799 (needs a funded issuer)
# Keys are loaded from /workspace/rayls-notes/keys and are never printed or logged.
# NOTE: the original run happened on 2 Dec 2026 (18:50:53-18:51:25 IST). Its throwaway keys were lost when the box was
# replaced, so this script cannot repeat that run with the same wallets; see runlog-testnet.json (rebuilt from chain data).
import json, sys, datetime, re, ast
from web3 import Web3
from eth_account import Account
from eth_abi import decode as abi_decode

MODE = sys.argv[1] if len(sys.argv) > 1 else "local"
RPC = "https://testnet-rpc.rayls.com"
EXPLORER = "https://testnet-explorer.rayls.com"
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
with open("build-artifact.json") as f: art = json.load(f)
FUND_EACH = Web3.to_wei(0.05, "ether")
FIXED_GAS_BLOCKED = 150_000

def load(role):
    with open(f"/workspace/rayls-notes/keys/week5-{role}.json") as f: k = json.load(f)
    return Account.from_key(k["key"])

acct = {r: load(r) for r in ["issuer", "alice", "bob", "carol"]}

if MODE == "local":
    from web3 import EthereumTesterProvider
    w3 = Web3(EthereumTesterProvider())
    rich = w3.eth.accounts[0]
    w3.eth.send_transaction({"from": rich, "to": acct["issuer"].address, "value": Web3.to_wei(5, "ether")})
else:
    w3 = Web3(Web3.HTTPProvider(RPC, request_kwargs={"timeout": 60}))
    assert w3.eth.chain_id == 7295799, "wrong chain"
    need = Web3.to_wei(0.2, "ether")
    have = w3.eth.get_balance(acct["issuer"].address)
    if have < need:
        sys.exit(f"issuer {acct['issuer'].address} has {have/1e18} USDr, needs at least 0.2 USDr. Fund it first; nothing was sent.")
CHAIN = w3.eth.chain_id

ERRORS = {}
for item in art["abi"]:
    if item["type"] == "error":
        types = [i["type"] for i in item["inputs"]]
        sel = Web3.keccak(text=f'{item["name"]}({",".join(types)})')[:4].hex().replace("0x", "")
        ERRORS[sel] = (item["name"], types)
REASON = {0: "OK", 1: "NOT_ATTESTED", 2: "REVOKED", 3: "EXPIRED", 4: "FROZEN"}

def decode_revert(data):
    if isinstance(data, (bytes, bytearray)): data = data.hex()
    data = str(data).replace("0x", "")
    sel = data[:8]
    if sel not in ERRORS: return f"unknown revert 0x{data[:8]}"
    name, types = ERRORS[sel]
    vals = abi_decode(types, bytes.fromhex(data[8:]))
    vals = [REASON.get(v, v) if t == "uint8" else v for v, t in zip(vals, types)]
    return f"{name}({', '.join(str(v) for v in vals)})"

def _revert_bytes(e):
    for cand in [getattr(e, "data", None)] + list(e.args):
        if isinstance(cand, dict): cand = cand.get("data")
        if isinstance(cand, (bytes, bytearray)): return bytes(cand)
        if isinstance(cand, str):
            m = re.search(r"b'.*'|b\".*\"", cand)
            if m:
                try: return ast.literal_eval(m.group(0))
                except Exception: pass
            m = re.search(r"0x[0-9a-fA-F]{8,}", cand)
            if m: return bytes.fromhex(m.group(0)[2:])
    return None

def simulate(tx):
    try:
        w3.eth.call(tx); return "simulated OK"
    except Exception as e:
        b = _revert_bytes(e)
        try: return decode_revert(b) if b else f"revert ({str(e)[:100]})"
        except Exception: return f"revert ({str(e)[:100]})"

log = []
def send(step, role, tx, expect, fixed_gas=None):
    a = acct[role]
    tx = {**tx, "from": a.address, "chainId": CHAIN, "nonce": w3.eth.get_transaction_count(a.address), "gasPrice": w3.eth.gas_price}
    pre = simulate({k: v for k, v in tx.items() if k in ("from", "to", "data", "value")})
    tx["gas"] = fixed_gas or int(w3.eth.estimate_gas({k: v for k, v in tx.items() if k in ("from", "to", "data", "value")}) * 1.3)
    signed = a.sign_transaction(tx)
    entry = {"step": step, "sender_role": role, "sender": a.address, "expect": expect, "precheck": pre, "gas_limit": tx["gas"]}
    try:
        h = w3.eth.send_raw_transaction(signed.raw_transaction)
        rc = w3.eth.wait_for_transaction_receipt(h, timeout=180)
        blk = w3.eth.get_block(rc.blockNumber)
        ts = datetime.datetime.fromtimestamp(blk.timestamp, IST)
        entry.update({"hash": h.hex() if h.hex().startswith("0x") else "0x" + h.hex(), "block": rc.blockNumber,
                      "time_ist": ts.strftime("%Y-%m-%d %H:%M:%S IST"), "status": "success" if rc.status == 1 else "failed (reverted onchain)",
                      "gas_used": rc.gasUsed, "contract": rc.contractAddress})
        entry["explorer"] = f"{EXPLORER}/tx/{entry['hash']}" if MODE == "testnet" else "(local dry run)"
    except Exception as e:
        # The node may refuse a tx that would revert. Record that honestly; do not invent a hash.
        entry.update({"status": "node rejected (not mined)" if MODE == "testnet" else "reverted (local, not mined)",
                      "error": str(e).split("\n")[0][:200], "hash": None, "block": None, "time_ist": None, "explorer": None})
    mined_fail = entry.get("status") == "failed (reverted onchain)"
    rejected = "not mined" in entry.get("status", "")
    entry["matches_expectation"] = (expect == "pass" and entry.get("status") == "success") or (expect == "blocked" and (mined_fail or rejected))
    entry["landed_onchain"] = entry.get("hash") is not None and "not mined" not in entry.get("status", "")
    log.append(entry)
    print(f'{step:<34} {entry["status"]:<26} {(entry.get("hash") or "-")[:18]} blk {entry.get("block","-")}  precheck: {pre}')
    return entry

C = None
def call(fn, role, expect, fixed=None, step=""):
    return send(step, role, {"to": C.address, "data": fn._encode_transaction_data()}, expect, fixed)

for r in ["alice", "bob"]:
    send(f"fund {r} 0.05 USDr", "issuer", {"to": acct[r].address, "value": FUND_EACH}, "pass")
d = send("deploy DemoGateToken", "issuer", {"data": art["bytecode"]}, "pass")
C = w3.eth.contract(address=d["contract"], abi=art["abi"])
S_A = Web3.keccak(text="demo-subject-alice"); S_B = Web3.keccak(text="demo-subject-bob")
U = 10**18
call(C.functions.attest(acct["alice"].address, S_A, 2, b"BR", 0), "issuer", "pass", step="attest Alice (L2, BR)")
call(C.functions.attest(acct["bob"].address, S_B, 1, b"BR", 0), "issuer", "pass", step="attest Bob (L1, BR)")
call(C.functions.mint(acct["alice"].address, 1000 * U), "issuer", "pass", step="mint 1000 to Alice")
call(C.functions.transfer(acct["bob"].address, 100 * U), "alice", "pass", step="Alice -> Bob 100")
call(C.functions.transfer(acct["carol"].address, 50 * U), "alice", "blocked", FIXED_GAS_BLOCKED, step="Alice -> Carol 50 (not attested)")
# freeze first, so the blocked transfer has one cause only (Bob is still valid here)
call(C.functions.setFrozen(acct["alice"].address, True), "issuer", "pass", step="freeze Alice")
call(C.functions.transfer(acct["bob"].address, 10 * U), "alice", "blocked", FIXED_GAS_BLOCKED, step="Alice -> Bob 10 (Alice frozen)")
call(C.functions.redeem(10 * U), "alice", "blocked", FIXED_GAS_BLOCKED, step="Alice redeem 10 (Alice frozen)")
call(C.functions.setFrozen(acct["alice"].address, False), "issuer", "pass", step="unfreeze Alice")
# then revoke Bob: transfers stop, exit stays open
call(C.functions.revoke(acct["bob"].address), "issuer", "pass", step="revoke Bob")
call(C.functions.transfer(acct["alice"].address, 10 * U), "bob", "blocked", FIXED_GAS_BLOCKED, step="Bob -> Alice 10 (Bob revoked)")
call(C.functions.redeem(40 * U), "bob", "pass", step="Bob redeem 40 (Bob revoked)")

final = {r: str(C.functions.balanceOf(acct[r].address).call()) for r in ["alice", "bob", "carol"]}
final["totalSupply"] = str(C.functions.totalSupply().call())
out = {"mode": MODE, "chain_id": CHAIN, "contract": C.address, "addresses": {r: a.address for r, a in acct.items()},
       "first_block": min(e["block"] for e in log if e.get("block")), "last_block": max(e["block"] for e in log if e.get("block")),
       "final_balances_wei": final, "txs": log}
with open(f"runlog-{MODE}.json", "w") as f: json.dump(out, f, indent=1)
print("contract", C.address, "final", final, "all as expected:", all(e["matches_expectation"] for e in log))
if MODE == "local":
    from rebuild import rebuild
    print("--- keyless rebuild (local dry run) ---")
    rebuild(w3, C.address, out["first_block"], out["last_block"], "rebuild-local.json")
print("total gas used", sum(e.get("gas_used", 0) for e in log))
