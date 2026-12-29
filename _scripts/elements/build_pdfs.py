"""Branded A4 PDFs of the element briefings and batch papers, each element with the full periodic table.
Compendium batches (batch >= 1) and papers get two versions: screen (clickable, red shoulder)
and print (light, toner-saving, copies cleanly in black and white). --all also rebuilds the first eight.
Text is the blog post itself (front matter and site-only markup removed).
Rendered with Chromium (Playwright) using the site's own fonts.

  python3 _scripts/elements/build_pdfs.py <repo_root>
  python3 _scripts/elements/build_pdfs.py <repo_root> --batch 2   # one batch and its paper
"""
import sys, os, re, html, glob, asyncio, markdown
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(__file__))
from featured import F, CHECKED, series_members
from build_posts import PAPERS
from base import ELEMENTS

ALL = '--all' in sys.argv
ONLY = int(sys.argv[sys.argv.index('--batch') + 1]) if '--batch' in sys.argv else None
ROOT = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith('--') and not a.isdigit()), '.'))
FONT = 'file://' + os.path.join(ROOT, 'assets/fonts')
LOGO = 'file://' + os.path.join(ROOT, 'assets/brand/logo.svg')
NAMES = {e[1]: (e[0], e[2]) for e in ELEMENTS}
LAND = ['P', 'N', 'S', 'F', 'Sb', 'Mg', 'C', 'Rn']

CSS = """
@font-face{font-family:'SS3';src:url('%(f)s/source-sans-3.woff')}
@font-face{font-family:'SS3';font-style:italic;src:url('%(f)s/source-sans-3-italic.woff')}
@font-face{font-family:'SS4';src:url('%(f)s/source-serif-4.woff')}
@font-face{font-family:'PM';src:url('%(f)s/ibm-plex-mono-regular.woff')}
@page{size:A4}
body{font-family:'SS3',sans-serif;font-size:9.8pt;line-height:1.48;color:#2b2b2b;margin:0}
.top{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:1px solid #e3dedb;padding-bottom:8px;margin-bottom:10px}
.top img{height:40px}
.meta{font-family:'PM',monospace;font-size:7.8pt;color:#5a5a5a;text-align:right;line-height:1.6}
.eyebrow{font-family:'PM',monospace;font-size:7.6pt;letter-spacing:.12em;text-transform:uppercase;color:#a61c1c;margin:4px 0 4px}
h1{font-family:'SS4',serif;font-weight:600;font-size:21pt;line-height:1.15;color:#1a1a1a;margin:0 0 6px}
.lead{font-family:'SS4',serif;font-size:11.2pt;line-height:1.45;margin:0 0 10px}
blockquote{border-left:4px solid #a61c1c;background:#f7eeee;margin:10px 0;padding:6px 12px;-webkit-print-color-adjust:exact;print-color-adjust:exact}blockquote p{margin:4px 0}
.table{margin:4px 0 12px;break-inside:avoid}
.table img{width:100%%;display:block;border:1px solid #e3dedb}
.table p{font-size:7.8pt;color:#5a5a5a;margin:3px 0 0}
h2{font-family:'SS4',serif;font-weight:600;font-size:13pt;color:#1a1a1a;margin:14px 0 5px;padding-top:8px;border-top:1px solid #e3dedb;break-after:avoid}
p{margin:0 0 7px} ul,ol{margin:0 0 7px;padding-left:17px} li{margin:0 0 3px} li::marker{color:#a61c1c}
a{color:#a61c1c;text-decoration:none}
table{border-collapse:collapse;width:100%%;margin:6px 0 10px;font-size:8.6pt;break-inside:avoid}
th{background:#faf3f3;text-align:left;border-bottom:2px solid #a61c1c;padding:4px 6px;font-weight:700}
td{border-bottom:1px solid #e3dedb;padding:4px 6px;vertical-align:top}
h2#safety-and-handling{color:#a61c1c}
h2#sources + ul{font-size:7.8pt;line-height:1.35} h2#sources + ul a{color:#2b2b2b}
.end{font-size:8.2pt;color:#5a5a5a;border-top:1px solid #e3dedb;padding-top:8px;margin-top:12px}
figure{margin:8px 0 12px;break-inside:avoid} figure img{width:100%%;display:block;border:1px solid #e3dedb} figcaption{font-size:7.8pt;color:#5a5a5a;margin-top:3px}
h3{font-family:'SS4',serif;font-weight:600;font-size:11pt;margin:10px 0 4px;break-after:avoid}
h2#almanac + ul{columns:2;column-gap:16px;font-size:8.2pt;line-height:1.38} h2#almanac + ul li{break-inside:avoid}
"""
PRINT = """
body{color:#111} a{color:#111} .eyebrow{color:#111} li::marker{color:#111} h2#safety-and-handling{color:#111}
th{background:none;border-bottom:1.5px solid #111} .top{border-bottom:1.5px solid #111}
figure img,.table img{border:1px solid #999}
"""

def post_path(url):
    slug = url.rstrip('/').split('/')[-1]
    return glob.glob(os.path.join(ROOT, '_posts', f'*-{slug}.md'))[0]

