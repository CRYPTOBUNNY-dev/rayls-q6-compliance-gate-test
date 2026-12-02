# Phase 2, Test A: LIVE results (Rayls testnet 7295799)
Run completed 2 Dec 2026, 18:50:53 to 18:51:25 IST. The original files were lost when the box was replaced around 18:57 to 19:00 IST. This file was rebuilt at about 19:05 IST from my notes of the run and from the public chain; every hash, block and time below was re-read from the RPC. The numbers match demo/runlog-testnet.json, demo/rebuild-testnet.json and demo/README.md.

## Contract
- Name: CryptoBunny Rail Demo Gate (TEST ONLY), symbol CBGATE-TEST
- Address: 0x31f3681cdB5Addb52e30598506B6458F67355A93
- Explorer: https://testnet-explorer.rayls.com/address/0x31f3681cdB5Addb52e30598506B6458F67355A93
- Deploy tx: https://testnet-explorer.rayls.com/tx/0xd2ef369c9dee44785c9bae5cf67428bee59d3d59ee4a8ff13100f2f3dce061a6
- Deploy block 26,588,847 at 2026-12-02 18:50:57 IST, issuer nonce 2
- Source check: the rebuilt DemoGateToken.sol (solc 0.8.24, optimizer 200 runs, paris) compiles to the deployed runtime bytecode exactly, apart from the issuer address stored as an immutable.

## Wallets (throwaway EOAs, test-only; keys lost with the old box, never printed)
- issuer 0xC593D71205E3e45C1A04E38af6b39852a7d69B43
- Alice  0x15F88A92331668A7ca5918d218240b1cfec4AA63
- Bob    0xBD5f0929AA2fe7F583850009D6090514C32154Fe
- Carol  0x461b9C2510f8cf05838bF6eC17691d61A1A49842

## Transactions
Step 0 is the faucet payout that funded the issuer. Steps 1 to 15 are the scripted test. All four blocked calls landed onchain as failed transactions (the node did not reject them). Gas used for steps 1 to 15: 1,558,820 (about 0.075 USDr at 48 gwei), plus 0.10 USDr funded to Alice and Bob.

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

## Keyless rebuild (rebuild.py against https://testnet-rpc.rayls.com/, no keys)
- Range: blocks 26,588,840 to 26,588,898. Rerun again at about 19:05 IST after the box replacement with the same result.
- 9 events decoded, 4 failed calls found by scanning those blocks
- Rebuilt vs onchain: Alice 900 / 900, Bob 60 / 60, Carol 0 / 0, totalSupply 960 / 960
- Alice: attested level 2, BR, not revoked, not frozen. Bob: attested level 1, BR, revoked, not frozen.
- rebuild_matches_chain: True

## Source verification
Not verified. POST to the Blockscout flattened-code endpoint returned HTTP 404 "Address is not a smart-contract" at 18:52:57 and again at 18:59:39 IST. The explorer's indexed height stayed at 26,582,906 while the RPC head moved from 26,589,062 to 26,589,791, so the indexer looks stalled. The deploy is at 26,588,847. Retry demo/verify.py after the explorer passes that block.

## Explorer URL list
- Contract: https://testnet-explorer.rayls.com/address/0x31f3681cdB5Addb52e30598506B6458F67355A93
- Step 0 faucet: https://testnet-explorer.rayls.com/tx/0x6df722703fc288e5e16a4bc8ea2fc68adf0f8ef6ef3b9909d20b3f455c5df5db
- Step 1: https://testnet-explorer.rayls.com/tx/0xe2eb67a30acb3cfb9200baefc7052892696810b724ec704269806cc1aefdc9be
- Step 2: https://testnet-explorer.rayls.com/tx/0x77abff648721538de108162ada7830d80eb2141e7f4a1ef58091e4b38d9c5f67
- Step 3 deploy: https://testnet-explorer.rayls.com/tx/0xd2ef369c9dee44785c9bae5cf67428bee59d3d59ee4a8ff13100f2f3dce061a6
- Step 4: https://testnet-explorer.rayls.com/tx/0x4cb2169c1301b704182f744df3307cde2786cba7cfbd26eb0076427c0340a6da
- Step 5: https://testnet-explorer.rayls.com/tx/0x27cac99503ab09eeb68348589bbba3142e352953ec1b5b9d5c4f4dadf99b452b
- Step 6: https://testnet-explorer.rayls.com/tx/0xe340b4c62a900c340aaa5b90bd9ee0c87304d999e12193673ee3f3f4a3685469
- Step 7: https://testnet-explorer.rayls.com/tx/0x01b4d9758930d05f2924bd983ec5e7f59f8b96da5b9108d9a3b0a8ebc4577d26
- Step 8 blocked: https://testnet-explorer.rayls.com/tx/0x3ecac1888ca56d6b45945788fb3caf0392080c02421210d76add3e0b5a7d539e
- Step 9: https://testnet-explorer.rayls.com/tx/0xfc53944dd08a4eb6c69f88df2882a19feae991cc46f82e4aaec0e3437a5a5347
- Step 10 blocked: https://testnet-explorer.rayls.com/tx/0x1447d94e23528acc46d17bc0531123f937bbf7a2427ab219937b553ebbbc12c2
- Step 11 blocked: https://testnet-explorer.rayls.com/tx/0x79b5cb51a993f23fb2cee002bf3c802a1dcd3894e4dffae8daa3ae9339c86ec6
- Step 12: https://testnet-explorer.rayls.com/tx/0x49cebf12a0f610c20b2c1c7c95ec1e7f6ee76d2dc846702b3fa67b4034821433
- Step 13: https://testnet-explorer.rayls.com/tx/0x1bf0250817bbc496ed6713aec64e9366a5e327f191012e9c8b7b62ac37492b6c
- Step 14 blocked: https://testnet-explorer.rayls.com/tx/0x877939424a9976a548168c033f32ba4910cdb980d894c8671ef73981403d13f0
- Step 15: https://testnet-explorer.rayls.com/tx/0x01eb3ada2ec9c310ca70cab4d51dec4fe2c8684cd39f726f885419edf0a623f3

