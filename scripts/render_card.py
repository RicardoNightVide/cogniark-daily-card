#!/usr/bin/env python3
"""Render a Cogniark JSON card to PNG using local Playwright Chromium."""
import argparse, json, sys
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("data", help="Path to card JSON")
    parser.add_argument("--template", default="templates/card.html")
    parser.add_argument("--out", default="output/card.png")
    parser.add_argument("--pdf", default=None, help="Optional PDF output path")
    args = parser.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Missing dependency. Run: python -m pip install playwright && python -m playwright install chromium", file=sys.stderr)
        return 2
    data_path = Path(args.data).resolve()
    template_path = Path(args.template).resolve()
    out_path = Path(args.out).resolve()
    if not data_path.is_file() or not template_path.is_file():
        print("Data JSON or HTML template not found.", file=sys.stderr)
        return 2
    payload = json.loads(data_path.read_text(encoding="utf-8"))
    html = template_path.read_text(encoding="utf-8")
    import json as _json
    safe = _json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    injection = "<script>window.CARD_DATA=" + safe + ";</script>"
    html = html.replace("</head>", injection + "</head>")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1600}, device_scale_factor=1)
        page.set_content(html, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.locator("#card").screenshot(path=str(out_path), type="png")
        if args.pdf:
            pdf_path = Path(args.pdf).resolve()
            pdf_path.parent.mkdir(parents=True, exist_ok=True)
            card_height = page.locator("#card").bounding_box()["height"]
            page.pdf(path=str(pdf_path), print_background=True, width="1080px", height=f"{card_height}px", margin={"top":"0","right":"0","bottom":"0","left":"0"})
        browser.close()
    print(f"Rendered: {out_path}")
    if args.pdf:
        print(f"PDF: {Path(args.pdf).resolve()}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
