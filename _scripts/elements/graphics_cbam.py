"""Infographics for batch 3 of the element compendium (the CBAM metals and hydrogen).
Called by `python3 _scripts/elements/graphics.py <repo_root> --batch 3`. Same house style as graphics.py.

Writes:
  atom-<sym>.svg            atom cards for H, Fe, Al, Cr, Ti, Mo
  periodic-trends-b3.svg    the linking graphic with batch 3 outlined
  steel-routes.svg          t CO2 per t crude steel by route, and the chemistry floor for carbon v. hydrogen
  smelter-cell.svg          a Hall-Heroult aluminium cell
  hydrogen-carbon.svg       kg CO2e per kg hydrogen by route, with the UK Low Carbon Hydrogen Standard line
  iron-phases.svg           iron's crystal structures with temperature
  passive-films.svg         the oxide films on stainless steel, aluminium and titanium
  carbon-footprints-b3.svg  cradle-to-gate kg CO2e per kg (log scale)
  cbam-uk-eu.svg            UK and EU CBAM side by side
  supply-shares-b3.svg      leading supplier's share for each supply chain
"""
from graphics import head, T, foot, arrow_defs, atom_card, trends, RED, INK, MUTED, RULE, PALE, BLUE, e
from graphics_magnets import log_bars
from featured_cbam import PHYS3

BATCH = list(PHYS3)

def steel_routes():
    W, H = 800, 470
    rows = [('Blast furnace – basic oxygen', 2.34, True), ('Direct reduced iron – electric arc', 1.47, True),
            ('Scrap – electric arc', 0.69, True), ('World average, all routes', 1.92, False)]
    o = head(W, H, 'Carbon per tonne of steel, by route',
             'Bars: blast furnace and basic oxygen 2.34 t CO2 per tonne crude steel; direct reduced iron and electric arc 1.47; scrap and electric arc 0.69; world average 1.92 (worldsteel, 2024 data). '
             'Below, the chemistry floor: reducing iron ore with carbon gives at least 1.18 t CO2 per tonne of iron; with hydrogen it needs about 54 kg of hydrogen and gives water.')
    o.append(T(24, 38, 'How a tonne of steel is made decides its carbon', 20, INK, 700))
    o.append(T(24, 58, 'Tonnes of CO₂ per tonne of crude steel, by production route (worldsteel, 2024 data).', 12.5, MUTED))
    x0, x1 = 330, 700
    for i, (lab, v, hl) in enumerate(rows):
        y = 86 + i * 46
        o.append(T(x0 - 10, y + 19, lab, 13.5, INK, 700 if hl else 400, 'end'))
        w = (x1 - x0) * v / 2.6
        o.append(f'<rect x="{x0}" y="{y+5}" width="{w:.1f}" height="20" fill="{RED if hl else "#9a9a9a"}"/>')
        o.append(T(x0 + w + 8, y + 21, f'{v:.2f} t', 14, RED if hl else INK, 700))
    cy = 290
    o.append(f'<line x1="24" y1="{cy-18}" x2="776" y2="{cy-18}" stroke="{RULE}"/>')
    o.append(T(24, cy + 4, 'The chemistry floor (per tonne of iron, from haematite)', 15, INK, 700))
    o.append(T(24, cy + 36, 'With carbon:', 13.5, INK, 700))
    o.append(T(140, cy + 36, 'Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂', 15, INK))
    o.append(T(470, cy + 36, 'at least 1.18 t CO₂', 15, RED, 700))
    o.append(T(24, cy + 72, 'With hydrogen:', 13.5, INK, 700))
    o.append(T(140, cy + 72, 'Fe₂O₃ + 3 H₂ → 2 Fe + 3 H₂O', 15, INK))
    o.append(T(470, cy + 72, 'about 54 kg H₂, and water', 15, BLUE, 700))
    o.append(T(24, cy + 108, 'Real blast furnaces emit about twice the floor: coke making, heat, sintering and the basic oxygen step all add carbon.', 12, MUTED))
    o.append(T(24, cy + 126, 'Hydrogen only helps if the hydrogen itself is low-carbon (see the hydrogen chart).', 12, MUTED))
    return foot(o, W, H, 'Sources: worldsteel, Sustainability Indicators 2025 (route table, 2024 data); stoichiometry by the author.')

