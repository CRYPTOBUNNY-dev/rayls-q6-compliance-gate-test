# Claims testnet USDr gas from the Rayls testnet faucet via its sign-in-with-Ethereum API, using a throwaway key. Never prints keys.
# Needs /workspace/rayls-notes/keys/week5-<role>.json (the original keys were lost when the box was replaced on 2 Dec 2026).
import json, sys, datetime, requests
from eth_account import Account
from eth_account.messages import encode_defunct
from web3 import Web3
role = sys.argv[1] if len(sys.argv) > 1 else "issuer"
k = json.load(open(f"/workspace/rayls-notes/keys/week5-{role}.json"))
acct = Account.from_key(k["key"])
API = "https://dapp-api-testnet.rayls.com/api"
w3 = Web3(Web3.HTTPProvider("https://testnet-rpc.rayls.com"))
s = requests.Session(); s.headers.update({"Origin": "https://dapp-testnet.rayls.com", "Referer": "https://dapp-testnet.rayls.com/faucet"})
r = s.get(API + "/auth/nonce"); nonce = r.text.strip().strip('"')
try: nonce = json.loads(r.text).get("nonce", nonce)
except Exception: pass
now = datetime.datetime.now(datetime.timezone.utc); exp = now + datetime.timedelta(minutes=10)
iso = lambda d: d.strftime("%Y-%m-%dT%H:%M:%S.") + f"{d.microsecond//1000:03d}Z"
msg = (f"dapp-testnet.rayls.com wants you to sign in with your Ethereum account:\n{acct.address}\n\n"
       f"Sign in with your wallet to stake on Rayls.\n\nURI: https://dapp-testnet.rayls.com\nVersion: 1\nChain ID: {w3.eth.chain_id}\n"
       f"Nonce: {nonce}\nIssued At: {iso(now)}\nExpiration Time: {iso(exp)}")
sig = acct.sign_message(encode_defunct(text=msg)).signature.hex()
if not sig.startswith("0x"): sig = "0x" + sig
v = s.post(API + "/auth/verify", json={"message": msg, "signature": sig}); print("verify", v.status_code)
print("session", s.get(API + "/auth/session").text[:200])
f = s.post(API + "/faucet/request"); print("faucet", f.status_code, f.text[:300])
