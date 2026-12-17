"""Infographics for the element compendium, in the Robert J. Park house style
(red #a61c1c, ink #1a1a1a, Source Sans 3 embedded so the SVGs render the same
on the website and inside the PDFs).

  python3 _scripts/elements/graphics.py <repo_root>

Writes to assets/learn/elements/:
  atom-<sym>.svg            one atom card per briefed element that has PHYS data
  periodic-trends.svg       the linking graphic: blocks, shells, electronegativity, size
  en-vs-size.svg            electronegativity against atomic size
  li-ion-cell.svg           how a lithium-ion cell charges and discharges
  vanadium-flow.svg         four colours of vanadium and the flow battery
  battery-voltages.svg      single-use and rechargeable cells by voltage
  em-spectrum.svg           electric + magnetic = light, and where everyday kit sits
  induction-hob.svg         how an induction hob heats a cast-iron pan
  electric-timeline.svg     two centuries of the electric age
"""
import sys, os, base64, html, math
sys.path.insert(0, os.path.dirname(__file__))
from base import ELEMENTS, position
from featured_batteries import PHYS as _PHYS1
from featured_magnets import PHYS2
from featured_cbam import PHYS3
PHYS = {**_PHYS1, **PHYS2, **PHYS3}

ROOT = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith('--') and not a.isdigit()), '.'))
RED, INK, MUTED, RULE, PALE, BLUE = '#a61c1c', '#1a1a1a', '#5a5a5a', '#d6cfcb', '#faf3f3', '#2f5d8a'
NAMES = {e[1]: e for e in ELEMENTS}
e = html.escape

def _font():
    b = base64.b64encode(open(os.path.join(ROOT, 'assets/fonts/source-sans-3.woff'), 'rb').read()).decode()
    return f"<style>@font-face{{font-family:'SS3';src:url(data:font/woff;base64,{b}) format('woff');font-weight:400 700}}</style>"

def head(w, h, title, desc):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="t d" font-family="SS3, \'Source Sans 3\', Arial, sans-serif">',
            f'<title id="t">{e(title)}</title><desc id="d">{e(desc)}</desc>', _font(),
            f'<rect width="{w}" height="{h}" fill="#fff"/>',
            f'<rect width="{w}" height="6" fill="{RED}"/>']

def T(x, y, s, size=14, fill=INK, w=400, anchor='start', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{e(str(s))}</text>'

def foot(o, w, h, src):
    o.append(T(24, h - 14, src, 11, MUTED))
    o.append(T(w - 24, h - 14, 'Robert J. Park · robertjpark.co.uk', 11, RED, 700, 'end'))
    o.append('</svg>')
    return '\n'.join(o)

def arrow_defs(o):
    o.append(f'<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
             f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
             f'<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
             f'<path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker>'
             f'<marker id="arb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
             f'<path d="M0,0 L10,5 L0,10 z" fill="{BLUE}"/></marker></defs>')

# ---------------------------------------------------------------- atom card
def atom_card(sym):
    p = PHYS[sym]; z, _, name, wt, _ = NAMES[sym]
    W, H = 760, 380
    o = head(W, H, f'{name}: the atom', f"{name} (element {z}) drawn as electron shells {', '.join(map(str, p['shells']))}, "
             f"with its electron configuration {p['config']}, electronegativity {p['en']} on a scale from caesium to fluorine, "
             f"covalent radius {p['rcov']} pm, ion {p['ion']} of {p['rion']} pm and standard potential {p['e0']} V.")
    o.append(T(24, 38, f'{name}: the atom behind the briefing', 20, INK, 700))
    o.append(T(24, 58, f'Element {z} · {p["block"]}-block · {p["config"]}', 13, MUTED))
    # shells
    cx, cy = 150, 195; n = len(p['shells'])
    o.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{RED}"/>')
    o.append(T(cx, cy + 5, sym, 14, '#fff', 700, 'middle'))
    step = 26 if n <= 4 else (21 if n == 5 else 18)
    for i, k in enumerate(p['shells']):
        r = 30 + i * step
        outer = i == n - 1
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RED if outer else RULE}" stroke-width="{1.6 if outer else 1}"/>')
        for j in range(k):
            a = 2 * math.pi * j / k - math.pi / 2 + i * 0.35
            o.append(f'<circle cx="{cx + r*math.cos(a):.1f}" cy="{cy + r*math.sin(a):.1f}" r="{4 if outer else 3}" fill="{RED if outer else INK}"/>')
    o.append(T(cx, H - 42, f'Shells: {" · ".join(map(str, p["shells"]))}  (outer electrons in red)', 11.5, MUTED, 400, 'middle'))
    # data bars
    x = 340; bw = 380
    def bar(y, label, val, lo, hi, marks, txt):
        o.append(T(x, y, label, 13, INK, 700))
        o.append(f'<rect x="{x}" y="{y+8}" width="{bw}" height="10" rx="5" fill="{PALE}" stroke="{RULE}"/>')
        for mv, ml in marks:
            mx = x + bw * (mv - lo) / (hi - lo)
            o.append(f'<line x1="{mx:.1f}" y1="{y+5}" x2="{mx:.1f}" y2="{y+21}" stroke="{MUTED}"/>')
            o.append(T(mx, y + 34, ml, 10.5, MUTED, 400, 'middle'))
        vx = x + bw * (val - lo) / (hi - lo)
        o.append(f'<circle cx="{vx:.1f}" cy="{y+13}" r="7" fill="{RED}"/>')
        o.append(T(x + bw, y, txt, 13, RED, 700, 'end'))
    bar(92, 'Electronegativity (Pauling)', p['en'], 0.7, 4.0,
        [(0.79, 'Cs 0.79'), (0.98, 'Li'), (2.20, 'H 2.20'), (3.44, 'O'), (3.98, 'F 3.98')], f"{p['en']:.2f}")
    bar(156, 'Covalent radius (pm)', p['rcov'], 50, 250, [(57, 'F 57'), (128, 'Li 128'), (166, 'Na'), (244, 'Cs 244')], f"{p['rcov']} pm")
    bar(220, f"Standard potential, {p['couple']} (V)", p['e0'], -3.2, 1.0,
        [(-3.04, 'Li −3.04'), (-1.66, 'Al'), (0, 'H₂ 0'), (0.34, 'Cu'), (0.8, 'Ag')], f"{p['e0']:+.2f} V".replace('-', '−'))
    o.append(T(x, 296, p.get('iontext') or f"{p.get('ionlabel', 'Ion in batteries and salts')}: {p['ion']}, about {p['rion']} pm across (Shannon, 6-coordinate).", 12, INK))
    return foot(o, W, H, 'Sources: Pauling; Cordero et al. 2008; Shannon 1976; potentials at 25 °C.')

