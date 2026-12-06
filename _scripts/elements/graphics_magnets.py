"""Infographics for batch 2 of the element compendium (magnets, fuel cells and the rare earths).
Called by `python3 _scripts/elements/graphics.py <repo_root> --batch 2`. Same house style as graphics.py.

Writes:
  atom-<sym>.svg            atom cards for Sc, La, Ce, Nb, Zr, Nd, Sm
  periodic-trends-b2.svg    the linking graphic with batch 2 outlined
  rare-earths-row.svg       the rare earth row: uses, light/heavy, prices of the batch lanthanides
  sofc.svg                  a solid oxide fuel cell and the four batch elements in it
  neutron-absorption.svg    slow-neutron absorption cross-sections (log scale)
  magnet-turbine.svg        rare earths per MW by drive type; a 15 MW direct-drive turbine
  supply-shares.svg         leading supplier's share for each supply chain
  carbon-footprints.svg     cradle-to-gate kg CO2e per kg (log scale)
  turbine-life-cycle.svg    a wind turbine's life, extension and end-of-life route for each part
"""
import math
from graphics import head, T, foot, arrow_defs, atom_card, trends, RED, INK, MUTED, RULE, PALE, BLUE, e
from featured_magnets import PHYS2

BATCH = list(PHYS2)

def log_bars(title, sub, rows, lo, hi, unit_label, src, desc, ticks):
    """rows: (label, value or (lo, hi), highlight, note)"""
    W = 800; top = 92; rh = 34; H = top + len(rows) * rh + 86
    o = head(W, H, title, desc)
    o.append(T(24, 38, title, 20, INK, 700)); o.append(T(24, 58, sub, 12.5, MUTED))
    x0, x1 = 270, 740
    X = lambda v: x0 + (x1 - x0) * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    yb = top + len(rows) * rh
    for t, lab in ticks:
        o.append(f'<line x1="{X(t):.1f}" y1="{top-8}" x2="{X(t):.1f}" y2="{yb}" stroke="#eee"/>')
        o.append(T(X(t), yb + 18, lab, 11, MUTED, 400, 'middle'))
    o.append(T((x0 + x1) / 2, yb + 38, unit_label, 12, INK, 700, 'middle'))
    for i, (lab, v, hl, note) in enumerate(rows):
        y = top + i * rh
        col = RED if hl else INK
        o.append(T(x0 - 10, y + 17, lab, 13, col, 700 if hl else 400, 'end'))
        if isinstance(v, tuple):
            a, b = v
            o.append(f'<rect x="{x0}" y="{y+6}" width="{X(a)-x0:.1f}" height="16" fill="{RED if hl else "#9a9a9a"}" opacity="0.9"/>')
            o.append(f'<rect x="{X(a):.1f}" y="{y+6}" width="{X(b)-X(a):.1f}" height="16" fill="{RED if hl else "#9a9a9a"}" opacity="0.35"/>')
            end = X(b)
        else:
            o.append(f'<rect x="{x0}" y="{y+6}" width="{max(X(v)-x0, 2):.1f}" height="16" fill="{RED if hl else "#9a9a9a"}"/>')
            end = X(v)
        if end + 6 < x1 - 90:
            o.append(T(end + 6, y + 19, note, 12, col, 700, 'start'))
        else:
            o.append(T(end - 6, y + 19, note, 12, '#fff', 700, 'end'))
    return foot(o, W, H, src)

def neutron():
    rows = [('Zirconium', 0.185, True, '0.185'), ('Cerium', 0.63, True, '0.63'), ('Niobium', 1.15, True, '1.15'),
            ('Iron (for comparison)', 2.56, False, '2.56'), ('Lanthanum', 8.97, True, '8.97'), ('Scandium', 27.5, True, '27.5'),
            ('Neodymium', 50.5, True, '50.5'), ('Hafnium (zirconium\'s twin)', 104.1, False, '104'),
            ('Samarium', 5922, True, '5,922'), ('Gadolinium', 49700, False, '49,700')]
    return log_bars('How strongly each element soaks up slow neutrons',
                    'Absorption cross-section of the natural element for slow (2,200 m/s) neutrons, in barns, on a logarithmic scale. Batch elements in red.',
                    rows, 0.1, 100000, 'Absorption cross-section, barns (log scale)',
                    'Source: NIST Center for Neutron Research, neutron scattering lengths and cross sections (Neutron News, 1992).',
                    'Bar chart, logarithmic: zirconium 0.185 barn, cerium 0.63, niobium 1.15, iron 2.56, lanthanum 8.97, scandium 27.5, neodymium 50.5, hafnium 104.1, samarium 5,922, gadolinium 49,700.',
                    [(0.1, '0.1'), (1, '1'), (10, '10'), (100, '100'), (1000, '1,000'), (10000, '10,000'), (100000, '100,000')])

