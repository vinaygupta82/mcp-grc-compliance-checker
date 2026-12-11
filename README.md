# 🛡️ MCP GRC Compliance Checker

A lightweight **Model Context Protocol (MCP)** server that exposes automated Governance, Risk, and Compliance (GRC) policy checks to AI coding assistants and agents (Claude Desktop, Cursor, Windsurf).

## Why I Built This
Inspired by building continuous compliance workflows for **AuditSync.ai**, this tool provides LLMs with deterministic policy context to catch cloud and IAM misconfigurations (SOC2 / ISO 27001) during code and configuration reviews.

## Tools Exposed
* **`audit_config_snippet(config_json)`**: Evaluates JSON cloud/IAM configuration snippets for public read exposure, disabled MFA, and unencrypted storage, returning structured remediation steps.

## Quickstart
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the MCP server:
   ```bash
   python server.py
   ```

## Claude Desktop / Cursor MCP Configuration
Add this entry to your MCP settings file to connect the tool locally:

```json
{
  "mcpServers": {
    "grc-auditor": {
      "command": "python",
      "args": ["path/to/server.py"]
    }
  }
}
```
