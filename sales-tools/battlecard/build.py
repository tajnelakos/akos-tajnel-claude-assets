"""Build the competitor battlecards: content/<rival>.json -> <rival>.html (two A4 pages) and <rival>.pdf.
Usage, from the repo root:  python sales-tools/battlecard/build.py            (all rivals)
                            python sales-tools/battlecard/build.py nexascore  (one rival)
Needs Playwright with Chromium for the PDFs."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
ORDER = ["ledgerline", "conturo", "nexascore", "pocketlens"]   # highest threat first
KB = "../../knowledge-base"
LOGO_PAPER = f"{KB}/flyer-design-system/assets/Logos/pw-lockup-paper.svg"
LOGO_NAVY = f"{KB}/flyer-design-system/assets/Logos/pw-lockup-navy.svg"


def chips(facts):
    out = []
    for f in facts:
        hot = f.startswith("Threat") or "head-to-head" in f.lower()
        out.append(f'<span class="{"hot" if hot else ""}">{f}</span>')
    return "".join(out)


def args(rows, left, right, cls=""):
    tab = {"": "", "red": " red"}[cls]
    cells = "".join(f'<div class="pt">{r["pt"]}</div><div class="say">{r["say"]}</div>' for r in rows)
    return (f'<section><div class="args {cls}"><div class="h"><span class="tab{tab}">{left}</span></div>'
            f'<div class="h"><span class="tab{tab} gold">{right}</span></div>{cells}</div></section>') if cls != "red" else (
            f'<section><div class="args red"><div class="h"><span class="tab red">{left}</span></div>'
            f'<div class="h"><span class="tab red">{right}</span></div>{cells}</div></section>')


def page(slug, c):
    rival = c["rival"]
    rows = lambda items: "".join(
        f'<div class="{"key" if g["key"] else ""}"><dt>{g["k"]}</dt><dd>{g["v"]}</dd></div>' for g in items)
    glance = (f'<div class="col"><p class="colh">The company</p><dl>{rows(c.get("company", []))}</dl></div>'
              f'<div class="col"><p class="colh">Against us</p><dl>{rows(c["glance"])}</dl></div>')
    changed = (f'<p class="changed"><b>{c["changed"][0]}</b><span>{c["changed"][1]}</span></p>'
               if c.get("changed") else "")
    differ = f'<p class="differ">{c["differ"]}</p>' if c.get("differ") else ""
    mines = "".join(f'<li><span class="q">{m["q"]}<span class="why">{m["why"]}</span></span></li>' for m in c["landmines"])
    quotes = "".join(f'<figure><blockquote>{q["q"]}</blockquote><figcaption>{q["by"]}</figcaption></figure>' for q in c["quotes"])
    dont = "".join(f"<li>{d}</li>" for d in c["dont_say"])
    nav = "".join(f'<a href="{s}.html"{" class=is-on aria-current=page" if s == slug else ""}>'
                  f'{json.loads((HERE / "content" / f"{s}.json").read_text())["rival"]}</a>' for s in ORDER)
    updated = next((f.split("<b>")[1].split("</b>")[0] for f in c["facts"] if f.startswith("Updated")), "")
    foot = lambda n: (f'<div class="line"><img src="{LOGO_NAVY}" alt="Seekridge"><span>Competitor battlecard · '
                      f'Internal use only · Updated {updated}</span><span>{n} / 2</span></div>')
    return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Competitor battlecard: Seekridge vs {rival}</title>
<meta name="description" content="Seekridge competitor battlecard vs {rival}: at a glance, their pitch and the quick dismiss, what to say, landmines, buyer quotes and what not to say. Two A4 pages.">
<link rel="stylesheet" href="battlecard.css"></head><body>
<div class="bar"><img src="{LOGO_PAPER}" alt="Seekridge"><span class="div"></span><span>Competitor battlecards</span>
<nav aria-label="Competitors">{nav}</nav><a class="pdf" href="{slug}.pdf" download>Download PDF</a></div>
<div class="sheets">

<article class="page" id="page-1">
  <header class="cover">
    <div class="wedge"><img src="{LOGO_PAPER}" alt="Seekridge"><p class="kind">Competitor battlecard</p><p class="internal">Internal use only</p></div>
    <div class="head"><p class="vs">Seekridge vs</p><h1>{rival}</h1><p class="lede">{c["lede"]}</p><div class="chips">{chips(c["facts"])}</div></div>
  </header>
  <div class="body">
    <section><span class="tab">At a glance</span><div class="glance">{glance}</div>{changed}</section>
    <section><span class="tab gold">Their pitch, and the quick dismiss</span>
      <div class="pitch"><div class="they"><span class="lbl">They say</span><p>{c["they_say"]}</p></div>
      <div class="dismiss"><span class="lbl">Quick dismiss</span>{c["quick_dismiss"]}</div></div>{differ}</section>
    <section><span class="tab gold">Landmines to lay</span><ol class="mines">{mines}</ol></section>
  </div>
  <footer class="foot">{foot(1)}</footer>
</article>

<article class="page" id="page-2">
  <div class="strip"><img src="{LOGO_PAPER}" alt="Seekridge"><span>Competitor battlecard · <b>Seekridge vs {rival}</b></span></div>
  <div class="body">
    {args(c["strong"], "Where they’re strong", "What to say")}
    {args(c["weak"], "Where they’re weak", "How to use it")}
    {args(c["we_weaker"], "Where we’re weaker", "How to handle it", "red")}
    <section><span class="tab">What buyers told us</span><div class="quotes">{quotes}</div></section>
    <section><span class="tab red">Don’t say</span><ul class="dont">{dont}</ul></section>
  </div>
  <footer class="foot"><p class="src">{c["sources"]}</p>{foot(2)}</footer>
</article>

</div>
<script>/* fit the A4 sheets to narrow screens */
function fit(){{var w=Math.min(1,(window.innerWidth-16)/(document.querySelector('.page').offsetWidth||794));document.querySelector('.sheets').style.zoom=w<1?w:'';}}
window.addEventListener('resize',fit);fit();</script>
<p class="web-foot">Seekridge is a fictional company; every figure is illustrative. A portfolio by Akos Tajnel · <a href="https://github.com/tajnelakos/akos-tajnel-claude-assets">See the whole repo</a></p>
</body></html>
"""


def main():
    slugs = sys.argv[1:] or ORDER
    for s in slugs:
        c = json.loads((HERE / "content" / f"{s}.json").read_text())
        (HERE / f"{s}.html").write_text(page(s, c))
        print("wrote", f"{s}.html")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright not installed: HTML written, PDFs skipped"); return
    with sync_playwright() as p:
        kw = {"executable_path": "/usr/bin/google-chrome"} if pathlib.Path("/usr/bin/google-chrome").exists() else {}
        b = p.chromium.launch(**kw); pg = b.new_page()
        for s in slugs:
            pg.goto((HERE / f"{s}.html").as_uri()); pg.wait_for_timeout(1200)
            for i, el in enumerate(pg.locator(".page").all(), 1):
                if el.evaluate("e => e.scrollHeight > e.clientHeight + 1"):
                    print(f"  WARNING {s}: page {i} overflows A4")
            pg.emulate_media(media="print")
            pg.pdf(path=str(HERE / f"{s}.pdf"), prefer_css_page_size=True, print_background=True)
            pg.emulate_media(media="screen")
            print("wrote", f"{s}.pdf")
        b.close()


if __name__ == "__main__":
    main()
