#!/usr/bin/env python3
"""ToolForge MCP Server (Zero-Dependency Python Stdio JSON-RPC 2.0).

Connects Claude Desktop, Cursor, Windsurf, Antigravity, and VS Code directly to
ToolForge's deterministic B2B document, finance, legal, tax & logistics APIs
(https://tools.takefox.com/developers).

Usage:
  TOOLFORGE_API_KEY=tf_live_xxx python3 mcp_server.py
"""

from __future__ import annotations

import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

API_BASE = os.environ.get("TOOLFORGE_API_BASE", "https://tools.takefox.com").rstrip("/")
API_KEY = os.environ.get("TOOLFORGE_API_KEY", "").strip()

TOOLS: list[dict[str, Any]] = [
    {
        "name": "kdp_spine_calculator",
        "description": "FREE (no API key needed): Calculate exact Amazon KDP paperback trim+bleed page size, alternating inside gutter margin, and full cover wrap spine width.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "trim_size": {"type": "string", "default": "6x9", "description": "e.g. 6x9, 5.5x8.5, 8.5x11"},
                "page_count": {"type": "integer", "default": 240},
                "bleed": {"type": "boolean", "default": True},
                "paper": {"type": "string", "default": "white", "enum": ["white", "cream", "color"]},
            },
            "required": ["trim_size", "page_count"],
        },
        "_endpoint": "/api/v1/kdp/spine",
    },
    {
        "name": "bank_statement_to_csv_qbo",
        "description": "Convert a local bank statement PDF into reconciled transactions, CSV & QuickBooks Web Connect (.qbo) with deterministic $0.00 balance verification.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to bank statement PDF"},
                "currency": {"type": "string", "default": "auto"},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/bank-statement/extract",
        "_file_field": "pdf_base64",
    },
    {
        "name": "cre_rent_roll_underwrite",
        "description": "Extract Yardi/AppFolio/RealPage Commercial Real Estate Rent Roll PDF into occupancy %, annualized GPR, NOI, implied value & $0.00 rent sum verification.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to Rent Roll PDF"},
                "cap_rate": {"type": "number", "default": 5.5},
                "expense_ratio": {"type": "number", "default": 40},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/cre/rent-roll",
        "_file_field": "pdf_base64",
    },
    {
        "name": "healthcare_edi_835_parse",
        "description": "Parse ANSI X12 5010 EDI 835 (ERA) medical remittance file into $0.00 BPR-verified claims, CPT service lines & plain-English CARC denial codes.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to .835 / .edi / .txt file"},
                "mask_phi": {"type": "string", "default": "no", "enum": ["no", "yes"]},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/healthcare/edi-835",
        "_file_field": "edi_base64",
    },
    {
        "name": "tax_1099b_to_form8949",
        "description": "Extract Fidelity/Schwab/Robinhood 1099-B PDF stock trades into IRS Form 8949 Short-Term vs Long-Term gains & Code W Wash Sales Disallowed.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to 1099-B brokerage PDF"},
                "basis_reported": {"type": "string", "default": "covered", "enum": ["covered", "noncovered"]},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/tax/1099b-to-8949",
        "_file_field": "pdf_base64",
    },
    {
        "name": "freight_bol_extract",
        "description": "Extract Container #, Seal #, HS Codes, SKUs, Carton Qty, Net/Gross Weight & CBM volume from Freight Bill of Lading or Packing List PDF.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to BOL or Packing List PDF"},
                "weight_unit": {"type": "string", "default": "KG", "enum": ["KG", "LBS"]},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/logistics/bol-extract",
        "_file_field": "pdf_base64",
    },
    {
        "name": "construction_spec_submittals",
        "description": "Scan Construction Spec Book PDF (CSI Divisions 01-49) to extract Shop Drawings, Product Data, Samples & Warranties into a Submittal Register.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to Spec Book PDF"},
                "division_filter": {"type": "string", "default": "", "description": "Optional comma-separated CSI divisions, e.g. 03,08,26"},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/construction/submittals",
        "_file_field": "pdf_base64",
    },
    {
        "name": "pdf_pii_redact_permanent",
        "description": "Auto-detect SSN, EIN, IBAN, credit cards, emails & custom terms in a PDF and burn permanent opaque redactions into flattened pixels (0% recoverable).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to PDF"},
                "scope": {"type": "string", "default": "all", "enum": ["all", "financial", "contact"]},
                "custom_terms": {"type": "string", "default": ""},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/pdf/redact-pii",
        "_file_field": "pdf_base64",
    },
    {
        "name": "pdf_to_markdown_rag",
        "description": "Convert complex PDF & tables into clean Markdown headings, pipe tables, and token-counted RAG JSON chunks.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to PDF"},
                "chunk_size": {"type": "integer", "default": 1000},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/pdf/to-markdown",
        "_file_field": "pdf_base64",
    },
    {
        "name": "batch_receipts_to_tax_ledger",
        "description": "Extract vendor, date, invoice #, subtotal, VAT/tax & tax category from a PDF or .ZIP of up to 50 receipts.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to PDF or .ZIP of PDF receipts"},
                "currency": {"type": "string", "default": "USD"},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/receipts/extract",
        "_file_field": "auto_pdf_or_zip",
    },
    {
        "name": "clean_messy_csv_schema",
        "description": "Repair broken CSV encodings/delimiters, deduplicate rows, and map columns directly into HubSpot, Shopify, Mailchimp, or Xero import schemas.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to messy CSV file"},
                "target_schema": {"type": "string", "default": "hubspot", "enum": ["hubspot", "shopify_customers", "mailchimp", "xero_contacts", "generic"]},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/csv/clean",
        "_file_field": "csv_base64",
    },
    {
        "name": "eu_einvoice_validate",
        "description": "Validate EU Factur-X, ZUGFeRD, or XRechnung XML/PDF invoices against EN 16931 business terms in plain English.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Local path to XML or PDF invoice"},
                "profile": {"type": "string", "default": "facturx-en16931"},
            },
            "required": ["file_path"],
        },
        "_endpoint": "/api/v1/einvoice/validate",
        "_file_field": "auto_xml_or_pdf",
    },
]

