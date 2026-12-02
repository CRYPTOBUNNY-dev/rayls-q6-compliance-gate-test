import json, solcx
solcx.install_solc("0.8.24")
src = open("DemoGateToken.sol").read()
settings = {"optimizer": {"enabled": True, "runs": 200}, "evmVersion": "paris"}
out = solcx.compile_standard({"language": "Solidity", "sources": {"DemoGateToken.sol": {"content": src}},
    "settings": {**settings, "outputSelection": {"*": {"*": ["abi", "evm.bytecode.object", "evm.deployedBytecode.object"]}}}}, solc_version="0.8.24")
c = out["contracts"]["DemoGateToken.sol"]["DemoGateToken"]
with open("build-artifact.json", "w") as f:
    json.dump({"abi": c["abi"], "bytecode": "0x" + c["evm"]["bytecode"]["object"], "compiler": "v0.8.24", "settings": settings}, f, indent=1)
print("compiled, bytecode bytes:", len(c["evm"]["bytecode"]["object"]) // 2)