def smelter():
    W, H = 800, 500
    o = head(W, H, 'Inside an aluminium smelter cell',
             'A Hall-Heroult cell: a steel box lined with carbon is the cathode; carbon anodes dip into molten cryolite at about 960 degrees C with alumina dissolved in it. '
             'Aluminium collects as a molten layer on the cathode and is siphoned off; oxygen from the alumina burns the anodes to CO2. '
             'Overall 2 Al2O3 + 3 C gives 4 Al + 3 CO2, at least 1.22 t CO2 per tonne of aluminium from the anode alone; most of the footprint comes from the electricity.')
    arrow_defs(o)
    o.append(T(24, 38, 'How aluminium is made: electrolysis in a bath of molten salt', 20, INK, 700))
    o.append(T(24, 58, 'The Hall–Héroult cell, unchanged in principle since 1886.', 12.5, MUTED))
    bx, by, bw, bh = 90, 190, 460, 230
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#3a3a3a" rx="6"/>')
    o.append(f'<rect x="{bx+14}" y="{by+14}" width="{bw-28}" height="{bh-28}" fill="#efe7d6"/>')
    o.append(f'<rect x="{bx+14}" y="{by+bh-70}" width="{bw-28}" height="56" fill="#b9c1c9"/>')
    o.append(T(bx + bw / 2, by + bh - 36, 'molten aluminium (cathode surface)', 13, INK, 700, 'middle'))
    o.append(T(bx + bw / 2, by + 108, 'molten cryolite + dissolved alumina, ~960 °C', 13, INK, 700, 'middle'))
    for i in range(3):
        ax = bx + 60 + i * 130
        o.append(f'<rect x="{ax}" y="{by-50}" width="90" height="120" fill="#2b2b2b"/>')
        o.append(f'<line x1="{ax+45}" y1="{by-80}" x2="{ax+45}" y2="{by-50}" stroke="{INK}" stroke-width="5"/>')
        o.append(f'<path d="M{ax+20} {by-58} q8 -20 16 0 q8 -20 16 0" fill="none" stroke="{RED}" stroke-width="2"/>')
    o.append(T(bx + 45 + 60, by - 92, 'carbon anodes (+)', 13, INK, 700, 'middle'))
    o.append(T(bx + 360, by - 92, 'CO₂ given off', 13, RED, 700, 'middle'))
    o.append(T(bx + bw / 2, by + bh + 22, 'carbon-lined steel shell: cathode (−)', 12.5, MUTED, 400, 'middle'))
    # right panel
    rx = 590
    o.append(T(rx, 200, 'The reaction', 15, INK, 700))
    o.append(T(rx, 226, '2 Al₂O₃ + 3 C → 4 Al + 3 CO₂', 14, INK))
    o.append(T(rx, 266, 'Carbon from anodes:', 13, INK, 700))
    o.append(T(rx, 286, '≥ 1.22 t CO₂ per t Al', 14, RED, 700))
    o.append(T(rx, 326, 'Electricity:', 13, INK, 700))
    o.append(T(rx, 346, 'the bigger share; it sets', 13, INK))
    o.append(T(rx, 364, 'whether primary metal is', 13, INK))
    o.append(T(rx, 382, '~4 or ~22 t CO₂e per t', 13, RED, 700))
    o.append(T(rx, 416, 'Inert anodes would give', 13, INK))
    o.append(T(rx, 434, 'oxygen instead of CO₂.', 13, INK))
    return foot(o, W, H, 'Sources: IAI, aluminium carbon footprint FAQs (range 4.5–22 t CO₂e/t primary); stoichiometry by the author.')

