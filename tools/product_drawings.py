#!/usr/bin/env python3
"""Save the book's product drawings as images.

    tools/product_drawings.py anniversary

Opens design/products/<name>.html in Playwright's Chromium and saves every
<figure id="..."> as data/products/images/<id>.png, at twice the pixels
(a 600 x 600 figure becomes 1200 x 1200).

Needs Python Playwright, like tools/design_figures.py.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent


def main(name):
    page_file = ROOT / "design" / "products" / f"{name}.html"
    out = ROOT / "data" / "products" / "images"
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=2)
        page.goto(page_file.as_uri())
        page.wait_for_load_state("networkidle")
        page.evaluate("document.fonts.ready")
        for fig in page.locator("figure[id]").all():
            fig_id = fig.get_attribute("id")
            fig.screenshot(path=str(out / f"{fig_id}.png"))
            print(f"data/products/images/{fig_id}.png")
        browser.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
