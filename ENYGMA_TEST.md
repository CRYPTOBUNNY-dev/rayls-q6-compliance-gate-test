# What did my own test of Enygma Public (a testnet pilot) show?

Shielding and unshielding were public. In the shielded send, no wallet address, username or amount appeared.

On 5 Dec 2026 I ran one short flow in [Enygma Public](https://enygma-testnet.rayls.com/), the Rayls testnet pilot, between 11:15 and 11:28 IST. I used two fresh throwaway wallets, A and B, funded only by the app's testnet faucet. I logged in with each wallet, registered both, shielded test RLS and test USDr from A, sent 1.25 shielded USDr from A to B, and unshielded 1 USDr back to A's own address. All ten transactions succeeded. One relayer address submitted every Enygma step; Rayls' docs say Rayls runs the relayer.

A public observer could see the faucet payouts, both registrations (address plus username), both shields and the unshield: each showed the wallet address, the token and the amount on the explorer. That matches the app's own warning that shielding is public.

In the shielded send, neither wallet address, neither username nor the 1.25 USDr amount appeared anywhere in the transaction, its logs or its raw trace. The explorer showed a relayed call, nullifier, commitment and encrypted-note events, and gas paid from Enygma's shared vault. B's app still showed the 1.25 USDr arriving.

Enygma Public's send screen describes what the auditor sees. I did not open an auditor view, so I can only repeat: shielded from the public, not from the auditor. This is a limited test of a testnet pilot, with one payment and two wallets. It says nothing about production use, the cryptography or legal compliance.

| # | Step (5 Dec 2026) | Block | Time (IST) | Status | Public sees | Tx |
|---|---|---|---|---|---|---|
| 1 | Faucet pays A 5 USDr and 2,500 RLS | 27,011,888 | 11:15:26 | Success | A's address, amounts | [USDr](https://testnet-explorer.rayls.com/tx/0xb8d784733d5195a3c783dcb4c325883c0bb476d3347ba1aa0fb4aaf47ec47173), [RLS](https://testnet-explorer.rayls.com/tx/0xaaee32d2107745d255b1bae5dd10d3cfc260e2461d74f7f92e9c660b6c1fb0c3) |
| 2 | Register A | 27,012,065 | 11:17:02 | Success | A's address, username, public keys | [link](https://testnet-explorer.rayls.com/tx/0x88f397d4afe29b164963286603f6f323f4b1dc5049727370224024fc565d21e7) |
| 3 | A shields 1,500 RLS | 27,012,459 | 11:20:37 | Success | A's address, 1,500 RLS | [link](https://testnet-explorer.rayls.com/tx/0x048ccefbe865800f5943608fe1b738f9b62161fe3106e251e2dd1cfae31ac3d5) |
| 4 | A shields 3 USDr | 27,012,634 | 11:22:13 | Success | A's address, 3 USDr, fee | [link](https://testnet-explorer.rayls.com/tx/0x3e61f007d18ec683dea2b648da755c169d6d38f24103fb828d7e2ab57e501edc) |
| 5 | Faucet pays B 5 USDr and 2,500 RLS | 27,012,843 | 11:24:07 | Success | B's address, amounts | [USDr](https://testnet-explorer.rayls.com/tx/0xd1abb004d34de9ca5ff5e46772cc48454c28b3e3ee8511d60cca4eb2d0c87b0e), [RLS](https://testnet-explorer.rayls.com/tx/0xe432c42069d6101e63edeff410c89bcecde023820fb9078b933459ce74dd4573) |
| 6 | Register B | 27,012,888 | 11:24:31 | Success | B's address, username, public keys | [link](https://testnet-explorer.rayls.com/tx/0x82b579701243f0d4d0d684573d5954f744936b26315c7423f96f6f9938a69e5c) |
| 7 | A sends B 1.25 shielded USDr | 27,013,016 | 11:25:41 | Success | That a payment happened; gas from Enygma's shared vault | [link](https://testnet-explorer.rayls.com/tx/0xc49dece8f81ca61402784ba0fa3b2e92e413b96f424616c2e311677329f481b8) |
| 8 | A unshields 1 USDr to its own address | 27,013,243 | 11:27:45 | Success | A's address, 1 USDr, fee | [link](https://testnet-explorer.rayls.com/tx/0xea27f20338d42c86408f2b07105e89f5bbec139010f07a40fb70409d1cfb0adc) |

![Step 7 on the Rayls testnet explorer: the shielded send's only token transfers are gas, paid from Enygma's shared vault. No wallet address or USDr amount appears. Block 27,013,016, 5 Dec 2026, 11:25:41 IST.](images/enygma/explorer-shielded_send_A_to_B-transfers.png)

*Step 7 on the Rayls testnet explorer: the shielded send's only token transfers are gas, paid from Enygma's shared vault. No wallet address or USDr amount appears. Block 27,013,016, 5 Dec 2026, 11:25:41 IST.*

![Step 4, for contrast: shielding is public. A's address and the 3 USDr amount show. Block 27,012,634, 5 Dec 2026, 11:22:13 IST.](images/enygma/explorer-shield_usdr_A-transfers.png)

*Step 4, for contrast: shielding is public. A's address and the 3 USDr amount show. Block 27,012,634, 5 Dec 2026, 11:22:13 IST.*

All explorer screenshots, one per step plus its token-transfers tab, are in `images/enygma/`. Keys were throwaway, created for this test only, and are not in this repository.
