"""Gyors ellenőrzés: betölti az index.html-t, kiírja a JS-hibákat,
készít egy képernyőképet és egy próbanyomat-PDF-et.

Használat:
    pip install playwright && playwright install chromium
    python tools/check.py                 # kimenet: /tmp/kabelcimke-*.png/pdf
    python tools/check.py --update-docs   # docs/probanyomat.pdf és docs/img/kepernyokep.png frissítése
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
update = "--update-docs" in sys.argv
shot = ROOT / "docs/img/kepernyokep.png" if update else Path("/tmp/kabelcimke-elonezet.png")
pdf = ROOT / "docs/probanyomat.pdf" if update else Path("/tmp/kabelcimke-probanyomat.pdf")

errors = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1500, "height": 950})
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto((ROOT / "index.html").as_uri())
    page.wait_for_timeout(1500)  # Google Fonts
    page.screenshot(path=str(shot))
    page.fill("#txt", "\n".join(f"TESZT {i}|hát {i}" for i in range(1, 31)))
    page.check("#ol")
    page.dispatch_event("#txt", "input")
    page.wait_for_timeout(300)
    page.pdf(path=str(pdf), prefer_css_page_size=True)
    browser.close()

print("Képernyőkép:", shot)
print("PDF:", pdf)
if errors:
    print("JS-HIBÁK:")
    for e in errors:
        print("  ", e)
    sys.exit(1)
print("Nincs JS-hiba.")
