# ToolForge Compliance & Document Utilities SDK (14 Tools · 17 APIs)

[![Live Web Suite](https://img.shields.io/badge/Web%20Tools-tools.takefox.com-2563eb)](https://tools.takefox.com)
[![RapidAPI Hub](https://img.shields.io/badge/RapidAPI-Subscribe-059669)](https://rapidapi.com/MingyangChen/api/toolforge-compliance-document-utilities)
[![Firefox Add-on](https://img.shields.io/badge/Firefox-Add--on-ea580c)](https://addons.mozilla.org/addon/toolforge-pdf-csv-toolkit/)
[![M8ven Score](https://m8ven.ai/badge/mcp/chmy1985012-toolforge-compliance-tools-7ygs7m?v=4ef724ae88e35bb0568630cc1a5673b3)](https://m8ven.ai/mcp/chmy1985012-toolforge-compliance-tools-7ygs7m?s=readme)
[![Agensi Skills](https://img.shields.io/badge/Agensi-10%20Live%20Skills-7c3aed)](https://www.agensi.io/creators/mingyang-chen)
[![Approved on SaaSHub](https://img.shields.io/badge/SaaSHub-Approved-0284c7)](https://www.saashub.com/toolforge-by-takefox)
[![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1.0-4f46e5)](https://tools.takefox.com/openapi.json)

Zero-bloat, deterministic **B2B compliance, bookkeeping, legal discovery, CRE underwriting, construction & PDF-to-data utilities** — available as instant zero-login web tools and a sub-second JSON REST API.

---

## 14 Live Deterministic Tools

| Category | Tool | Live Web URL | What It Solves |
| :--- | :--- | :--- | :--- |
| **AI Security** | **AgentGuard Enterprise Execution Firewall** | https://tools.takefox.com/agent-guard | Sub-15ms LLM spend/loop circuit breaker (`HTTP 429`) & production blast-radius gate (`HTTP 409`) — Cloud or `$4,999` Zero-Egress VPC. |
| **GCC Tax & Payroll** | **UAE WPS `.SIF`, 9% CT Bank Excel & Saudi ZATCA Phase 2** | https://tools.takefox.com/gcc | Deterministic MOHRE WPS `.SIF`, UAE FTA VAT/9% CT Excel & Saudi ZATCA Phase 2 UBL 2.1 XML + Binary TLV QR. |
| **CRE / Real Estate** | **CRE Rent Roll PDF → Underwriting Excel** | https://tools.takefox.com/rent-roll-to-excel | Yardi/AppFolio/RealPage Rent Roll PDFs → 3-tab Excel model with Occupancy %, NOI & `$0.00` rent footing. |
| **Construction** | **Spec Book PDF → CSI Submittal Log** | https://tools.takefox.com/spec-book-submittals | Scan CSI Divisions 01–49 for Shop Drawings, Product Data, Samples & Warranties → Procore Excel Register. |
| **Finance** | **Bank Statement PDF → Excel / CSV / QBO** *(Web + `$19` Offline Desktop App)* | https://tools.takefox.com/bank-statement-converter | 1,000+ bank PDFs → styled `.xlsx`, CSV, QuickBooks `.qbo` & Xero CSV with `$0.00` balance check (or 100% air-gapped local Mac/Win/Linux app). |
| **Legal & Privacy** | **Permanent PDF PII Redactor** | https://tools.takefox.com/pdf-pii-redactor | Auto-detect SSN, EIN, IBAN, cards & custom keywords → burn into flattened pixels (`0%` recoverable). |
| **Legal Discovery** | **Legal Bates Stamping & Exhibit Index** | https://tools.takefox.com/bates-stamper | Sequential Bates numbering (`CASE-000001`) + `CONFIDENTIAL` stamp + Excel Exhibit Index. |
| **Legal / Leases** | **Dual-PDF Contract Redline Diff** | https://tools.takefox.com/pdf-contract-diff | Catch sneaky `$`, `%` & deadline edits between 2 PDF contract versions → watermark-free Redline PDF + Excel. |
| **AI & RAG** | **PDF & Tables → Markdown & RAG JSON** | https://tools.takefox.com/pdf-to-markdown | Layout-preserving Markdown headings, pipe tables, token-counted RAG JSON chunks & Excel tables. |
| **Tax & Expense** | **Batch Receipts PDF → Tax Excel** | https://tools.takefox.com/receipt-to-excel | Single PDF or `.zip` of 50 receipts → math-verified Tax-Ready Excel & Schedule C/HMRC categories. |
| **Data Ops** | **Messy CSV Cleaner & Schema Mapper** | https://tools.takefox.com/csv-schema-cleaner | Repair BOM/semicolons/dupes & map columns to HubSpot, Shopify, Mailchimp & Xero import CSVs. |
| **HR & Recruiting** | **Batch Resume PDF → Ranked Excel** | https://tools.takefox.com/resume-batch-to-excel | Upload `.zip` of up to 50 PDF resumes → keyword-scored, ranked Excel candidate shortlist. |
| **Publishing** | **Amazon KDP Print PDF Auto-Fixer** | https://tools.takefox.com/kdp-pdf-fixer | Free bleed, alternating gutter margin & font preflight + 1-click KDP print-ready auto-fix. |
| **EU Compliance** | **EU E-Invoice (Factur-X / XRechnung)** | https://tools.takefox.com/eu-einvoice | Plain-English EN 16931 XML validator + PDF-to-Hybrid PDF/A-3 converter. |
| **Bookkeeping** | **Payout CSV → QuickBooks & Xero** | https://tools.takefox.com/payout-to-quickbooks | Zero-OAuth TikTok Shop, Whatnot, Faire, Etsy & Gumroad settlement CSV to balanced QBO/Xero journals. |
| **Accessibility** | **ADA Title II & PDF/UA Fixer** | https://tools.takefox.com/ada-pdf-fixer | Free 0–100 WCAG 2.1 AA audit + 1-click `/StructTreeRoot`, `/Lang` & XMP auto-tagging. |

---

## REST API v1 Quickstart (17 Endpoints)

Full docs & OpenAPI 3.1 spec: **https://tools.takefox.com/developers**

```bash
# Public Free Endpoint — Amazon KDP Spine & Margin Calculator
curl -X POST https://tools.takefox.com/api/v1/kdp/spine \
  -H "Content-Type: application/json" \
  -d '{"trim_size":"6x9","page_count":240,"bleed":true,"paper":"white"}'
```

Subscribe on RapidAPI (`$0` Basic / `$19/mo` Pro / `$49/mo` Business):
**https://rapidapi.com/MingyangChen/api/toolforge-compliance-document-utilities**

## License

MIT
