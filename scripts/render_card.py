#!/usr/bin/env python3
"""Render a Cogniark JSON card to PNG (and optional PDF).

优先使用 Playwright Chromium；若环境未安装，则回退到本机可用的
无头 Chrome / Chromium（探针取 #card 实际高度后截图）。
"""
import argparse, json, re, subprocess, sys, tempfile
from pathlib import Path

CANDIDATE_CHROME = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/usr/bin/google-chrome",
    "/usr/bin/google-chrome-stable",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
]


def find_chrome():
    for p in CANDIDATE_CHROME:
        if Path(p).is_file():
            return p
    return None


def build_html(payload: dict, template: str) -> str:
    safe = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    injection = "<script>window.CARD_DATA=" + safe + ";</script>"
    return template.replace("</head>", injection + "</head>")


def render_with_chrome(html: str, out_png: Path, out_pdf: Path | None) -> None:
    chrome = find_chrome()
    if not chrome:
        print("No Playwright and no local Chrome/Chromium found. Cannot render PNG.", file=sys.stderr)
        sys.exit(2)

    work = Path(tempfile.mkdtemp(prefix="cogniark-card-"))
    probe = work / "probe.html"
    probe.write_text(
        html.replace("</body>", "<div id='probe'></div>"
                     "<script>document.getElementById('probe').textContent="
                     "document.getElementById('card').scrollHeight;</script></body>"),
        encoding="utf-8",
    )
    dom = subprocess.run(
        [chrome, "--headless=new", "--disable-gpu", "--dump-dom", probe.as_uri()],
        capture_output=True, text=True,
    ).stdout
    m = re.search(r"<div id=\"probe\">(\d+)</div>", dom)
    height = int(m.group(1)) if m else 1600

    card = work / "card.html"
    card.write_text(html, encoding="utf-8")
    out_png.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
         "--force-device-scale-factor=1", f"--window-size=1080,{height}",
         f"--screenshot={out_png}", card.as_uri()],
        check=True,
    )

    if out_pdf:
        out_pdf.parent.mkdir(parents=True, exist_ok=True)
        page = (f"@page{{size:1080px {height + 80}px;margin:0}}"
                "@media print{html,body{background:#fff}#card{margin:0;min-height:0}}")
        pdf_html = html.replace("</style>", page + "</style>")
        pdf_card = work / "pdf.html"
        pdf_card.write_text(pdf_html, encoding="utf-8")
        subprocess.run(
            [chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             f"--print-to-pdf={out_pdf}", pdf_card.as_uri()],
            check=True,
        )
    print(f"Rendered: {out_png}")
    if out_pdf:
        print(f"PDF: {out_pdf.resolve()}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("data", help="Path to card JSON")
    parser.add_argument("--template", default="templates/card.html")
    parser.add_argument("--out", default="output/card.png")
    parser.add_argument("--pdf", default=None, help="Optional PDF output path")
    args = parser.parse_args()

    data_path = Path(args.data).resolve()
    template_path = Path(args.template).resolve()
    out_path = Path(args.out).resolve()
    if not data_path.is_file() or not template_path.is_file():
        print("Data JSON or HTML template not found.", file=sys.stderr)
        return 2

    payload = json.loads(data_path.read_text(encoding="utf-8"))
    html = build_html(payload, template_path.read_text(encoding="utf-8"))
    pdf_path = Path(args.pdf).resolve() if args.pdf else None

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        render_with_chrome(html, out_path, pdf_path)
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1600}, device_scale_factor=1)
        page.set_content(html, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.locator("#card").screenshot(path=str(out_path), type="png")
        if pdf_path:
            pdf_path.parent.mkdir(parents=True, exist_ok=True)
            card_height = page.locator("#card").bounding_box()["height"]
            page.pdf(path=str(pdf_path), print_background=True,
                     width="1080px", height=f"{card_height}px",
                     margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        browser.close()
    print(f"Rendered: {out_path}")
    if pdf_path:
        print(f"PDF: {pdf_path.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
