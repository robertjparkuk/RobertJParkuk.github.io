"""Diagrams for the Learn explainers on carbon budgets and carbon trading (v0.94.0, 15 Dec 2026).
Usage: python3 _scripts/learn/batch_f_budgets_trading.py <repo_root>
Reuses helpers from gases.py, batch_a.py, batch_b.py and batch_c.py.
Figures: Carbon Budget Orders 2009-2026 (UK), SR 2024/215 and SR 2026/202 (NI), DESNZ provisional
statistics 2025 (2 Apr 2026), DAERA/NISRA NI GHG inventory 1990-2024 (Jun 2026), IGCC 2025 (ESSD, Jun 2026),
DESNZ UK-EU linking explainer (20 Nov 2026). See each explainer's Sources.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gases import svg, text, RED, INK, GREY, MUTED, RULE, TINT  # noqa: E402
from batch_a import arrow_defs, arr, cycle, BLUE, GREEN  # noqa: E402
from batch_b import panel, lines  # noqa: E402
from batch_c import hbars  # noqa: E402


# ================================================================ carbon budgets

def budget_levels():
    """Process scheme: from the world's remaining budget to UK and NI five-year budgets."""
    w, h = 960, 560
    b = arrow_defs(INK, RED)
    b += text(20, 30, 'One idea, three levels', 20, INK, 'start', '700')
    b += text(20, 52, 'The science sets a global total. Laws in London and Belfast split the road to net zero into five-year allowances.', 13, MUTED, 'start')
    cols = [
        (20, 'The world', 'a physical limit', True, [
            'Warming tracks the total CO₂', 'ever emitted, not this year’s rate.', '',
            'About 130 billion tonnes of CO₂', 'left from the start of 2026 for', 'a 50:50 chance of 1.5 °C (IGCC 2025).', '',
            'At today’s rate: about three years.', '', 'No law enforces it.']),
        (335, 'The UK', 'a legal limit, in tonnes', False, [
            'Climate Change Act 2008.', 'Five-year budgets set 12 years ahead', 'by Order, on the CCC’s advice.', '',
            'Seventh budget, 2038–42:', '535 million tonnes CO₂e in total', '(about 87% below 1990).', '',
            'All greenhouse gases, not only CO₂.', 'The Government must meet it.']),
        (650, 'Northern Ireland', 'a legal limit, in percent', False, [
            'Climate Change Act (NI) 2022.', 'Five-year budgets set by DAERA', 'regulations, approved by the Assembly.', '',
            'Fourth budget, 2038–42:', 'an annual average 77% below', 'the baseline (made 24 Nov 2026).', '',
            'Sits inside the UK budget:', 'NI is about 5% of UK emissions.']),
    ]
    for x, title, sub, hot, rows in cols:
        b += panel(x, 75, 290, 420, title, sub, hot)
        b += lines(x + 145, 150, rows, 13, 21)
    b += arr(312, 285, 333, 285, 1, RED) + arr(627, 285, 648, 285, 1, RED)
    b += text(480, 525, 'The global figure is a scientific estimate with wide error bars; the UK and NI figures are law.', 13, RED, weight='700')
    svg('carbon-budget-levels.svg', w, h, 'One idea, three levels',
        'Three panels joined by arrows. The world: a physical limit. Warming tracks the total CO2 ever emitted, not the rate in any one year. '
        'About 130 billion tonnes of CO2 were left from the start of 2026 for a 50:50 chance of holding warming to 1.5 degrees (Indicators of Global Climate Change 2025); '
        'at today\'s rate that is about three years. No law enforces it. The UK: a legal limit in tonnes. Under the Climate Change Act 2008, five-year budgets are set 12 years ahead by Order, on the Climate Change Committee\'s advice. '
        'The seventh budget, 2038 to 2042, is 535 million tonnes of CO2 equivalent in total, about 87% below 1990. It covers all greenhouse gases and the Government must meet it. '
        'Northern Ireland: a legal limit in percent. Under the Climate Change Act (Northern Ireland) 2022, five-year budgets are set by DAERA regulations approved by the Assembly. '
        'The fourth budget, 2038 to 2042, is an annual average 77% below the baseline, made on 24 November 2026. It sits inside the UK budget; NI is about 5% of UK emissions. '
        'A note says the global figure is a scientific estimate with wide error bars, while the UK and NI figures are law.', b)


