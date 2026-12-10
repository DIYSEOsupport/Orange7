"""Build pdf/owner-guide.pdf and the webpage owner-guide.html from OWNER_GUIDE.md, styled like the website.

Needs: pip install markdown pypdf   (and Playwright, which this machine already has)
Run from the repo root:  python3 tools/make_owner_guide.py   (add --web-only to rebuild just the webpage)
"""
import json
import pathlib
import re
import subprocess

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
md = (ROOT / "OWNER_GUIDE.md").read_text(encoding="utf-8")
md = md.replace("- [ ] ", "- &#9744; ")          # checklist boxes
title, _, md = md.partition("\n")                  # "# Website Owner's Guide" goes on the cover
body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"])

# "## 5. Making everyday updates" -> big number + heading, like the site's section heads
body = re.sub(r"<h2>(\d+)\. (.*?)</h2>",
              lambda m: f'<h2><span class="sec-num">{int(m.group(1)):02d}</span><span>{m.group(2)}</span></h2>', body)
# Each section gets an id so the table of contents can link to it
body = re.sub(r'<h2><span class="sec-num">(\d+)</span>', lambda m: f'<h2 id="s{int(m.group(1))}"><span class="sec-num">{m.group(1)}</span>', body)
sections = re.findall(r'<h2 id="s(\d+)"><span class="sec-num">\d+</span><span>(.*?)</span></h2>', body)
# The intro (everything before the first section) shares page 1 with the table of contents
intro, _, rest = body.partition('<hr />')
# Swap the plain "What's inside" list for a linked table of contents with page numbers (filled in below)
intro = re.sub(r"<p><strong>What's inside:</strong></p>\s*<ol>.*?</ol>", "TOC_HERE", intro, flags=re.S)
toc = ('<nav class="toc"><div class="eyebrow">Contents</div><ol>' + "".join(
    f'<li><a href="#s{n}"><span class="toc-n">{int(n):02d}</span><span class="toc-t">{t}</span>'
    f'<span class="toc-dots"></span><span class="toc-p">{{PAGE_{n}}}</span></a></li>' for n, t in sections) + '</ol></nav>')
intro = intro.replace("TOC_HERE", toc)

asset = lambda f: (ROOT / "assets" / f).as_uri()
# DIYSEO slogan drawn as SVG: every line starts at x=0 on a fixed baseline, 16 units apart,
# so the three lines are perfectly level and evenly spaced at any size
def slogan_svg(h):
    w = round(h * 104 / 48, 2)
    t = 'font-family="Inter, Helvetica, Arial, sans-serif" font-weight="800" font-size="14" letter-spacing="-0.14"'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 104 48" width="{w}" height="{h}" role="img" '
            f'aria-label="No budget. No tech skills. No problem." style="display:block;overflow:visible;text-rendering:geometricPrecision">'
            f'<text {t} x="0" y="13" fill="#dc763a">No budget.</text>'
            f'<text {t} x="0" y="29" fill="#446386">No tech skills.</text>'
            f'<text {t} x="0" y="45" fill="#1c2d3d">No problem.</text></svg>')
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Seven Grill Sports Bar: Website Owner's Guide</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800;900&family=Barlow:ital,wght@0,400;0,600;0,700;1,400&family=Barlow+Condensed:wght@600;700&display=swap">
<style>
/* Website colors: charcoal, red, bronze, cream (light theme of the site) */
:root {{ --char:#3B3839; --char2:#454142; --accent:#B04500; --accent-hi:#FF6B00; --gold:#8C5A2B; --gold-hi:#FFB800;
        --cream:#F7F1E3; --card:#FFFBF2; --line:#DDD2BC; --ink:#1C1C1C; --muted:#5A544C;
        --display:"Big Shoulders Display","Arial Narrow",Impact,sans-serif; --body:"Barlow",system-ui,sans-serif;
        --util:"Barlow Condensed","Arial Narrow",sans-serif; }}
@page {{ size: Letter; margin: 0.65in 0.7in 1in; }}
@page cover {{ margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ font-family: var(--body); color: var(--ink); font-size: 10.8pt; line-height: 1.55; margin: 0; }}