def carbon():
    rows = [('Zircon sand', 0.32, True, '0.32'), ('Crude steel (CO₂ only, comparison)', 1.92, False, '1.92'),
            ('Niobium pentoxide', 4.70, True, '4.70'), ('Ferroniobium', 5.09, True, '5.09'), ('Neodymium metal', 17.6, True, '17.6'),
            ('NdFeB magnet, primary (China)', 69, True, '≈69'), ('Al–Sc master alloy (2% Sc)', 172, True, '≈172'),
            ('Scandium oxide', (1930, 5290), True, '1,930–5,290')]
    return log_bars('Carbon per kilogram across the batch',
                    'Cradle-to-gate footprint, kg CO₂e per kg of material, logarithmic scale. Per product, multiply by the grams actually used.',
                    rows, 0.1, 10000, 'kg CO₂e per kg (log scale)',
                    'Sources: ZIA 2019; worldsteel; Lima 2022; Nuss & Eckelman 2014; PASSENGER; Hengevoss 2024 (range = allocation).',
                    'Bar chart, logarithmic: zircon sand 0.32; crude steel 1.92 (CO2 only); niobium pentoxide 4.70; ferroniobium 5.09; neodymium 17.6; primary NdFeB magnet about 69; Al-Sc master alloy about 172; scandium oxide 1,930 to 5,290.',
                    [(0.1, '0.1'), (1, '1'), (10, '10'), (100, '100'), (1000, '1,000'), (10000, '10,000')])

def supply():
    rows = [('Niobium mining · Brazil', 93, 'USGS 2025'), ('Sintered rare earth magnets · China', 94, 'IEA 2024'),
            ('Magnet rare earth refining · China', 91, 'IEA 2024'), ('All rare earth mining · China', 69, 'USGS 2025: 270 of 390 kt'),
            ('Magnet rare earth mining · China', 60, 'IEA 2024'), ('Zirconium concentrates · Australia', 33, 'USGS 2025: 400 of 1,200 kt')]
    W = 800; top = 92; rh = 40; H = top + len(rows) * rh + 70
    o = head(W, H, 'One country leads each supply chain', 'Horizontal bars of the leading supplier\'s share: ' + '; '.join(f'{a} {b}%' for a, b, _ in rows) + '.')
    o.append(T(24, 38, 'One country leads each supply chain', 20, INK, 700))
    o.append(T(24, 58, 'Share held by the leading country. For magnets the concentration is in refining and manufacture, not in the ground.', 12.5, MUTED))
    x0, x1 = 300, 700
    for i, (lab, v, src) in enumerate(rows):
        y = top + i * rh
        o.append(T(x0 - 10, y + 18, lab, 13, INK, 700, 'end'))
        o.append(f'<rect x="{x0}" y="{y+5}" width="{x1-x0}" height="18" fill="{PALE}" stroke="{RULE}"/>')
        o.append(f'<rect x="{x0}" y="{y+5}" width="{(x1-x0)*v/100:.1f}" height="18" fill="{RED}"/>')
        o.append(T(x1 + 8, y + 19, f'{v}%', 14, RED, 700))
        o.append(T(x0, y + 37, src, 10.5, MUTED))
    return foot(o, W, H, 'Sources: USGS Mineral Commodity Summaries 2026; IEA, Rare earth elements (2026).')

