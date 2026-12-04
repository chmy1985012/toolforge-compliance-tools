# ToolForge Compliance & Document Utilities SDK

[![Live Web Suite](https://img.shields.io/badge/Web%20Tools-tools.takefox.com-2563eb)](https://tools.takefox.com)
[![RapidAPI Hub](https://img.shields.io/badge/RapidAPI-Subscribe-059669)](https://rapidapi.com/MingyangChen/api/toolforge-compliance-document-utilities)
[![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1.0-4f46e5)](https://tools.takefox.com/openapi.json)

Zero-bloat, deterministic **compliance, bookkeeping, and PDF-to-data utilities** — available as instant zero-login web tools and a sub-second JSON REST API.

---

## 7 Live Deterministic Tools

| Tool | Live Web URL | What It Solves |
| :--- | :--- | :--- |
| **Bank Statement PDF → Excel / CSV / QBO** | https://tools.takefox.com/bank-statement-converter | Convert Chase, BofA, Wells Fargo, Barclays, HSBC, Revolut, Wise & 1,000+ bank PDFs into styled `.xlsx`, `.csv`, QuickBooks `.qbo` & Xero CSV with `$0.00` balance reconciliation. |
| **PDF & Tables → Markdown, RAG JSON & Excel** | https://tools.takefox.com/pdf-to-markdown | Layout-preserving Markdown headings & pipe tables, token-counted RAG JSON chunks (LangChain / LlamaIndex / OpenAI / Claude), plus Excel workbook of all extracted tables. |
| **Batch Receipt & Invoice PDF → Excel** | https://tools.takefox.com/receipt-to-excel | Upload 1 PDF, a multi-page merged PDF, or a `.zip` of up to 50 receipts/invoices. Extract vendor, date, invoice #, subtotal, VAT/tax & Schedule C/HMRC tax category into Excel & CSV. |
| **Amazon KDP Print PDF Preflight & Auto-Fixer** | https://tools.takefox.com/kdp-pdf-fixer | Free bleed, alternating gutter margin, trim size & font preflight + 1-click print-ready KDP auto-fix. |
| **EU E-Invoice (Factur-X / ZUGFeRD / XRechnung)** | https://tools.takefox.com/eu-einvoice | Plain-English EN 16931 XML validator + PDF invoice to hybrid PDF/A-3 + XML converter. |
| **Marketplace Payout CSV → QuickBooks & Xero** | https://tools.takefox.com/payout-to-quickbooks | Zero-OAuth TikTok Shop, Whatnot, Faire, Etsy & Gumroad settlement CSV to balanced QBO & Xero journals. |
| **ADA Title II & EU EAA PDF/UA Fixer** | https://tools.takefox.com/ada-pdf-fixer | Free 0–100 WCAG 2.1 AA / PDF/UA audit + 1-click `/StructTreeRoot`, `/Lang` & XMP auto-tagging. |

---

## REST API v1 Quickstart (10 Endpoints)

Full interactive docs & OpenAPI 3.1 spec: **https://tools.takefox.com/developers**

### 1. Free Public Endpoint (No Auth Required) — KDP Spine & Margin Calculator
```bash
curl -X POST https://tools.takefox.com/api/v1/kdp/spine \
  -H "Content-Type: application/json" \
  -d '{"trim_size":"6x9","page_count":240,"bleed":true,"paper":"white"}'
```

### 2. Bank Statement PDF → Reconciled Transactions, CSV & QuickBooks `.QBO`
```python
import base64, requests

with open("statement.pdf", "rb") as f:
    pdf_b64 = base64.b64encode(f.read()).decode("ascii")

resp = requests.post(
    "https://tools.takefox.com/api/v1/bank-statement/extract",
    headers={"X-API-Key": "YOUR_API_KEY"},
    json={"pdf_base64": pdf_b64, "currency": "auto"},
)
data = resp.json()
print("Bank:", data["summary"]["bank_name"], "Variance:", data["summary"]["variance"])
```

### 3. Complex PDF & Tables → Clean Markdown & RAG JSON Chunks
```python
resp = requests.post(
    "https://tools.takefox.com/api/v1/pdf/to-markdown",
    headers={"X-API-Key": "YOUR_API_KEY"},
    json={"pdf_base64": pdf_b64, "chunk_size": 1000},
)
print(resp.json()["markdown"][:500])
```

### 4. Batch Receipt / Invoice PDF (or `.ZIP`) → Structured Tax Expense Ledger
```python
resp = requests.post(
    "https://tools.takefox.com/api/v1/receipts/extract",
    headers={"X-API-Key": "YOUR_API_KEY"},
    json={"pdf_base64": pdf_b64, "currency": "USD"},
)
print("Total Spend:", resp.json()["total_spend"], "Tax/VAT:", resp.json()["total_tax"])
```

---

## Pricing & API Access

- **Web Tools**: Free instant audit/preview — `$4.90` to `$9` one-time unlock (no subscription required).
- **Developer API (RapidAPI)**: Basic Free (`50 req/mo`), Pro (`$19/mo · 2,500 req`), Business (`$49/mo · 15,000 req`) → [Subscribe on RapidAPI](https://rapidapi.com/MingyangChen/api/toolforge-compliance-document-utilities)

## License

MIT
