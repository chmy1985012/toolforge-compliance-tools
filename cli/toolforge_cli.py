#!/usr/bin/env python3
"""Zero-dependency Python CLI client for ToolForge Compliance & Document APIs."""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

DIRECT_BASE = os.environ.get("TOOLFORGE_API_BASE", "https://tools.takefox.com").rstrip("/")
RAPIDAPI_HOST = "toolforge-compliance-document-utilities.p.rapidapi.com"


def _post(path: str, payload: dict, require_auth: bool = True) -> dict:
    rapid_key = os.environ.get("RAPIDAPI_KEY", "").strip()
    direct_key = os.environ.get("TOOLFORGE_API_KEY", "").strip()

    headers = {"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "toolforge-cli/1.0"}
    if require_auth and rapid_key:
        url = f"https://{RAPIDAPI_HOST}{path}"
        headers["x-rapidapi-key"] = rapid_key
        headers["x-rapidapi-host"] = RAPIDAPI_HOST
    else:
        url = f"{DIRECT_BASE}{path}"
        if direct_key:
            headers["X-API-Key"] = direct_key

    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="ignore")
        print(f"HTTP {exc.code}: {body}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description="ToolForge Compliance & Document Utilities CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_spine = sub.add_parser("kdp-spine", help="Calculate KDP trim+bleed size, gutter & spine width (free public endpoint)")
    p_spine.add_argument("--trim", default="6x9", help="KDP trim size (e.g. 5x8, 6x9, 8.5x11)")
    p_spine.add_argument("--pages", type=int, default=240, help="Total interior pages (24-828)")
    p_spine.add_argument("--bleed", action="store_true", help="Include 0.125\" bleed")
    p_spine.add_argument("--paper", default="white", choices=["white", "cream", "color"])

    p_qbo = sub.add_parser("payout-reconcile", help="Reconcile marketplace payout CSV to QuickBooks & Xero journals")
    p_qbo.add_argument("--csv", required=True, help="Path to payout CSV file")
    p_qbo.add_argument("--platform", default="auto", help="auto|tiktok_shop|whatnot|etsy|faire|gumroad")

    p_ada = sub.add_parser("ada-audit", help="Audit a PDF for ADA Title II & PDF/UA compliance (0-100 score)")
    p_ada.add_argument("--pdf", required=True, help="Path to PDF file")

    args = parser.parse_args()
    if args.cmd == "kdp-spine":
        res = _post(
            "/api/v1/kdp/spine",
            {"trim_size": args.trim, "page_count": args.pages, "bleed": args.bleed, "paper": args.paper},
            require_auth=False,
        )
    elif args.cmd == "payout-reconcile":
        csv_text = Path(args.csv).read_text(encoding="utf-8-sig")
        res = _post("/api/v1/payout/reconcile", {"platform": args.platform, "csv_text": csv_text})
    elif args.cmd == "ada-audit":
        b64 = base64.b64encode(Path(args.pdf).read_bytes()).decode("ascii")
        res = _post("/api/v1/ada-pdf/audit", {"pdf_base64": b64})
    else:
        parser.error("Unknown command")
        return

    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
