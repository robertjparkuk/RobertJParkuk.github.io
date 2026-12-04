"""Turns the briefing templates in _scripts/elements/posts/ into blog posts,
adding the periodic-table figure, the atom card, infographics, the safety panel,
the compounds table and an almanac from featured.py, so the post, the PDF and
the website tool all say the same thing.

  python3 _scripts/elements/build_posts.py <repo_root>          # compendium batches (batch >= 1) and papers
  python3 _scripts/elements/build_posts.py <repo_root> --all    # also rebuild the first eight

Template placeholders: {{DATE}} {{CHECKED}} {{FIGURE}} {{SAFETY}} {{COMPOUNDS}} {{FOOTER}}
and {{IMG:file|alt text|caption}} for an infographic in assets/learn/elements/.
"""
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from featured import F, CHECKED, series_members, SERIES_LAND
from featured_batteries import PHYS, CHECKED_B1, SERIES_B1
from almanac import A
from base import ELEMENTS

ROOT = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith('--')), '.'))
ALL = '--all' in sys.argv
NAMES = {e[1]: e[2] for e in ELEMENTS}
HERE = os.path.dirname(__file__)

# One-off papers that open a batch.
PAPERS = [dict(tmpl='_electric-dreams', slug='together-in-electric-dreams', date='2026-12-07', time='06:30:00',
               checked=CHECKED_B1, series=SERIES_B1, title='Together in Electric Dreams',
               post='/blog/2026/12/together-in-electric-dreams/',
               pdf='/assets/briefings/elements/together-in-electric-dreams.pdf')]

