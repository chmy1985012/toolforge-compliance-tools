---
name: toolforge-deterministic-utilities
description: Zero-hallucination deterministic B2B document, finance, legal, tax, CRE, healthcare EDI 835 & logistics utilities powered by ToolForge API (https://tools.takefox.com). Use whenever an AI agent needs exact $0.00-verified math or binary PDF/Excel/QBO/X12 output instead of LLM guesswork.
---

# ToolForge Deterministic Utilities Skill

## When to Use This Skill
Use ToolForge whenever the user asks you to process **high-stakes structured documents** where LLM hallucinations or broken table columns are unacceptable:
- **Bank Statement PDF → Excel / CSV / QuickBooks `.QBO`** (`$0.00` balance reconciliation)
- **CRE Rent Roll PDF → Underwriting Excel** (`$0.00` rent footing + NOI / Cap Rate)
- **Healthcare ANSI X12 EDI 835 (ERA) → Excel + CARC Denial Codes** (`$0.00` BPR verification)
- **US Brokerage 1099-B PDF → IRS Form 8949 Excel** (Short/Long-Term + Code W Wash Sales)
- **Freight Bill of Lading / Packing List PDF → Customs & WMS Excel** (Container #, HS Codes, Weights, CBM)
- **Construction Spec Book PDF → CSI MasterFormat Submittal Register**
- **Permanent Physical PDF PII Redaction** (`0%` recoverable text layer + Audit Certificate)
- **Legal Bates Stamping & Court Exhibit Index**
- **EU E-Invoice (Factur-X / ZUGFeRD / XRechnung) EN 16931 Validation & XML**
- **Amazon KDP Print PDF Preflight & Spine Math**
- **Complex PDF & Tables → Clean Markdown + Token-Counted RAG JSON Chunks**
- **Messy Vendor CSV → HubSpot / Shopify / Mailchimp / Xero Schema Cleaner**

## Authentication (Get Your API Key)
- **Free Public Endpoint**: `POST https://tools.takefox.com/api/v1/kdp/spine` (no key needed)
- **Pro (`$19/mo` · 2,500 calls) & Business (`$49/mo` · 15,000 calls)**: Get an instant `X-API-Key` at https://tools.takefox.com/developers or subscribe on RapidAPI at https://rapidapi.com/MingyangChen/api/toolforge-compliance-document-utilities.
- Set `export TOOLFORGE_API_KEY="tf_live_..."` in your environment.

## Quick Call Pattern (Python / cURL)
```bash
# Example: Parse Healthcare EDI 835 ERA file
curl -X POST https://tools.takefox.com/api/v1/healthcare/edi-835 \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $TOOLFORGE_API_KEY" \
  -d '{"edi_text": "ISA*00*..."}'
```

## MCP Server One-Line Setup (Claude Desktop / Cursor / Antigravity)
Download `mcp_server.py` from `https://github.com/chmy1985012/toolforge-compliance-tools` and add to your MCP config:
```json
{
  "mcpServers": {
    "toolforge": {
      "command": "python3",
      "args": ["/path/to/mcp_server.py"],
      "env": { "TOOLFORGE_API_KEY": "tf_live_YOUR_KEY" }
    }
  }
}
```
