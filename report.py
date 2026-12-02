# Builds README.md and tests-run-table-testnet.md from the LIVE run logs so every number matches.
import json, sys, os
with open("runlog-testnet.json") as f: r = json.load(f)
with open("rebuild-testnet.json") as f: rb = json.load(f)
with open("faucet_payout.json") as f: faucet = json.load(f)
with open("verify-status.json") as f: verify = json.load(f)
X = "https://testnet-explorer.rayls.com"
names = {a.lower(): n for n, a in r["addresses"].items()}
def nice(t):
    t = str(t)
    for a, n in names.items(): t = t.replace(a, n)
    return t
rows = ["| # | Step | Sender | Expected | Result | Block | Time (IST) | Tx | Precheck (eth_call) |", "|---|---|---|---|---|---|---|---|---|",
        f"| 0 | {faucet['step_name']} | {faucet['sender_role']} | {faucet['expect']} | {faucet['status']} | {faucet['block']} | {faucet['time_ist']} | [{faucet['hash'][:12]}…]({faucet['explorer']}) | {faucet['precheck']} |"]
for i, e in enumerate(r["txs"], 1):
    rows.append(f"| {i} | {e['step']} | {e['sender_role']} | {e['expect']} | {e['status']} | {e['block']} | {e['time_ist']} | [{e['hash'][:12]}…]({X}/tx/{e['hash']}) | {nice(e['precheck'])} |")
table = "\n".join(rows)
holders = dict(rb["holders"]); carol = r["addresses"]["carol"]
if carol not in holders: holders[carol] = {"rebuilt": "0", "onchain_balanceOf": "0", "attestation": None, "frozen": False}
order = [r["addresses"][n] for n in ("alice", "bob", "carol")]
hold = "\n".join(
    f"| {names.get(h.lower(), h)} `{h}` | {int(holders[h]['rebuilt'])/1e18:g} | {int(holders[h]['onchain_balanceOf'])/1e18:g} | {bool(holders[h]['attestation'])} | {bool(holders[h]['attestation'] and holders[h]['attestation']['revoked'])} | {holders[h].get('frozen', False)} |"
    for h in order)
link = f"{X}/address/{r['contract']}"
urls = "\n".join(f"- Step {i}, {e['step']}: {X}/tx/{e['hash']}" for i, e in enumerate(r["txs"], 1))
readme = f"""# CryptoBunny Rail Demo Gate (TEST ONLY), live on Rayls testnet

A throwaway teaching contract for Rayls Rail week 5, question 6. Not a Rayls product, no value, not audited, not a security.
It shows that WHO MAY TRANSACT (an attestation gate in the contract) and WHO MAY READ (anyone, on a public chain) are separate controls.

This README is generated from `runlog-testnet.json` and `rebuild-testnet.json`. Both were regenerated from public chain data on 2 Dec 2026 after the working box was replaced (see "Provenance").

- Chain ID: {r['chain_id']} (Rayls testnet), RPC https://testnet-rpc.rayls.com/
- Contract: `{r['contract']}`
- Explorer (may lag): {link}
- Block range of the scripted test: {r['first_block']} to {r['last_block']}
- Wallets (throwaway EOAs, test-only): issuer `{r['addresses']['issuer']}`, Alice `{r['addresses']['alice']}`, Bob `{r['addresses']['bob']}`, Carol `{r['addresses']['carol']}`
- Compiler: solc 0.8.24, optimizer on, 200 runs, evmVersion paris. The source in this folder compiles to the same runtime bytecode as the deployed contract, except for the issuer address stored as an immutable.
- Source verification on the explorer: **{verify['status']}** (HTTP {verify['verify_http_status']}: {verify['verify_body']['message']}, last tried {verify['checked_at_ist']}). Retry `python verify.py` once the explorer indexes block {r['txs'][2]['block']}.

## Rules in the contract (DemoGateToken.sol)
- Send or receive needs: attested, not revoked, not expired, not frozen (both sides).
- Revoke/expiry stops transfers but never stops `redeem` (exit stays open).
- Freeze is enforcement: it stops transfers and `redeem` for that wallet.

## Transactions
Step 0 is the faucet payout that funded the issuer. Steps 1 to 15 are the scripted test. All four blocked calls landed onchain as failed transactions.

{table}

## Keyless rebuild (rebuild.py, public RPC only)
Events decoded: {rb['events']}; failed calls found by block scan: {len(rb['failed_calls'])}; totalSupply rebuilt {int(rb['totalSupply_rebuilt'])/1e18:g} vs onchain {int(rb['totalSupply_onchain'])/1e18:g}; rebuild matches chain: **{rb['rebuild_matches_chain']}**.
Rebuild range: blocks {rb['from_block']} to {rb['to_block']}.

| Wallet | Rebuilt balance | balanceOf | Attested | Revoked | Frozen |
|---|---|---|---|---|---|
{hold}

Carol never received tokens (the transfer was blocked) and was never attested.

## Explorer URLs
- Contract: {link}
- Step 0, faucet payout: {faucet['explorer']}
{urls}

## Provenance
- The test was run live on 2 Dec 2026 between 18:50:53 and 18:51:25 IST using `run_test.py testnet`.
- The working box was replaced around 18:57 to 19:00 IST, which deleted the original files and the throwaway keys. Nothing on chain was affected.
- Contract source, scripts, run logs and this README were rebuilt afterwards. The transaction hashes are the ones recorded at run time; the blocks, times, senders and statuses in `runlog-testnet.json` were re-read from the public RPC, and `rebuild.py` was rerun against the chain.
- `run_test.py` cannot repeat the run with the same wallets because the keys are gone. Anyone can rerun it with their own funded throwaway keys.

## Files
- DemoGateToken.sol, compile.py, build-artifact.json: source and build output
- run_test.py: the scripted test (`local` dry run or `testnet` live)
- rebuild.py: keyless reconstruction from the public RPC
- verify.py: explorer source verification
- faucet.py: faucet claim through the faucet's sign-in API
- report.py: generates this README from the logs
- runlog-testnet.json, rebuild-testnet.json, faucet_payout.json, verify-status.json: results
Keys are never stored in this folder.

## What this does NOT prove
- Anything about the quality of real-world KYC or who stands behind a wallet.
- Legal compliance with MiCA, the EU travel rule, FATF, OFAC or any securities law. A contract enforces a rule; it does not make an actor licensed.
- That TokenOne's or any Rayls production module behaves the same in every case; it shows the same pattern works.
- Anything about Rayls Private or Sovereign Networks, or about Enygma confidentiality.
- Resistance to attack: the demo is unaudited and the issuer is a single key (no multisig or timelock).
"""
open("README.md", "w").write(readme); open("tests-run-table-testnet.md", "w").write(table + "\n")
print("README.md written; contract", r["contract"], "blocks", r["first_block"], r["last_block"], "rebuild match", rb["rebuild_matches_chain"])
