# Keyless rebuild: reconstructs every balance, attestation, revoke, freeze and redemption of the demo
# token from the PUBLIC RPC only (no keys, no explorer API). It also lists failed calls to the contract
# by scanning blocks in the range, because reverted txs emit no events.
# Usage: rebuild.py <contract> <from_block> <to_block>     (defaults read from runlog-testnet.json)
import json, sys, datetime
from collections import defaultdict
from web3 import Web3

IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
with open("build-artifact.json") as f: ABI = json.load(f)["abi"]

def rebuild(w3, address, frm, to, out_path=None):
    C = w3.eth.contract(address=Web3.to_checksum_address(address), abi=ABI)
    evs = []
    for name in ["Transfer", "Attested", "Revoked", "FreezeSet", "Redeemed"]:
        for lg in getattr(C.events, name).get_logs(from_block=frm, to_block=to):
            evs.append(lg)
    evs.sort(key=lambda l: (l.blockNumber, l.logIndex))
    bal = defaultdict(int); att = {}; frozen = {}; timeline = []
    for l in evs:
        a = dict(l.args); n = l.event
        if n == "Transfer":
            if a["from"] != "0x0000000000000000000000000000000000000000": bal[a["from"]] -= a["value"]
            if a["to"] != "0x0000000000000000000000000000000000000000": bal[a["to"]] += a["value"]
        elif n == "Attested":
            att[a["wallet"]] = {"subject": "0x" + a["subject"].hex().replace("0x", ""), "level": a["level"],
                                "jurisdiction": a["jurisdiction"].decode(), "expiresAt": a["expiresAt"], "revoked": False}
        elif n == "Revoked": att[a["wallet"]]["revoked"] = True
        elif n == "FreezeSet": frozen[a["wallet"]] = a["frozen"]
        row = {"block": l.blockNumber, "tx": "0x" + l.transactionHash.hex().replace("0x", ""), "event": n,
               "args": {k: (("0x" + v.hex().replace("0x", "")) if isinstance(v, (bytes, bytearray)) and len(v) == 32 else (v.decode() if isinstance(v, (bytes, bytearray)) else v)) for k, v in a.items()}}
        timeline.append(row)
    failed = []
    for b in range(frm, to + 1):
        blk = w3.eth.get_block(b, full_transactions=True)
        for tx in blk.transactions:
            if tx["to"] and tx["to"].lower() == C.address.lower():
                rc = w3.eth.get_transaction_receipt(tx["hash"])
                if rc.status == 0:
                    fn, args = C.decode_function_input(tx.get("input", tx.get("data")))
                    failed.append({"block": b, "tx": "0x" + tx["hash"].hex().replace("0x", ""), "from": tx["from"],
                                   "call": f"{fn.fn_name}({', '.join(str(v) for v in args.values())})", "gas_used": rc.gasUsed,
                                   "time_ist": datetime.datetime.fromtimestamp(blk.timestamp, IST).strftime("%Y-%m-%d %H:%M:%S IST")})
    holders = sorted(set(list(bal) + list(att)))
    check = {h: {"rebuilt": str(bal[h]), "onchain_balanceOf": str(C.functions.balanceOf(h).call(block_identifier=to)),
                 "attestation": att.get(h), "frozen": frozen.get(h, False)} for h in holders}
    supply_rebuilt = sum(bal.values()); supply_chain = C.functions.totalSupply().call(block_identifier=to)
    ok = all(v["rebuilt"] == v["onchain_balanceOf"] for v in check.values()) and supply_rebuilt == supply_chain
    res = {"contract": C.address, "chain_id": w3.eth.chain_id, "from_block": frm, "to_block": to, "events": len(evs),
           "failed_calls": failed, "holders": check, "totalSupply_rebuilt": str(supply_rebuilt),
           "totalSupply_onchain": str(supply_chain), "rebuild_matches_chain": ok, "timeline": timeline}
    if out_path:
        with open(out_path, "w") as f: json.dump(res, f, indent=1, default=str)
    print(f"events {len(evs)}, failed calls {len(failed)}, holders {len(holders)}, totalSupply rebuilt {supply_rebuilt} vs chain {supply_chain}, match: {ok}")
    for h, v in check.items():
        a = v["attestation"]
        print(f"  {h}  balance {int(v['rebuilt'])/1e18:g}  attested {bool(a)}  revoked {a and a['revoked']}  level {a and a['level']}  jur {a and a['jurisdiction']}  frozen {v['frozen']}")
    for f_ in failed: print(f"  FAILED blk {f_['block']} {f_['call'][:70]} from {f_['from']}")
    return res

if __name__ == "__main__":
    if len(sys.argv) == 4:
        addr, frm, to = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    else:
        with open("runlog-testnet.json") as f: r = json.load(f)
        addr, frm, to = r["contract"], r["first_block"], r["last_block"]
    w3 = Web3(Web3.HTTPProvider("https://testnet-rpc.rayls.com", request_kwargs={"timeout": 60}))
    assert w3.eth.chain_id == 7295799
    rebuild(w3, addr, frm, to, "rebuild-testnet.json")