/* Cover: light and simple: the owner's logo, the title, and the DIYSEO credit */
.cover {{ page: cover; height: 10.99in; width: 8.5in; background: var(--cream); color: var(--char); display: flex; flex-direction: column;
          align-items: center; text-align: center; padding: 1.3in 0.8in 0.8in; break-after: page; position: relative; }}
.cover::before, .cover::after {{ content: ""; position: absolute; left: 0; right: 0; height: 10px; background: var(--accent-hi); }}
.cover::before {{ top: 0; }} .cover::after {{ bottom: 0; }}
.cover .mark {{ width: 1.9in; height: 1.9in; filter: drop-shadow(0 6px 12px rgba(0,0,0,.25)); }}
.cover .word {{ width: 3.6in; height: auto; margin-top: .12in; filter: drop-shadow(0 4px 8px rgba(0,0,0,.2)); }}
/* the title sits halfway between the wordmark and the DIYSEO credit */
.cover .mid {{ flex: 1; display: flex; align-items: center; justify-content: center; }}
.cover h1 {{ font-family: var(--display); font-weight: 900; text-transform: uppercase; font-size: 36pt; line-height: 1; margin: 0; letter-spacing: .02em; color: var(--char); }}
/* DIYSEO credit: logo, slogan and contact in DIYSEO brand colors and Inter */
.cover .by {{ display: flex; flex-direction: column; align-items: center; gap: 12px; font-family: Inter, Helvetica, Arial, sans-serif; }}
.cover .by .row {{ display: flex; align-items: center; gap: 20px; }}
.cover .by .row img {{ height: 52px; width: auto; }}
.cover .by .contact {{ font-family: Inter, Helvetica, Arial, sans-serif; font-size: 11pt; color: #446386; font-weight: 600; }}
.cover .by .contact i {{ font-style: normal; color: #dc763a; padding: 0 6px; }}

.eyebrow {{ font-family: var(--util); text-transform: uppercase; letter-spacing: .16em; font-weight: 700; font-size: 10pt; color: var(--accent); }}

/* Intro page */
.intro h1 {{ display: none; }}
.intro > p:first-of-type {{ font-size: 12pt; line-height: 1.45; margin-top: 0; }}
.intro-unused ol {{ columns: 2; column-gap: 28px; padding-left: 1.4em; font-family: var(--util); font-weight: 600; font-size: 11.5pt; text-transform: uppercase; letter-spacing: .04em; }}
.intro ol li {{ margin: 3px 0; break-inside: avoid; }}
.intro ol li::marker {{ color: var(--accent); }}

/* Table of contents */
.toc {{ margin: 14px 0 4px; }}
.toc ol {{ list-style: none; margin: 8px 0 0; padding: 0; border-top: 2px solid var(--gold); }}
.toc li {{ border-bottom: 1px solid var(--line); margin: 0; }}
.toc a {{ display: flex; align-items: baseline; gap: 10px; padding: 3px 2px; border: 0; color: var(--ink); font-weight: 600; }}
.toc-n {{ font-family: var(--display); font-weight: 900; color: var(--accent); font-size: 13pt; width: 30px; }}
.toc-t {{ font-family: var(--util); text-transform: uppercase; letter-spacing: .05em; font-size: 11.5pt; }}
.toc-dots {{ flex: 1; border-bottom: 2px dotted var(--line); transform: translateY(-4px); }}
.toc-p {{ font-family: var(--util); font-weight: 700; color: var(--gold); font-size: 11.5pt; min-width: 22px; text-align: right; }}

/* Section heads, like the site's: big number, uppercase display type, bronze rule */
h2 {{ font-family: var(--display); font-weight: 900; text-transform: uppercase; font-size: 25pt; line-height: .95; letter-spacing: .01em;
      margin: 0 0 10px; padding-bottom: 8px; border-bottom: 3px solid var(--gold); display: flex; align-items: baseline; gap: 12px; break-after: avoid; break-before: page; }}
h2 .sec-num {{ color: var(--accent); font-size: 30pt; }}
h3 {{ font-family: var(--util); text-transform: uppercase; letter-spacing: .1em; font-weight: 700; font-size: 12.5pt; color: var(--accent);
      margin: 18px 0 4px; break-after: avoid; }}
h2 + *, h3 + * {{ break-before: avoid; }}
p {{ margin: 6px 0; }}
a {{ color: var(--accent); font-weight: 600; text-decoration: none; border-bottom: 1px solid rgba(176,69,0,.35); }}
strong {{ font-weight: 700; }}
li {{ margin: 3px 0; }}
ul li::marker {{ color: var(--accent); }}
ol li::marker {{ color: var(--accent); font-weight: 700; }}
hr {{ border: 0; height: 0; margin: 10px 0; }}

/* Tables like the site's hours table */
table {{ border-collapse: collapse; width: 100%; margin: 10px 0; font-size: 9.8pt; break-inside: avoid; background: var(--card); border: 1px solid var(--line); border-radius: 8px; overflow: hidden; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px 9px; text-align: left; vertical-align: top; }}
th {{ background: var(--char); color: #fff; font-family: var(--util); text-transform: uppercase; letter-spacing: .08em; font-weight: 700; font-size: 9.5pt; }}
tr:last-child td {{ border-bottom: 0; }}

code {{ background: #F3EBDD; color: #6b3f19; padding: 1px 5px; border-radius: 4px; font-size: 9.3pt; font-family: ui-monospace, Menlo, Consolas, monospace; }}
pre {{ background: var(--char); color: #f3ebdd; padding: 10px 12px; border-radius: 8px; white-space: pre-wrap; word-break: break-all; font-size: 9pt; break-inside: avoid; }}
pre code {{ background: none; color: inherit; padding: 0; }}

/* Callouts like the site's Game Day box: cream card, red left edge */
blockquote {{ margin: 12px 0; padding: 10px 14px; background: var(--card); border: 1px solid var(--line); border-left: 5px solid var(--accent-hi);
              border-radius: 8px; break-inside: avoid; }}
blockquote p {{ margin: 0; }}
blockquote strong:first-child {{ font-family: var(--util); text-transform: uppercase; letter-spacing: .08em; color: var(--accent); }}

/* Running header on every page after the cover */
.runhead {{ display: flex; align-items: center; gap: 10px; padding: 6px 14px; background: var(--char); border-bottom: 4px solid var(--accent-hi);
            border-radius: 8px; margin-bottom: 12px; }}
.runhead img:first-child {{ height: 52px; width: 52px; }}
.runhead img:nth-child(2) {{ height: 56px; width: auto; }}
.runhead span {{ margin-left: auto; color: var(--gold-hi); font-family: var(--util); text-transform: uppercase; letter-spacing: .14em; font-weight: 700; font-size: 10pt; }}
</style></head><body>

<section class="cover">
  <img class="mark" src="{asset('logo-mark.png')}" alt="">
  <img class="word" src="{asset('wordmark.webp')}" alt="Seven Grill Sports Bar">
  <div class="mid"><h1>{title.lstrip('# ').strip()}</h1></div>
  <div class="by">
    <div class="row"><img src="{asset('diyseo-logo-wide.png')}" alt="DIYSEO">{slogan_svg(52)}</div>
    <div class="contact">941-500-3707<i>·</i>DIYSEO.support@gmail.com</div>
  </div>
</section>

<div class="runhead"><img src="{asset('logo-mark.png')}" alt=""><img src="{asset('wordmark.webp')}" alt="Seven Grill Sports Bar"><span>Owner's Guide</span></div>
<div class="intro">{intro}</div>
{rest}
</body></html>"""

# ---------------------------------------------------------------------------------------------
# Webpage version: owner-guide.html at the repo root, same look as the PDF, for reading online.
# Animated logos for both brands, clickable phone and email, contents that jump to each section.
import sys
style = html.split("<style>", 1)[1].split("</style>", 1)[0]
style = style.split("/* Running header", 1)[0]
style = re.sub(r"@page[^}]*\}\s*", "", style)                      # print-only page rules
style = style.replace("break-before: page;", "")
web_css = style + """
/* Webpage layout */
html {{ scroll-behavior: smooth; }}
body {{ background: var(--cream); font-size: 17px; }}
.cover {{ height: auto; min-height: 100vh; width: auto; padding: 56px 24px 40px; }}
.cover .mark {{ width: 170px; height: 170px; }}
.cover .word {{ width: min(340px, 80vw); }}
.cover .mid {{ padding: 40px 0; }}
.cover h1 {{ font-size: clamp(30px, 7vw, 48px); }}
.cover .by .row {{ flex-wrap: wrap; justify-content: center; }}
.cover .by .row img {{ height: 120px; width: 120px; }}
.cover .by .contact {{ font-size: 16px; }}
.cover .start {{ margin-top: 26px; font-family: var(--util); text-transform: uppercase; letter-spacing: .14em; font-weight: 700; font-size: 14px; color: var(--accent); border: 0; }}
.dlink, .cover .by .contact a {{ color: #446386; border: 0; font-weight: 600; white-space: nowrap; }}
a[href^="tel:"], a[href^="mailto:"] {{ white-space: nowrap; }}
main {{ max-width: 860px; margin: 0 auto; padding: 32px 22px 24px; background: var(--card); }}
h2 {{ font-size: 34px; margin-top: 56px; scroll-margin-top: 16px; }}
h2 .sec-num {{ font-size: 40px; }}
h3 {{ font-size: 16px; }}
table {{ display: block; overflow-x: auto; font-size: 15px; }}
code {{ font-size: .88em; overflow-wrap: anywhere; }}
pre {{ font-size: 14px; }}
.toc {{ margin-top: 22px; }}
.toc-t {{ font-size: 16px; }}
.toc-n {{ font-size: 20px; width: 40px; }}
.toc-dots, .toc-p {{ display: none; }}
.toc a {{ padding: 8px 2px; }}
.top {{ display: block; text-align: right; margin-top: 10px; font-family: var(--util); text-transform: uppercase; letter-spacing: .12em; font-size: 13px; border: 0; }}
.site-foot {{ max-width: 860px; margin: 0 auto 40px; padding: 18px 22px; border-top: 3px solid var(--accent-hi); background: var(--card);
             display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; font-family: Inter, Helvetica, Arial, sans-serif; }}
.site-foot .brand {{ display: flex; align-items: center; gap: 14px; }}
.site-foot .brand img {{ width: 96px; height: 96px; }}
.site-foot .contact {{ text-align: right; font-size: 15px; line-height: 1.8; }}
.site-foot .contact i {{ font-style: normal; color: #dc763a; padding: 0 6px; }}
@media (max-width: 600px) {{ .site-foot {{ justify-content: center; text-align: center; }} .site-foot .contact {{ text-align: center; }} }}
""".replace("{{", "{").replace("}}", "}")
web_intro = re.sub(r'<span class="toc-dots"></span><span class="toc-p">\{PAGE_\d+\}</span>', "", intro)
web_rest = re.sub(r"(<h2 id=\"s\d+\">)", r'<a class="top" href="#contents">Back to contents ↑</a>\1', rest)
web_rest = web_rest.replace('<a class="top" href="#contents">Back to contents ↑</a>', "", 1) + '<a class="top" href="#contents">Back to contents ↑</a>'
web_intro = web_intro.replace('<nav class="toc">', '<nav class="toc" id="contents">', 1)
contact = ('<a class="dlink" href="tel:+19415003707">941-500-3707</a><i>·</i>'
           '<a class="dlink" href="mailto:DIYSEO.support@gmail.com">DIYSEO.support@gmail.com</a>')
web = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Seven Grill Sports Bar: Website Owner's Guide</title>
<link rel="icon" href="assets/favicon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800;900&family=Barlow:ital,wght@0,400;0,600;0,700;1,400&family=Barlow+Condensed:wght@600;700&family=Inter:wght@600;800&display=swap">
<style>{web_css}</style></head><body>
<!-- Built by tools/make_owner_guide.py from OWNER_GUIDE.md. Edit the guide there, then rerun the script. -->
<header class="cover">
  <img class="mark" src="assets/logo-mark-flicker.gif" alt="">
  <img class="word" src="assets/wordmark.webp" alt="Seven Grill Sports Bar">
  <div class="mid"><h1>{title.lstrip('# ').strip()}</h1></div>
  <div class="by">
    <div class="row"><img src="assets/diyseo-logo-small.gif" alt="DIYSEO">{slogan_svg(72)}</div>
    <div class="contact">{contact}</div>
  </div>
  <a class="start" href="#contents">Start reading ↓</a>
</header>
<main><div class="intro">{web_intro}</div>
{web_rest}</main>
<footer class="site-foot">
  <div class="brand"><img src="assets/diyseo-logo-small.gif" alt="DIYSEO">{slogan_svg(56)}</div>
  <div class="contact">{contact}</div>
</footer>
</body></html>
"""
(ROOT / "owner-guide.html").write_text(web, encoding="utf-8")
print("wrote owner-guide.html")
if "--web-only" in sys.argv:
    sys.exit()

# The cover is printed on its own (no page footer), then joined to the rest
start, _, after = html.partition('<section class="cover">')
cover, _, main = after.partition('</section>')
end = "</body></html>"
out_cover = ROOT / "tools" / ".owner-guide-cover.html"
out_html = ROOT / "tools" / ".owner-guide.html"
out_cover.write_text(start + '<section class="cover">' + cover + '</section>' + end, encoding="utf-8")
main_tpl = start + main
out_pdf = ROOT / "pdf" / "owner-guide.pdf"
tmp_cover, tmp_main = ROOT / "tools" / ".cover.pdf", ROOT / "tools" / ".main.pdf"
# Page footer: page number centered above the red line; DIYSEO logo and slogan left, contact right-aligned (DIYSEO brand colors, Inter)
import base64
wide64 = base64.b64encode((ROOT / "assets" / "diyseo-logo-wide.png").read_bytes()).decode()
footer = (
    '<div style="-webkit-print-color-adjust:exact;print-color-adjust:exact;width:100%;margin:0 0.7in;font-family:Inter,Helvetica,Arial,sans-serif;font-size:9.5px;color:#1c2d3d">'
    '<div style="text-align:center;color:#446386;font-weight:600;padding-bottom:4px"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'
    '<div style="padding-top:6px;border-top:2px solid #FF6B00;display:flex;align-items:center;gap:10px">'
    f'<span style="flex:1;display:flex;align-items:center;gap:10px"><img src="data:image/png;base64,{wide64}" alt="DIYSEO" style="height:40px;width:auto">'
    + slogan_svg(40) + '</span>'
    '<span style="flex:1;text-align:right;line-height:1.4">'
    '<span style="font-family:Inter,Helvetica,Arial,sans-serif;font-weight:600;font-size:10px;color:#446386">941-500-3707 <span style="color:#dc763a">·</span> DIYSEO.support@gmail.com</span></span></div></div>'
)
js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto({json.dumps(out_cover.as_uri())}); await p.waitForTimeout(1500);
  await p.pdf({{ path: {json.dumps(str(tmp_cover))}, printBackground: true, preferCSSPageSize: true }});
  await p.goto({json.dumps(out_html.as_uri())}); await p.waitForTimeout(1500);
  await p.pdf({{ path: {json.dumps(str(tmp_main))}, printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: FOOTER }});
  await b.close();
}})();
"""
js = js.replace("FOOTER", json.dumps(footer))
import pypdf                                       # pip install pypdf

def render(pages):
    html = main_tpl
    for n, _ in sections:
        html = html.replace("{PAGE_%s}" % n, str(pages.get(n, "00")))
    out_html.write_text(html, encoding="utf-8")
    subprocess.run(["node", "-e", js], check=True)
    r = pypdf.PdfReader(str(tmp_main))
    found = {}
    for name, dest in r.named_destinations.items():
        m = re.fullmatch(r"/?s(\d+)", str(name))
        if m:
            found[m.group(1)] = r.get_destination_page_number(dest) + 1   # same numbering as the footer
    return found

pages = render({})
check = render(pages)
assert check == pages, ("page numbers moved", pages, check)
w = pypdf.PdfWriter()
w.append(str(tmp_cover), pages=(0, 1))
w.append(str(tmp_main))
w.set_page_label(0, 0, prefix="Cover")
w.set_page_label(1, len(w.pages) - 1, style="/D", start=1)
w.add_metadata({"/Title": "Seven Grill Sports Bar: Website Owner's Guide"})
with open(out_pdf, "wb") as f:
    w.write(f)
for t in (out_html, out_cover, tmp_cover, tmp_main):
    t.unlink()
print("wrote", out_pdf.relative_to(ROOT))