def hydrogen_carbon():
    W, H = 800, 440
    rows = [('From coal, unabated', (22, 26), False), ('From natural gas, unabated', (10, 12), False),
            ('Electrolysis on a 200–240 g CO₂/kWh grid', (10, 12), False), ('UK low-carbon threshold', 2.4, True)]
    o = head(W, H, 'Carbon per kilogram of hydrogen',
             'Bars: coal-based hydrogen 22 to 26 kg CO2e per kg; gas-based 10 to 12; electrolysis breaks even with gas when grid electricity is about 200 to 240 g CO2 per kWh (IEA). '
             'The UK Low Carbon Hydrogen Standard threshold is 20 g CO2e per MJ, about 2.4 kg CO2e per kg.')
    o.append(T(24, 38, 'Hydrogen is only as clean as the way it is made', 20, INK, 700))
    o.append(T(24, 58, 'kg CO₂e per kg of hydrogen at the point of production.', 12.5, MUTED))
    x0, x1 = 330, 720; sc = (x1 - x0) / 28
    for i, (lab, v, hl) in enumerate(rows):
        y = 90 + i * 52
        o.append(T(x0 - 10, y + 19, lab, 13.5, INK, 700, 'end'))
        if isinstance(v, tuple):
            a, b = v
            o.append(f'<rect x="{x0}" y="{y+5}" width="{a*sc:.1f}" height="20" fill="#7a7a7a"/>')
            o.append(f'<rect x="{x0 + a*sc:.1f}" y="{y+5}" width="{(b-a)*sc:.1f}" height="20" fill="#7a7a7a" opacity="0.45"/>')
            o.append(T(x0 + b * sc + 8, y + 21, f'{a}–{b} kg', 14, INK, 700))
        else:
            o.append(f'<rect x="{x0}" y="{y+5}" width="{v*sc:.1f}" height="20" fill="{RED}"/>')
            o.append(T(x0 + v * sc + 8, y + 21, f'≈{v} kg (20 g CO₂e/MJ)', 14, RED, 700))
    lx = x0 + 2.4 * sc
    o.append(f'<line x1="{lx:.1f}" y1="80" x2="{lx:.1f}" y2="300" stroke="{RED}" stroke-dasharray="4 3"/>')
    o.append(T(24, 330, 'Electrolysis uses about 50–55 kWh of electricity per kg of hydrogen (the minimum is 32.7 kWh).', 13, INK))
    o.append(T(24, 352, 'On wind or solar it can fall below the UK threshold; on an average fossil-heavy grid it is no better than gas.', 13, INK))
    o.append(T(24, 384, 'Today almost all hydrogen is grey: less than 1% was low-emissions in 2024 (IEA).', 13, RED, 700))
    return foot(o, W, H, 'Sources: IEA, Global Hydrogen Review 2024 and 2025; DESNZ, UK Low Carbon Hydrogen Standard (20 g CO₂e/MJ LHV).')