# ------------------------------------------------------- linking trends graphic
BLOCK = {'s': '#f3e6d8', 'p': '#e7efe2', 'd': '#e8edf2', 'f': '#f4e7ec'}
def block_of(z):
    if z in (1, 2): return 's'
    if 57 <= z <= 71 or 89 <= z <= 103: return 'f'
    r, c = position(z)
    if c <= 2: return 's'
    if c >= 13: return 'p'
    return 'd'

def trends(highlight=()):
    cw, ch, g = 44, 40, 3; x0, y0 = 40, 120
    W = x0 * 2 + 18 * (cw + g) + 250; H = y0 + 10 * (ch + g) + 170
    o = head(W, H, 'The periodic table in one picture',
             'The periodic table coloured by s, p, d and f blocks. Arrows show electronegativity rising towards fluorine at the top right '
             'and atoms growing larger towards caesium and francium at the bottom left. Noble gases with closed shells are outlined. '
             'Lithium and fluorine are marked as opposite extremes. Batch elements are outlined in red.')
    arrow_defs(o)
    o.append(T(x0, 40, 'The periodic table in one picture: shells, blocks, pull and size', 22, INK, 700))
    o.append(T(x0, 62, 'Why lithium gives electrons away, fluorine grabs them, noble gases do neither, and big atoms are soft and "floppy".', 13.5, MUTED))
    for z, sym, name, wt, cat in ELEMENTS:
        r, c = position(z)
        x = x0 + (c - 1) * (cw + g); y = y0 + (r - 1) * (ch + g) + (14 if r >= 9 else 0)
        b = block_of(z)
        hl = sym in highlight
        stroke = RED if hl else ('#6c5fa8' if cat == 'noble-gas' else RULE)
        sw = 2.4 if hl or cat == 'noble-gas' else 0.8
        o.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="3" fill="{BLOCK[b]}" stroke="{stroke}" stroke-width="{sw}"/>')
        o.append(T(x + cw / 2, y + 17, sym, 13, RED if hl else INK, 700, 'middle'))
        o.append(T(x + cw / 2, y + 32, z, 9, MUTED, 400, 'middle'))
    # extremes
    for sym, lab, dx in (('Li', 'gives away', -1), ('F', 'grabs', 1)):
        r, c = position(NAMES[sym][0]); x = x0 + (c - 1) * (cw + g) + cw / 2; y = y0 + (r - 1) * (ch + g) + ch / 2
        o.append(f'<circle cx="{x}" cy="{y}" r="27" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="4 3"/>')
    o.append(T(x0 + 0 * (cw + g), y0 - 14, 'Li: one loose 2s electron', 12, RED, 700))
    o.append(T(x0 + 17 * (cw + g) - 30, y0 + (ch + g) - 40, 'F: one short of a full shell', 12, RED, 700, 'end'))
    # arrows across the table
    ax = x0 + 18 * (cw + g) + 30
    o.append(f'<line x1="{x0 + 2*(cw+g)}" y1="{y0 + 10*(ch+g) + 26}" x2="{x0 + 16*(cw+g)}" y2="{y0 + 10*(ch+g) + 26}" stroke="{RED}" stroke-width="3" marker-end="url(#arr)"/>')
    o.append(T(x0 + 9 * (cw + g), y0 + 10 * (ch + g) + 48, 'Across a period: more protons pull the same shell tighter → atoms shrink, electronegativity rises', 12.5, RED, 700, 'middle'))
    o.append(f'<line x1="{ax}" y1="{y0 + 10}" x2="{ax}" y2="{y0 + 7*(ch+g) - 10}" stroke="{BLUE}" stroke-width="3" marker-end="url(#arb)"/>')
    lines = [('Down a group', 700), ('each new shell sits', 400), ('further out → bigger,', 400), ('softer, more', 400),
             ('polarisable clouds;', 400), ('outer electrons are', 400), ('easier to remove', 400)]
    for i, (l, wgt) in enumerate(lines):
        o.append(T(ax + 14, y0 + 30 + i * 18, l, 12.5, BLUE, wgt))
    # key
    ky = H - 100; kx = x0
    for b, lab in (('s', 's-block: outer electrons in s orbitals (reactive metals)'), ('p', 'p-block: filling p orbitals (non-metals, semiconductors, halogens)'),
                   ('d', 'd-block: transition metals, filling d orbitals (colours, magnetism, batteries)'), ('f', 'f-block: lanthanides and actinides, filling f orbitals (magnets, nuclear)')):
        o.append(f'<rect x="{kx}" y="{ky-11}" width="13" height="13" fill="{BLOCK[b]}" stroke="{RULE}"/>')
        o.append(T(kx + 19, ky, lab, 12, INK)); ky += 17
    o.append(f'<rect x="{x0 + 560}" y="{H-111}" width="13" height="13" fill="#fff" stroke="#6c5fa8" stroke-width="2.4"/>')
    o.append(T(x0 + 579, H - 100, 'Noble gases: closed shells, almost no pull or push', 12, INK))
    if highlight:
        o.append(f'<rect x="{x0 + 560}" y="{H-94}" width="13" height="13" fill="#fff" stroke="{RED}" stroke-width="2.4"/>')
        o.append(T(x0 + 579, H - 83, 'Outlined in red: elements in this batch', 12, INK))
    return foot(o, W, H, 'Positions and blocks: IUPAC periodic table. Trends are general; transition metals and the heaviest elements have exceptions.')

