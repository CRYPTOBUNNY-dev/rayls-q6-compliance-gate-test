# CryptoBunny Rail Demo Gate (TEST ONLY), live on Rayls testnet

A throwaway teaching contract for Rayls Rail week 5, question 6. Not a Rayls product, no value, not audited, not a security.
It shows that WHO MAY TRANSACT (an attestation gate in the contract) and WHO MAY READ (anyone, on a public chain) are separate controls.

This README is generated from `runlog-testnet.json` and `rebuild-testnet.json`. Both were regenerated from public chain data on 2 Dec 2026 after the working box was replaced (see "Provenance").

- Chain ID: 7295799 (Rayls testnet), RPC https://testnet-rpc.rayls.com/
- Contract: `0x31f3681cdB5Addb52e30598506B6458F67355A93`
- Explorer (may lag): https://testnet-explorer.rayls.com/address/0x31f3681cdB5Addb52e30598506B6458F67355A93
- Block range of the scripted test: 26588840 to 26588898
- Wallets (throwaway EOAs, test-only): issuer `0xC593D71205E3e45C1A04E38af6b39852a7d69B43`, Alice `0x15F88A92331668A7ca5918d218240b1cfec4AA63`, Bob `0xBD5f0929AA2fe7F583850009D6090514C32154Fe`, Carol `0x461b9C2510f8cf05838bF6eC17691d61A1A49842`
- Compiler: solc 0.8.24, optimizer on, 200 runs, evmVersion paris. The source in this folder compiles to the same runtime bytecode as the deployed contract, except for the issuer address stored as an immutable.
- Source verification on the explorer: **not verified: explorer indexer stalled at block 26,582,906 (seen unchanged at 18:52:57, 18:55 and 18:59:39 IST); deploy is at 26,588,847** (HTTP 404: Address is not a smart-contract, last tried 2026-12-02 18:59:39 IST). Retry `python verify.py` once the explorer indexes block 26588847.

## Rules in the contract (DemoGateToken.sol)
- Send or receive needs: attested, not revoked, not expired, not frozen (both sides).
- Revoke/expiry stops transfers but never stops `redeem` (exit stays open).
- Freeze is enforcement: it stops transfers and `redeem` for that wallet.

## Transactions
Step 0 is the faucet payout that funded the issuer. Steps 1 to 15 are the scripted test. All four blocked calls landed onchain as failed transactions.