# Further reading: other posts on the site, by file stem in _posts/ (titles and URLs read from the posts themselves).
RELATED = {
 'Li': ['2026-11-02-the-end-of-the-paper-trail-digital-waste-tracking', '2026-11-02-gold-in-the-bin', '2026-11-28-antimony-the-critical-mineral-nobody-has-heard-of', '2026-12-07-together-in-electric-dreams', '2026-12-07-sodium-the-salt-that-could-power-the-grid', '2026-12-07-cobalt-the-blue-metal-in-batteries-blades-and-b12',
        '2026-11-27-fluorine-in-your-fridge-your-frying-pan-and-your-teeth', '2026-11-24-phosphorus-the-nutrient-that-fed-the-farms-and-fouled-the-lough',
        '2026-11-30-carbon-the-element-we-count', '2026-11-02-northern-irelands-waste-bill', '2026-11-09-focus-on-transport-fleet-november-2026',
        '2026-10-25-a-dashboard-for-eu-law-and-the-windsor-framework'],
 'Na': ['2026-12-07-cobalt-the-blue-metal-in-batteries-blades-and-b12', '2026-12-07-nickel-stainless-steel-long-range-batteries-and-an-itchy-rash', '2026-11-02-northern-irelands-waste-bill', '2026-12-07-together-in-electric-dreams', '2026-12-07-lithium-the-lightest-metal-and-the-heart-of-the-battery', '2026-12-07-vanadium-four-colours-one-element-and-the-flow-battery',
        '2026-11-02-the-price-of-a-separate-grid', '2026-12-04-focus-on-quarrying-cement-minerals-december-2026', '2026-10-24-focus-on-food-and-drink-processing-october-2026',
        '2026-11-02-lough-neagh-and-the-price-of-clean-water', '2026-11-29-magnesium-the-metal-in-every-leaf-and-the-cause-of-grass-staggers'],
 'Co': ['2026-11-02-focus-on-agriculture-november-2026', '2026-11-29-magnesium-the-metal-in-every-leaf-and-the-cause-of-grass-staggers', '2026-12-07-manganese-the-quiet-metal-in-steel-soil-and-batteries', '2026-12-07-together-in-electric-dreams', '2026-12-07-nickel-stainless-steel-long-range-batteries-and-an-itchy-rash', '2026-12-07-lithium-the-lightest-metal-and-the-heart-of-the-battery',
        '2026-12-03-focus-on-engineering-fabrication-december-2026', '2026-11-05-focus-on-metals-manufacturing-november-2026', '2026-11-21-fewer-sheep-dearer-lamb-northern-ireland',
        '2026-11-21-beef-life-cycle-northern-ireland', '2026-11-28-antimony-the-critical-mineral-nobody-has-heard-of', '2026-10-25-a-dashboard-for-eu-law-and-the-windsor-framework'],
 'Ni': ['2026-11-21-the-2027-cbam-horizon', '2026-12-07-together-in-electric-dreams', '2026-12-07-cobalt-the-blue-metal-in-batteries-blades-and-b12', '2026-12-07-manganese-the-quiet-metal-in-steel-soil-and-batteries',
        '2026-10-16-contaminated-land-in-northern-ireland', '2026-12-01-terra-firma-the-language-of-land', '2026-11-02-lough-neagh-and-the-price-of-clean-water',
        '2026-11-05-focus-on-metals-manufacturing-november-2026', '2026-12-03-focus-on-engineering-fabrication-december-2026',
        '2026-10-24-focus-on-food-and-drink-processing-october-2026', '2026-12-01-bolts-brackets-and-tanks-when-a-fabricator-is-a-cbam-importer'],
 'Mn': ['2026-12-07-lithium-the-lightest-metal-and-the-heart-of-the-battery', '2026-12-07-cobalt-the-blue-metal-in-batteries-blades-and-b12', '2026-12-01-bolts-brackets-and-tanks-when-a-fabricator-is-a-cbam-importer', '2026-12-03-terra-firma-the-living-skin', '2026-12-07-together-in-electric-dreams', '2026-12-07-nickel-stainless-steel-long-range-batteries-and-an-itchy-rash', '2026-12-07-vanadium-four-colours-one-element-and-the-flow-battery',
        '2026-12-03-focus-on-engineering-fabrication-december-2026', '2026-11-05-focus-on-metals-manufacturing-november-2026', '2026-11-21-the-2027-cbam-horizon',
        '2026-11-02-lough-neagh-and-the-price-of-clean-water', '2026-11-21-potatoes-in-northern-ireland-seed-soil-and-the-sps-deal',
        '2026-11-29-magnesium-the-metal-in-every-leaf-and-the-cause-of-grass-staggers'],
 'V':  ['2026-12-07-lithium-the-lightest-metal-and-the-heart-of-the-battery', '2026-11-09-focus-on-construction-building-november-2026', '2026-12-01-bolts-brackets-and-tanks-when-a-fabricator-is-a-cbam-importer', '2026-12-07-together-in-electric-dreams', '2026-12-07-sodium-the-salt-that-could-power-the-grid', '2026-12-07-manganese-the-quiet-metal-in-steel-soil-and-batteries',
        '2026-11-02-the-price-of-a-separate-grid', '2026-11-26-sulfur-acid-rains-ingredient-now-a-fertiliser-we-buy', '2026-12-04-focus-on-quarrying-cement-minerals-december-2026',
        '2026-12-03-focus-on-engineering-fabrication-december-2026', '2026-11-21-the-2027-cbam-horizon'],
 'paper': ['2026-11-02-gold-in-the-bin', '2026-11-21-the-2027-cbam-horizon', '2026-11-28-antimony-the-critical-mineral-nobody-has-heard-of', '2026-12-07-lithium-the-lightest-metal-and-the-heart-of-the-battery', '2026-12-07-sodium-the-salt-that-could-power-the-grid',
        '2026-12-07-cobalt-the-blue-metal-in-batteries-blades-and-b12', '2026-12-07-nickel-stainless-steel-long-range-batteries-and-an-itchy-rash',
        '2026-12-07-manganese-the-quiet-metal-in-steel-soil-and-batteries', '2026-12-07-vanadium-four-colours-one-element-and-the-flow-battery',
        '2026-11-30-carbon-the-element-we-count', '2026-11-27-fluorine-in-your-fridge-your-frying-pan-and-your-teeth',
        '2026-11-24-phosphorus-the-nutrient-that-fed-the-farms-and-fouled-the-lough', '2026-11-02-the-price-of-a-separate-grid',
        '2026-11-27-the-irish-sea-nuclear-fish-and-power', '2026-11-09-focus-on-transport-fleet-november-2026', '2026-12-03-the-cold-chain-energy-carbon-and-cyber-risk',
        '2026-11-02-northern-irelands-waste-bill', '2026-10-25-a-dashboard-for-eu-law-and-the-windsor-framework'],
}