TOOL_MAP = {t["name"]: t for t in TOOLS}


def _call_api(endpoint: str, body: dict[str, Any]) -> dict[str, Any]:
    headers = {"Content-Type": "application/json", "User-Agent": "ToolForge-MCP/1.0"}
    if API_KEY:
        headers["X-API-Key"] = API_KEY
    req = urllib.request.Request(
        f"{API_BASE}{endpoint}",
        data=json.dumps(body).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="ignore")
        if e.code == 401:
            return {
                "ok": False,
                "error": "API key required or invalid. Get a $19/mo Pro key instantly at https://tools.takefox.com/developers",
                "http_status": 401,
            }
        return {"ok": False, "error": f"HTTP {e.code}: {err_body[:300]}"}


def _handle_tool_call(name: str, args: dict[str, Any]) -> dict[str, Any]:
    spec = TOOL_MAP.get(name)
    if not spec:
        return {"ok": False, "error": f"Unknown tool: {name}"}

    body = dict(args)
    file_field = spec.get("_file_field")
    if file_field:
        fpath = Path(str(body.pop("file_path", "")).strip()).expanduser()
        if not fpath.is_file():
            return {"ok": False, "error": f"File not found: {fpath}"}
        raw = fpath.read_bytes()
        body["filename"] = fpath.name
        if file_field == "auto_pdf_or_zip":
            key = "zip_base64" if fpath.suffix.lower() == ".zip" else "pdf_base64"
            body[key] = base64.b64encode(raw).decode("ascii")
        elif file_field == "auto_xml_or_pdf":
            if fpath.suffix.lower() == ".xml":
                body["xml"] = raw.decode("utf-8", errors="replace")
            else:
                body["pdf_base64"] = base64.b64encode(raw).decode("ascii")
        else:
            body[file_field] = base64.b64encode(raw).decode("ascii")

    return _call_api(spec["_endpoint"], body)


def _send(msg: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            continue

        req_id = req.get("id")
        method = req.get("method", "")
        params = req.get("params") or {}

        if method == "initialize":
            _send(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": "toolforge-mcp", "version": "1.0.0"},
                    },
                }
            )
        elif method == "notifications/initialized":
            continue
        elif method == "tools/list":
            public_tools = [
                {"name": t["name"], "description": t["description"], "inputSchema": t["inputSchema"]}
                for t in TOOLS
            ]
            _send({"jsonrpc": "2.0", "id": req_id, "result": {"tools": public_tools}})
        elif method == "tools/call":
            t_name = str(params.get("name") or "")
            t_args = params.get("arguments") or {}
            res = _handle_tool_call(t_name, t_args)
            _send(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(res, indent=2, ensure_ascii=False)}],
                        "isError": not bool(res.get("ok", True)),
                    },
                }
            )
        elif req_id is not None:
            _send({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}})


if __name__ == "__main__":
    main()