def budget_cycle():
    nodes = [('1. CCC advises', 'independent advice on', 'the level and the path', False),
             ('2. Government proposes', 'draft Order (UK) or', 'draft regulations (NI)', False),
             ('3. MPs or MLAs approve', 'the draft is voted:', 'the budget becomes law', True),
             ('4. Delivery plan', 'policies to meet it', '(UK) or Climate Action Plan (NI)', False),
             ('5. Progress each year', 'CCC reports; ministers', 'must respond', False),
             ('6. Final statement', 'after the five years:', 'met or missed, and why', True)]
    cycle('carbon-budget-cycle.svg', 'How a carbon budget is set and tested',
          'The same six steps under the UK Act and the NI Act. Each budget is set years before it starts.',
          nodes, ['Every five years', 'the next budget is set', 'while earlier ones run'],
          'A six-step loop. 1, the Climate Change Committee gives independent advice on the level and the path. 2, the Government proposes a draft Order at UK level, or DAERA draft regulations in Northern Ireland. '
          '3, MPs at Westminster or MLAs at Stormont approve the draft and the budget becomes law. 4, a delivery plan sets out the policies to meet it: the Carbon Budget Delivery Plan in the UK, the Climate Action Plan in Northern Ireland. '
          '5, the Committee reports on progress every year and ministers must respond. 6, after the five years, a final statement says whether the budget was met or missed, and why. '
          'In the centre: every five years the next budget is set while earlier ones are still running.',
          w=900, h=600, cx=450, cy=330, R=205)


def uk_budgets():
    rows = [('CB1, 2008–12', 603.6, GREY, '604 Mt a year (met)'),
            ('CB2, 2013–17', 556.4, GREY, '556 Mt (met)'),
            ('CB3, 2018–22', 508.8, GREY, '509 Mt (met)'),
            ('CB4, 2023–27', 390.0, RED, '390 Mt (now running)'),
            ('CB5, 2028–32', 345.0, INK, '345 Mt'),
            ('CB6, 2033–37*', 193.0, INK, '193 Mt'),
            ('CB7, 2038–42*', 107.0, INK, '107 Mt'),
            ('Actual UK emissions, 2025', 367.0, BLUE, '367 Mt (provisional)')]
    hbars('uk-carbon-budgets.svg', 'The UK’s seven carbon budgets, as a yearly average',
          'Each budget is a five-year total in million tonnes of CO₂e; divided by five here to compare with one year’s emissions.',
          rows, 650, 'Million tonnes of CO₂e a year (0 to 650)',
          'Horizontal bar chart of the UK carbon budgets as yearly averages, in million tonnes of CO2 equivalent. First budget, 2008 to 2012, 604 a year, met. '
          'Second, 2013 to 2017, 556, met. Third, 2018 to 2022, 509, met. Fourth, 2023 to 2027, 390, now running. Fifth, 2028 to 2032, 345. Sixth, 2033 to 2037, 193. '
          'Seventh, 2038 to 2042, 107. For comparison, actual UK emissions in 2025 were 367 million tonnes, provisional. '
          'The sixth and seventh budgets include international aviation and shipping; the earlier ones do not.',
          note=['* Includes international aviation and shipping; the first five budgets do not.',
                'Five-year totals: 3,018; 2,782; 2,544; 1,950; 1,725; 965; 535 Mt CO₂e (Carbon Budget Orders 2009–2026).'],
          L=300, W=480, extra_h=90)


def ni_budgets():
    rows = [('NI actual, 2024', 29.4, BLUE, '29.4% below the base year'),
            ('CB1, 2023–27', 33, RED, '33% (now running)'),
            ('CB2, 2028–32', 48, INK, '48%'),
            ('CB3, 2033–37', 62, INK, '62%'),
            ('CB4, 2038–42', 77, INK, '77% (set 24 Nov 2026)'),
            ('2050 target', 100, GREY, 'net zero')]
    hbars('ni-carbon-budgets.svg', 'Northern Ireland’s carbon budgets',
          'Annual average cut below the baseline (1990 for CO₂, methane and nitrous oxide; 1995 for F-gases).',
          rows, 100, 'Per cent below the baseline (0 to 100)',
          'Horizontal bar chart of Northern Ireland\'s carbon budgets as annual average percentage cuts below the baseline. '
          'Actual emissions in 2024 were 29.4% below the base year. First budget, 2023 to 2027, 33%, now running. Second, 2028 to 2032, 48%. '
          'Third, 2033 to 2037, 62%. Fourth, 2038 to 2042, 77%, set on 24 November 2026. The 2050 target is net zero. '
          'The baseline is 1990 for carbon dioxide, methane and nitrous oxide and 1995 for fluorinated gases.',
          note=['A single year is not the test: the budget is an average over five years, judged when the period ends.',
                'Sources: SR 2024/215 and SR 2026/202; DAERA and NISRA, NI GHG inventory 1990–2024 (June 2026).'],
          L=230, W=520, extra_h=90)


