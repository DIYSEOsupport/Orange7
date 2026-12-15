# Writes menu/seven-grill-menu.pdf from data/menu.json and data/site.json, so the printed menu
# always matches the site. Run by .github/workflows/menu-pdf.yml. Needs Chrome.
import json
import pathlib
import re
import shutil
import subprocess
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
BAR = ["COCKTAILS", "DRAFT", "BOTTLE", "CANS"]  # same as the site's BAR tab; printed on their own last page
LOGO = "https://diyseosupport.github.io/Red7/assets/logo-mark.png"  # the Seven medallion, still version for print
OUT = ROOT / "menu/seven-grill-menu.pdf"
MARK = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='280' height='170'%3E%3Ctext x='140' y='90' "
        "text-anchor='middle' transform='rotate(-30 140 90)' font-family='Arial,sans-serif' font-size='18' font-weight='700' "
        "fill='%23808080' fill-opacity='0.16'%3EMade by DIYSEO%3C/text%3E%3C/svg%3E")
CSS = """@page{size:letter;margin:0.5in}
body{font:9.5pt/1.25 'Roboto Condensed',Arial,sans-serif;color:#141414;margin:0}
body::after{content:"";position:fixed;inset:0;background:url("%s") repeat;-webkit-print-color-adjust:exact}
table.pg{width:100%%;border-collapse:collapse}table.pg td{padding:0}
header{display:flex;align-items:center;gap:10px;border-bottom:2px solid #FF6B00;padding-bottom:4px;margin-bottom:8px}
h1{font:700 15pt/1 Oswald,Arial,sans-serif;margin:0;flex:1}
header div{font-size:8pt;text-align:right}
h2{font:700 13pt Oswald,Arial,sans-serif;color:#A84300;border-bottom:1px solid #FF6B00;margin:10px 0 4px;break-after:avoid}
main{columns:3;column-gap:20px}
.item{break-inside:avoid;margin-bottom:4px}
.row{display:flex;justify-content:space-between;gap:8px;font-weight:700}
.desc{color:#444;font-size:8.5pt}
.note{font-size:8.5pt;margin:0 0 5px;break-inside:avoid}
a{color:inherit;text-decoration:none}
.logo{width:0.45in;height:0.45in}
.bar{break-before:page}
.drinks{display:grid;grid-template-columns:1fr 1fr;gap:6px 20px;margin-bottom:10px}
.drink{break-inside:avoid;border-left:3px solid #FF6B00;padding:3px 0 3px 8px}
.drink b{font:700 11pt Oswald,Arial,sans-serif;text-transform:uppercase;display:block}""" % MARK


def page(menu, site):
    # header repeats at the top of every printed page (table header rows repeat in Chrome)
    head = (f'<header><img class="logo" src="{LOGO}" alt=""><h1>Seven GRILL Sports Bar</h1>'
            f'<div>1100 El Jobean Rd Unit 128, Port Charlotte, FL 33948<br><a href="tel:+19419798657">941.979.8657</a></div></header>')
    sections = {False: [], True: []}
    drinks = ""  # bar categories with no prices (cocktails): a 2-column block across the top of the bar page
    for cat in menu["categories"]:
        shown = [i for i in menu["items"] if i["category"] == cat and not i.get("hidden")]
        if cat in BAR and shown and all(i.get("price") in (None, "") for i in shown):
            drinks += f'<h2>{escape(cat)}</h2><div class="drinks">' + "".join(
                f'<div class="drink"><b>{escape(i["name"])}</b>{escape(i.get("description") or "")}</div>' for i in shown) + "</div>"
            continue
        descs = {i.get("description") or "" for i in shown}
        note = descs.pop() if len(shown) > 1 and len(descs) == 1 else ""  # same text on every item (wings): print it once
        SIDE = re.compile(r"\s*(Served with one side:.*)$")  # same sentence on every item (burgers, handhelds): print it once, same words
        tails = {m.group(1) for i in shown if (m := SIDE.search(i.get("description") or ""))}
        side = tails.pop() if len(shown) > 1 and len(tails) == 1 and all(SIDE.search(i.get("description") or "") for i in shown) else ""
        rows = [f'<div class="item"><div class="row"><span>{escape(i["name"])}</span><span>{"" if i.get("price") in (None, "") else "%g" % float(i["price"])}</span></div>'
                f'<div class="desc">{"" if note else escape(SIDE.sub("", i.get("description") or "") if side else i.get("description") or "")}</div></div>'
                for i in shown]
        if rows:
            sections[cat in BAR].append(f"<h2>{escape(cat)}</h2>" + (f'<p class="note">{escape(note)}</p>' if note else "") + (f'<p class="note">{escape(side)}</p>' if side else "") + "".join(rows))
    return (f'<!DOCTYPE html><meta charset="utf-8"><title>Seven GRILL Sports Bar Menu</title>'
            f'<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Roboto+Condensed:wght@400;700&display=swap" rel="stylesheet">'
            f'<style>{CSS}</style>'
            + "".join(f'<table class="pg{cls}"><thead><tr><td>{head}</td></tr></thead><tbody><tr><td>{body}</td></tr></tbody></table>'
                      for cls, body in (("", f'<main>{"".join(sections[False])}</main>'),
                                        (" bar", f'{drinks}<main>{"".join(sections[True])}</main>'))))


def main():
    load = lambda name: json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))
    menu = load("menu.json")
    html = page(menu, load("site.json"))
    missing = [i["name"] for i in menu["items"] if not i.get("hidden") and escape(i["name"]) not in html]
    assert not missing, f"left out of the PDF: {missing}"
    src = ROOT / "menu/.menu-print.html"
    src.write_text(html, encoding="utf-8")
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    try:
        subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        "--virtual-time-budget=10000", f"--print-to-pdf={OUT}", src.as_uri()], check=True, timeout=120)
    finally:
        src.unlink()
    assert OUT.read_bytes()[:4] == b"%PDF"
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
