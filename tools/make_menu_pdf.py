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
header div{font-size:10pt;font-weight:700;line-height:1.2;text-align:right}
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
            f'<div>1100 El Jobean Rd Unit 128<br>Port Charlotte, FL 33948<br><a href="tel:+19419798657">941.979.8657</a></div></header>')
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
        texts = [i.get("description") or "" for i in shown]

        def cut(rx):  # same ending on every item (burgers, handhelds, salads): take it off the items, print it once, same words
            ms = [re.search(rx, t) for t in texts]
            if len(shown) < 2 or not all(ms) or len({m.group(1) for m in ms}) != 1:
                return ""
            texts[:] = [re.sub(rx, "", t) for t in texts]
            return ms[0].group(1)
        side = cut(r"\s*(Served with one side:.*)$")
        protein = cut(r"\s*Add (.+?\+\$\d+)\.\s*$")
        dressings = []  # salads: every dressing in one line; a salad with its own dressing keeps it in its text
        if cat == "SALADS":
            for n, t in enumerate(texts):
                c = re.search(r"your choice of dressing:\s*([^.]*)\.", t)
                f = re.search(r"(?:,\s*with|\s+tossed in)\s+([^,.]+?)\s*\.?\s*$", t)
                if c:
                    dressings += re.split(r",\s*|\s+or\s+", c.group(1))
                    texts[n] = re.sub(r":\s*[^.]*\.", ".", t)
                elif f:
                    dressings.append(f.group(1))
        dressings = [d for n, d in enumerate(dressings) if [x.lower() for x in dressings].index(d.lower()) == n]
        by = {}  # sides: regular and premium listed apart, each price once
        if len(shown) > 1 and all(re.fullmatch(r"(regular|premium) side", t, re.I) for t in texts):
            for i, t in zip(shown, texts):
                by.setdefault(t, []).append(i)
            if any(len({str(i.get("price")) for i in g}) != 1 for g in by.values()):
                by = {}
        if by:
            body = "".join(f'<p class="note"><b>{escape(k.replace(" side", " sides").upper())} {"%g" % float(g[0]["price"])}</b>: '
                           + escape(", ".join(i["name"] for i in g)) + "</p>" for k, g in by.items())
            sections[cat in BAR].append(f"<h2>{escape(cat)}</h2>{body}")
            continue
        rows = [f'<div class="item"><div class="row"><span>{escape(i["name"])}</span><span>{"" if i.get("price") in (None, "") else "%g" % float(i["price"])}</span></div>'
                f'<div class="desc">{"" if note else escape(t)}</div></div>'
                for i, t in zip(shown, texts)]
        if rows:
            extra = "".join(f'<p class="note">{escape(x)}</p>' for x in (
                note, side, f"Add protein: {protein}." if protein else "", f"Dressings: {', '.join(dressings)}." if dressings else "") if x)
            sections[cat in BAR].append(f"<h2>{escape(cat)}</h2>" + extra + "".join(rows))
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
