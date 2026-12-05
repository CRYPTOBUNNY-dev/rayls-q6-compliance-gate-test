# How can institutions use DeFi and stay compliant?

> Rayls Rail week 5, question 6. Independent research, not official Rayls material. Last checked 5 Dec 2026.

Institutions can use DeFi and stay compliant when their own compliance checks are enforced through two separate controls: who may transact, and who may read the transactions. Rayls offers both controls: gated vaults such as TokenOne's TKONE02 on the Rayls Public Chain, Enygma Public (a testnet pilot) for payments shielded from the public but not from the auditor, and private networks. A token contract can enforce who may transact, as ERC-3643 tokens, BlackRock's BUIDL and Aave Horizon do. The ledger design decides who may read. A contract alone does not make anyone compliant, because rules such as MiCA and OFAC apply to the firms and people involved.

![How can institutions use DeFi and stay compliant? Rayls Deep Answer, tested on the Rayls testnet on 2 and 5 Dec 2026](images/cover.png)

Facts checked between 2 and 5 Dec 2026. Each source below carries its own date.

## What are the four ways to set the two controls?

![Summary table. Four ways institutions can set who may transact and who may read, with dated examples and the main trade-off of each. Privacy and auditor statements are specific to the named product.](images/table1_summary.png)

*Summary table. Four ways institutions can set who may transact and who may read, with dated examples and the main trade-off of each. Privacy and auditor statements are specific to the named product.*