def iron_phases():
    W, H = 800, 420
    o = head(W, H, 'Iron changes its crystal with temperature',
             'A temperature scale from room temperature to 1,600 degrees C: body-centred cubic alpha iron to 912 degrees C, face-centred cubic gamma iron from 912 to 1,394, body-centred cubic delta iron to the melting point at 1,538. '
             'Carbon dissolves far better in the face-centred form, which is why steel is heated into it and then cooled fast to harden it.')
    o.append(T(24, 38, 'Iron changes its crystal as it heats, and that is why steel can be hardened', 19, INK, 700))
    o.append(T(24, 58, 'Pure iron at atmospheric pressure.', 12.5, MUTED))
    x0, x1, y = 60, 740, 130
    X = lambda t: x0 + (x1 - x0) * t / 1600
    segs = [(20, 912, 'α-iron: body-centred cubic', '#e8edf2'), (912, 1394, 'γ-iron: face-centred cubic', '#f4e7ec'),
            (1394, 1538, 'δ (bcc)', '#e8edf2'), (1538, 1600, 'liquid', '#f3e6d8')]
    for a, b, lab, col in segs:
        o.append(f'<rect x="{X(a):.1f}" y="{y}" width="{X(b)-X(a):.1f}" height="40" fill="{col}" stroke="{RULE}"/>')
        o.append(T((X(a) + X(b)) / 2, y + 25, lab, 12 if b - a > 300 else 10.5, INK, 700, 'middle'))
    for t in (20, 912, 1394, 1538):
        o.append(T(X(t), y + 58, f'{t} °C', 11, MUTED, 400, 'middle'))
    # lattice sketches
    def cube(cx, cy, s, fcc):
        o.append(f'<rect x="{cx}" y="{cy}" width="{s}" height="{s}" fill="none" stroke="{INK}"/>')
        o.append(f'<rect x="{cx+s*0.35}" y="{cy-s*0.35}" width="{s}" height="{s}" fill="none" stroke="{INK}" opacity="0.5"/>')
        corners = [(0, 0), (s, 0), (0, s), (s, s)]
        for dx, dy in corners:
            o.append(f'<circle cx="{cx+dx}" cy="{cy+dy}" r="5" fill="{INK}"/>')
            o.append(f'<circle cx="{cx+dx+s*0.35}" cy="{cy+dy-s*0.35}" r="5" fill="{INK}" opacity="0.5"/>')
        if fcc:
            for dx, dy in ((s/2, 0), (s/2, s), (0, s/2), (s, s/2), (s/2, s/2)):
                o.append(f'<circle cx="{cx+dx+ (s*0.175 if (dx, dy) == (s/2, s/2) else 0)}" cy="{cy+dy - (s*0.175 if (dx, dy) == (s/2, s/2) else 0)}" r="5" fill="{RED}"/>')
        else:
            o.append(f'<circle cx="{cx+s/2+s*0.175}" cy="{cy+s/2-s*0.175}" r="6" fill="{RED}"/>')
    cube(120, 250, 70, False); o.append(T(120, 350, 'Body-centred cubic: one atom in the middle.', 12, INK))
    o.append(T(120, 368, 'Small gaps: carbon barely fits (≤0.02%).', 12, MUTED))
    cube(470, 250, 70, True); o.append(T(470, 350, 'Face-centred cubic: an atom on each face.', 12, INK))
    o.append(T(470, 368, 'Bigger gaps: up to about 2% carbon dissolves.', 12, MUTED))
    return foot(o, W, H, 'Source: the iron–carbon phase diagram (standard metallurgy texts).')

def passive_films():
    W, H = 800, 360
    o = head(W, H, 'The thin oxide skins that stop corrosion',
             'Three panels: stainless steel with a chromium oxide film a few nanometres thick, which needs at least 10.5% chromium; aluminium with an aluminium oxide film; titanium with a titanium dioxide film. '
             'Each film is far thinner than a soap bubble and re-forms in seconds if scratched, as long as there is oxygen.')
    o.append(T(24, 38, 'Three metals that protect themselves', 20, INK, 700))
    o.append(T(24, 58, 'Each grows an oxide skin a few nanometres thick that heals when scratched.', 12.5, MUTED))
    panels = [('Stainless steel', 'Cr₂O₃ film', 'needs ≥10.5% chromium; molybdenum helps against salt'),
              ('Aluminium', 'Al₂O₃ film', 'anodising thickens it for windows and frames'),
              ('Titanium', 'TiO₂ film', 'why it survives seawater and the human body')]
    for i, (a, b, c) in enumerate(panels):
        x = 40 + i * 250
        o.append(f'<rect x="{x}" y="120" width="210" height="110" fill="#c9ced3"/>')
        o.append(f'<rect x="{x}" y="112" width="210" height="8" fill="{RED}"/>')
        o.append(f'<path d="M{x+120} 112 l10 18 l10 -18" fill="#c9ced3" stroke="{INK}" stroke-width="1"/>')
        o.append(T(x + 105, 100, b, 14, RED, 700, 'middle'))
        o.append(T(x + 105, 180, a, 15, INK, 700, 'middle'))
        ws, l1 = c.split(), ''
        while ws and len(l1) + len(ws[0]) < 34: l1 = (l1 + ' ' + ws.pop(0)).strip()
        o.append(T(x + 105, 252, l1, 11.5, MUTED, 400, 'middle'))
        o.append(T(x + 105, 268, ' '.join(ws), 11.5, MUTED, 400, 'middle'))
    o.append(T(24, 310, 'Scratch the film and it re-forms in seconds in air or water with oxygen. Starve it of oxygen, or flood it with chloride, and it can fail.', 12.5, INK))
    return foot(o, W, H, 'Sources: standard corrosion texts; EN 10088 (10.5% minimum chromium for stainless steel).')