# ================================================================ carbon trading

def cap_and_trade():
    w, h = 960, 600
    b = arrow_defs(INK, RED, GREEN, BLUE)
    b += text(20, 30, 'Cap and trade in one picture', 20, INK, 'start', '700')
    b += text(20, 52, 'A government caps the total. Firms that cut cheaply sell spare allowances to firms that cannot. The cap falls each year.', 13, MUTED, 'start')
    # cap bars
    b += panel(20, 75, 300, 500, 'The cap', 'allowances issued each year', True)
    base = 520
    for i, hgt in enumerate([300, 270, 240, 210, 180]):
        x = 55 + i * 50
        b += f'<rect x="{x}" y="{base-hgt}" width="36" height="{hgt}" rx="3" fill="{RED if i == 0 else "#D9A3A3"}"/>'
        b += text(x + 18, base + 18, f'Yr {i+1}', 11.5, MUTED)
    b += text(170, 555, '1 allowance = 1 tonne of CO₂e', 13, INK, weight='700')
    b += arr(322, 200, 372, 200, 1, RED)
    b += text(347, 190, 'sold or', 11, MUTED) + text(347, 222, 'given', 11, MUTED)
    # two firms
    for y, name, rows, col in [
        (75, 'Firm A: cuts are cheap', ['Emits 80 t, holds 100 allowances', 'Has 20 to spare'], GREEN),
        (300, 'Firm B: cuts are dear', ['Emits 120 t, holds 100 allowances', 'Short by 20']
         , RED)]:
        b += f'<rect x="375" y="{y}" width="290" height="175" rx="8" fill="#fff" stroke="{col}" stroke-width="2"/>'
        b += text(520, y + 28, name, 15, INK, weight='700')
        b += lines(520, y + 60, rows, 13, 21)
    b += arr(520, 252, 520, 298, 2, GREEN)
    b += text(530, 282, 'sells 20 allowances to B', 12.5, GREEN, 'start', '700')
    # surrender
    b += f'<rect x="700" y="75" width="240" height="400" rx="8" fill="{TINT}" stroke="{RED}" stroke-width="1.5"/>'
    b += text(820, 100, 'Each spring', 15, INK, weight='700')
    b += lines(820, 130, ['Every firm hands in one', 'allowance for every tonne', 'it emitted last year.', '',
                          'Short? Pay a penalty of', 'about £100 a tonne (UK) or', '€100 (EU), inflation-adjusted,', 'and still hand them in.', '',
                          'Allowances handed in', 'are cancelled for good.'], 13, 21)
    b += arr(667, 160, 698, 160, 1, RED) + arr(667, 385, 698, 385, 1, RED)
    b += text(820, 515, 'The total is fixed by the cap;', 13, RED, weight='700')
    b += text(820, 533, 'trading decides who cuts.', 13, RED, weight='700')
    svg('cap-and-trade.svg', w, h, 'Cap and trade in one picture',
        'Left: the cap, the number of allowances issued each year, shrinking over five years; one allowance equals one tonne of CO2 equivalent. Allowances are sold at auction or given free. '
        'Middle: Firm A can cut cheaply; it emits 80 tonnes and holds 100 allowances, so it has 20 to spare. Firm B finds cuts dear; it emits 120 tonnes and holds 100, so it is short by 20. A sells 20 allowances to B. '
        'Right: each spring every firm hands in one allowance for every tonne it emitted the previous year. A firm that is short pays a penalty of about 100 pounds a tonne in the UK or 100 euros in the EU, adjusted for inflation, and must still hand them in. '
        'Allowances handed in are cancelled for good. A note says the total is fixed by the cap; trading decides who cuts.', b)


