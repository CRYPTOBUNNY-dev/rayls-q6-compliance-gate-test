"""Fresh read-only live checks (no keys). Run: chain/.venv/bin/python verify/recheck_live.py"""
import json,urllib.request,datetime
from web3 import Web3
def ist(): return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).strftime('%Y-%m-%d %H:%M:%S IST')
print('run at',ist())
w=Web3(Web3.HTTPProvider('https://testnet-rpc.rayls.com/',request_kwargs={'headers':{'User-Agent':'Mozilla/5.0','Content-Type':'application/json'}}))
bn=w.eth.block_number;print('testnet block',bn)
R=Web3.to_checksum_address('0xA473291FFb33e2276F364fAE169f03c4406719e9')
abi=[{"name":n,"type":"function","stateMutability":"view","inputs":[],"outputs":[{"type":t}]} for n,t in [("getUserCount","uint256"),("getAuditorAccounts","address[]"),("registrationFee","uint256"),("importOpen","bool")]]
c=w.eth.contract(address=R,abi=abi)
print('users',c.functions.getUserCount().call(),'auditors',len(c.functions.getAuditorAccounts().call()),'fee',c.functions.registrationFee().call(),'importOpen',c.functions.importOpen().call())
m=Web3(Web3.HTTPProvider('https://mainnet-rpc.rayls.com',request_kwargs={'headers':{'User-Agent':'Mozilla/5.0','Content-Type':'application/json'}}))
print('mainnet chain',m.eth.chain_id,'block',m.eth.block_number)
V=Web3.to_checksum_address('0x870c2c4cfAf895f55163385813164E5808AE7029')
erc=[{"name":"balanceOf","type":"function","stateMutability":"view","inputs":[{"type":"address"}],"outputs":[{"type":"uint256"}]},
 {"name":"totalSupply","type":"function","stateMutability":"view","inputs":[],"outputs":[{"type":"uint256"}]},
 {"name":"canTransfer","type":"function","stateMutability":"view","inputs":[{"type":"address"},{"type":"address"},{"type":"uint256"}],"outputs":[{"type":"bool"}]},
 {"name":"transfer","type":"function","stateMutability":"nonpayable","inputs":[{"type":"address"},{"type":"uint256"}],"outputs":[{"type":"bool"}]}]
v=m.eth.contract(address=V,abi=erc)
print('TKONE02 totalSupply',v.functions.totalSupply().call())
# wallets known only by abbreviation in notes; full addresses from tx logs not stored; skip canTransfer if unknown