def carbon_b3():
    rows = [('Crude steel, scrap EAF', 0.69, True, '0.69'), ('Crude steel, blast furnace', 2.34, True, '2.34'),
            ('Technical Mo oxide (per kg product)', 3.79, True, '3.79'), ('Ferromolybdenum (per kg product)', 7.41, True, '7.41'),
            ('Aluminium, all incl. recycled', 10.04, True, '10.0'), ('Primary aluminium, 2023 average', 14.8, True, '14.8'), ('Chromium via ferrochrome (per kg Cr)', 10, True, '≈10'),
            ('Hydrogen from natural gas', (10, 12), True, '10–12'), ('Primary aluminium', (4.5, 22), True, '4.5–22'),
            ('Hydrogen from coal', (22, 26), True, '22–26'), ('Titanium sponge (2007 study, unverified)', 35.7, True, '≈36')]
    return log_bars('Carbon per kilogram across the batch',
                    'Cradle-to-gate footprint, kg CO₂e per kg, logarithmic scale. Ranges show the spread between routes and grids.',
                    rows, 0.1, 100, 'kg CO₂e per kg (log scale)',
                    'Steel bars are CO₂ only. Sources: worldsteel 2025; IMOA 2024 LCI; IAI; ICDA 2021 via Outokumpu; IEA; Norgate et al. 2007.',
                    'Bar chart, logarithmic: crude steel scrap EAF 0.69, blast furnace 2.34; technical molybdenum oxide 3.79 and ferromolybdenum 7.41 per kg product; aluminium, all including recycled, 10.0; primary aluminium 2023 average 14.8; chromium via ferrochrome about 10 per kg chromium; hydrogen from gas 10 to 12; primary aluminium 4.5 to 22; hydrogen from coal 22 to 26; titanium sponge about 36.',
                    [(0.1, '0.1'), (1, '1'), (10, '10'), (100, '100')])

def cbam_uk_eu():
    W, H = 800, 520
    rows = [('Start of charges', 'Definitive period from 1 Jan 2026; certificates on sale from 1 Feb 2027', 'Imports from 1 Jan 2027; keep records from then; registration opens 1 Jan 2028'),
            ('Sectors', 'Iron and steel, aluminium, cement, fertilisers, hydrogen, electricity', 'Iron and steel, aluminium, cement, fertilisers, hydrogen (no electricity)'),
            ('Who is caught', 'Importers of more than 50 t a year of steel, aluminium, cement and fertilisers (no threshold for hydrogen or electricity)', 'Importers of £50,000 or more of CBAM goods in 12 months'),
            ('Indirect emissions', 'Included for cement and fertilisers', 'Not before 2029'),
            ('Price set by', 'EU ETS auction prices', 'Rate set by HMRC from the UK ETS price'),
            ('Northern Ireland', 'Ask a customs adviser how EU CBAM bites on NI goods', 'Applies throughout the UK, including NI')]
    o = head(W, H, 'UK and EU CBAM side by side', 'A two-column table comparing EU and UK carbon border adjustment mechanisms: ' + '; '.join(f'{a}: EU {b}; UK {c}' for a, b, c in rows) + '.')
    o.append(T(24, 38, 'Two carbon borders: EU and UK CBAM side by side', 20, INK, 700))
    o.append(T(24, 58, 'As at 17 December 2026. Simplified: check the regulations and HMRC guidance for your goods.', 12.5, MUTED))
    cx = [24, 220, 510]
    o.append(f'<rect x="{cx[1]-6}" y="76" width="284" height="30" fill="{PALE}"/>')
    o.append(f'<rect x="{cx[2]-6}" y="76" width="272" height="30" fill="{PALE}"/>')
    o.append(T(cx[1], 97, 'EU CBAM', 15, INK, 700)); o.append(T(cx[2], 97, 'UK CBAM', 15, RED, 700))
    def wrap(s, n):
        out, line = [], ''
        for w in s.split():
            if len(line) + len(w) + 1 > n: out.append(line); line = w
            else: line = (line + ' ' + w).strip()
        return out + [line]
    y = 130
    for a, b, c in rows:
        lb, lc = wrap(b, 40), wrap(c, 38)
        n = max(len(lb), len(lc))
        o.append(T(cx[0], y, a, 13, INK, 700))
        for j, l in enumerate(lb): o.append(T(cx[1], y + j * 17, l, 12.5, INK))
        for j, l in enumerate(lc): o.append(T(cx[2], y + j * 17, l, 12.5, INK))
        y += n * 17 + 18
        o.append(f'<line x1="24" y1="{y-12}" x2="776" y2="{y-12}" stroke="#eee"/>')
    o.append(T(24, y + 10, 'The UK intends to exempt EU-origin goods from 1 January 2027, and the EU exemption for UK goods is expected from 2028.', 12, MUTED))
    o.append(T(24, y + 28, 'Neither is law until regulations are made.', 12, MUTED))
    return foot(o, W, H, 'Sources: Reg. (EU) 2023/956 as amended by 2025/2083; Finance Act 2026; HMRC guidance.')