RE = [('Sc', 21, 'fuel cells, Al alloys, 5G filters'), ('Y', 39, 'lasers, phosphors, zirconia'), ('La', 57, 'refinery catalysts, NiMH'),
      ('Ce', 58, 'exhaust catalysts, polish'), ('Pr', 59, 'magnets (with Nd)'), ('Nd', 60, 'NdFeB magnets'), ('Pm', 61, 'radioactive; none mined'),
      ('Sm', 62, 'SmCo magnets'), ('Eu', 63, 'red phosphors'), ('Gd', 64, 'MRI contrast, neutron absorber'), ('Tb', 65, 'magnets, green phosphor'),
      ('Dy', 66, 'magnets that run hot'), ('Ho', 67, 'lasers, magnets'), ('Er', 68, 'fibre-optic amplifiers'), ('Tm', 69, 'medical lasers'),
      ('Yb', 70, 'lasers, atomic clocks'), ('Lu', 71, 'PET detectors, medicine')]
PRICE = {'La': 1.00, 'Ce': 1.71, 'Pr': 74, 'Nd': 73, 'Sm': 2.82}
def rare_row():
    W, H = 1000, 560
    o = head(W, H, 'The rare earth row', 'Seventeen rare earths, scandium and yttrium then lanthanum to lutetium, each with its main uses; lanthanum, cerium, neodymium, samarium and scandium outlined in red; 2025 oxide prices for La 1.00, Ce 1.71, Pr 74, Nd 73 and Sm 2.82 US dollars per kg.')
    arrow_defs(o)
    o.append(T(24, 38, 'The rare earths: seventeen elements that behave alike', 20, INK, 700))
    o.append(T(24, 58, 'Scandium and yttrium plus the fifteen lanthanides. Batch elements outlined in red. Light rare earths dominate the big ores; heavy ones come mainly from clays.', 12.5, MUTED))
    cw, ch, g, x0, y0 = 52, 150, 3, 24, 86
    for i, (sym, z, use) in enumerate(RE):
        x = x0 + i * (cw + g); hl = sym in ('Sc', 'La', 'Ce', 'Nd', 'Sm')
        heavy = z >= 64 or sym == 'Y'
        fill = '#e8edf2' if sym in ('Sc', 'Y') else ('#f4e7ec' if not heavy else '#efe0f0')
        o.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" rx="4" fill="{fill}" stroke="{RED if hl else RULE}" stroke-width="{2.6 if hl else 0.8}"/>')
        o.append(T(x + cw / 2, y0 + 20, z, 10, MUTED, 400, 'middle'))
        o.append(T(x + cw / 2, y0 + 44, sym, 18, RED if hl else INK, 700, 'middle'))
        words = use.split(' '); lines = []; cur = ''
        for wd in words:
            if len(cur) + len(wd) + 1 > 9 and cur: lines.append(cur); cur = wd
            else: cur = (cur + ' ' + wd).strip()
        lines.append(cur)
        for j, l in enumerate(lines[:5]):
            o.append(T(x + cw / 2, y0 + 68 + j * 14, l, 9.5, INK, 400, 'middle'))
    # brackets
    ly = y0 + ch + 18
    xl0 = x0 + 2 * (cw + g); xl1 = x0 + 9 * (cw + g) - g; xh0 = x0 + 9 * (cw + g); xh1 = x0 + 17 * (cw + g) - g
    for a, b, lab in ((xl0, xl1, 'Light rare earths: bastnäsite and monazite ores'), (xh0, xh1, 'Heavy rare earths (with yttrium): mainly ion-adsorption clays')):
        o.append(f'<path d="M{a},{ly} v8 H{b} v-8" fill="none" stroke="{INK}"/>'); o.append(T((a + b) / 2, ly + 26, lab, 12, INK, 700, 'middle'))
    o.append(f'<line x1="{xl0}" y1="{ly+46}" x2="{xh1}" y2="{ly+46}" stroke="{BLUE}" stroke-width="2.5" marker-end="url(#arb)"/>')
    o.append(T((xl0 + xh1) / 2, ly + 64, 'Lanthanide contraction: ions shrink from La³⁺ (about 103 pm) to Lu³⁺ (about 86 pm)', 12, BLUE, 700, 'middle'))
    # prices
    py = ly + 92
    o.append(T(24, py, 'Oxide price, 2025 average (US$ per kg, USGS): the balance problem in five numbers', 13, INK, 700))
    for i, (sym, v) in enumerate(PRICE.items()):
        y = py + 12 + i * 20; w = 420 * v / 74
        col = RED if sym in ('La', 'Ce', 'Nd', 'Sm') else '#9a9a9a'
        o.append(T(40, y + 12, sym, 12.5, RED if col == RED else INK, 700, 'end'))
        o.append(f'<rect x="50" y="{y+2}" width="{max(w, 2):.1f}" height="13" fill="{col}"/>')
        o.append(T(56 + max(w, 2), y + 13, f'${v:,.2f}' if v < 10 else f'${v:,.0f}', 12, INK, 700))
    return foot(o, W, H, 'Sources: IUPAC; USGS Mineral Commodity Summaries 2026 (prices); Shannon (1976) ionic radii. Uses are the main ones, not all.')