# ------------------------------------------------- electronegativity vs size
EN = {'H': (2.20, 31), 'Li': (0.98, 128), 'Be': (1.57, 96), 'B': (2.04, 84), 'C': (2.55, 76), 'N': (3.04, 71), 'O': (3.44, 66), 'F': (3.98, 57),
      'Na': (0.93, 166), 'Mg': (1.31, 141), 'Al': (1.61, 121), 'Si': (1.90, 111), 'P': (2.19, 107), 'S': (2.58, 105), 'Cl': (3.16, 102),
      'K': (0.82, 203), 'Ca': (1.00, 176), 'V': (1.63, 153), 'Mn': (1.55, 139), 'Fe': (1.83, 132), 'Co': (1.88, 126), 'Ni': (1.91, 124),
      'Cu': (1.90, 132), 'Zn': (1.65, 122), 'Br': (2.96, 120), 'I': (2.66, 139), 'Cs': (0.79, 244), 'Pb': (2.33, 146)}
def en_size(highlight=()):
    W, H = 760, 470; x0, y0, pw, ph = 80, 80, 620, 320
    o = head(W, H, 'Electronegativity against atomic size',
             'Scatter chart. Small atoms at the right of the table such as fluorine and oxygen have high electronegativity; '
             'large alkali metals such as caesium, potassium, sodium and lithium have low electronegativity. Batch elements are in red.')
    o.append(T(24, 38, 'Small and greedy, big and generous', 20, INK, 700))
    o.append(T(24, 58, 'Electronegativity (Pauling) against covalent radius. Battery anodes want the bottom right; cathodes and oxidisers sit up the slope.', 12.5, MUTED))
    X = lambda r: x0 + pw * (r - 20) / (260 - 20); Y = lambda v: y0 + ph - ph * (v - 0.6) / (4.2 - 0.6)
    o.append(f'<rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="#fff" stroke="{RULE}"/>')
    for v in (1, 2, 3, 4):
        o.append(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x0+pw}" y2="{Y(v):.1f}" stroke="#eee"/>'); o.append(T(x0 - 8, Y(v) + 4, v, 11, MUTED, 400, 'end'))
    for r in (50, 100, 150, 200, 250):
        o.append(T(X(r), y0 + ph + 18, r, 11, MUTED, 400, 'middle'))
    o.append(T(x0 + pw / 2, y0 + ph + 38, 'Covalent radius, picometres (bigger atom →)', 12, INK, 700, 'middle'))
    o.append(T(30, y0 + ph / 2, 'Electronegativity →', 12, INK, 700, 'middle', f'transform="rotate(-90 30 {y0+ph/2})"'))
    for s, (v, r) in EN.items():
        hl = s in highlight
        o.append(f'<circle cx="{X(r):.1f}" cy="{Y(v):.1f}" r="{7 if hl else 5}" fill="{RED if hl else "#fff"}" stroke="{RED if hl else INK}" stroke-width="1.4"/>')
        dx, dy, an = {'Co': (-9, -8, 'end'), 'Ni': (-2, 20, 'end'), 'Fe': (9, 12, 'start'), 'Cu': (9, -4, 'start'), 'Zn': (-9, 0, 'end'), 'Al': (9, 10, 'start')}.get(s, (9, 4, 'start'))
        o.append(T(X(r) + dx, Y(v) + dy, s, 12, RED if hl else INK, 700 if hl else 400, an))
    return foot(o, W, H, 'Data: Pauling electronegativities; Cordero et al. (2008) covalent radii (low-spin values for Mn, Fe, Co).')