## What this test does NOT prove
- The quality of any real KYC, or who actually stands behind a wallet.
- Legal compliance with MiCA, the EU travel rule (TFR), FATF R.15/16, OFAC, Basel or any securities law. A contract enforces a rule; it does not license anyone.
- That TokenOne's module or any Rayls production contract behaves the same in every case; it shows the same pattern works on the Rayls chain.
- Anything about Rayls Private or Sovereign Networks, or about Enygma confidentiality.
- Resistance to attack: the demo is unaudited and the issuer is a single key (no multisig or timelock).

## Differences from the earlier in-memory dry run
- Outcomes, revert reasons, final balances and gas used (1,558,820) were the same.
- All four blocked transactions also landed onchain on testnet; the node did not reject them.
- Step 0 (faucet payout) exists only on the live run. The contract address equals the dry-run address because the same issuer key deployed at nonce 2 (CREATE = sender + nonce). The dry-run files were lost with the old box and are not recreated.

## Funding history (2 Dec 2026)
- 18:40 to 18:42 IST: three attempts at POST https://dapp-api-testnet.rayls.com/api/faucet/request after a valid sign-in (nonce 200, verify 201, session signedIn true) returned HTTP 400 "Wallet does not have permission to call this function. Please ensure FAUCET_WALLET_ROLE is granted." The faucet contract 0xf10A827AC3e930873AcE860bdBa2f310d802Da24 pays only through requestEthFor(address) from backend wallets holding FAUCET_WALLET_ROLE. No captcha was involved.
- 18:48:08 IST retry: HTTP 201, body {"id":"6b101a956adad11722b52303","walletAddress":"0xC593D71205E3e45C1A04E38af6b39852a7d69B43","requestedAt":"2026-12-02T13:18:13.204Z"}. Payout tx 0x6df72270...5db at block 26,588,543, 18:48:09 IST, 5 USDr, sent by backend wallet 0x89a6c920d68CF9f0D1344ea68dbD4d44c210CD8F.
- No faucet_error.png was made because the retry succeeded.

## Mainnet reads used in the article (read-only, 2 Dec 2026)
- TokenOne TKONE02 vault 0x870c2c4cfAf895f55163385813164E5808AE7029, compliance module proxy 0x7Aa92401dF4C0f52E744bB5C9d96CaF5aB07D026 (ComplianceModuleV2 implementation 0x539381daa5012B8E8cF91b79cD21865020cb7518).
- Module plugged into the vault: block 14,862,478, 20 Nov 2026 17:53 IST, tx 0xb4c872b3129f97ca86805f513140e618ba60366bc9de877b26d8c3cda77b522e, sent by EOA 0x14f918B1739E325ef588b725F1EE63c6215DB335.
- Subject 0x6618bf96d0aeddf35b30666ce34b01bb8e782c9db1d4b9cb1e923407e3115df3, jurisdiction BR (0x4252): attested 10 Oct 2026 19:02 IST (block 12,229,453, tx 0xceea075b95629f201ef4cee33eb1b9eeb61df828a7598d63544aad02e6593f1a, proxy contract 0x9B170C46e8f8B9E7706abca1045828dE45619e10, level 2); 20 Nov 2026 17:54 IST Safe 0x94bD10D7f58d02a4f01b9D45C52f1335df7A7892, level 1 (block 14,862,540, tx 0x13374c576c6510206ec25c3415fa7c63f7bba778474faaf1e8d8bb3676dd85d4); 20 Nov 2026 17:56 IST EOA 0xE6dfEdc5425EC7F61Af5D334EdDb990581037913, level 3 (block 14,862,617, tx 0xba37e01322ccf968dc5c24b4334bf1d5dd88d6ead0a3ef4096ba32e15cc1b9a6).
- eth_call simulation at block 15,634,359 (2 Dec 2026 15:59:57 IST), pre-gate EOA holder 0xa54f6ac333dC33EE1F315B758FF0508C756F66e0 (about 0.011 shares): transfer to or from an attested wallet reverts CannotTransfer (selector 0x0522e404); attested to attested passes; redeem by the pre-gate holder passes (maxRedeem equals the balance).
- First bound wallet, re-read from the 10 Oct tx logs on 2 Dec 2026: 0x9B170C46e8f8B9E7706abca1045828dE45619e10 (proxy contract; issued by EOA 0x14f9...B335).