def compliance_year():
    nodes = [('1. Emit and monitor', '1 Jan to 31 Dec:', 'meters, fuel records', False),
             ('2. Verify', 'an accredited verifier', 'checks the report', False),
             ('3. Report', 'verified report', 'by 31 March', False),
             ('4. Surrender', 'UK ETS: by 30 April', 'EU ETS: by 30 September', True),
             ('5. Allocate', 'free allowances issued;', 'auctions run all year', False)]
    cycle('ets-compliance-year.svg', 'A year in an emissions trading scheme',
          'The cycle every installation in the UK ETS or EU ETS follows, from the meter to the registry.',
          nodes, ['One tonne,', 'one allowance,', 'every year'],
          'A five-step loop. 1, emit and monitor from 1 January to 31 December, using meters and fuel records. 2, an accredited verifier checks the emissions report. '
          '3, the verified report is submitted by 31 March. 4, allowances are surrendered: by 30 April in the UK ETS and by 30 September in the EU ETS. '
          '5, free allowances are issued and auctions run through the year. In the centre: one tonne, one allowance, every year.',
          w=900, h=590, cx=450, cy=325, R=195)


def ni_two_markets():
    w, h = 960, 560
    b = text(20, 30, 'Northern Ireland: two carbon markets, and a lot left outside both', 20, INK, 'start', '700')
    b += text(20, 52, 'Who pays a carbon price in NI today (December 2026), and what is expected to change if the UK and EU schemes link in 2028.', 13, MUTED, 'start')
    cols = [(20, 'EU ETS', 'EU rules, under the Windsor Framework', True, [
        'Power stations selling into', 'the all-island electricity market', '',
        'Covers electricity only: no other', 'NI site is in the EU ETS', '',
        'Pay the EU carbon price', 'Price reaches NI bills', 'through the wholesale market']),
        (335, 'UK ETS', 'UK rules, run by the four governments', False, [
        'Industrial sites with combustion', 'plant over 20 MW, and some', 'process sites (cement, lime,', 'chemicals)', '',
        'Flights within the UK and', 'to the EEA; ships of 5,000 GT', 'and over since 1 July 2026', '',
        'Regulator in NI: NIEA']),
        (650, 'Neither', 'no direct carbon price', False, [
        'Farming: 31.4% of NI emissions', 'Road transport and homes', '(the EU’s new ETS2 does not', 'apply in NI)', '',
        'Small sites under the', 'thresholds', '', 'They feel carbon prices', 'only through energy and goods'])]
    for x, title, sub, hot, rows in cols:
        b += panel(x, 75, 290, 340, title, sub, hot)
        b += lines(x + 145, 145, rows, 13, 21)
    b += f'<rect x="20" y="430" width="920" height="110" rx="8" fill="#fff" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="5 4"/>'
    b += text(480, 456, 'From 2028, if the linking agreement is ratified', 15, INK, weight='700')
    b += lines(480, 480, ['UK and EU allowances count in both schemes, so the two prices should converge. The UK follows EU ETS rules as they change.',
                          'NI power stations (and, under the linking terms, energy-from-waste plants) are in the EU ETS. The 50% discount for NI–GB sailings ends.',
                          'Farming, road fuel and homes stay outside both. Not yet law: both sides must ratify.'], 12.5, 19)
    svg('ni-two-carbon-markets.svg', w, h, 'Northern Ireland: two carbon markets, and a lot left outside both',
        'Three panels. EU ETS, applying under the Windsor Framework only so far as the rules concern electricity: power stations selling into the all-island electricity market pay the EU carbon price, which reaches NI bills through the wholesale market. '
        'UK ETS, run by the four governments: industrial sites with combustion plant over 20 megawatts and some process sites such as cement, lime and chemicals; flights within the UK and to the EEA; ships of 5,000 gross tonnage and over since 1 July 2026. The regulator in NI is the Northern Ireland Environment Agency. '
        'Neither, with no direct carbon price: farming, 31.4% of NI emissions; road transport and homes, since the EU\'s new ETS2 does not apply in NI; small sites under the thresholds. They feel carbon prices only through energy and goods. '
        'A dashed box below: from 2028, if the linking agreement is ratified, UK and EU allowances count in both schemes, so prices should converge, and the UK follows EU ETS rules as they change. '
        'NI power stations, and under the linking terms energy-from-waste plants, are in the EU ETS. The 50% discount for NI to GB sailings ends. Farming, road fuel and homes stay outside both. It is not yet law: both sides must ratify.', b)


