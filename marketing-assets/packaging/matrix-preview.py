"""Draws a spreadsheet-style preview of the packaging matrix for the portfolio card (pkg-4.jpg).
The portfolio front page lives in its own repo (tajnelakos/tajnelakos.github.io), so the image is written
to that repo's src/shots folder. Point SHOTS at it if your checkout is somewhere else.
Run from the repo root: SHOTS=../tajnelakos.github.io/src/shots python marketing-assets/packaging/matrix-preview.py"""
import os
import pathlib, html, openpyxl
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SHOTS = pathlib.Path(os.environ.get("SHOTS", ROOT.parent / "tajnelakos.github.io/src/shots"))
wb = openpyxl.load_workbook(ROOT / "marketing-assets/packaging/seekridge-packaging-matrix.xlsx")
ws = wb["Moments platform"]
rows = []
for r in range(4, 37):
    cells = []
    for c in range(1, 6):
        cell = ws.cell(row=r, column=c); v = cell.value or ""
        fill = cell.fill.fgColor.rgb if cell.fill and cell.fill.fill_type == "solid" else None
        col = cell.font.color.rgb if cell.font and cell.font.color and isinstance(cell.font.color.rgb, str) else "FF1C1C1A"
        st = f"color:#{col[-6:]};" + (f"background:#{fill[-6:]};" if fill else "") + ("font-weight:700;" if cell.font.bold else "") + ""
        cells.append(f'<td style="{st}">{html.escape(str(v))}</td>')
    rows.append(f'<tr><th>{r}</th>{"".join(cells)}</tr>')
tabs = "".join(f'<span class="{"on" if s == ws.title else ""}">{s}</span>' for s in wb.sheetnames)
page = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{{margin:0;font:13px Arial,sans-serif;background:#fff}}
.bar{{height:34px;background:#1A3A5C;color:#fff;display:flex;align-items:center;padding:0 14px;font-weight:600}}
.fx{{height:26px;border-bottom:1px solid #D9D9D9;display:flex;align-items:center;padding:0 10px;color:#555;font-size:12px}}
table{{border-collapse:collapse;table-layout:fixed;width:100%}}
td,th{{border:1px solid #E1E1E1;height:22px;padding:0 6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
th{{background:#F3F3F3;color:#666;font-weight:400;width:34px;text-align:center}}
thead th{{height:20px}} col.a{{width:170px}} col.b{{width:360px}} col.c{{width:180px}} col.d{{width:200px}} col.e{{width:230px}}
.tabs{{position:fixed;bottom:0;left:0;right:0;height:30px;background:#F3F3F3;border-top:1px solid #D9D9D9;display:flex;gap:2px;padding-left:40px;align-items:stretch}}
.tabs span{{padding:6px 14px;color:#444;font-size:12px}} .tabs span.on{{background:#fff;color:#1A3A5C;font-weight:700;border-bottom:2px solid #C1892E}}
</style></head><body><div class="bar">seekridge-packaging-matrix.xlsx</div><div class="fx">fx&nbsp;&nbsp;Moments platform: features by package</div>
<table><colgroup><col style="width:34px"><col class="a"><col class="b"><col class="c"><col class="d"><col class="e"></colgroup>
<thead><tr><th></th><th>A</th><th>B</th><th>C</th><th>D</th><th>E</th></tr></thead>{''.join(rows)}</table><div class="tabs">{tabs}</div></body></html>"""
tmp = SHOTS / "_matrix.html"; tmp.write_text(page)
with sync_playwright() as p:
    kw = {"executable_path": "/usr/bin/google-chrome"} if pathlib.Path("/usr/bin/google-chrome").exists() else {}
    b = p.chromium.launch(**kw); pg = b.new_page(viewport={"width": 1280, "height": 820})
    pg.goto(tmp.as_uri()); pg.wait_for_timeout(500); png = SHOTS / "pkg-4.png"; pg.screenshot(path=str(png)); b.close()
im = Image.open(png).convert("RGB"); im.thumbnail((1200, 1400)); im.save(SHOTS / "pkg-4.jpg", quality=72, optimize=True)
png.unlink(); tmp.unlink(); print("ok pkg-4")