def sofc():
    W, H = 800, 470
    o = head(W, H, 'A solid oxide fuel cell', 'Three layers: air electrode of lanthanum strontium manganite at top; scandia- or yttria-stabilised zirconia electrolyte in the middle; fuel electrode of nickel and doped ceria at the bottom. Oxygen takes electrons on the air side and crosses the electrolyte as oxide ions; on the fuel side hydrogen takes them up, giving water and releasing electrons, which flow through an external load back to the air side.')
    arrow_defs(o)
    o.append(T(24, 38, 'A solid oxide fuel cell: four batch elements in one ceramic sandwich', 20, INK, 700))
    o.append(T(24, 58, 'Oxide ions cross the ceramic. Electrons cannot, so they go the long way round, through whatever the cell powers. Runs at 600–1,000 °C.', 12.5, MUTED))
    x0, x1 = 150, 560
    layers = [(110, 60, '#f4e7ec', 'Air electrode: lanthanum strontium manganite (LSM)', 'La'),
              (170, 46, '#e8edf2', 'Electrolyte: Sc- or Y-stabilised zirconia', 'Sc · Zr'),
              (216, 60, '#f3e6d8', 'Fuel electrode: nickel + doped ceria', 'Ce')]
    for y, h, fill, lab, chip in layers:
        o.append(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{h}" fill="{fill}" stroke="{INK}"/>')
        o.append(T(x0 + 10, y + h / 2 + 5, lab, 12.5, INK, 700))
        o.append(f'<rect x="{x1+10}" y="{y + h/2 - 13}" width="{12 + 11*len(chip)}" height="26" rx="13" fill="{RED}"/>')
        o.append(T(x1 + 16 + 5.5 * len(chip), y + h / 2 + 5, chip, 13, '#fff', 700, 'middle'))
    # gas flows
    o.append(T(x0, 96, 'Air in: O₂ + 4e⁻ → 2 O²⁻', 13, BLUE, 700))
    o.append(T(x0, 300, 'Fuel in: 2 H₂ + 2 O²⁻ → 2 H₂O + 4e⁻', 13, BLUE, 700))
    for xx in (430, 470, 510):
        o.append(f'<line x1="{xx}" y1="{176}" x2="{xx}" y2="{208}" stroke="{RED}" stroke-width="2.4" marker-end="url(#arr)"/>')
    o.append(T(415, 198, 'O²⁻ →', 13, RED, 700, 'end'))
    # external circuit
    o.append(f'<path d="M{x0-10},{246} H90 V140 H{x0-10}" fill="none" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>')
    o.append(f'<circle cx="90" cy="193" r="16" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    o.append(T(90, 198, 'load', 10, INK, 700, 'middle'))
    o.append(T(60, 330, 'Electrons flow round the outside: the current', 12, INK, 700))
    # notes
    ny = 360
    notes = ['Why zirconia conducts: each pair of Sc³⁺ or Y³⁺ ions in place of Zr⁴⁺ leaves one oxygen site empty; O²⁻ hops gap to gap.',
             'Run it backwards with electricity and steam and the same cell splits water: a solid oxide electrolyser.',
             'On natural gas it still makes CO₂, but without combustion, so with little nitrogen oxide. Samarium-doped ceria is a lower-temperature electrolyte.']
    for i, n in enumerate(notes):
        o.append(T(24, ny + i * 20, '• ' + n, 12, INK))
    return foot(o, W, H, 'Schematic, not to scale. Materials are typical choices; makers vary them.')

def turbine():
    W, H = 800, 470
    o = head(W, H, 'Rare earths in a wind turbine', 'Bars of neodymium per megawatt by drive type: direct-drive permanent magnet 180 kg, hybrid permanent magnet 50 kg, geared doubly-fed 12 kg. A 15 MW direct-drive turbine holds about 2,700 kg neodymium, 525 kg praseodymium, 255 kg dysprosium and 105 kg terbium, the neodymium of about 2,700 electric-car motors.')
    o.append(T(24, 38, 'How much rare earth is in a wind turbine?', 20, INK, 700))
    o.append(T(24, 58, 'It depends on the drivetrain. Direct drive drops the gearbox and adds tonnes of magnet.', 12.5, MUTED))
    # left bars
    o.append(T(24, 98, 'Neodymium per MW, by drive type (kg)', 14, INK, 700))
    bars = [('Direct-drive, permanent magnet', 180), ('Hybrid, permanent magnet', 50), ('Geared, doubly-fed', 12)]
    for i, (lab, v) in enumerate(bars):
        y = 118 + i * 52
        o.append(T(24, y + 14, lab, 12.5, INK))
        o.append(f'<rect x="24" y="{y+22}" width="{v*1.8:.1f}" height="18" fill="{RED if i == 0 else "#9a9a9a"}"/>')
        o.append(T(30 + v * 1.8, y + 36, f'{v} kg', 13, RED if i == 0 else INK, 700))
    # turbine glyph
    tx, ty = 560, 130
    o.append(f'<line x1="{tx}" y1="{ty}" x2="{tx}" y2="{ty+200}" stroke="{INK}" stroke-width="7"/>')
    o.append(f'<rect x="{tx-24}" y="{ty-12}" width="48" height="22" rx="6" fill="{RED}"/>')
    for a in (90, 210, 330):
        r = math.radians(a)
        o.append(f'<line x1="{tx}" y1="{ty}" x2="{tx + 95*math.cos(r):.1f}" y2="{ty - 95*math.sin(r):.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    o.append(T(tx - 34, ty - 30, 'generator with permanent magnets', 11, RED, 700, 'end'))
    # composition
    cy = 360
    o.append(T(24, cy, 'One 15 MW direct-drive turbine (15 × JRC kg per MW):', 14, INK, 700))
    comp = [('Neodymium', 2700), ('Praseodymium', 525), ('Dysprosium', 255), ('Terbium', 105)]
    x = 24
    for lab, v in comp:
        o.append(T(x, cy + 26, f'{lab}', 12.5, INK)); o.append(T(x, cy + 46, f'{v:,} kg', 16, RED, 700)); x += 150
    o.append(T(24, cy + 72, 'About 3.6 tonnes in all. The neodymium alone equals about 2,700 electric-car motors at roughly 1 kg each (RAEng NEPC).', 12, MUTED))
    return foot(o, W, H, 'Source: EU Joint Research Centre, Material requirements for wind turbines (JRC139701); RAEng NEPC, Windfall.')

def life_cycle():
    W, H = 800, 560
    o = head(W, H, 'The life cycle of a wind turbine',
             'Timeline: build, then 20 to 25 years of design life, then 5 to 10 years of life extension, with formal assessment from year 17 to 20 onshore. '
             'About half of UK onshore turbines are modelled to be decommissioned after 32 years, offshore after about 30. Below, where each part goes at the end: '
             'tower and nacelle steel to scrap and electric-arc steelmaking; copper and aluminium to metal recyclers; magnets to recyclers in Belfast and Birmingham; '
             'foundation concrete often only partly removed; blades reused, ground into fillers or boards, burned in cement kilns, chemically recycled, or landfilled where allowed.')
    o.append(T(24, 38, 'A wind turbine from build to second life', 20, INK, 700))
    o.append(T(24, 58, 'Most of the mass is easy to recycle. The blades and the buried concrete are the hard parts.', 12.5, MUTED))
    # timeline
    x0, x1, y = 40, 760, 120
    yr = lambda v: x0 + (x1 - x0) * v / 40
    o.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{RULE}" stroke-width="2"/>')
    o.append(f'<rect x="{yr(0):.1f}" y="{y-14}" width="{yr(25)-yr(0):.1f}" height="28" fill="{INK}"/>')
    o.append(f'<rect x="{yr(25):.1f}" y="{y-14}" width="{yr(35)-yr(25):.1f}" height="28" fill="{RED}"/>')
    o.append(f'<rect x="{yr(17):.1f}" y="{y+16}" width="{yr(20)-yr(17):.1f}" height="6" fill="{RED}"/>')
    o.append(T((yr(0)+yr(25))/2, y + 5, 'Design life: 20 to 25 years', 13, '#fff', 700, 'middle'))
    o.append(T((yr(25)+yr(35))/2, y + 5, 'Extension: +5 to 10', 12, '#fff', 700, 'middle'))
    o.append(T(yr(18.5), y + 40, 'life assessment, year 17 to 20 (onshore)', 11, RED, 400, 'middle'))
    for v in (0, 10, 20, 30, 40):
        o.append(T(yr(v), y - 22, f'year {v}', 11, MUTED, 400, 'middle'))
    o.append(f'<line x1="{yr(32):.1f}" y1="{y-30}" x2="{yr(32):.1f}" y2="{y+60}" stroke="{INK}" stroke-dasharray="4 3"/>')
    o.append(T(yr(32) + 4, y + 74, 'half of UK onshore fleet out by year 32 (modelled)', 11, INK, 700, 'middle'))
    # routes table
    rows = [
        ('Tower, nacelle frame, gearbox', 'steel and cast iron', 'Scrap merchant, then electric-arc steelmaking', 'Easy'),
        ('Cables, generator windings', 'copper, aluminium', 'Metal recyclers', 'Easy'),
        ('Generator magnets', 'NdFeB (direct drive)', 'Ionic Technologies, Belfast; HyProMag, Birmingham', 'Possible'),
        ('Foundation (onshore)', 'reinforced concrete', 'Often only partly removed; the rest stays buried', 'Partly'),
        ('Blades and nacelle cover', 'glass or carbon fibre in resin', 'Reuse; grinding (Plaswire, Lurgan); cement kilns; chemical recycling', 'Hard'),
    ]
    ty = 230
    o.append(T(24, ty, 'Part', 12.5, MUTED, 700)); o.append(T(250, ty, 'Made of', 12.5, MUTED, 700))
    o.append(T(420, ty, 'Where it goes', 12.5, MUTED, 700)); o.append(T(776, ty, 'Recovery', 12.5, MUTED, 700, 'end'))
    for i, (a, b, c, d) in enumerate(rows):
        yy = ty + 30 + i * 50
        o.append(f'<line x1="24" y1="{yy-18}" x2="776" y2="{yy-18}" stroke="#eee"/>')
        col = RED if d in ('Hard', 'Partly') else INK
        o.append(T(24, yy, a, 13, INK, 700)); o.append(T(250, yy, b, 12.5, INK))
        words = c.split('; ')
        line1 = '; '.join(words[:2]); line2 = '; '.join(words[2:])
        o.append(T(420, yy, line1, 12, INK))
        if line2: o.append(T(420, yy + 16, line2, 12, INK))
        o.append(T(776, yy, d, 13, col, 700, 'end'))
    return foot(o, W, H, 'Sources: DESNZ RAF020/2526 (2026); ORE Catapult (2021); WindEurope (2025).')

def build():
    files = {f'atom-{s.lower()}.svg': atom_card(s) for s in BATCH}
    files.update({'periodic-trends-b2.svg': trends(BATCH), 'rare-earths-row.svg': rare_row(), 'sofc.svg': sofc(),
                  'neutron-absorption.svg': neutron(), 'magnet-turbine.svg': turbine(), 'supply-shares.svg': supply(),
                  'carbon-footprints.svg': carbon(), 'turbine-life-cycle.svg': life_cycle()})
    return files