def compliance_vs_voluntary():
    w, h = 960, 500
    b = text(20, 30, 'Compliance market or voluntary market?', 20, INK, 'start', '700')
    b += text(20, 52, 'Both trade “tonnes”, but they are different products under different rules. One cannot stand in for the other.', 13, MUTED, 'start')
    rows = [('What is traded', 'Allowances: a permit to emit', 'Credits: a tonne cut or removed elsewhere'),
            ('Who must take part', 'Sites the law names', 'Nobody: firms choose to buy'),
            ('Who sets the total', 'Government, through a falling cap', 'No cap; projects create supply'),
            ('Who checks', 'Regulator and accredited verifiers', 'Private standards and registries'),
            ('Typical price', 'About £60 (UK) and €82 (EU), Nov 2026', 'From a few pounds to over £100'),
            ('UK examples', 'UK ETS, EU ETS in NI power', 'Woodland and Peatland Codes'),
            ('Use for the other?', 'Cannot be used as an offset claim*', 'Cannot be handed in under the UK ETS')]
    x0, x1, x2 = 20, 250, 600
    b += f'<rect x="{x1}" y="70" width="340" height="38" rx="6" fill="{TINT}" stroke="{RED}" stroke-width="1.5"/>'
    b += f'<rect x="{x2}" y="70" width="340" height="38" rx="6" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    b += text(x1 + 170, 95, 'Compliance (emissions trading)', 15, INK, weight='700')
    b += text(x2 + 170, 95, 'Voluntary (offsets)', 15, INK, weight='700')
    for i, (lab, a, c) in enumerate(rows):
        y = 140 + i * 46
        b += f'<line x1="20" y1="{y-24}" x2="940" y2="{y-24}" stroke="{RULE}" stroke-width="1"/>'
        b += text(x0, y, lab, 13.5, INK, 'start', '700')
        b += text(x1 + 10, y, a, 13, INK, 'start')
        b += text(x2 + 10, y, c, 13, INK, 'start')
    b += text(20, 478, '* Some buyers cancel allowances voluntarily to take them off the market; that is a different claim from an offset. Prices: Reuters, 20 November 2026; illustrative.', 11.5, MUTED, 'start')
    svg('compliance-vs-voluntary.svg', w, h, 'Compliance market or voluntary market?',
        'A comparison table. What is traded: compliance markets trade allowances, a permit to emit; voluntary markets trade credits, a tonne cut or removed elsewhere. '
        'Who must take part: sites the law names, against nobody, since firms choose to buy. Who sets the total: government through a falling cap, against no cap, with projects creating supply. '
        'Who checks: the regulator and accredited verifiers, against private standards and registries. Typical price: about 60 pounds in the UK and 82 euros in the EU in November 2026, against from a few pounds to over 100 pounds. '
        'UK examples: the UK ETS and the EU ETS for NI power, against the Woodland Carbon Code and Peatland Code. Use for the other: allowances cannot be used as an offset claim, and credits cannot be handed in under the UK ETS. '
        'A footnote says some buyers cancel allowances voluntarily to take them off the market, which is a different claim from an offset; prices from Reuters, 20 November 2026, illustrative.', b)