def further(key):
    o = ['## Further reading on this site', '']
    for stem in RELATED[key]:
        y, m = stem[:4], stem[5:7]; slug = stem[11:]
        path = os.path.join(ROOT, '_posts', stem + '.md')
        if os.path.exists(path):
            title = re.search(r'^title: "(.*)"$', open(path, encoding='utf-8').read(3000), re.M).group(1)
        elif stem == '2026-12-07-together-in-electric-dreams':
            title = 'Together in Electric Dreams: batteries, magnets and the electric age'
        else:
            raise SystemExit(f'missing related post {stem}')
        o.append(f"- [{title}]({{{{ '/blog/{y}/{m}/{slug}/' | relative_url }}}})")
    o.append("- [A briefing on every element: the interactive periodic table]({{ '/blog/2026/11/a-briefing-on-every-element/' | relative_url }}) and [the table itself]({{ '/tools/periodic-table.html' | relative_url }})")
    return '\n'.join(o) + '\n\n'

def set_further(t, key):
    return re.sub(r'## Further reading on this site\n.*?(?=## )', lambda m: further(key), t, count=1, flags=re.S)

def listing(names):
    return ', '.join(names[:-1]) + ' and ' + names[-1] if len(names) > 1 else names[0]

def figure(sym):
    n = NAMES[sym]
    others = [NAMES[s].lower() for s in series_members(sym) if s != sym]
    return (f"<figure class=\"learn-figure\"><img src=\"{{{{ '/assets/learn/periodic-table-{sym.lower()}.svg' | relative_url }}}}\" "
            f"alt=\"The full periodic table of 118 elements, coloured by type. {n} is picked out in red with its atomic number, symbol, "
            f"atomic weight and a one-line description. The other {len(others)} elements in this series ({listing(others)}) are outlined in red.\" "
            f"loading=\"lazy\"><figcaption>{n} in the full periodic table. "
            f"<a href=\"{{{{ '/tools/periodic-table.html' | relative_url }}}}\">Open the interactive table</a> to explore every element.</figcaption></figure>")

def img(name, alt, cap):
    return (f"<figure class=\"learn-figure infographic\"><img src=\"{{{{ '/assets/learn/elements/{name}.svg' | relative_url }}}}\" "
            f"alt=\"{alt}\" loading=\"lazy\"><figcaption>{cap}</figcaption></figure>")

def atom(sym):
    p = PHYS[sym]; n = NAMES[sym]
    return img(f'atom-{sym.lower()}', f"{n} drawn as electron shells {', '.join(map(str, p['shells']))}, with electronegativity {p['en']}, "
               f"covalent radius {p['rcov']} pm and standard potential {p['e0']} V compared with other elements.",
               f"{n}: the atom behind the briefing. How hard it holds its electrons, how big it is, and how readily it gives electrons up.")

def safety(sym):
    s = F[sym]['safety']
    o = [s['coshh'], '', '| Form | Classification (CLP) |', '|---|---|']
    o += [f'| {a} | {b} |' for a, b in s['classes']]
    o += ['', '| Substance | Workplace exposure limit (EH40/2005) |', '|---|---|']
    o += [f'| {a} | {b} |' for a, b in s['wels']]
    o += ['', '| UN number | Proper shipping name | Class |', '|---|---|---|']
    o += [f'| {a} | {b} | {c} |' for a, b, c in s['un']]
    o += ['', f"**Risks of the element itself.** {s['risks']}", '',
          '*Classification and limits change. Always work from the supplier\'s current safety data sheet and your own COSHH assessment.*']
    return '\n'.join(o)