| # | Step | Sender | Expected | Result | Block | Time (IST) | Tx | Precheck (eth_call) |
|---|---|---|---|---|---|---|---|---|
| 0 | faucet payout to issuer (5 USDr) | faucet backend | pass | success | 26588543 | 2026-12-02 18:48:09 IST | [0x6df722703f…](https://testnet-explorer.rayls.com/tx/0x6df722703fc288e5e16a4bc8ea2fc68adf0f8ef6ef3b9909d20b3f455c5df5db) | n/a (backend call after HTTP 201 from POST /api/faucet/request at 18:48:08 IST) |
| 1 | fund alice 0.05 USDr | issuer | pass | success | 26588840 | 2026-12-02 18:50:53 IST | [0xe2eb67a30a…](https://testnet-explorer.rayls.com/tx/0xe2eb67a30acb3cfb9200baefc7052892696810b724ec704269806cc1aefdc9be) | simulated OK |
| 2 | fund bob 0.05 USDr | issuer | pass | success | 26588844 | 2026-12-02 18:50:56 IST | [0x77abff6487…](https://testnet-explorer.rayls.com/tx/0x77abff648721538de108162ada7830d80eb2141e7f4a1ef58091e4b38d9c5f67) | simulated OK |
| 3 | deploy DemoGateToken | issuer | pass | success | 26588847 | 2026-12-02 18:50:57 IST | [0xd2ef369c9d…](https://testnet-explorer.rayls.com/tx/0xd2ef369c9dee44785c9bae5cf67428bee59d3d59ee4a8ff13100f2f3dce061a6) | simulated OK |
| 4 | attest Alice (L2, BR) | issuer | pass | success | 26588851 | 2026-12-02 18:50:59 IST | [0x4cb2169c13…](https://testnet-explorer.rayls.com/tx/0x4cb2169c1301b704182f744df3307cde2786cba7cfbd26eb0076427c0340a6da) | simulated OK |
| 5 | attest Bob (L1, BR) | issuer | pass | success | 26588856 | 2026-12-02 18:51:02 IST | [0x27cac99503…](https://testnet-explorer.rayls.com/tx/0x27cac99503ab09eeb68348589bbba3142e352953ec1b5b9d5c4f4dadf99b452b) | simulated OK |
| 6 | mint 1000 to Alice | issuer | pass | success | 26588861 | 2026-12-02 18:51:05 IST | [0xe340b4c62a…](https://testnet-explorer.rayls.com/tx/0xe340b4c62a900c340aaa5b90bd9ee0c87304d999e12193673ee3f3f4a3685469) | simulated OK |
| 7 | Alice -> Bob 100 | alice | pass | success | 26588865 | 2026-12-02 18:51:07 IST | [0x01b4d97589…](https://testnet-explorer.rayls.com/tx/0x01b4d9758930d05f2924bd983ec5e7f59f8b96da5b9108d9a3b0a8ebc4577d26) | simulated OK |
| 8 | Alice -> Carol 50 (not attested) | alice | blocked | failed (reverted onchain) | 26588868 | 2026-12-02 18:51:09 IST | [0x3ecac1888c…](https://testnet-explorer.rayls.com/tx/0x3ecac1888ca56d6b45945788fb3caf0392080c02421210d76add3e0b5a7d539e) | TransferBlocked(alice, carol, OK, NOT_ATTESTED) |
| 9 | freeze Alice | issuer | pass | success | 26588872 | 2026-12-02 18:51:11 IST | [0xfc53944dd0…](https://testnet-explorer.rayls.com/tx/0xfc53944dd08a4eb6c69f88df2882a19feae991cc46f82e4aaec0e3437a5a5347) | simulated OK |
| 10 | Alice -> Bob 10 (Alice frozen) | alice | blocked | failed (reverted onchain) | 26588876 | 2026-12-02 18:51:13 IST | [0x1447d94e23…](https://testnet-explorer.rayls.com/tx/0x1447d94e23528acc46d17bc0531123f937bbf7a2427ab219937b553ebbbc12c2) | TransferBlocked(alice, bob, FROZEN, OK) |
| 11 | Alice redeem 10 (Alice frozen) | alice | blocked | failed (reverted onchain) | 26588880 | 2026-12-02 18:51:15 IST | [0x79b5cb51a9…](https://testnet-explorer.rayls.com/tx/0x79b5cb51a993f23fb2cee002bf3c802a1dcd3894e4dffae8daa3ae9339c86ec6) | RedeemBlocked(alice, FROZEN) |
| 12 | unfreeze Alice | issuer | pass | success | 26588885 | 2026-12-02 18:51:18 IST | [0x49cebf12a0…](https://testnet-explorer.rayls.com/tx/0x49cebf12a0f610c20b2c1c7c95ec1e7f6ee76d2dc846702b3fa67b4034821433) | simulated OK |
| 13 | revoke Bob | issuer | pass | success | 26588889 | 2026-12-02 18:51:20 IST | [0x1bf0250817…](https://testnet-explorer.rayls.com/tx/0x1bf0250817bbc496ed6713aec64e9366a5e327f191012e9c8b7b62ac37492b6c) | simulated OK |
| 14 | Bob -> Alice 10 (Bob revoked) | bob | blocked | failed (reverted onchain) | 26588893 | 2026-12-02 18:51:23 IST | [0x877939424a…](https://testnet-explorer.rayls.com/tx/0x877939424a9976a548168c033f32ba4910cdb980d894c8671ef73981403d13f0) | TransferBlocked(bob, alice, REVOKED, OK) |
| 15 | Bob redeem 40 (Bob revoked) | bob | pass | success | 26588898 | 2026-12-02 18:51:25 IST | [0x01eb3ada2e…](https://testnet-explorer.rayls.com/tx/0x01eb3ada2ec9c310ca70cab4d51dec4fe2c8684cd39f726f885419edf0a623f3) | simulated OK |

## Keyless rebuild (rebuild.py, public RPC only)
Events decoded: 9; failed calls found by block scan: 4; totalSupply rebuilt 960 vs onchain 960; rebuild matches chain: **True**.
Rebuild range: blocks 26588840 to 26588898.

| Wallet | Rebuilt balance | balanceOf | Attested | Revoked | Frozen |
|---|---|---|---|---|---|
| alice `0x15F88A92331668A7ca5918d218240b1cfec4AA63` | 900 | 900 | True | False | False |
| bob `0xBD5f0929AA2fe7F583850009D6090514C32154Fe` | 60 | 60 | True | True | False |
| carol `0x461b9C2510f8cf05838bF6eC17691d61A1A49842` | 0 | 0 | False | False | False |

Carol never received tokens (the transfer was blocked) and was never attested.

## Explorer URLs
- Contract: https://testnet-explorer.rayls.com/address/0x31f3681cdB5Addb52e30598506B6458F67355A93
- Step 0, faucet payout: https://testnet-explorer.rayls.com/tx/0x6df722703fc288e5e16a4bc8ea2fc68adf0f8ef6ef3b9909d20b3f455c5df5db
- Step 1, fund alice 0.05 USDr: https://testnet-explorer.rayls.com/tx/0xe2eb67a30acb3cfb9200baefc7052892696810b724ec704269806cc1aefdc9be
- Step 2, fund bob 0.05 USDr: https://testnet-explorer.rayls.com/tx/0x77abff648721538de108162ada7830d80eb2141e7f4a1ef58091e4b38d9c5f67
- Step 3, deploy DemoGateToken: https://testnet-explorer.rayls.com/tx/0xd2ef369c9dee44785c9bae5cf67428bee59d3d59ee4a8ff13100f2f3dce061a6
- Step 4, attest Alice (L2, BR): https://testnet-explorer.rayls.com/tx/0x4cb2169c1301b704182f744df3307cde2786cba7cfbd26eb0076427c0340a6da
- Step 5, attest Bob (L1, BR): https://testnet-explorer.rayls.com/tx/0x27cac99503ab09eeb68348589bbba3142e352953ec1b5b9d5c4f4dadf99b452b
- Step 6, mint 1000 to Alice: https://testnet-explorer.rayls.com/tx/0xe340b4c62a900c340aaa5b90bd9ee0c87304d999e12193673ee3f3f4a3685469
- Step 7, Alice -> Bob 100: https://testnet-explorer.rayls.com/tx/0x01b4d9758930d05f2924bd983ec5e7f59f8b96da5b9108d9a3b0a8ebc4577d26
- Step 8, Alice -> Carol 50 (not attested): https://testnet-explorer.rayls.com/tx/0x3ecac1888ca56d6b45945788fb3caf0392080c02421210d76add3e0b5a7d539e
- Step 9, freeze Alice: https://testnet-explorer.rayls.com/tx/0xfc53944dd08a4eb6c69f88df2882a19feae991cc46f82e4aaec0e3437a5a5347
- Step 10, Alice -> Bob 10 (Alice frozen): https://testnet-explorer.rayls.com/tx/0x1447d94e23528acc46d17bc0531123f937bbf7a2427ab219937b553ebbbc12c2
- Step 11, Alice redeem 10 (Alice frozen): https://testnet-explorer.rayls.com/tx/0x79b5cb51a993f23fb2cee002bf3c802a1dcd3894e4dffae8daa3ae9339c86ec6
- Step 12, unfreeze Alice: https://testnet-explorer.rayls.com/tx/0x49cebf12a0f610c20b2c1c7c95ec1e7f6ee76d2dc846702b3fa67b4034821433
- Step 13, revoke Bob: https://testnet-explorer.rayls.com/tx/0x1bf0250817bbc496ed6713aec64e9366a5e327f191012e9c8b7b62ac37492b6c
- Step 14, Bob -> Alice 10 (Bob revoked): https://testnet-explorer.rayls.com/tx/0x877939424a9976a548168c033f32ba4910cdb980d894c8671ef73981403d13f0
- Step 15, Bob redeem 40 (Bob revoked): https://testnet-explorer.rayls.com/tx/0x01eb3ada2ec9c310ca70cab4d51dec4fe2c8684cd39f726f885419edf0a623f3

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