def supply_b3():
    rows = [('Titanium sponge · China', 70, 'USGS 2025: 260 of 370 kt'), ('Primary aluminium · China', 61, 'USGS 2025: 45 of 74 Mt'),
            ('TiO₂ pigment capacity · China', 61, 'USGS 2025: 6.0 of 9.9 Mt'), ('Chromite ore · South Africa', 45, 'USGS 2025 data, via a secondary table: 23 of 51 Mt'),
            ('Molybdenum · China', 37, 'USGS 2025: 97 of 260 kt'), ('Steel · blast furnace route, world', 70, 'IEA 2025: share of global output')]
    W = 800; top = 92; rh = 40; H = top + len(rows) * rh + 70
    o = head(W, H, 'Who supplies the CBAM metals', 'Horizontal bars of the leading supplier\'s share: ' + '; '.join(f'{a} {b}%' for a, b, _ in rows) + '.')
    o.append(T(24, 38, 'Who supplies these metals, and how steel is made', 20, INK, 700))
    o.append(T(24, 58, 'Share held by the leading country (last bar: share of world steel from the blast furnace route).', 12.5, MUTED))
    x0, x1 = 300, 700
    for i, (lab, v, src) in enumerate(rows):
        y = top + i * rh
        o.append(T(x0 - 10, y + 18, lab, 13, INK, 700, 'end'))
        o.append(f'<rect x="{x0}" y="{y+5}" width="{x1-x0}" height="18" fill="{PALE}" stroke="{RULE}"/>')
        o.append(f'<rect x="{x0}" y="{y+5}" width="{(x1-x0)*v/100:.1f}" height="18" fill="{RED if i < 5 else "#7a7a7a"}"/>')
        o.append(T(x1 + 8, y + 19, f'{v}%', 14, RED if i < 5 else INK, 700))
        o.append(T(x0, y + 37, src, 10.5, MUTED))
    return foot(o, W, H, 'Sources: USGS Mineral Commodity Summaries 2026 (2025 estimates); IEA, Breakthrough Agenda Report 2025.')