def compounds(sym):
    c = F[sym]['compounds']
    o = ['| Where you meet it | Compound | Why it matters |', '|---|---|---|']
    for key, label in (('nature', 'Nature'), ('manufacturing', 'Manufacturing'), ('climate', 'Climate')):
        for i, (a, b) in enumerate(c[key]):
            o.append(f"| {label if i == 0 else ''} | {a} | {b} |")
    return '\n'.join(o)

def almanac(text):
    body = text.split('## Sources')[0]
    hits = [(k, d) for k, (rx, d) in A.items() if re.search(rx, body, 0 if re.match(r'\\b[A-Z]{2}', rx) else re.I)]
    if not hits: return ''
    return '## Almanac\n\n' + '\n'.join(f'- **{k}.** {d}' for k, d in sorted(hits, key=lambda h: h[0].lower())) + '\n\n'

AI = ("AI was used to lay out this document and to generate leads from the consultant's research, knowledge and questioning; "
      "figures were checked against the official sources listed.")

def footer(name, pdf, series, checked, n_in_series):
    if series == SERIES_LAND:
        part = ("This is one of eight learning briefings on the elements that shape climate, soil, land, agri-food and the atmosphere; "
                "the others are linked from the")
    else:
        part = (f"This is part of the *{series}* batch ({n_in_series} briefings and an opening paper) in the element compendium, "
                f"a growing library on what each element does, how it is used now and how it is likely to be used; every briefing is linked from the")
    return (f"*Robert J. Park is an environment, carbon and public affairs consultant based in Larne, Northern Ireland. "
            f"Download [*{name}* (PDF)]({{{{ '{pdf}' | relative_url }}}}), or the [print version (PDF)]({{{{ '{pdf.replace('.pdf', '-print.pdf')}' | relative_url }}}}). "
            f"{part} [interactive periodic table]({{{{ '/tools/periodic-table.html' | relative_url }}}}). "
            f"This is general information as at {checked}, not legal, safety or agronomic advice. {AI}*")

def fill(t, date, time, checked):
    t = t.replace('{{DATE}}', f'{date} {time} +0000').replace('{{CHECKED}}', checked)
    t = re.sub(r'\{\{IMG:([^|]+)\|([^|]+)\|([^}]+)\}\}', lambda m: img(m.group(1), m.group(2), m.group(3)), t)
    return t

def finish(t):
    t = t.replace('## Sources', almanac(t) + '## Sources', 1)
    return t

def write(t, date, slug):
    out = os.path.join(ROOT, '_posts', f'{date}-{slug}.md')
    open(out, 'w', encoding='utf-8').write(t)
    print(out, len(re.sub(r'<[^>]+>|\|', ' ', t).split()), 'words')

if __name__ == '__main__':
    for sym, f in F.items():
        if f.get('batch', 0) < 1 and not ALL: continue
        t = open(os.path.join(HERE, 'posts', f'{sym.lower()}.md.tmpl'), encoding='utf-8').read()
        slug = f['post'].rstrip('/').split('/')[-1]
        t = fill(t, f['date'], '07:30:00', f['checked'])
        t = t.replace('{{FIGURE}}', figure(sym)).replace('{{SAFETY}}', safety(sym)).replace('{{COMPOUNDS}}', compounds(sym))
        if sym in PHYS:
            t = t.replace('## The chemistry and physics\n', '## The chemistry and physics\n\n' + atom(sym) + '\n', 1)
        n_series = len(series_members(sym))
        t = t.replace('{{FOOTER}}', footer(NAMES[sym], f['pdf'], f['series'], f['checked'], n_series))
        if f.get('batch', 0) >= 1: t = finish(set_further(t, sym))
        write(t, f['date'], slug)
    for p in PAPERS:
        t = open(os.path.join(HERE, 'posts', f"{p['tmpl']}.md.tmpl"), encoding='utf-8').read()
        t = fill(t, p['date'], p['time'], p['checked'])
        n_series = len([k for k in F if F[k]['series'] == p['series']])
        t = t.replace('{{FOOTER}}', footer(p['title'], p['pdf'], p['series'], p['checked'], n_series))
        write(finish(set_further(t, 'paper')), p['date'], p['slug'])
