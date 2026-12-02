# Submits the demo contract source to the Rayls testnet Blockscout explorer for verification (public source, no keys).
import json, sys, requests
addr = "0x31f3681cdB5Addb52e30598506B6458F67355A93"
with open("build-artifact.json") as f: art = json.load(f)
body = {"compiler_version": "v0.8.24+commit.e11b9ed9", "license_type": "mit", "source_code": open("DemoGateToken.sol").read(),
        "is_optimization_enabled": True, "optimization_runs": 200, "contract_name": "DemoGateToken",
        "evm_version": art["settings"]["evmVersion"], "autodetect_constructor_args": True}
u = f"https://testnet-explorer.rayls.com/api/v2/smart-contracts/{addr}/verification/via/flattened-code"
p = requests.post(u, json=body, timeout=60); print("submit", p.status_code, p.text[:200])
