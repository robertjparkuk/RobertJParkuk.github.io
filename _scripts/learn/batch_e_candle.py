"""Diagrams for the Learn explainer on candle chemistry (v0.93.0, 12 Dec 2026).
Usage: python3 _scripts/learn/batch_e_candle.py <repo_root>
Reuses helpers from gases.py, batch_a.py, batch_b.py and batch_c.py. Figures are worked from
IPCC 2006 default factors and the chemistry shown on the page (see its Sources).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gases import svg, text, RED, INK, GREY, MUTED, RULE, TINT  # noqa: E402
from batch_a import arrow_defs, arr, BLUE, GREEN  # noqa: E402
from batch_b import panel, lines, MONO  # noqa: E402
from batch_c import hbars  # noqa: E402

AMBER = '#E0A030'
SOOT = '#3A3A3A'


def flame():
    """Process scheme: what happens in a candle flame, bottom to top."""
    w, h = 960, 600
    b = arrow_defs(INK, RED, BLUE)
    b += text(20, 30, 'Inside a candle flame', 20, INK, 'start', '700')
    b += text(20, 52, 'The wax never burns as a solid or a liquid. It burns as a vapour, in three zones.', 13, MUTED, 'start')
    cx = 230
    # candle body and pool
    b += f'<rect x="{cx-70}" y="470" width="140" height="110" fill="#F4EFE6" stroke="{GREY}" stroke-width="1.5"/>'
    b += f'<ellipse cx="{cx}" cy="470" rx="70" ry="10" fill="#EADFC8" stroke="{GREY}" stroke-width="1.5"/>'
    b += f'<line x1="{cx}" y1="470" x2="{cx}" y2="395" stroke="{INK}" stroke-width="4"/>'
    # flame: outer blue mantle, luminous yellow, dark core
    b += (f'<path d="M{cx} 150 C {cx+85} 260, {cx+80} 390, {cx} 455 C {cx-80} 390, {cx-85} 260, {cx} 150 z" '
          f'fill="#EAF1FB" stroke="{BLUE}" stroke-width="3"/>')
    b += (f'<path d="M{cx} 175 C {cx+68} 270, {cx+62} 380, {cx} 440 C {cx-62} 380, {cx-68} 270, {cx} 175 z" '
          f'fill="#FBE3A8" stroke="{AMBER}" stroke-width="2"/>')
    b += (f'<path d="M{cx} 330 C {cx+30} 370, {cx+28} 420, {cx} 438 C {cx-28} 420, {cx-30} 370, {cx} 330 z" '
          f'fill="#5B4A3A" opacity="0.85"/>')
    for x, y in [(cx-14, 250), (cx+10, 232), (cx-4, 280), (cx+20, 300), (cx-22, 310), (cx+4, 210)]:
        b += f'<circle cx="{x}" cy="{y}" r="3" fill="{SOOT}"/>'
    # labels with leader lines
    def lab(y_pt, x_pt, y_txt, title, rows, col):
        out = f'<line x1="{x_pt}" y1="{y_pt}" x2="420" y2="{y_txt-5}" stroke="{col}" stroke-width="1.5"/>'
        out += f'<circle cx="{x_pt}" cy="{y_pt}" r="4" fill="{col}"/>'
        out += text(430, y_txt, title, 15, col, 'start', '700')
        out += lines(430, y_txt + 20, rows, 12.5, 18, INK, 'start')
        return out
    b += lab(170, cx + 8, 110, '3. Outer edge, faint blue: complete burning', [
        'Oxygen from the air meets the fuel. Carbon goes to CO₂, hydrogen to water.',
        'The hottest part of the flame, roughly 1,400 °C.'], BLUE)
    b += lab(265, cx + 40, 235, '2. Bright yellow zone: soot that glows', [
        'Short of oxygen, the vapour breaks up and frees tiny particles of carbon.',
        'They glow white-hot, which is where the light comes from (Faraday, Lecture II).',
        'Most burn away at the edge. If they escape, you see black smoke.'], AMBER)
    b += lab(400, cx + 10, 360, '1. Dark core: wax vapour, little oxygen', [
        'Heat from the flame melts the wax; the wick draws the liquid up;',
        'near the flame it turns to vapour. Little burns here.',
        'Faraday drew this vapour off through a glass tube and lit it.'], INK)
    b += lab(470, cx + 60, 470, 'Pool of melted wax', [
        'A well-made candle keeps a cup of liquid wax; the cooler rim holds it in.'], MUTED)
    b += panel(430, 520, 510, 66, 'Overall reaction, for a typical paraffin molecule')
    b += text(685, 572, 'C₂₅H₅₂ + 38 O₂ → 25 CO₂ + 26 H₂O + heat and light', 14, INK, weight='700', extra=MONO)
    svg('candle-flame.svg', w, h, 'Inside a candle flame',
        'A cut-away of a lit candle. Heat melts a pool of wax at the top of the candle; the wick draws the liquid up and near the flame it turns to vapour. '
        'Zone 1, the dark core, is wax vapour with little oxygen, and little burns there; Faraday drew this vapour off through a glass tube and lit it. '
        'Zone 2, the bright yellow zone, is short of oxygen, so the vapour breaks up and frees tiny particles of carbon, soot, which glow white-hot and give the light. Most burn away at the edge; if they escape you see black smoke. '
        'Zone 3, the faint blue outer edge, is where oxygen from the air meets the fuel and burning is complete: carbon goes to carbon dioxide and hydrogen to water. It is the hottest part, roughly 1,400 degrees Celsius. '
        'The overall reaction for a typical paraffin molecule is C25H52 plus 38 O2 gives 25 CO2 plus 26 H2O plus heat and light.', b)


def two_carbons():
    """Comparison: fossil wax is a one-way trip; plant and bee wax is a loop."""
    w, h = 960, 470
    b = arrow_defs(INK, RED, GREEN)
    b += text(20, 30, 'Same flame, two kinds of carbon', 20, INK, 'start', '700')
    b += text(20, 52, 'A paraffin candle and a soy or beeswax candle give off much the same CO₂. Where that carbon came from is what differs.', 13, MUTED, 'start')
    b += panel(20, 75, 450, 370, 'Paraffin wax: fossil carbon', 'a one-way trip, millions of years to a few hours', True)
    ys = [150, 230, 310, 390]
    rows = [('Ancient plants and plankton', 'carbon locked away in rock'),
            ('Crude oil, refined', 'paraffin wax is a by-product'),
            ('Candle burns', 'about 3 kg CO₂ per kg of wax'),
            ('CO₂ added to the air', 'no plant took it out this year')]
    for i, (t1, t2) in enumerate(rows):
        b += f'<rect x="85" y="{ys[i]-24}" width="320" height="52" rx="8" fill="#fff" stroke="{GREY}" stroke-width="1.5"/>'
        b += text(245, ys[i] - 3, t1, 14, INK, weight='700') + text(245, ys[i] + 15, t2, 12, MUTED)
        if i < 3:
            b += arr(245, ys[i] + 29, 245, ys[i + 1] - 29, 1, RED)
    b += panel(490, 75, 450, 370, 'Soy, rapeseed or beeswax: biogenic carbon', 'a short loop, one growing season')
    cx, cy, r = 715, 275, 105
    nodes = [(cx, cy - r, 'Crop or flowers', 'take CO₂ from the air'),
             (cx + r + 20, cy, 'Wax', 'oil hardened, or made by bees'),
             (cx, cy + r, 'Candle burns', 'CO₂ back to the air'),
             (cx - r - 20, cy, 'Next season', 'the crop takes it up again')]
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GREEN}" stroke-width="8" opacity="0.35"/>'
    for x, y, t1, t2 in nodes:
        b += f'<rect x="{x-85}" y="{y-26}" width="170" height="52" rx="8" fill="#fff" stroke="{GREEN}" stroke-width="1.5"/>'
        b += text(x, y - 4, t1, 13.5, INK, weight='700') + text(x, y + 13, t2, 11.5, MUTED)
    b += text(715, 425, 'Not zero: farming, fertiliser, processing and transport all emit,', 12, RED, weight='700')
    b += text(715, 441, 'and palm or soy grown on cleared forest can be worse than paraffin.', 12, RED, weight='700')
    svg('candle-two-carbons.svg', w, h, 'Same flame, two kinds of carbon',
        'Two panels. Left, paraffin wax, fossil carbon, a one-way trip: ancient plants and plankton lock carbon in rock; crude oil is refined and paraffin wax is a by-product; '
        'the candle burns, giving about 3 kilograms of CO2 per kilogram of wax; the CO2 is added to the air and no plant took it out this year. '
        'Right, soy, rapeseed or beeswax, biogenic carbon, a short loop of one growing season: the crop or flowers take CO2 from the air; the oil is hardened into wax or bees make it; '
        'the candle burns and returns the CO2; next season the crop takes it up again. A note says this is not zero: farming, fertiliser, processing and transport all emit, '
        'and palm or soy grown on cleared forest can be worse than paraffin.', b)


def per_candle():
    rows = [
        ('Tea light, 10 g paraffin', 0.03, GREY, '0.03 kg'),
        ('Dinner candle, 70 g paraffin', 0.21, GREY, '0.21 kg'),
        ('Jar candle, 200 g paraffin', 0.59, RED, '0.59 kg fossil'),
        ('Jar candle, 200 g soy wax', 0.56, GREEN, '0.56 kg biogenic*'),
        ('Same heat as the 200 g paraffin jar, from a gas boiler', 0.50, BLUE, '0.50 kg fossil'),
    ]
    hbars('candle-co2-per-candle.svg', 'How much CO₂ does a candle give off?',
          'Kilograms of CO₂ from burning the whole candle. Worked from the wax mass; see the explainer for the method.',
          rows, 0.7, 'kg CO₂ per candle (0 to 0.7)',
          'Horizontal bar chart of kilograms of CO2 from burning a whole candle. A 10 gram paraffin tea light, 0.03 kilograms. A 70 gram paraffin dinner candle, 0.21. '
          'A 200 gram paraffin jar candle, 0.59, fossil. A 200 gram soy wax jar candle, 0.56, biogenic, which carbon reports show separately and do not add to the total, though growing and processing the soy has its own footprint. '
          'The same heat as the 200 gram paraffin jar candle from a 90 percent efficient gas boiler, 0.50 kilograms, fossil.',
          note=['* Biogenic CO₂ is reported separately, outside the usual totals; growing and processing the wax still emits.',
                'Gas: 8.0 MJ of heat at 56.1 kg CO₂ per GJ (IPCC default), burned at 90% efficiency.'],
          L=400, W=420, extra_h=80)


if __name__ == '__main__':
    flame(); two_carbons(); per_candle()
    print('ok')