def budget_to_you():
    """Flow: from the NI carbon budget to the people it reaches."""
    w, h = 960, 760
    b = arrow_defs(INK, RED, GREY)
    b += text(20, 30, 'From the carbon budget to you', 20, INK, 'start', '700')
    b += text(20, 52, 'How a limit set in Stormont for 2038–2042 reaches firms, councils, farms and homes. The budget sets the total; the plans decide who does what.', 13, MUTED, 'start')
    # tier 1
    def blk(x, y, ww, hh, title, rows, hot=False, col=INK):
        o = f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" rx="8" fill="{TINT if hot else "#fff"}" stroke="{RED if hot else col}" stroke-width="1.8"/>'
        o += text(x + ww / 2, y + 24, title, 15, INK, weight='700')
        o += lines(x + ww / 2, y + 46, rows, 12.5, 18, MUTED)
        return o
    b += blk(230, 72, 500, 78, 'The law: carbon budgets', ['33% (2023–27) · 48% · 62% · 77% (2038–42) below the baseline', 'Set by DAERA regulations, approved by the Assembly'], True)
    b += arr(480, 152, 480, 180, 1, RED)
    b += blk(230, 182, 500, 78, 'The plans', ['Climate Action Plan for each budget period, sectoral plans', 'for energy, transport, farming, industry, waste, fisheries'])
    b += arr(480, 262, 480, 290, 1, RED)
    b += blk(130, 292, 700, 78, 'The tools government uses', ['Grants and support schemes · building and planning rules · public procurement (section 52)',
                                                           'carbon prices (UK ETS, EU ETS for power, CBAM) · reporting duties · advice and data'])
    xs = [20, 257, 494, 731]
    for x in xs:
        b += arr(480, 372, x + 104, 418, 1, RED)
    cards = [('Firms', ['Customers, lenders and public', 'buyers ask for carbon data', 'Energy and materials carry', 'a carbon price', 'Support for efficiency', 'and low-carbon heat'],
              'Do now: an audit-ready', 'carbon inventory'),
             ('Councils and public bodies', ['Statutory climate reports', 'read against the budgets', 'Duties in planning and', 'procurement', 'Own estate, fleet and', 'buildings to cut'],
              'Do now: show your baseline', 'and the 33–77% path'),
             ('Farmers', ['No budget sets a herd size', 'The plans decide farming’s', 'share of the cut', 'Measures likely on slurry,', 'feed, fertiliser and soils', 'Imported fertiliser: CBAM'],
              'Do now: know your farm’s', 'footprint per litre or kg'),
             ('Households', ['Heating and travel are about', 'a third of NI emissions', 'Expect rules and support', 'for heat pumps, insulation', 'and electric vehicles', 'Power bills carry the EU price'],
              'Do now: check grants', 'before replacing a boiler')]
    for x, (t, rows, d1, d2) in zip(xs, cards):
        b += f'<rect x="{x}" y="420" width="209" height="250" rx="8" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        b += text(x + 104.5, 446, t, 14.5, INK, weight='700')
        b += lines(x + 104.5, 474, rows, 12.2, 18, INK)
        b += f'<rect x="{x+10}" y="{620}" width="189" height="42" rx="6" fill="{TINT}" stroke="{RED}" stroke-width="1"/>'
        b += text(x + 104.5, 637, d1, 12, RED, weight='700') + text(x + 104.5, 653, d2, 12, RED, weight='700')
    b += f'<line x1="20" y1="694" x2="940" y2="694" stroke="{RULE}" stroke-width="1"/>'
    b += text(20, 716, 'Then the checks: progress report in the third year of each budget; final statement two years after it ends; the CCC’s verdict; a make-good plan if it is missed.', 12.5, INK, 'start')
    b += text(20, 736, 'General information, not advice. The first Climate Action Plan was still with the Executive at DAERA\u2019s last update (3 September 2026).', 12, MUTED, 'start')
    svg('ni-budget-to-you.svg', w, h, 'From the carbon budget to you',
        'A flow diagram. At the top, the law: Northern Ireland carbon budgets of 33% for 2023 to 2027, then 48%, 62% and 77% for 2038 to 2042, below the baseline, set by DAERA regulations approved by the Assembly. '
        'An arrow leads to the plans: a Climate Action Plan for each budget period and sectoral plans for energy, transport, farming, industry, waste and fisheries. '
        'An arrow leads to the tools government uses: grants and support schemes, building and planning rules, public procurement under section 52, carbon prices (the UK ETS, the EU ETS for power, and CBAM), reporting duties, and advice and data. '
        'Four arrows lead to four groups. Firms: customers, lenders and public buyers ask for carbon data; energy and materials carry a carbon price; support for efficiency and low-carbon heat. Do now: an audit-ready carbon inventory. '
        'Councils and public bodies: statutory climate reports are read against the budgets; duties in planning and procurement; their own estate, fleet and buildings to cut. Do now: show your baseline and the 33 to 77% path. '
        'Farmers: no budget sets a herd size; the plans decide farming\'s share of the cut; measures likely on slurry, feed, fertiliser and soils; imported fertiliser carries the CBAM charge. Do now: know your farm\'s footprint per litre or kilogram. '
        'Households: heating and travel are about a third of NI emissions; expect rules and support for heat pumps, insulation and electric vehicles; power bills carry the EU carbon price. Do now: check grants before replacing a boiler. '
        'Below: then the checks, a progress report in the third year of each budget, a final statement two years after it ends, the Climate Change Committee\'s verdict, and a make-good plan if it is missed. '
        'General information, not advice; the first Climate Action Plan was still with the Executive at DAERA\'s last update on 3 September 2026.', b)


if __name__ == '__main__':
    budget_levels(); budget_cycle(); uk_budgets(); ni_budgets()
    cap_and_trade(); compliance_year(); ni_two_markets(); compliance_vs_voluntary()
    budget_to_you()
    print('ok')
