"""Print a case study page to an A4 PDF next to it.
Usage, from the repo root: python marketing-assets/case-study-builder/make-pdf.py case-study-alpenkreis-bank.html"""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
src = HERE / sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto(src.as_uri()); pg.wait_for_timeout(1500)
    for i, el in enumerate(pg.locator(".page").all(), 1):
        if el.evaluate("e => e.scrollHeight > e.clientHeight + 1"): print(f"page {i} overflows A4")
    pg.emulate_media(media="print")
    pg.pdf(path=str(src.with_suffix(".pdf")), prefer_css_page_size=True, print_background=True)
    print("wrote", src.with_suffix(".pdf").name)