def parts(url, keep_further=True):
    s = open(post_path(url), encoding='utf-8').read()
    fm, body = s.split('---', 2)[1], s.split('---', 2)[2]
    title = re.search(r'^title: "(.*)"$', fm, re.M).group(1)
    body = re.sub(r'<figure class="learn-figure"><img src="\{\{ \'/assets/learn/periodic-table.*?</figure>', '', body, flags=re.S)
    body = re.sub(r"<img src=\"\{\{ '([^']+)' \| relative_url \}\}\"", lambda m: f'<img src="file://{ROOT}{m.group(1)}"', body)
    body = re.sub(r"\{\{ '([^']+)' \| relative_url \}\}", r'https://robertjpark.co.uk\1', body)
    body = body.split('\n---\n')[0]
    if not keep_further: body = re.sub(r'## Further reading on this site.*?(?=\n## )', '', body, flags=re.S)
    first = re.search(r'^\*(.+)\*\s*$', body.strip().split('\n')[0])
    lead = first.group(1) if first else ''
    if first: body = body.strip().split('\n', 1)[1]
    return title, lead, body

def doc(url, meta, eyebrow, table_sym, checked, version):
    title, lead, body = parts(url, keep_further=table_sym not in LAND)
    h = markdown.markdown(body, extensions=['tables', 'md_in_html'])
    for hid in ('Sources', 'Safety and handling', 'Almanac'):
        h = h.replace(f'<h2>{hid}</h2>', f'<h2 id="{hid.lower().replace(" ", "-")}">{hid}</h2>')
    tbl = ''
    if table_sym:
        name = NAMES[table_sym][1]
        svg = 'file://' + os.path.join(ROOT, f'assets/learn/periodic-table-{table_sym.lower()}.svg')
        tbl = (f'<div class="table"><img src="{svg}" alt="The full periodic table with {name} picked out in red"><p>{name} in the full periodic table. '
               f'Interactive version with every element: <a href="https://robertjpark.co.uk/tools/periodic-table.html">robertjpark.co.uk/tools/periodic-table.html</a></p></div>')
    web = 'robertjpark.co.uk' + url
    css = CSS % {'f': FONT} + (PRINT if version == 'print' else '')
    ver = 'Print version' if version == 'print' else 'Screen version'
    return f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{css}</style></head><body>
<div class="top"><img src="{LOGO}" alt="Robert J. Park"><div class="meta">{meta}<br>{checked} · Northern Ireland · {ver}</div></div>
<div class="eyebrow">{eyebrow}</div>
<h1>{html.escape(title)}</h1>
<p class="lead">{html.escape(lead)}</p>
{tbl}
{h}
<div class="end">Online version: <a href="https://{web}">{web}</a><br>
Robert J. Park · Environment · Carbon · Public Affairs · robert@robertjpark.co.uk · 07450 349480 · WhatsApp @robertjpark · X @RJPConsultingNI<br>
General information as at {checked}, not legal, safety or agronomic advice. Work from current safety data sheets and your own COSHH assessment.
AI was used as an assistive tool to help research, draft and lay out this document from the consultant's research, knowledge and questioning; figures were checked against the official sources listed.</div>
</body></html>"""

def jobs():
    out = []
    if ALL:
        for i, sym in enumerate(LAND, 1):
            z, name = NAMES[sym]
            out.append((F[sym]['post'], F[sym]['pdf'], f'Elements of the land · briefing {i} of 8<br>{name} (element {z})',
                        'Learning briefing · Climate · Soil · Land · Agri-food · Atmosphere', sym, CHECKED, ['screen']))
    for p in PAPERS:
        if ONLY is not None and p['batch'] != ONLY: continue
        out.append((p['post'], p['pdf'], f"{p['series']} · opening paper<br>Element compendium",
                    'Element compendium · Paper · Chemistry · Physics · Energy', None, p['checked'], ['screen', 'print']))
    series = {}
    for sym, f in F.items():
        if ONLY is not None and f.get('batch', 0) != ONLY: continue
        if f.get('batch', 0) >= 1: series.setdefault(f['series'], []).append(sym)
    for sname, syms in series.items():
        for i, sym in enumerate(syms, 1):
            z, name = NAMES[sym]; f = F[sym]
            out.append((f['post'], f['pdf'], f'{sname} · briefing {i} of {len(syms)}<br>{name} (element {z})',
                        f'Element compendium · {sname} · what it does, how it is used, what comes next', sym, f['checked'], ['screen', 'print']))
    return out

HEAD_SCREEN = ('<div style="width:100%;height:15mm;margin-top:-1px;position:relative;-webkit-print-color-adjust:exact;print-color-adjust:exact">'
               '<div style="position:absolute;left:0;right:0;top:0;height:5mm;background:#a61c1c"></div></div>')
HEAD_PRINT = ('<div style="width:100%;height:15mm;position:relative"><div style="position:absolute;left:15mm;right:15mm;top:4mm;height:0;border-top:0.6mm solid #111"></div></div>')

async def main():
    os.makedirs(os.path.join(ROOT, 'assets/briefings/elements'), exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        for url, pdf, meta, eyebrow, sym, checked, versions in jobs():
            for v in versions:
                tmp = f'/tmp/element-{os.path.basename(pdf)}-{v}.html'
                open(tmp, 'w', encoding='utf-8').write(doc(url, meta, eyebrow, sym, checked, v))
                await pg.goto('file://' + tmp); await pg.wait_for_timeout(400)
                out = os.path.join(ROOT, (pdf if v == 'screen' else pdf.replace('.pdf', '-print.pdf')).lstrip('/'))
                await pg.pdf(path=out, format='A4', print_background=True,
                             display_header_footer=True,
                             header_template='<style>#header{padding:0!important}</style>' + (HEAD_PRINT if v == 'print' else HEAD_SCREEN),
                             footer_template='<div style="font-size:7pt;color:#777;width:100%;text-align:right;padding-right:15mm">Robert J. Park · <span class="pageNumber"></span>/<span class="totalPages"></span></div>',
                             margin=dict(top='15mm', bottom='17mm', left='15mm', right='15mm'))
                print(out)
        await b.close()

asyncio.run(main())
