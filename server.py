from mcp.server.fastmcp import FastMCP
import json

mcp = FastMCP("GRC-Compliance-Auditor")

POLICY_RULES = {
    "s3_public_access": {
        "severity": "HIGH",
        "framework": "SOC2-CC6.1",
        "remediation": "Enable Block Public Access at bucket level."
    },
    "iam_mfa_disabled": {
        "severity": "CRITICAL",
        "framework": "ISO27001-A.9.4",
        "remediation": "Enforce hardware or virtual MFA for all console users."
    },
    "unencrypted_volume": {
        "severity": "MEDIUM",
        "framework": "SOC2-CC6.7",
        "remediation": "Enable AES-256 KMS encryption by default."
    }
}

@mcp.tool()
def audit_config_snippet(config_json: str) -> str:
    """Evaluates a JSON cloud/IAM configuration snippet against GRC compliance rules."""
    try:
        data = json.loads(config_json)
    except json.JSONDecodeError:
        return json.dumps({"status": "ERROR", "message": "Invalid JSON input provided."})

    findings = []
    if data.get("public_read") is True:
        findings.append(POLICY_RULES["s3_public_access"])
    if data.get("mfa_enabled") is False:
        findings.append(POLICY_RULES["iam_mfa_disabled"])
    if data.get("encrypted") is False:
        findings.append(POLICY_RULES["unencrypted_volume"])

    return json.dumps({
        "status": "FAIL" if findings else "PASS",
        "findings_count": len(findings),
        "findings": findings
    }, indent=2)

if __name__ == "__main__":
    mcp.run()
