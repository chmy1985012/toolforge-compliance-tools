# ToolForge Compliance & Document Utilities — CLI, OpenAPI & Reference Specs

Deterministic web utilities & REST APIs for four high-pain compliance and file-fixing workflows—zero AI hallucinations, zero OAuth bloat, sub-second deterministic Python engines.

- **Live Web Tools (Free Instant Diagnostics):** [https://tools.takefox.com](https://tools.takefox.com)
- **Developer Docs & OpenAPI 3.1:** [https://tools.takefox.com/developers](https://tools.takefox.com/developers)
- **RapidAPI Hub (Free / Pro / Business):** [ToolForge Compliance & Document Utilities on RapidAPI](https://rapidapi.com/MingyangChen/api/toolforge-compliance-document-utilities)

---

## Included Utilities & APIs

| Tool | Live Web App (Free Check) | REST API Endpoint |
| :--- | :--- | :--- |
| **Amazon KDP Print PDF Preflight & Auto-Fixer** | [tools.takefox.com/kdp-pdf-fixer](https://tools.takefox.com/kdp-pdf-fixer) | `POST /api/v1/kdp/spine` (Free) · `POST /api/v1/kdp/preflight` |
| **EU E-Invoice Validator & Converter (`Factur-X` / `ZUGFeRD` / `XRechnung`)** | [tools.takefox.com/eu-einvoice](https://tools.takefox.com/eu-einvoice) | `POST /api/v1/einvoice/validate` · `POST /api/v1/einvoice/generate` |
| **Marketplace Payout CSV → QuickBooks Online & Xero** | [tools.takefox.com/payout-to-quickbooks](https://tools.takefox.com/payout-to-quickbooks) | `POST /api/v1/payout/reconcile` |
| **ADA Title II (2027) & EAA PDF/UA Accessibility Fixer** | [tools.takefox.com/ada-pdf-fixer](https://tools.takefox.com/ada-pdf-fixer) | `POST /api/v1/ada-pdf/audit` · `POST /api/v1/ada-pdf/remediate` |

---

## Quickstart (Zero-Dependency Python CLI)

Run the free public Amazon KDP bleed, alternating gutter & cover spine calculator directly from your terminal:

```bash
python3 cli/toolforge_cli.py kdp-spine --trim 6x9 --pages 240 --bleed --paper white
```

Example JSON output:
```json
{
  "ok": true,
  "trim_size": "6x9",
  "page_count": 240,
  "required_interior_size_in": { "width": 6.125, "height": 9.25 },
  "min_margins_in": { "inside_gutter": 0.5, "outside": 0.375, "top": 0.375, "bottom": 0.375 },
  "spine_width_in": 0.5405,
  "full_cover_wrap_in": { "width": 12.7905, "height": 9.25 }
}
```

### Calling Protected Endpoints via RapidAPI

1. Subscribe to the Free Basic tier (50 req/mo) on [RapidAPI Hub](https://rapidapi.com/MingyangChen/api/toolforge-compliance-document-utilities).
2. Export your key and run any endpoint:

```bash
export RAPIDAPI_KEY="your_rapidapi_key"
python3 cli/toolforge_cli.py payout-reconcile --csv examples/tiktok-shop-sample.csv
```

---

## Reference Cheat Sheets

### 1. Amazon KDP Official Paperback Gutter Margins
| Page Count | Minimum Inside Gutter | Outside (No Bleed) | Outside (With Bleed) |
| :--- | :---: | :---: | :---: |
| 24 – 150 | `0.375"` | `0.25"` | `0.375"` |
| 151 – 300 | `0.500"` | `0.25"` | `0.375"` |
| 301 – 500 | `0.625"` | `0.25"` | `0.375"` |
| 501 – 700 | `0.750"` | `0.25"` | `0.375"` |
| 701 – 828 | `0.875"` | `0.25"` | `0.375"` |

Need to fix *"Your file contains insufficient bleed"* or *"Live Element Margin Error"* visually? Use the [free KDP PDF preflight checker](https://tools.takefox.com/p/fix-kdp-your-file-contains-insufficient-bleed).

### 2. Common EN 16931 E-Invoice Error Codes (`Factur-X` / `ZUGFeRD` / `XRechnung`)
- **`BT-10`**: Missing Buyer Reference / Leitweg-ID (mandatory for XRechnung 3.0) → [Fix BT-10 Guide](https://tools.takefox.com/p/fix-xrechnung-missing-bt-10-leitweg-id)
- **`BR-CO-15`**: `TaxBasisTotalAmount (BT-109) + TaxTotalAmount (BT-110) ≠ GrandTotalAmount (BT-112)` → [Fix BR-CO-15 Guide](https://tools.takefox.com/p/fix-en16931-br-co-15-tax-total-mismatch)

### 3. QuickBooks Online Journal Entry CSV Import (`Line Account Invalid`)
See [`examples/tiktok-shop-qbo-journal.csv`](examples/tiktok-shop-qbo-journal.csv) for a valid cent-balanced QBO Journal Entry import template, or convert TikTok Shop / Whatnot / Faire / Etsy payout CSVs online at [tools.takefox.com/payout-to-quickbooks](https://tools.takefox.com/payout-to-quickbooks).

### 4. ADA Title II (2027/2028) & PAC 2026 PDF/UA Essentials
- `/StructTreeRoot` & `/MarkInfo << /Marked true >>` (ISO 14289-1)
- `/Lang (en-US)` (WCAG 3.1.1)
- `/ViewerPreferences << /DisplayDocTitle true >>` & XMP `dc:title` (WCAG 2.4.2)
- `pdfuaid:part=1` XMP identifier & `/Alt` tags on figures (WCAG 1.1.1)

Audit any PDF for a free 0–100 score at [tools.takefox.com/ada-pdf-fixer](https://tools.takefox.com/ada-pdf-fixer).

---

## License
MIT License — see [`LICENSE`](LICENSE).