# --------------------------------------------------------- lithium-ion cell
def li_cell():
    W, H = 760, 400
    o = head(W, H, 'How a lithium-ion cell works',
             'Diagram of a lithium-ion cell: graphite anode on the left, separator and electrolyte in the middle, metal-oxide cathode on the right. '
             'On discharge lithium ions move through the electrolyte to the cathode while electrons flow through the outside circuit to power a device. '
             'Charging pushes them back.')
    arrow_defs(o)
    o.append(T(24, 38, 'A lithium-ion cell: ions inside, electrons outside', 20, INK, 700))
    o.append(T(24, 58, 'Discharging (powering your phone). Charging runs every arrow the other way.', 13, MUTED))
    # electrodes
    o.append(f'<rect x="90" y="130" width="170" height="200" fill="#e9e9e9" stroke="{INK}"/>')
    for i in range(7):
        o.append(f'<line x1="98" y1="{145+i*27}" x2="252" y2="{145+i*27}" stroke="#555" stroke-width="2"/>')
    o.append(f'<rect x="500" y="130" width="170" height="200" fill="#e8edf2" stroke="{INK}"/>')
    for i in range(6):
        o.append(f'<line x1="508" y1="{150+i*30}" x2="662" y2="{150+i*30}" stroke="{BLUE}" stroke-width="3"/>')
    o.append(f'<line x1="380" y1="130" x2="380" y2="330" stroke="{MUTED}" stroke-dasharray="5 4" stroke-width="2"/>')
    o.append(T(175, 350, 'Anode: graphite (carbon layers)', 12.5, INK, 700, 'middle'))
    o.append(T(585, 350, 'Cathode: layered metal oxide', 12.5, INK, 700, 'middle'))
    o.append(T(585, 366, 'e.g. NMC (Ni, Mn, Co) or LFP (Fe, P)', 11.5, MUTED, 400, 'middle'))
    o.append(T(380, 350, 'Separator + electrolyte', 12.5, INK, 700, 'middle'))
    o.append(T(380, 366, 'lets Li⁺ through, not electrons', 11.5, MUTED, 400, 'middle'))
    # ions
    for i, y in enumerate((175, 230, 285)):
        o.append(f'<line x1="270" y1="{y}" x2="488" y2="{y}" stroke="{RED}" stroke-width="2.5" marker-end="url(#arr)"/>')
        o.append(f'<circle cx="{300 + i*60}" cy="{y}" r="11" fill="{RED}"/>'); o.append(T(300 + i * 60, y + 4, 'Li⁺', 10, '#fff', 700, 'middle'))
    # circuit
    o.append(f'<path d="M175 130 V90 H585 V128" fill="none" stroke="{INK}" stroke-width="2.5" marker-end="url(#ar)"/>')
    o.append(f'<rect x="340" y="74" width="80" height="32" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    o.append(T(380, 95, 'device', 13, INK, 700, 'middle'))
    o.append(T(250, 84, 'electrons e⁻ →', 13, INK, 700, 'middle'))
    o.append(T(175, 122, '−', 22, INK, 700, 'middle')); o.append(T(585, 122, '+', 22, INK, 700, 'middle'))
    o.append(T(710, 200, '≈ 3.6–3.7 V', 13, RED, 700, 'middle')); o.append(T(710, 216, 'per cell (NMC)', 11, MUTED, 400, 'middle'))
    o.append(T(710, 240, '≈ 3.2 V', 13, RED, 700, 'middle')); o.append(T(710, 256, '(LFP)', 11, MUTED, 400, 'middle'))
    return foot(o, W, H, 'Simplified. Nominal voltages are typical manufacturer values for the chemistry, not for any one product.')

# --------------------------------------------------------- vanadium flow
def vanadium():
    W, H = 760, 420
    o = head(W, H, 'Vanadium: four colours and a flow battery',
             'Four swatches show vanadium in solution: V2+ violet, V3+ green, VO2+ blue, VO2+ (pervanadyl) yellow. Below, a flow battery: two tanks '
             'pump vanadium solutions past a membrane in a cell stack connected to the grid.')
    arrow_defs(o)
    o.append(T(24, 38, 'Vanadium: one element, four colours, one long-life battery', 20, INK, 700))
    sw = [('V²⁺', '+2', '#6b3fa0', 'violet'), ('V³⁺', '+3', '#2e8b57', 'green'), ('VO²⁺', '+4', '#2f6fb3', 'blue'), ('VO₂⁺', '+5', '#e0b000', 'yellow')]
    for i, (ion, ox, col, nm) in enumerate(sw):
        x = 40 + i * 175
        o.append(f'<rect x="{x}" y="62" width="150" height="70" rx="8" fill="{col}"/>')
        o.append(T(x + 75, 100, ion, 20, INK if nm == 'yellow' else '#fff', 700, 'middle'))
        o.append(T(x + 75, 150, f'{nm} · oxidation state {ox}', 12, INK, 400, 'middle'))
        if i < 3:
            o.append(f'<line x1="{x+152}" y1="97" x2="{x+173}" y2="97" stroke="{MUTED}" stroke-width="1.5" marker-end="url(#ar)"/>')
    o.append(T(40, 170, 'Each step removes one electron, and the solution changes colour: d electrons absorb light up to blue VO²⁺; yellow VO₂⁺ absorbs by charge transfer.', 12.5, MUTED))
    # flow battery
    o.append(f'<rect x="60" y="210" width="130" height="140" rx="10" fill="#d9cdea" stroke="{INK}"/>')
    o.append(T(125, 270, 'Tank: V²⁺/V³⁺', 13, INK, 700, 'middle')); o.append(T(125, 288, 'negative side', 11.5, MUTED, 400, 'middle'))
    o.append(f'<rect x="570" y="210" width="130" height="140" rx="10" fill="#d6e3f3" stroke="{INK}"/>')
    o.append(T(635, 270, 'Tank: VO²⁺/VO₂⁺', 13, INK, 700, 'middle')); o.append(T(635, 288, 'positive side', 11.5, MUTED, 400, 'middle'))
    o.append(f'<rect x="320" y="225" width="120" height="110" rx="6" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<line x1="380" y1="225" x2="380" y2="335" stroke="{RED}" stroke-width="3" stroke-dasharray="6 4"/>')
    o.append(T(380, 352, 'cell stack + membrane', 12, INK, 700, 'middle'))
    for y in (250, 315):
        o.append(f'<line x1="192" y1="{y}" x2="318" y2="{y}" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>')
        o.append(f'<line x1="568" y1="{y}" x2="442" y2="{y}" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>')
    o.append(T(255, 243, 'pumped', 11, MUTED, 400, 'middle')); o.append(T(505, 243, 'pumped', 11, MUTED, 400, 'middle'))
    o.append(f'<path d="M350 225 V204 H410 V225" fill="none" stroke="{RED}" stroke-width="2"/>')
    o.append(T(380, 198, 'grid / wind farm ≈ 1.26 V per cell', 12, RED, 700, 'middle'))
    o.append(T(635, 368, 'Bigger tanks = more hours of storage', 12, INK, 700, 'middle'))
    return foot(o, W, H, 'Standard cell potential of the all-vanadium redox couple ≈ 1.26 V; colours are typical of acidic sulphate solutions.')

# --------------------------------------------------------- battery voltages
CELLS = [('Zinc-carbon / alkaline (AA, AAA)', 1.5, 'single'), ('Zinc-air (hearing aids)', 1.4, 'single'), ('Lithium coin (CR2032)', 3.0, 'single'),
         ('Lithium-thionyl chloride (meters, trackers)', 3.6, 'single'),
         ('Nickel-metal hydride (rechargeable AA)', 1.2, 're'), ('Lead-acid (car starter, per cell)', 2.0, 're'),
         ('Lithium iron phosphate (LFP)', 3.2, 're'), ('Sodium-ion', 3.1, 're'), ('Lithium-ion, NMC or cobalt oxide', 3.7, 're'),
         ('Vanadium flow (per cell)', 1.26, 're')]
def voltages():
    W, H = 760, 490; x0 = 330; bw = 340
    o = head(W, H, 'Single-use and rechargeable cells by voltage',
             'Bar chart of typical nominal voltage per cell: alkaline 1.5 V, zinc-air 1.4 V, lithium coin 3.0 V, lithium-thionyl chloride 3.6 V, '
             'nickel-metal hydride 1.2 V, lead-acid 2.0 V, LFP 3.2 V, sodium-ion 3.1 V, lithium-ion 3.7 V, vanadium flow 1.26 V.')
    o.append(T(24, 38, 'One cell, one voltage: set by the chemistry', 20, INK, 700))
    o.append(T(24, 58, 'Typical nominal voltage per cell. Grey: single-use (primary). Red: rechargeable (secondary).', 12.5, MUTED))
    y = 90
    for lab, v, kind in CELLS:
        col = RED if kind == 're' else '#9a9a9a'
        o.append(T(x0 - 10, y + 13, lab, 12.5, INK, 400, 'end'))
        o.append(f'<rect x="{x0}" y="{y}" width="{bw * v / 4:.1f}" height="18" fill="{col}"/>')
        o.append(T(x0 + bw * v / 4 + 6, y + 14, f'{v:g} V', 12, INK, 700))
        y += 32
    for v in (1, 2, 3, 4):
        o.append(f'<line x1="{x0 + bw*v/4}" y1="84" x2="{x0 + bw*v/4}" y2="{y}" stroke="#eee"/>')
    o.append(T(24, y + 22, 'Why the difference? The voltage is the gap in electron "pull" between the two electrodes, so lithium (the most', 12, MUTED))
    o.append(T(24, y + 38, 'electropositive metal) gives the highest single-cell voltages. Packs reach 12 V, 48 V or 800 V by joining cells in series.', 12, MUTED))
    return foot(o, W, H, 'Typical nominal values for each chemistry; actual voltage varies with charge, load and temperature.')

# --------------------------------------------------------- EM spectrum
def em():
    W, H = 780, 500
    o = head(W, H, 'Electricity, magnetism and light',
             'Top: an electromagnetic wave, with the electric field and magnetic field oscillating at right angles to each other and to the direction of travel. '
             'Bottom: the electromagnetic spectrum by wavelength from kilometre-long radio waves to gamma rays, with markers for an induction hob, '
             'wireless phone charging, mains electricity, mobile phones and Wi-Fi, microwave ovens, infrared, visible light, the sodium street-lamp line, ultraviolet and X-rays.')
    arrow_defs(o)
    o.append(T(24, 38, 'Electricity and its twin, magnetism: together they make light', 20, INK, 700))
    o.append(T(24, 58, 'A changing electric field makes a magnetic field, and a changing magnetic field makes an electric field. Together they travel as a wave.', 12.5, MUTED))
    # wave
    x0, xc, L = 60, 150, 600
    pe = ' '.join(f'{x0 + i:.1f},{xc - 45*math.sin(i/600*4*math.pi):.1f}' for i in range(0, L + 1, 4))
    o.append(f'<line x1="{x0}" y1="{xc}" x2="{x0+L+30}" y2="{xc}" stroke="{MUTED}" marker-end="url(#ar)"/>')
    o.append(f'<polyline points="{pe}" fill="none" stroke="{RED}" stroke-width="2.6"/>')
    pb = ' '.join(f'{x0 + i + 30*math.sin(i/600*4*math.pi)*0.6:.1f},{xc + 18*math.sin(i/600*4*math.pi):.1f}' for i in range(0, L + 1, 4))
    o.append(f'<polyline points="{pb}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>')
    o.append(T(x0 + 80, xc - 58, 'Electric field (E)', 13, RED, 700)); o.append(T(x0 + L - 10, xc + 50, 'Magnetic field (B), at right angles', 13, BLUE, 700, 'end'))
    o.append(T(x0 + L + 30, xc - 8, 'travels at c', 12, INK, 700, 'end'))
    o.append(T(x0 + 150, xc - 72, '← one wavelength (λ) →', 12, MUTED, 400, 'middle'))
    # spectrum (log scale of wavelength, 1e4 m to 1e-12 m)
    sy, sx, sw = 270, 40, 700
    X = lambda lam: sx + sw * (4 - math.log10(lam)) / 16
    bands = [('Radio', 1e4, 1e-1, '#ead9c5'), ('Micro-', 1e-1, 1e-3, '#e6d3d3'), ('Infrared', 1e-3, 7.5e-7, '#f1c9c0'),
             ('', 7.5e-7, 3.8e-7, None), ('UV', 3.8e-7, 1e-8, '#ddd0ee'), ('X-ray', 1e-8, 1e-11, '#d3dbe8'), ('Gamma', 1e-11, 1e-12, '#c9d1d9')]
    for lab, a, b, col in bands:
        if col is None:
            n = 12
            for k in range(n):
                hue = int(0 + 270 * k / n)
                xa = X(a) + (X(b) - X(a)) * k / n
                o.append(f'<rect x="{xa:.1f}" y="{sy}" width="{(X(b)-X(a))/n + .5:.1f}" height="34" fill="hsl({hue},85%,55%)"/>')
        else:
            o.append(f'<rect x="{X(a):.1f}" y="{sy}" width="{X(b)-X(a):.1f}" height="34" fill="{col}"/>')
            o.append(T((X(a) + X(b)) / 2, sy + 22, lab, 12, INK, 700, 'middle'))
    o.append(T(X(5.5e-7) + 30, sy - 26, 'visible', 11.5, INK, 700, 'middle'))
    for lam in (1e4, 1e2, 1, 1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12):
        lab = {1e4: '10 km', 1e2: '100 m', 1: '1 m', 1e-2: '1 cm', 1e-4: '0.1 mm', 1e-6: '1 µm', 1e-8: '10 nm', 1e-10: '0.1 nm', 1e-12: '1 pm'}[lam]
        o.append(f'<line x1="{X(lam):.1f}" y1="{sy+34}" x2="{X(lam):.1f}" y2="{sy+40}" stroke="{INK}"/>')
        o.append(T(X(lam), sy + 52, lab, 10.5, MUTED, 400, 'middle'))
    marks = [(None, 'Mains electricity, 50 Hz: about 6,000 km (off the scale)'), (6e3, 'Induction hob, ~20–100 kHz: about 3–15 km'),
             (2e3, 'Wireless phone charging (Qi), ~100–200 kHz'), (0.33, 'Mobile phones, ~0.7–3.5 GHz: ~10–40 cm'),
             (0.12, 'Microwave oven and Wi-Fi, 2.45 GHz: 12 cm'), (1e-5, 'Heat you feel from a radiator: ~10 µm'),
             (5.89e-7, 'Old sodium street lamps: 589 nm'), (3e-7, 'Sunburn (UV-B): ~280–315 nm'), (5e-11, 'Medical X-ray: ~0.01–0.1 nm')]
    for i, (lam, lab) in enumerate(marks, 1):
        xx = sx + 4 if lam is None else X(lam)
        o.append(f'<circle cx="{xx:.1f}" cy="{sy-14}" r="8" fill="{RED}"/>')
        o.append(T(xx, sy - 10.5, i, 10, '#fff', 700, 'middle'))
        col, row = (i - 1) // 5, (i - 1) % 5
        kx, ky = 40 + col * 370, sy + 74 + row * 17
        o.append(f'<circle cx="{kx}" cy="{ky-4}" r="7" fill="{RED}"/>'); o.append(T(kx, ky - 0.5, i, 9.5, '#fff', 700, 'middle'))
        o.append(T(kx + 12, ky, lab, 11.5, INK))
    o.append(T(24, sy + 176, 'Longer wavelength = lower frequency = less energy per photon. Wavelength × frequency = speed of light (about 300,000 km/s).', 12.5, INK))
    o.append(T(24, sy + 194, 'An induction hob works in the near field: its kilometre-long "wave" never really forms; the pan sits in the coil\'s changing magnetic field.', 12.5, MUTED))
    return foot(o, W, H, 'Frequencies are typical operating ranges; wavelengths are in free space and rounded.')

# --------------------------------------------------------- induction hob
def induction():
    W, H = 760, 430
    o = head(W, H, 'How an induction hob heats a cast-iron pan',
             'Cross-section: a copper coil under a glass-ceramic top carries alternating current at tens of kilohertz. Its changing magnetic field passes '
             'into the base of a cast-iron pan, where it drives circulating eddy currents and magnetic losses that heat the metal. The glass stays cool '
             'except where the hot pan sits on it. An aluminium or copper pan barely heats unless it has a magnetic base.')
    arrow_defs(o)
    o.append(T(24, 38, 'Induction: heat made inside the pan, not under it', 20, INK, 700))
    o.append(T(24, 58, 'Plug in, switch on: the hob turns 50 Hz mains into high-frequency current, and the pan becomes the heater.', 12.5, MUTED))
    # pan
    o.append(f'<path d="M180 110 H580 V150 H180 Z" fill="#3a3a3a"/>')
    o.append(f'<rect x="170" y="150" width="420" height="26" fill="#2a2a2a"/>')
    o.append(T(380, 135, 'Cast-iron pan (magnetic, resistive)', 13, '#fff', 700, 'middle'))
    for i in range(5):
        cx = 220 + i * 80
        o.append(f'<ellipse cx="{cx}" cy="163" rx="26" ry="7" fill="none" stroke="#ffb347" stroke-width="2"/>')
    o.append(T(596, 168, 'eddy currents', 12, RED, 700)); o.append(T(596, 183, 'heat the base', 12, RED, 700))
    # glass
    o.append(f'<rect x="120" y="182" width="520" height="16" fill="#cfd8dc" stroke="{MUTED}"/>')
    o.append(T(640, 214, 'glass-ceramic top (stays cooler)', 12, MUTED, 400, 'end'))
    # field lines
    for i, dx in enumerate((-160, -90, 90, 160)):
        x = 380 + dx
        o.append(f'<path d="M{x} 260 C {x} 220, {x} 190, {x} 160" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#arb)"/>')
    o.append(T(120, 236, 'changing magnetic field', 12.5, BLUE, 700))
    # coil
    for i in range(9):
        x = 190 + i * 45
        o.append(f'<circle cx="{x}" cy="270" r="11" fill="#c46a2b" stroke="#7a3d12"/>')
        o.append(T(x, 274, '×' if i < 4 else ('•' if i > 4 else ''), 12, '#fff', 700, 'middle'))
    o.append(T(380, 302, 'Copper coil: alternating current, typically ~20–100 kHz', 13, INK, 700, 'middle'))
    # electronics
    o.append(f'<rect x="226" y="330" width="316" height="40" rx="6" fill="{PALE}" stroke="{RED}"/>')
    o.append(T(384, 355, 'Power electronics: 50 Hz mains → high frequency', 12.5, INK, 700, 'middle'))
    o.append(f'<line x1="380" y1="330" x2="380" y2="284" stroke="{INK}" stroke-width="1.5" marker-end="url(#ar)"/>')
    o.append(f'<path d="M130 350 H222" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>'); o.append(T(40, 354, 'wall socket', 12.5, INK, 700))
    o.append(T(24, 396, 'Aluminium, copper and glass pans barely warm: they are not magnetic and conduct too well. "Induction-ready" pans have a steel or iron base.', 12, MUTED))
    return foot(o, W, H, 'Simplified cross-section. Operating frequency varies by make; check the appliance and pan instructions.')

# --------------------------------------------------------- timeline
EVENTS = [(1800, 'Volta\'s pile: the first battery'), (1831, 'Faraday: induction, a moving magnet makes a current'),
          (1859, 'Planté: lead-acid, the first rechargeable'), (1865, 'Maxwell: light is an electromagnetic wave'),
          (1899, 'Jungner: nickel-cadmium cell'), (1971, 'Induction cooking demonstrated in the US'),
          (1991, 'Sony sells the first lithium-ion cells'), (2003, 'Oyster: contactless cards in London'),
          (2010, 'Qi standard for wireless phone charging'), (2019, 'Nobel Prize for the lithium-ion battery'),
          (2024, 'EU Batteries Regulation applies in NI (18 Feb)'), (2027, 'User-replaceable portable batteries (EU, from 18 Feb)')]
def timeline():
    W = 780; rowh = 30; top = 86; H = top + len(EVENTS) * rowh + 50
    o = head(W, H, 'Two centuries of the electric age', 'Timeline from 1800 to 2027: ' + '; '.join(f'{a}: {b}' for a, b in EVENTS) + '.')
    o.append(T(24, 38, 'Two centuries of the electric age', 20, INK, 700))
    o.append(T(24, 58, 'From a stack of zinc and copper discs to batteries you must be able to replace yourself. Red: since 2000.', 12.5, MUTED))
    lx = 120
    o.append(f'<line x1="{lx}" y1="{top-8}" x2="{lx}" y2="{top + (len(EVENTS)-1)*rowh + 8}" stroke="{RULE}" stroke-width="3"/>')
    for i, (yr, lab) in enumerate(EVENTS):
        y = top + i * rowh; rec = yr >= 2000
        o.append(f'<circle cx="{lx}" cy="{y}" r="7" fill="{RED if rec else INK}"/>')
        o.append(T(lx - 18, y + 5, yr, 15, RED if rec else INK, 700, 'end'))
        o.append(T(lx + 20, y + 5, lab, 14, RED if rec else INK, 700 if rec else 400))
    return foot(o, W, H, 'Dates as generally recorded; 2024 and 2027 from Regulation (EU) 2023/1542 and GOV.UK guidance (checked 4 Dec 2026).')

if __name__ == '__main__':
    out = os.path.join(ROOT, 'assets/learn/elements'); os.makedirs(out, exist_ok=True)
    if '--batch' in sys.argv and sys.argv[sys.argv.index('--batch') + 1] == '2':
        import graphics_magnets
        for n, svg in graphics_magnets.build().items():
            open(os.path.join(out, n), 'w', encoding='utf-8').write(svg); print(n)
        sys.exit(0)
    if '--batch' in sys.argv and sys.argv[sys.argv.index('--batch') + 1] == '3':
        import graphics_cbam
        for n, svg in graphics_cbam.build().items():
            open(os.path.join(out, n), 'w', encoding='utf-8').write(svg); print(n)
        sys.exit(0)
    batch = list(_PHYS1)
    files = {f'atom-{s.lower()}.svg': atom_card(s) for s in _PHYS1}
    files.update({'periodic-trends.svg': trends(batch), 'en-vs-size.svg': en_size(batch), 'li-ion-cell.svg': li_cell(),
                  'vanadium-flow.svg': vanadium(), 'battery-voltages.svg': voltages(), 'em-spectrum.svg': em(),
                  'induction-hob.svg': induction(), 'electric-timeline.svg': timeline()})
    for n, s in files.items():
        open(os.path.join(out, n), 'w', encoding='utf-8').write(s); print(n)