def ellingham():
    """Simplified Ellingham diagram: dG = dH - T dS per mol O2, rounded textbook values (illustrative)."""
    W, H = 800, 560
    lines = [('4/3 Al + O₂ → 2/3 Al₂O₃', -1117, -0.208, '#555', False), ('Ti + O₂ → TiO₂', -944, -0.185, '#555', False),
             ('4/3 Cr + O₂ → 2/3 Cr₂O₃', -754, -0.170, '#555', False), ('2 Fe + O₂ → 2 FeO', -528, -0.130, INK, True),
             ('2 H₂ + O₂ → 2 H₂O', -492, -0.110, BLUE, True), ('2 C + O₂ → 2 CO', -221, 0.179, RED, True)]
    o = head(W, H, 'Which oxides carbon and hydrogen can break',
             'A simplified Ellingham diagram: free energy of forming each oxide, per mole of oxygen, against temperature from 0 to 2,000 degrees C. '
             'Lower lines are more stable oxides. The carbon to carbon monoxide line slopes downwards and crosses below iron oxide above about 720 degrees C, which is why a blast furnace works. '
             'Hydrogen sits close to iron: it reduces iron ore in practice because flowing gas sweeps away the water, but it cannot reduce aluminium, titanium or chromium oxides.')
    o.append(T(24, 38, 'Why carbon can strip iron ore but not bauxite', 20, INK, 700))
    o.append(T(24, 58, 'Free energy of forming the oxide, kJ per mole O₂ (lower = harder to break). Rounded, illustrative.', 12.5, MUTED))
    x0, x1, y0, y1 = 90, 560, 80, 440
    X = lambda t: x0 + (x1 - x0) * t / 2000
    Y = lambda g: y0 + (y1 - y0) * (0 - g) / 1100
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="{RULE}"/>')
    for g in (0, -200, -400, -600, -800, -1000):
        o.append(f'<line x1="{x0}" y1="{Y(g):.1f}" x2="{x1}" y2="{Y(g):.1f}" stroke="#eee"/>')
        o.append(T(x0 - 8, Y(g) + 4, str(g), 11, MUTED, 400, 'end'))
    for t in (0, 500, 1000, 1500, 2000):
        o.append(T(X(t), y1 + 18, f'{t} °C', 11, MUTED, 400, 'middle'))
    off = {'2 Fe + O₂ → 2 FeO': -7, '2 H₂ + O₂ → 2 H₂O': 11, '2 C + O₂ → 2 CO': -8, '4/3 Al + O₂ → 2/3 Al₂O₃': 12}
    for lab, dh, ds, col, hl in lines:
        g = lambda t: dh - (t + 273) * ds
        o.append(f'<line x1="{X(0):.1f}" y1="{Y(g(0)):.1f}" x2="{X(2000):.1f}" y2="{Y(g(2000)):.1f}" stroke="{col}" stroke-width="{3 if hl else 2}"/>')
        o.append(T(x1 + 8, Y(g(2000)) + 4 + off.get(lab, 0), lab, 12, col, 700 if hl else 400))
    tx = (528 - 221) / (0.179 + 0.130) - 273
    o.append(f'<circle cx="{X(tx):.1f}" cy="{Y(-221 - (tx + 273) * 0.179):.1f}" r="6" fill="none" stroke="{RED}" stroke-width="2"/>')
    cy_ = Y(-221 - (tx + 273) * 0.179)
    o.append(f'<line x1="{X(tx)+4:.1f}" y1="{cy_-6:.1f}" x2="{X(tx)+40:.1f}" y2="{Y(-262):.1f}" stroke="{RED}"/>')
    o.append(T(X(tx) + 44, Y(-262), f'≈{round(tx, -1):.0f} °C: carbon beats iron', 12, RED, 700))
    o.append(T(24, 488, 'Below a line, the element can strip oxygen from oxides above it. Chromium oxide needs over about 1,200 °C (electric smelting to ferrochrome).', 11.5, INK))
    o.append(T(24, 506, 'Titanium and aluminium sit lower still: carbon gives titanium carbide, so the Kroll process uses magnesium; aluminium needs electrolysis.', 11.5, INK))
    return foot(o, W, H, 'Method: ΔG° ≈ ΔH° − TΔS°, rounded standard values; FeO line simplified. For teaching, not design.')

def build():
    files = {f'atom-{s.lower()}.svg': atom_card(s) for s in BATCH}
    files.update({'periodic-trends-b3.svg': trends(BATCH), 'steel-routes.svg': steel_routes(), 'smelter-cell.svg': smelter(),
                  'hydrogen-carbon.svg': hydrogen_carbon(), 'iron-phases.svg': iron_phases(), 'passive-films.svg': passive_films(),
                  'carbon-footprints-b3.svg': carbon_b3(), 'cbam-uk-eu.svg': cbam_uk_eu(), 'supply-shares-b3.svg': supply_b3(), 'ellingham.svg': ellingham()})
    return files