| Setup | Who may transact | Who may read | Examples, status and date | Main trade-off |
|---|---|---|---|---|
| Plain public DeFi | Anyone | Anyone | Aave Horizon, supply side of its stablecoin pools (permissionless per [Aave docs](https://aave.com/docs/aave-v3/horizon), fetched 2 Dec 2026). | Deepest liquidity, but no eligibility check and full public visibility. |
| Gated token on a public chain | Only allowlisted or attested wallets | Anyone | [ERC-3643](https://eips.ethereum.org/EIPS/eip-3643) (Final, created 9 Jul 2021). [BlackRock BUIDL](https://securitize.io/blackrock/buidl) and [Ondo OUSG](https://docs.ondo.finance/qualified-access-products/ousg/eligibility-and-onboarding) (live, fetched 2 Dec 2026). [Aave Horizon](https://aave.com/blog/horizon-launch) collateral side (live since 26 Aug 2025). [J.P. Morgan JPMD](https://www.jpmorgan.com/payments/newsroom/jpm-coin-usd-deposit-token-institutional-clients) on Base (12 Nov 2025). On Rayls mainnet: TokenOne vault TKONE02 (pilot, read by me on 2 Dec 2026). | Eligibility is enforced, but balances and transfers stay public. |
| Open entry, restricted reading | Anyone who registers (registration fee 0 in my reads of 2 and 5 Dec 2026) | Public: accounts, shield and unshield amounts, and that a shielded payment happened. Auditor: Rayls docs say it can read shielded payments (check docs.rayls.com for the exact scope). | Rayls Enygma Public, a testnet pilot ([Rayls docs](https://docs.rayls.com/docs/enygma-public-who-sees-what), updated 11 Nov 2026). Public side tested by me on 5 Dec 2026; auditor view not observed. | Shielded from the public, not from the auditor. Docs say no contract can freeze or block funds. |
| Gated network | Approved participants only | Rayls Private Networks: the operator's audit key and the participant ([Rayls docs](https://docs.rayls.com/docs/auditing), 11 Nov 2026). Avalanche Spruce: not stated in its [launch post](https://kr.avax.network/blog/financial-institutions-join-avalanche-evergreen-subnet-spruce-to-drive-on-chain-finance-innovation). | Rayls Private and Sovereign Networks (Rayls docs, 22 Oct and 11 Nov 2026; documented, not tested by me). Avalanche Spruce ([launch post](https://kr.avax.network/blog/financial-institutions-join-avalanche-evergreen-subnet-spruce-to-drive-on-chain-finance-innovation), testnet, valueless tokens, Apr 2023). | Most control. Shared liquidity only if the ledger is bridged to a public chain ([Rayls docs](https://docs.rayls.com/docs/connecting-rayls-sovereign-to-the-public-chain), 22 Oct 2026). |

"Permissioned" and "private" are two different settings. In my view, treating them as one is a common mix-up.

## Why are "who may transact" and "who may read" separate questions?

A compliance officer usually asks two things about any venue. Can someone we have not onboarded trade with us? And who can see our positions and counterparties?

On a public EVM chain the first question has an answer in code: a token contract can refuse a transfer to a wallet with no valid attestation. That code says nothing about the second. Every balance, transfer and failed attempt stays public, because that is how the ledger works.

So when a project says "institutional DeFi", ask which of the two controls it sets.

![The two controls are independent. Each example sits where its own documentation or on-chain behaviour puts it. Rayls items follow Rayls docs unless marked as read on chain by me.](images/diagram_two_controls.png)

*The two controls are independent. Each example sits where its own documentation or on-chain behaviour puts it. Rayls items follow Rayls docs unless marked as read on chain by me.*

In text, if the image does not load:
- Gated, read by anyone: ERC-3643, BlackRock BUIDL, Ondo OUSG, Aave Horizon's collateral side, J.P. Morgan JPMD, and my demo gate on the Rayls testnet. On Rayls mainnet: TokenOne's TKONE02.
- Gated, reading restricted: Rayls Private Networks (the operator's audit key can read, per Rayls docs, 11 Nov 2026; not tested by me). Avalanche Spruce is not placed; its read model is not stated in its launch post (Apr 2023).
- Open, read by anyone: the supply side of Aave Horizon's stablecoin pools (permissionless per Aave docs, fetched 2 Dec 2026).
- Open, reading restricted: Rayls Enygma Public, a testnet pilot (shielded from the public, not from the auditor).

## How can a contract control who may transact?

In each of these products an issuer or transfer agent decides who is eligible, and the token contract enforces that decision on every transfer. What differs is how much identity data sits on chain.

ERC-3643 (T-REX) is an Ethereum standard (status Final) for permissioned security tokens. Each transfer is checked against an identity registry and a compliance module, and an agent can pause, freeze or force transfers. Documented in [EIP-3643](https://eips.ethereum.org/EIPS/eip-3643) (created 9 Jul 2021).

BlackRock's BUIDL moves only between wallets that Securitize, as transfer agent, has whitelisted after KYC and eligibility checks ([Securitize BUIDL page](https://securitize.io/blackrock/buidl), [whitelist API](https://developers.securitize.io/secid-api/whitelist-a-wallet), both fetched 2 Dec 2026). Ondo's docs say only onboarded investors can invest in, redeem, hold, transfer or receive OUSG ([Ondo docs](https://docs.ondo.finance/qualified-access-products/ousg/eligibility-and-onboarding), fetched 2 Dec 2026).

Aave Horizon, launched 26 Aug 2025, accepts tokenised fund collateral only from wallets the asset issuer allows, enforced by the asset's own contract, while stablecoin lenders can supply without permission ([Aave blog](https://aave.com/blog/horizon-launch), [Horizon docs](https://aave.com/docs/aave-v3/horizon)). I like this design because the gate sits on the restricted asset and leaves the rest of the market open.

Uniswap documents "permissioned pools" for v4. A permissions adapter holds the restricted token so the shared pool manager never does, and a hook checks a swap flag and a liquidity flag on every action. LP positions cannot be transferred, and the issuer can unwind a position if a holder loses eligibility ([Uniswap docs](https://developers.uniswap.org/docs/protocols/uniswap-labs-hooks/permissioned-pools/architecture), page undated, fetched 2 Dec 2026).

J.P. Morgan says its JPMD deposit token on Base lets only its institutional clients send and receive ([J.P. Morgan, 12 Nov 2025](https://www.jpmorgan.com/payments/newsroom/jpm-coin-usd-deposit-token-institutional-clients)).

Chainlink's ACE, which its docs describe as in beta, stores credential types such as kyc, kyb and aml against a cross-chain identity. Chainlink's own docs say the identity-to-address mapping is public on chain by design ([CCID concepts, updated 17 Jul 2026](https://docs.chain.link/ace/concepts/cross-chain-identity)).

Each of these products sets who may transact. None of them, by itself, shields anything from the public.

## What did my test of a compliance gate on the Rayls testnet show?

In my Rayls testnet run, the compliance gate decided who could move the demo token. Anyone could still read who held it, who tried to send it and why they were refused.

I built one small contract to test the first control and to see what it leaves open to readers. I used fresh wallets so every step has a link.

The contract is a demo token, "CryptoBunny Rail Demo Gate (TEST ONLY)", deployed on the Rayls public testnet (chain 7295799, as listed in [Rayls docs](https://docs.rayls.com/docs/try-enygma-public-on-testnet), updated 11 Nov 2026). It is my own teaching contract, not a Rayls product, and it has no value. The rules are simple:

1. A wallet can send or receive only if it is attested, not revoked, not expired and not frozen. Both sides are checked.
2. Revoking an attestation stops transfers but never stops redemption, so someone who loses eligibility can still exit.
3. A freeze is an enforcement action. It stops both transfers and redemption for that wallet.

All four wallets are fresh throwaway EOAs (externally owned accounts rather than Safes or contracts): an issuer, Alice, Bob and Carol. Alice and Bob get attested with country code BR. Carol never does. The keys existed only for this run and are gone, so I cannot repeat it myself. What you can check is the chain record and a rebuild script that needs no keys (`rebuild.py` in this repository).

Everything ran on 2 Dec 2026 between 18:50:53 and 18:51:25 IST, blocks 26,588,840 to 26,588,898. The issuer was funded by the official testnet faucet at 18:48:09 IST ([faucet payout, block 26,588,543](https://testnet-explorer.rayls.com/tx/0x6df722703fc288e5e16a4bc8ea2fc68adf0f8ef6ef3b9909d20b3f455c5df5db)).

| # | Step | Result | Block | Time (IST) | Reason the contract gave | Tx |
|---|---|---|---|---|---|---|
| 1 | Issuer sends Alice gas | Success | 26,588,840 | 18:50:53 | | [link](https://testnet-explorer.rayls.com/tx/0xe2eb67a30acb3cfb9200baefc7052892696810b724ec704269806cc1aefdc9be) |
| 2 | Issuer sends Bob gas | Success | 26,588,844 | 18:50:56 | | [link](https://testnet-explorer.rayls.com/tx/0x77abff648721538de108162ada7830d80eb2141e7f4a1ef58091e4b38d9c5f67) |
| 3 | Deploy the demo token | Success | 26,588,847 | 18:50:57 | | [link](https://testnet-explorer.rayls.com/tx/0xd2ef369c9dee44785c9bae5cf67428bee59d3d59ee4a8ff13100f2f3dce061a6) |
| 4 | Attest Alice (level 2, BR) | Success | 26,588,851 | 18:50:59 | | [link](https://testnet-explorer.rayls.com/tx/0x4cb2169c1301b704182f744df3307cde2786cba7cfbd26eb0076427c0340a6da) |
| 5 | Attest Bob (level 1, BR) | Success | 26,588,856 | 18:51:02 | | [link](https://testnet-explorer.rayls.com/tx/0x27cac99503ab09eeb68348589bbba3142e352953ec1b5b9d5c4f4dadf99b452b) |
| 6 | Mint 1,000 to Alice | Success | 26,588,861 | 18:51:05 | | [link](https://testnet-explorer.rayls.com/tx/0xe340b4c62a900c340aaa5b90bd9ee0c87304d999e12193673ee3f3f4a3685469) |
| 7 | Alice sends Bob 100 | Success | 26,588,865 | 18:51:07 | | [link](https://testnet-explorer.rayls.com/tx/0x01b4d9758930d05f2924bd983ec5e7f59f8b96da5b9108d9a3b0a8ebc4577d26) |
| 8 | Alice sends Carol 50 | Failed on chain | 26,588,868 | 18:51:09 | Carol not attested | [link](https://testnet-explorer.rayls.com/tx/0x3ecac1888ca56d6b45945788fb3caf0392080c02421210d76add3e0b5a7d539e) |
| 9 | Freeze Alice | Success | 26,588,872 | 18:51:11 | | [link](https://testnet-explorer.rayls.com/tx/0xfc53944dd08a4eb6c69f88df2882a19feae991cc46f82e4aaec0e3437a5a5347) |
| 10 | Frozen Alice sends Bob 10 | Failed on chain | 26,588,876 | 18:51:13 | Alice frozen | [link](https://testnet-explorer.rayls.com/tx/0x1447d94e23528acc46d17bc0531123f937bbf7a2427ab219937b553ebbbc12c2) |
| 11 | Frozen Alice redeems 10 | Failed on chain | 26,588,880 | 18:51:15 | Alice frozen | [link](https://testnet-explorer.rayls.com/tx/0x79b5cb51a993f23fb2cee002bf3c802a1dcd3894e4dffae8daa3ae9339c86ec6) |
| 12 | Unfreeze Alice | Success | 26,588,885 | 18:51:18 | | [link](https://testnet-explorer.rayls.com/tx/0x49cebf12a0f610c20b2c1c7c95ec1e7f6ee76d2dc846702b3fa67b4034821433) |
| 13 | Revoke Bob | Success | 26,588,889 | 18:51:20 | | [link](https://testnet-explorer.rayls.com/tx/0x1bf0250817bbc496ed6713aec64e9366a5e327f191012e9c8b7b62ac37492b6c) |
| 14 | Revoked Bob sends Alice 10 | Failed on chain | 26,588,893 | 18:51:23 | Bob revoked | [link](https://testnet-explorer.rayls.com/tx/0x877939424a9976a548168c033f32ba4910cdb980d894c8671ef73981403d13f0) |
| 15 | Revoked Bob redeems 40 | Success | 26,588,898 | 18:51:25 | Exit stays open | [link](https://testnet-explorer.rayls.com/tx/0x01eb3ada2ec9c310ca70cab4d51dec4fe2c8684cd39f726f885419edf0a623f3) |

![Step 8 on the Rayls testnet explorer: Alice's transfer to the unattested Carol shows Failed. Block 26,588,868, 2 Dec 2026, 18:51:09 IST.](images/step8_blocked_transfer.png)

*Step 8 on the Rayls testnet explorer: Alice's transfer to the unattested Carol shows Failed. Block 26,588,868, 2 Dec 2026, 18:51:09 IST.*

![Step 15: Bob, whose attestation was revoked, still redeems 40 tokens. Block 26,588,898, 2 Dec 2026, 18:51:25 IST.](images/step15_redeem_after_revoke.png)

*Step 15: Bob, whose attestation was revoked, still redeems 40 tokens. Block 26,588,898, 2 Dec 2026, 18:51:25 IST.*

![The explorer shows the demo contract source as verified (exact match), compiler 0.8.24, checked 5 Dec 2026.](images/contract_verified.png)

*The explorer shows the demo contract source as verified (exact match), compiler 0.8.24, checked 5 Dec 2026.*

Contract: [0x31f3681cdB5Addb52e30598506B6458F67355A93](https://testnet-explorer.rayls.com/address/0x31f3681cdB5Addb52e30598506B6458F67355A93). I read every result from the public RPC on 2 Dec 2026, and on 5 Dec 2026 all 16 transaction pages on the testnet explorer showed the same blocks, times and statuses.

I ordered the steps so each failure has exactly one cause. In a first dry run I froze Alice after Bob was already revoked, so her failed transfer had two reasons. I moved the freeze earlier.

After the run, a second script with no keys read only the public RPC for those 59 blocks and rebuilt the picture: 9 events and all 4 failed calls. Balances came out as Alice 900, Bob 60, Carol 0, with a total supply of 960, matching the contract's own `balanceOf` and `totalSupply`. Bob's revocation, Alice's level and both country codes were visible too.

This test says nothing about the quality of real KYC or who actually controls a wallet. It is not evidence of legal compliance with any rule. It shows the pattern works on the Rayls testnet. It does not show that any production contract behaves the same in every case. The demo is also unaudited and has a single issuer key.

## Does the same pattern work live on Rayls mainnet?

TKONE02 on Rayls mainnet would refuse a transfer between an attested and an unattested wallet, in both directions. That result comes from my simulated calls on 2 Dec 2026, not from sent transactions.

TokenOne, a Brazilian issuer, has tokenised debentures on the Rayls Public Chain. Rayls says the first three are worth R$35M ([Rayls blog, 11 Nov 2026](https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain?utm_source=github&utm_medium=community&utm_campaign=the_rail&utm_content=cryptobunny); Rayls' figure, which I did not test).

I read one of its vaults, TKONE02 ([0x870c…7029](https://explorer.rayls.com/address/0x870c2c4cfAf895f55163385813164E5808AE7029)), and the compliance module behind it ([0x7Aa9…D026](https://explorer.rayls.com/address/0x7Aa92401dF4C0f52E744bB5C9d96CaF5aB07D026), a proxy). I checked both contracts on the explorer and found:

- A `setCompliance` call on the vault pointed it at this module on 20 Nov 2026, 17:53 IST ([tx, block 14,862,478](https://explorer.rayls.com/tx/0xb4c872b3129f97ca86805f513140e618ba60366bc9de877b26d8c3cda77b522e)).
- The source of TKONE02's compliance module keeps personal data off chain. A wallet maps to an opaque subject id, and the subject holds an attestation with a level, a country code and an expiry.
- The module recorded three attestations for one subject with country code BR, on 10 Oct 2026 ([tx](https://explorer.rayls.com/tx/0xceea075b95629f201ef4cee33eb1b9eeb61df828a7598d63544aad02e6593f1a)) and 20 Nov 2026 ([tx](https://explorer.rayls.com/tx/0x13374c576c6510206ec25c3415fa7c63f7bba778474faaf1e8d8bb3676dd85d4), [tx](https://explorer.rayls.com/tx/0xba37e01322ccf968dc5c24b4334bf1d5dd88d6ead0a3ef4096ba32e15cc1b9a6)).

On 5 Dec 2026 I rechecked the public records. The `setCompliance` and three `attest` transactions listed above still show as successful on the Rayls explorer with the same blocks and times, and both contracts show as verified there (the vault as an exact match; the module, a proxy, as a partial match, with its implementation an exact match).

Separately, I simulated calls with `eth_call` at block 15,634,359 (2 Dec 2026, 15:59 IST). These were simulations, not sent transactions. The public node no longer serves state at that block, so anyone repeating this has to run the calls at the current block (I did not rerun the simulations on 5 Dec 2026). The results:

- A transfer between two attested wallets would pass.
- A transfer between an attested wallet and an unattested one would be refused in both directions.

The module keeps the person's identity off chain behind an id. What stays public is which wallets share that id and its country code, the same trade-off Chainlink's docs describe for its identity design. Gating protects eligibility; reading privacy needs the second control.

The terms for vaults on Rayls add the off-chain part. Before a first deposit they require self-attested status and location, a geolocation check and KYC, plus wallet screening against blockchain analytics. Shares can be frozen if a wallet is later flagged ([terms for vaults on Rayls, last modified 1 Oct 2026](https://dapp.rayls.com/vaults/terms)).

For the launch deposits, Rayls says a KYC check with Sumsub was required and the pilot was capped at R$100,000 ([Rayls blog, 15 Oct 2026](https://www.rayls.com/blog/first-vault-on-rayls-launch-deposits-open?utm_source=github&utm_medium=community&utm_campaign=the_rail&utm_content=cryptobunny)). I have not tied that post to TKONE02 specifically. All of this is Rayls' published policy and figures, and I did not test any of it.

## What does connecting a private ledger to the public chain enable for an institution?

As the Rayls docs describe it, connecting a Rayls Sovereign ledger directly to the Rayls Public Chain lets an institution keep its book private, distribute a token publicly, carry its KYC gate into the bridge, avoid stranded transfers and reach open DeFi liquidity ([Rayls docs, connecting Rayls Sovereign to the Rayls Public Chain](https://docs.rayls.com/docs/connecting-rayls-sovereign-to-the-public-chain), updated 22 Oct 2026, and [introducing the Rayls Public Chain](https://docs.rayls.com/docs/a-warm-intro-do-rayls-public-chain), updated 25 Nov 2026). I did not test the bridge.

An institution's own ledger is called a Rayls Sovereign ledger, and Rayls documents two routes out of it. The first goes through a shared Private Network Hub to other institutions. The second is a direct one-to-one link to the Rayls Public Chain that skips the Hub (same connecting-docs page).

- The issuer registers a token in its own ledger and activates it, and a mirror token is then deployed automatically on the public chain, so the book stays private while the token is distributed publicly. Sending to the public chain locks the tokens on the private side and mints them on the public side. Coming back burns them on the public side and unlocks the originals.
- Only users registered in the ledger's user governance contract can send tokens to the public chain. The docs say this is how KYC and compliance requirements are carried into the bridge itself.
- Every message carries a pre-built revert payload, so a failed transfer returns the tokens to the sender instead of leaving them half moved.
- Rayls describes the Public Chain as the connection between Sovereign ledgers and open DeFi liquidity ([Rayls docs, introducing the Rayls Public Chain](https://docs.rayls.com/docs/a-warm-intro-do-rayls-public-chain), updated 25 Nov 2026).

Two points matter for the second control. Message encryption is always on for the Private Network route and optional on this route (same docs page). And a mirror token on the public chain sits on a public ledger, so its transfers are readable unless it is shielded. In the docs I read, shielded payments on the Public Chain are Enygma Public, a testnet pilot, which its docs say needs no Rayls Sovereign ledger and no Private Network ([Rayls docs, Enygma Public](https://docs.rayls.com/docs/enygma-public), updated 11 Nov 2026). Whether a bridged token can be shielded there is an open question below.

Who runs the public side matters to a compliance team too. The Rayls site showed "currently seven active validators and growing" on 5 Dec 2026 ([Rayls, What is Rayls](https://www.rayls.com/what-is-rayls?utm_source=github&utm_medium=community&utm_campaign=the_rail&utm_content=cryptobunny), fetched 5 Dec 2026). The Public Chain launched on 30 Apr 2026 with a permissioned validator set under the Rayls Foundation's control, and external partners can apply to join. Rayls' docs, updated 22 Oct 2026, also state a plan to grow the set to about 20 across 2026 ([Rayls docs, run a validator](https://docs.rayls.com/docs/running-a-rayls-public-chain-validator)). I did not verify the count on chain.

## How can a ledger control who may read?

Rayls has two designs here, and they sit in different places on the diagram.

Enygma Public (a testnet pilot) shields payments from the public, not from the auditor. Rayls' docs say the auditor can read shielded payments ([Rayls docs: Enygma Public, who sees what](https://docs.rayls.com/docs/enygma-public-who-sees-what), updated 11 Nov 2026). On the testnet, Rayls is the auditor ([Rayls docs, Enygma Public](https://docs.rayls.com/docs/enygma-public), updated 11 Nov 2026). Shielding, unshielding and registering are public: the address, token and amount show on chain. For a shielded payment the public sees that it happened, and nothing about who paid, who received or how much.

On who can change the rules, the docs for Enygma Public (a testnet pilot) say no contract can freeze, pause or block funds, and that only an upgrade by the owner multisig could change the rules of the registry or of Enygma's shared vault. The relayer, run by Rayls, can refuse to relay a transaction, but the vaults accept a valid proof from anyone ([Rayls docs: Enygma Public, who sees what](https://docs.rayls.com/docs/enygma-public-who-sees-what), updated 11 Nov 2026).

Enygma Public is documented by Rayls as a testnet pilot. I tested the public side on 5 Dec 2026 (next section). I did not test the freeze claims or the upgrade path.

So Enygma Public (a testnet pilot) sits in the opposite corner from my demo token: open to transact, restricted to read. For a compliance team the trade is open access to transact, with oversight through the deployment's auditor access, which Rayls holds on the testnet (Rayls docs).

I checked the parts visible on chain. On 2 Dec 2026 at 15:56 IST (testnet block about 26,569,863), the user registry at [0xA473…19e9](https://testnet-explorer.rayls.com/address/0xA473291FFb33e2276F364fAE169f03c4406719e9) showed:

- Registration was open to anyone with a fee of 0.
- The registry had 556 registered users and 7 auditor accounts. When I read it again on 5 Dec 2026 at 10:56 IST (testnet block 27,009,783) it had 568 users, 7 auditor accounts and a fee of 0. Rayls' docs say auditors share one key and an existing auditor can add new ones ([Rayls docs, Enygma Public who sees what](https://docs.rayls.com/docs/enygma-public-who-sees-what), updated 11 Nov 2026). I did not trace who holds the seven accounts.
- Only a user can unregister itself.
- Enygma Public's registry has no allowlist function and no freeze function.

That is consistent with the docs. It does not prove anything about the encryption itself.

Rayls Private Networks and Rayls Sovereign ledgers are gated on both controls. According to Rayls' docs on [freezing participants](https://docs.rayls.com/docs/freezing-participants) and [auditing](https://docs.rayls.com/docs/auditing) (updated 22 Oct and 11 Nov 2026):

- The operator can mark a participant as frozen at the hub. That blocks its cross-chain messages, Enygma transfers and delivery versus payment, but activity inside the participant's own chain continues.
- Rayls' docs describe one audit key per Private Network, held by the operator. For the exact scope of that access, check docs.rayls.com.

I did not test this.

## What did my own test of Enygma Public (a testnet pilot) show?

In my test of Enygma Public on the testnet, the shielded send showed no wallet address, username or amount on chain. Shielding and unshielding were public.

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

![Step 7 on the Rayls testnet explorer: the shielded send's only token transfers are gas, paid from Enygma's shared vault. No wallet address or USDr amount appears. Block 27,013,016, 5 Dec 2026, 11:25:41 IST.](images/enygma_step7_shielded_send.png)

*Step 7 on the Rayls testnet explorer: the shielded send's only token transfers are gas, paid from Enygma's shared vault. No wallet address or USDr amount appears. Block 27,013,016, 5 Dec 2026, 11:25:41 IST.*

![Step 4, for contrast: shielding is public. A's address and the 3 USDr amount show. Block 27,012,634, 5 Dec 2026, 11:22:13 IST.](images/enygma_step4_shield_usdr.png)

*Step 4, for contrast: shielding is public. A's address and the 3 USDr amount show. Block 27,012,634, 5 Dec 2026, 11:22:13 IST.*

## Where does Rayls fit among these options?

[Rayls](https://www.rayls.com/?utm_source=github&utm_medium=community&utm_campaign=the_rail&utm_content=cryptobunny) is one place where the two controls can be set separately: a gated vault on the public chain (TokenOne's TKONE02, on mainnet), a shielded design with an auditor (Enygma Public, a testnet pilot) and private networks with an operator key (documented), plus a documented one-to-one bridge from a private ledger to the public chain. It is not the only route. The Ethereum products above set the first control without the second. I tested the first control on the Rayls testnet and read it on mainnet. For the second, I tested only the public side of Enygma Public, a testnet pilot.

## Which compliance rule applies to whom?

Each rule below applies to a named kind of firm or instrument.

![What MiCA, the EU travel rule, FATF, Basel and OFAC actually apply to, and what they do not apply to by themselves.](images/table2_rules.png)

*What MiCA, the EU travel rule, FATF, Basel and OFAC actually apply to, and what they do not apply to by themselves.*

| Rule | Applies to | Does not, by itself, apply to | Status and date | Source |
|---|---|---|---|---|
| MiCA, Reg. (EU) 2023/1114 | Issuers and offerors of crypto-assets, and crypto-asset service providers (CASPs), in the EU | Crypto-assets that are financial instruments, or deposits (Art. 2(4)). Services provided in a fully decentralised way (Recital 22; the Regulation does not define the term). | Fully applicable since 30 Dec 2024. ESMA asked on 30 Sep 2026 for a narrow definition of "fully decentralised". | [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2023/1114/oj), [ESMA](https://www.esma.europa.eu/sites/default/files/2026-09/ESMA75-113276571-1721_Response_to_the_EC_consultation_MiCA_regulation_review.pdf) |
| EU transfer of funds rule, Reg. (EU) 2023/1113 | CASPs: originator and beneficiary data on every crypto transfer; ownership checks on self-hosted addresses above EUR 1,000 | A smart contract or a self-hosted wallet. The duty sits with the CASP. | Applies since 30 Dec 2024. | [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A32023R1113) |
| FATF R.15 and R.16 (travel rule) | Countries, which must apply them to virtual asset service providers (VASPs). In DeFi, persons with control or sufficient influence. | Arrangements with no identifiable controller (FATF DeFi report, 21 Jul 2026). | R.16 revised 18 Jun 2025, effective by the end of 2030. | [FATF R.16](https://www.fatf-gafi.org/en/publications/Fatfrecommendations/update-Recommendation-16-payment-transparency-june-2025.html), [FATF DeFi report](https://www.fatf-gafi.org/en/publications/Virtualassets/targeted-report-decentralised-finance-2026.html) |
| Basel crypto standard (SCO60) | Banks' capital for crypto exposures | Non-banks. It prices exposures rather than banning them. | Implementation date 1 Jan 2026. On 3 Dec 2026 the Basel Committee said its targeted review continues, with an update due in Q1 2027. | [BIS, Jul 2024](https://www.bis.org/publications/202407-standards-cryptoasset-standard-amendments.pdf), [BIS, 3 Dec 2026](https://www.bis.org/media-releases/20261203-basel-committee-review-prudential-standard-banks-cryptoasset-exposures) |
| OFAC sanctions | US persons, with strict liability | Non-US persons with no US nexus | Guidance Oct 2021. | [OFAC](https://ofac.treasury.gov/system/files/126/virtual_currency_guidance_brochure.pdf) |

Applying this to the examples above:

- Rayls' blog describes TokenOne's debentures as securities issued within Brazil's securities rules, and notes the CVM's 2023 position that receivable-backed tokens can be securities ([Rayls blog, 11 Nov 2026](https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain?utm_source=github&utm_medium=community&utm_campaign=the_rail&utm_content=cryptobunny)). In the EU, a token that is a financial instrument falls under MiFID II rules and outside MiCA.
- A token that is legally a bank deposit, as J.P. Morgan describes JPMD, would sit outside MiCA under Art. 2(4) if offered in the EU. Whether a token counts as a deposit depends on its legal terms.
- A bank holding any of these would apply its supervisor's Basel-based capital rules, which depend on how the asset is classified.
- A firm acting as a CASP or VASP carries the travel rule duties wherever it sits in the flow.

A contract can enforce the firm's onboarding decision on every transfer. The firm's duties stay.

## What checklist can an institution use?

1. What is the asset legally (security, deposit, e-money token, other)? That decides the rulebook.
2. Which firm in the flow is regulated (issuer, CASP, bank, transfer agent)? That decides who carries the duty.
3. Who may transact? Pick the gate: token-level allowlist, attestation with expiry, pool-level hook or a whole gated network.
4. What must stay open? Decide whether redemption survives a lost eligibility, as in my test, and what a freeze should stop.
5. Who may read? Decide whether public visibility is acceptable, or whether you need an auditor-only view like Enygma Public (a testnet pilot, so not production) or an operator view like a Rayls Private Network.
6. Who holds the override keys, and is it one key, a multisig or a timelock?

## What do my tests prove, and what do they not prove?

Tested by me: on the Rayls testnet, a contract I wrote could decide who moves a token, keep exit open for someone who lost eligibility, and leave every refusal readable by anyone. The mainnet reads show a production vault gating transfers by attestation. My Enygma Public test, one payment on a testnet pilot, showed the public seeing addresses and amounts when shielding and unshielding, but not who paid whom or how much in the shielded send.

My tests do not show that any setup is legally compliant, that real KYC works, or what the Enygma auditor sees. For that I rely on Rayls' docs and say so.

## What is still unanswered?

- Can a gated token like my demo be shielded into Enygma Public (a testnet pilot)? Enygma's shared vault code takes any ERC-20 address as a token id, but deposits come through a trusted forwarder or settler role, and I do not know whether the app supports custom tokens.
- Can a token bridged from a Rayls Sovereign ledger be shielded in Enygma Public, the testnet pilot? The docs I read do not say.
- The Basel Committee's targeted review of its cryptoasset standard is still running, with an update due in the first quarter of 2027. It could change the bank capital picture after this piece is published.
- The read model for Avalanche Spruce is not stated in its launch post (Apr 2023), so I do not claim either way.

## Sources

Other pages cited in the text are linked where they appear.

Regulators and standards:
- MiCA, Reg. (EU) 2023/1114: https://eur-lex.europa.eu/eli/reg/2023/1114/oj
- FATF targeted report on DeFi, 21 Jul 2026: https://www.fatf-gafi.org/en/publications/Virtualassets/targeted-report-decentralised-finance-2026.html
- BIS, Basel Committee review of the cryptoasset standard, 3 Dec 2026: https://www.bis.org/media-releases/20261203-basel-committee-review-prudential-standard-banks-cryptoasset-exposures
- OFAC virtual currency guidance, Oct 2021: https://ofac.treasury.gov/system/files/126/virtual_currency_guidance_brochure.pdf

Projects:
- ERC-3643: https://eips.ethereum.org/EIPS/eip-3643
- Aave Horizon, 26 Aug 2025: https://aave.com/blog/horizon-launch
- Securitize BUIDL (fetched 2 Dec 2026): https://securitize.io/blackrock/buidl

Rayls docs:
- Enygma Public (updated 11 Nov 2026): https://docs.rayls.com/docs/enygma-public
- Enygma Public who sees what (updated 11 Nov 2026): https://docs.rayls.com/docs/enygma-public-who-sees-what
- Auditing (updated 11 Nov 2026): https://docs.rayls.com/docs/auditing
- Freezing participants (updated 22 Oct 2026): https://docs.rayls.com/docs/freezing-participants
- Run a validator (updated 22 Oct 2026): https://docs.rayls.com/docs/running-a-rayls-public-chain-validator
- Introducing the Rayls Public Chain (updated 25 Nov 2026): https://docs.rayls.com/docs/a-warm-intro-do-rayls-public-chain
- Connecting Rayls Sovereign to the Rayls Public Chain (updated 22 Oct 2026): https://docs.rayls.com/docs/connecting-rayls-sovereign-to-the-public-chain

Rayls posts and pages:
- TokenOne on Rayls, 11 Nov 2026: https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain?utm_source=github&utm_medium=community&utm_campaign=the_rail&utm_content=cryptobunny
- First vault launch deposits, 15 Oct 2026: https://www.rayls.com/blog/first-vault-on-rayls-launch-deposits-open?utm_source=github&utm_medium=community&utm_campaign=the_rail&utm_content=cryptobunny
- Terms for vaults on Rayls, last modified 1 Oct 2026: https://dapp.rayls.com/vaults/terms
- What is Rayls (validator count, fetched 5 Dec 2026): https://www.rayls.com/what-is-rayls?utm_source=github&utm_medium=community&utm_campaign=the_rail&utm_content=cryptobunny

Contracts and my tests:
- TKONE02 vault: https://explorer.rayls.com/address/0x870c2c4cfAf895f55163385813164E5808AE7029
- TKONE02 compliance module (proxy): https://explorer.rayls.com/address/0x7Aa92401dF4C0f52E744bB5C9d96CaF5aB07D026
- Demo contract on testnet: https://testnet-explorer.rayls.com/address/0x31f3681cdB5Addb52e30598506B6458F67355A93
- Scripts, run logs and the keyless rebuild: this repository (see [TEST_RUN.md](TEST_RUN.md))

Disclosure: This is my own research, not financial or legal advice.

## Repository contents

- [TEST_RUN.md](TEST_RUN.md): the full record of the 2 Dec 2026 testnet run, with all 16 transactions
- [ENYGMA_TEST.md](ENYGMA_TEST.md) and `enygma-steps.json`: the 5 Dec 2026 Enygma Public testnet pilot test (two throwaway wallets, faucet funds only), with explorer screenshots in `images/enygma/`
- `DemoGateToken.sol`, `compile.py`, `build-artifact.json`: the demo gate contract and its build output
- `run_test.py`, `rebuild.py`, `verify.py`, `faucet.py`, `report.py`: the scripted test and the keyless rebuild
- `recheck_live.py`: read-only recheck of the public records (no keys)
- `runlog-testnet.json`, `rebuild-testnet.json`, `faucet_payout.json`, `verify-status.json`: results
- `images/`: the graphics and explorer screenshots used above

Keys are never stored in this repository. The demo token is a teaching contract with no value, not a Rayls product.
