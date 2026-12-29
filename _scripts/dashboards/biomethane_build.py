"""Build tools/dashboards/ni-biomethane-nutrients.html (static; charts pre-rendered as SVG so the page reads without JavaScript).
Run from the repo root: python3 _scripts/dashboards/biomethane_build.py
Figures and sources are fixed below; update AS_AT and the lists when anything changes."""
import html, json, re, pathlib
e = html.escape
AS_AT = '9 December 2026'
ROOT = pathlib.Path(__file__).resolve().parents[2]

# Phosphorus surplus: reuse the series already published on the Agriculture dashboard (DAERA, 28 Sep 2026).
src = (ROOT / 'tools/dashboards/ni-agriculture-land-carbon.html').read_text()
i = src.find('"nutrients":['); j = src.find(']', i)
NUT = [(d['year'], d['p_surplus']) for d in json.loads(src[i + 12:j + 1])]
assert NUT[0] == (1991, 16.32) and NUT[-1] == (2024, 9.78)

BUDGET = 13e6
def gwh(p): return BUDGET / (p / 100) / 1e6
assert round(gwh(3)) == 433 and round(gwh(5)) == 260

def bars(rows, unit, maxv, accent=(), w=680, lab=250, dp=1):
    bh, gap = 26, 12; h = len(rows) * (bh + gap) + 6
    o = [f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="{e(" ; ".join(f"{a}: {b} {unit}" for a, b in rows))}">']
    y = 0
    for name, v in rows:
        bw = max(2, (w - lab - 90) * v / maxv); col = 'var(--red)' if name in accent else 'var(--bar)'
        o.append(f'<text x="{lab-8}" y="{y+18}" text-anchor="end" class="t">{e(name)}</text><rect x="{lab}" y="{y}" width="{bw:.1f}" height="{bh}" fill="{col}"/>'
                 f'<text x="{lab+bw+6:.1f}" y="{y+18}" class="t n">{v:,.{dp}f} {unit}</text>')
        y += bh + gap
    o.append('</svg>'); return ''.join(o)

def line(series, w=680, h=240):
    x0, x1, y0, y1 = 44, w - 14, 16, h - 30; ymax = 20
    X = lambda yr: x0 + (x1 - x0) * (yr - series[0][0]) / (series[-1][0] - series[0][0]); Y = lambda v: y1 - (y1 - y0) * v / ymax
    o = [f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Phosphorus surplus fell from {series[0][1]:.1f} kg per hectare in 1991 to {series[-1][1]:.1f} in 2024, with a low of 8.7 in 2022">']
    for g in (0, 5, 10, 15, 20):
        o.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(g):.1f}" y2="{Y(g):.1f}" class="g"/><text x="{x0-6}" y="{Y(g)+4:.1f}" text-anchor="end" class="t n">{g}</text>')
    for yr in (1991, 2000, 2010, 2020, 2024):
        o.append(f'<text x="{X(yr):.1f}" y="{h-10}" text-anchor="middle" class="t n">{yr}</text>')
    o.append('<polyline fill="none" stroke="var(--red)" stroke-width="2.5" points="' + ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in series) + '"/>')
    for yr, v in (series[0], series[-1]):
        o.append(f'<circle cx="{X(yr):.1f}" cy="{Y(v):.1f}" r="4" fill="var(--red)"/><text x="{X(yr)+(8 if yr<2000 else -8):.1f}" y="{Y(v)-9:.1f}" text-anchor="{"start" if yr<2000 else "end"}" class="t b">{v:.1f}</text>')
    o.append('</svg>'); return ''.join(o)

STACK = bars([('Feedstock potential (academic estimate, in the consultation)', 7.6), ('Projects identified by the operators\' survey', 3.6),
              ('Most advanced projects, by 2030 (survey)', 1.6), ('Operators\' proposed target, 2030', 1.5),
              ('What £13m a year covers at 3p/kWh', 0.433)], 'TWh', 7.6, accent=('What £13m a year covers at 3p/kWh',), lab=360, dp=1)
SUPPORT = bars([(f'at {p}p/kWh', gwh(p)) for p in (2, 3, 4, 5, 6)] + [('Operators\' proposed target', 1500)], 'GWh', 1500, accent=("Operators' proposed target",), w=460, lab=170, dp=0)

SOURCES = [
 ('DfE and DAERA, Biomethane Strategy and Policy Framework consultation (launched 20 Oct 2026; closes 5pm 15 Dec 2026)', 'https://www.economy-ni.gov.uk/articles/biomethane-strategy-and-policy-framework-supporting-energy-and-agricultural-resilience-nutrient-management-and-decarbonisation'),
 ('DfE news release, 20 Oct 2026', 'https://www.economy-ni.gov.uk/news/ministers-launch-consultation-future-biomethane-northern-ireland'),
 ('NI gas network operators, Biomethane: Northern Ireland\'s Potential, Request for Information results (industry source)', 'https://gasnetworks.ie/docs/corporate/gas-regulation/NI-Biomethane-Northern-Irelands-Potential-Request-for-Information-Results.pdf'),
 ('Utility Regulator, decision on Phoenix Energy licence extension (26 Feb 2025)', 'https://www.uregni.gov.uk/publications/decision-phoenix-energy-gas-conveyance-licence-extension'),
 ('Utility Regulator, decision on biomethane modifications to gas conveyance licences (31 Mar 2026)', 'https://www.uregni.gov.uk/node/8391'),
 ('SGN/Evolve, first Northern Irish homes powered by biomethane (20 Nov 2023)', 'https://sgn.co.uk/news/first-northern-irish-homes-powered-biomethane-through-gas-network'),
 ('DAERA, Soil Nutrient Balances for NI Agriculture 1991–2024 (28 Sep 2026)', 'https://www.daera-ni.gov.uk/publications/soil-nutrient-balances-northern-ireland-agriculture'),
 ('AFBI, Soil Nutrient Health Scheme (results as reported by AFBI, June 2026)', 'https://www.afbini.gov.uk/article/soil-nutrient-health-scheme'),
 ('DAERA/NISRA, NI Greenhouse Gas Inventory 1990–2024 (9 Jun 2026)', 'https://datavis.nisra.gov.uk/daera/northern-ireland-greenhouse-gas-inventory-1990-2024-statistical-bulletin.html'),
 ('DAERA, SULS Phase 2 contract awards', 'https://www.daera-ni.gov.uk/news/daera-awards-third-company-ps4million-advance-sustainable-utilisation-livestock-slurry'),
 ('DESNZ, Green Gas Support Scheme budget caps 2026/27', 'https://www.gov.uk/government/publications/green-gas-support-scheme-budget-management/ggss-budget-caps-production-factors-and-inflation-forecasts-for-2026-2027'),
 ('Government of Ireland, National Biomethane Strategy', 'https://www.gov.ie/en/publication/d115e-national-biomethane-strategy'),
 ('The Nutrient Action Programme Regulations (Northern Ireland) 2019, regulation 12 (digestate)', 'https://www.legislation.gov.uk/nisr/2019/81/regulation/12'),
]

PAGE = r'''---
layout: null
permalink: /tools/dashboards/ni-biomethane-nutrients.html
---
{%- assign agri_t = site.time | date: '%Y%m%d%H%M' | plus: 0 -%}{%- if agri_t >= 202612100700 -%}{%- assign agri_live = true -%}{%- endif -%}
<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>NI Biomethane and Nutrients dashboard</title>
<meta name="description" content="Northern Ireland biomethane and farm nutrients in one page: the consultation closing 15 December 2026, what a £13m support budget covers, grid injection sites, the phosphorus surplus since 1991, and where the Nutrients Action Programme stands. By Robert J. Park.">
<link rel="canonical" href="https://robertjpark.co.uk/tools/dashboards/ni-biomethane-nutrients.html">
<meta property="og:title" content="NI Biomethane and Nutrients dashboard">
<meta property="og:description" content="The biomethane consultation, the support arithmetic, injection sites and the phosphorus surplus, from official sources.">
<meta property="og:url" content="https://robertjpark.co.uk/tools/dashboards/ni-biomethane-nutrients.html">
<meta property="og:image" content="https://robertjpark.co.uk/assets/og-image.jpg">
<link rel="icon" type="image/svg+xml" href="/assets/tools-mark.svg">
<link rel="stylesheet" href="/assets/fonts/fonts.css">
<style>
:root{--bg:#FFFFFF;--fg:#1B1817;--muted:#5F5856;--panel:#F6F4F2;--line:#DDD6D2;--red:#B3121B;--bar:#8A817D;--grid:#ECE7E4;
 --serif:'Fraunces',Georgia,'Times New Roman',serif;--sans:'Source Sans 3','Segoe UI',system-ui,sans-serif;--mono:'IBM Plex Mono',ui-monospace,monospace;color-scheme:light}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#171413;--fg:#F1ECE9;--muted:#B3AAA6;--panel:#221E1D;--line:#3A3332;--red:#E5484D;--bar:#8A817D;--grid:#2E2827;color-scheme:dark}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--sans);font-size:17px;line-height:1.5;padding:24px max(16px,env(safe-area-inset-right,0px)) 48px max(16px,env(safe-area-inset-left,0px))}
.wrap{max-width:72rem;margin:0 auto}
.site-top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:20px}
.brand{display:flex;align-items:center;gap:10px;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);text-decoration:none}
.brand b{color:var(--red)}
.site-top nav{display:flex;gap:16px;flex-wrap:wrap;font-size:14px}.site-top nav a{color:var(--muted);text-decoration:none}.site-top nav a:hover{color:var(--red)}
a{color:var(--red)}
h1{font-family:var(--serif);font-size:clamp(30px,4.4vw,46px);line-height:1.08;margin:6px 0 10px}
h2{font-family:var(--serif);font-size:clamp(22px,2.8vw,30px);line-height:1.15;margin:0 0 6px}
h3{font-size:17px;margin:0 0 4px}
.eyebrow{font-family:var(--mono);font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--red)}
.lede{color:var(--muted);max-width:68ch;font-size:19px;margin:0 0 6px}
.asat{font-size:14px;color:var(--muted)}
section{border-top:3px solid var(--fg);padding-top:16px;margin-top:34px}
.sub{color:var(--muted);max-width:75ch;margin:0 0 12px}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(11.5rem,1fr));gap:12px;margin-top:22px}
.tile{background:var(--panel);border-top:4px solid var(--red);padding:12px 14px;border-radius:6px}
.tile b{display:block;font-family:var(--serif);font-size:30px;line-height:1.1}
.tile span{font-size:14px;color:var(--muted)}
.card{background:var(--panel);border-radius:8px;padding:16px}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,24rem),1fr));gap:16px}
svg .t{font-family:var(--sans);font-size:13px;fill:var(--fg)} svg .n{font-family:var(--mono);font-size:12px;fill:var(--muted)} svg .b{font-weight:700} svg .g{stroke:var(--grid);stroke-width:1}
.cap{font-size:14px;color:var(--muted);margin:8px 0 0;max-width:80ch}
table{border-collapse:collapse;width:100%;font-size:15px}th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}th{font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.scroll{overflow-x:auto}
.pill{display:inline-block;font-size:12px;font-weight:700;padding:2px 8px;border-radius:99px;border:1px solid var(--line);white-space:nowrap}
.pill.live{background:var(--red);border-color:var(--red);color:#fff}
ol.steps{list-style:none;margin:0;padding:0;display:grid;gap:10px}
ol.steps li{display:grid;grid-template-columns:7.5rem 1fr;gap:12px;align-items:start;border-left:4px solid var(--line);padding:2px 0 2px 12px}
ol.steps li.now{border-left-color:var(--red)}
label{font-weight:600}input[type=range]{width:100%;accent-color:var(--red)}
output{font-family:var(--serif);font-size:26px;font-weight:600}
.cta{border:2px solid var(--fg);border-radius:8px;padding:16px;display:flex;gap:14px;flex-wrap:wrap;align-items:center;justify-content:space-between}
.btn{display:inline-block;font-weight:700;text-decoration:none;border:2px solid var(--red);background:var(--red);color:#fff;padding:8px 14px;border-radius:6px}
.btn.ghost{background:transparent;color:var(--fg);border-color:var(--fg)}
:focus-visible{outline:3px solid var(--red);outline-offset:2px}
.src{font-size:14px;columns:2 22rem;padding-left:1.2em}.src li{margin-bottom:4px;break-inside:avoid}
.site-foot{border-top:1px solid var(--line);margin-top:36px;padding-top:14px;font-size:14px;color:var(--muted)}
@media print{.site-top nav,.cta,input{display:none}}
</style>
</head>
<body>
<div class="wrap">
<header class="site-top">
  <a class="brand" href="/" aria-label="Robert J. Park home"><picture style="display:flex"><source srcset="/assets/tools-mark-reverse.svg" media="(prefers-color-scheme: dark)"><img src="/assets/tools-mark.svg" alt="" width="30" height="30"></picture>Robert J. <b>Park</b> · Dashboards</a>
  <nav aria-label="Main"><a href="/">Home</a><a href="/services/">Services</a><a href="/tools/">Tools</a><a href="/dashboards/">Dashboards</a><a href="/blog/">Blog</a><a href="/contact/">Contact</a><a href="/site-index/">Site index</a></nav>
</header>
<main>
<p class="eyebrow">Dashboard · Northern Ireland</p>
<h1>Biomethane and nutrients</h1>
<p class="lede">Gas from slurry, and the phosphorus it leaves behind. The consultation, the money, the pipes and the soil, on one page.</p>
<p class="asat">Figures and status as at __ASAT__. Fixed figures from the sources listed; nothing is fetched from your device. General information, not legal, tax or investment advice.</p>

<div class="tiles">
 <div class="tile"><b id="cd">15 Dec</b><span id="cdl">consultation closes at 5pm, Tuesday 15 December 2026</span></div>
 <div class="tile"><b>80+</b><span>anaerobic digestion plants in NI, most making electricity (DfE/DAERA)</span></div>
 <div class="tile"><b>1 + 3</b><span>plant injecting gas into the grid, and three more sites in licensed areas</span></div>
 <div class="tile"><b>£13m</b><span>a year: the proposed, capped support budget (subject to business case)</span></div>
 <div class="tile"><b>9.8</b><span>kg of surplus phosphorus per hectare, 2024 (16.3 in 1991)</span></div>
 <div class="tile"><b>4.3 Mt</b><span>CO₂e of methane from livestock in 2024, of 5.4 Mt from all sources</span></div>
</div>

<section aria-labelledby="h-stack">
<h2 id="h-stack">How the numbers stack up</h2>
<p class="sub">Biomethane a year, in terawatt-hours. The consultation sets no production target. The 1.5 TWh figure is the gas network operators' proposal, not Executive policy.</p>
<div class="card">__STACK__</div>
<p class="cap">Sources: DfE/DAERA consultation (feedstock estimate: over 80% of gas distribution demand, about 7.6 TWh); NI gas network operators' Request for Information (industry survey, self-reported projects); support line is our arithmetic: £13m ÷ 3p/kWh.</p>
</section>

<section aria-labelledby="h-sup">
<h2 id="h-sup">What £13 million a year covers</h2>
<p class="sub">The consultation proposes a pence-per-kWh scheme with volume and price caps, paid from leftover Renewable Heat Incentive money. It gives no rate. Move the slider to see how far the budget goes.</p>
<div class="two">
 <div class="card">
  <label for="rate">Support rate: <span id="ratev">3.0</span>p per kWh</label>
  <input id="rate" type="range" min="1" max="8" step="0.5" value="3">
  <p style="margin:12px 0 4px">The budget covers <output id="o-gwh">433 GWh</output> a year,</p>
  <p style="margin:0 0 4px">which is <output id="o-pct">29%</output> of the operators' proposed 1.5 TWh.</p>
  <p style="margin:0">Supporting all 1.5 TWh at this rate would cost <output id="o-cost">£45m</output> a year.</p>
  <p class="cap">Arithmetic only: budget ÷ rate. No scheme, rate or eligibility rule has been decided.</p>
 </div>
 <div class="card">__SUPPORT__</div>
</div>
</section>

<section aria-labelledby="h-sites">
<h2 id="h-sites">Where gas can enter the grid</h2>
<div class="scroll"><table>
<tr><th>Site</th><th>Network</th><th>Status</th><th>Source</th></tr>
<tr><td>Granville Eco Park, Dungannon (Bio Capital). Food waste.</td><td>Evolve</td><td><span class="pill live">Injecting</span> since 16 Nov 2023; first on the island</td><td>SGN/Evolve</td></tr>
<tr><td>United Renewables Ltd, Hannahstown Road, Lisburn</td><td>Phoenix</td><td><span class="pill">Licensed area</span> extended 26 Feb 2025</td><td>Utility Regulator</td></tr>
<tr><td>RGWP Ltd, Bowtown Road, Newtownards</td><td>Phoenix</td><td><span class="pill">Licensed area</span> extended 26 Feb 2025</td><td>Utility Regulator</td></tr>
<tr><td>Rea Hill Farm Ltd, Rea Hill Road, Newtownabbey</td><td>Phoenix</td><td><span class="pill">Licensed area</span> extended 26 Feb 2025</td><td>Utility Regulator</td></tr>
</table></div>
<p class="cap">"Licensed area" means the regulator has extended Phoenix's licence so that gas from the site can be carried. It does not mean the site is injecting; that was not confirmed from a primary source as at __ASAT__. On 31 March 2026 the Utility Regulator changed all gas conveyance licences so that renewable gas can enter at injection points.</p>
</section>

<section aria-labelledby="h-p">
<h2 id="h-p">The phosphorus surplus</h2>
<p class="sub">Kilograms of phosphorus per hectare a year that farms bring in and do not send out in milk, meat or crops. Three-year averages. Digestion does not change it: the phosphorus that goes into a digester comes out in the digestate.</p>
<div class="two">
 <div class="card">__PLINE__<p class="cap">Source: DAERA, Soil Nutrient Balances for NI Agriculture 1991–2024 (28 Sep 2026).</p></div>
 <div>
  <div class="tiles" style="margin-top:0">
   <div class="tile"><b>40%</b><span>of sampled fields are above the phosphorus target (Index 2+)</span></div>
   <div class="tile"><b>5.8</b><span>average pH on mineral soils; the target is 6.2</span></div>
   <div class="tile"><b>1,000 t</b><span>of phosphorus a year: what DAERA's £12m slurry programme aims to remove by Oct 2028</span></div>
  </div>
  <p class="cap">Soil figures: AFBI Soil Nutrient Health Scheme, over 536,000 fields sampled (as reported June 2026). See <a href="/terra-firma/the-living-skin/">Terra Firma: The Living Skin</a>. Before spreading or building, check for peat with the <a href="/tools/peat-checker.html">Peat Checker</a>.</p>
 </div>
</div>
</section>

<section aria-labelledby="h-nap">
<h2 id="h-nap">Where the Nutrients Action Programme stands</h2>
<p class="sub">The NAP sets the rules for spreading slurry, digestate and fertiliser. Regulations for 2027–2030 have been proposed by DAERA. They are not law.</p>
<ol class="steps">
 <li class="now"><span class="pill live">Awaited</span><div><b>Executive approval.</b> On 3 December the DAERA Minister asked the First Minister and deputy First Minister to approve the regulations under the Urgent Procedure by Monday 7 December 2026. On 6 December a DUP spokesperson said the proposals "require further clarification and work". No decision had been announced by DAERA or the Executive Office as at __ASAT__.</div></li>
 <li><span class="pill">Not started</span><div><b>Committee scrutiny.</b> If approved, the Assembly's Agriculture, Environment and Rural Affairs Committee has six weeks.</div></li>
 <li><span class="pill">Not started</span><div><b>Laid before the Assembly.</b></div></li>
 <li><span class="pill">In force</span><div><b>Today's rules.</b> The Nutrient Action Programme Regulations (NI) 2019 still apply. Under regulation 12, digestate cannot be spread without a nutrient analysis, and (with an exception for digestate made and used on the same holding) not above the crop's phosphorus need.</div></li>
</ol>
<p class="cap">Sources: press reports of the Minister's statement, 3 December 2026, and the Irish News, 6 December 2026 (secondary); DAERA and Executive Office news pages, checked 8 December 2026; legislation.gov.uk. Disclosure: Robert J. Park has contacted the First Minister and deputy First Minister to oppose the use of the Urgent Procedure for these regulations. This panel reports the position without comment.</p>
</section>

<section aria-labelledby="h-cmp">
<h2 id="h-cmp">Next door</h2>
<div class="scroll"><table>
<tr><th></th><th>Northern Ireland (proposed)</th><th>Great Britain</th><th>Ireland</th></tr>
<tr><th scope="row">Revenue support</th><td>Capped p/kWh scheme, about £13m a year</td><td>Green Gas Support Scheme: 15-year tariff funded by a levy on gas suppliers; 2026/27 allocation budget cap £124.9m; commissioning deadline 31 Mar 2030</td><td>Renewable Heat Obligation on suppliers (design awaited)</td></tr>
<tr><th scope="row">Capital grants</th><td>None proposed</td><td>None central</td><td>€200m to 2030</td></tr>
<tr><th scope="row">Connection costs</th><td>Share essential reinforcement across gas customers, with a cap; producer pays own connection</td><td>Up to £2m a connection from a capped allowance (£20m)</td><td>Producer pays 30%</td></tr>
<tr><th scope="row">Target</th><td>None in the consultation</td><td>None for the scheme</td><td>Up to 5.7 TWh a year by 2030</td></tr>
</table></div>
<p class="cap">GB and Ireland positions as set out in the DfE/DAERA consultation and by DESNZ and the Government of Ireland. The schemes differ in kind and are not like for like.</p>
</section>

<section aria-labelledby="h-dates">
<h2 id="h-dates">Dates</h2>
<div class="scroll"><table>
<tr><th>When</th><th>What</th><th>Status</th></tr>
<tr><td>Mon 7 Dec 2026</td><td>Date by which the Minister asked for NAP approval</td><td>Passed; no decision announced</td></tr>
<tr><td>5pm, Tue 15 Dec 2026</td><td>Biomethane Strategy and Policy Framework consultation closes</td><td>Fixed</td></tr>
<tr><td>2028</td><td>UK and EU emissions trading schemes intended to link; recognition of grid biomethane depends on an accounting system</td><td>Intended, not law</td></tr>
<tr><td>Oct 2028</td><td>DAERA slurry (SULS Phase 2) projects due to finish</td><td>Contracted</td></tr>
<tr><td>31 Mar 2030</td><td>GB Green Gas Support Scheme commissioning deadline</td><td>In force</td></tr>
</table></div>
</section>

<section aria-labelledby="h-next">
<h2 id="h-next">Use it</h2>
<div class="cta">
 <div><b>Got slurry?</b> Estimate the gas, the energy and the nutrients in it with the free Slurry to Gas calculator, then read the briefing.</div>
 <div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="/tools/slurry-to-gas.html">Open Slurry to Gas</a>{% if agri_live %}<a class="btn ghost" href="/blog/focus-on-agriculture-december-2026/">Focus on Agriculture, December</a>{% endif %}<a class="btn ghost" href="/contact/">Book a free first call</a></div>
</div>
</section>

<section aria-labelledby="h-src">
<h2 id="h-src">Sources</h2>
<ol class="src">__SOURCES__</ol>
</section>
</main>
<footer class="site-foot">Robert J. Park · Environment · Carbon · Public Affairs · Northern Ireland. Figures as at __ASAT__; see {% if agri_live %}<a href="/blog/focus-on-agriculture-december-2026/">Focus on Agriculture, December 2026</a>{% else %}Focus on Agriculture, December 2026 (published 10 December){% endif %} for the commentary. AI was used as an assistive tool to help research, draft and lay out this document from the consultant's research, knowledge and questioning; figures were checked against the official sources listed. <a href="/contact/">Contact</a> · <a href="/privacy/">Privacy</a></footer>
</div>
<script>
(function(){
  var B=13e6,T=1500,r=document.getElementById('rate');
  function f(n){return Math.round(n).toLocaleString('en-GB')}
  function upd(){var p=+r.value,g=B/(p/100)/1e6;
    document.getElementById('ratev').textContent=p.toFixed(1);
    document.getElementById('o-gwh').textContent=f(g)+' GWh';
    document.getElementById('o-pct').textContent=Math.round(100*g/T)+'%';
    document.getElementById('o-cost').textContent='£'+f(T*1e6*p/100/1e6)+'m';}
  r.addEventListener('input',upd);upd();
  var close=new Date('2026-12-15T17:00:00Z'),ms=close-new Date(),d=Math.floor(ms/864e5);
  if(ms>0){document.getElementById('cd').textContent=d<1?'Today':d+(d===1?' day':' days');document.getElementById('cdl').textContent='until the consultation closes at 5pm on Tuesday 15 December 2026';}
  else{document.getElementById('cd').textContent='Closed';document.getElementById('cdl').textContent='The consultation closed at 5pm on 15 December 2026';}
})();
</script>
</body>
</html>
'''
out = (PAGE.replace('__ASAT__', AS_AT).replace('__STACK__', STACK).replace('__SUPPORT__', SUPPORT).replace('__PLINE__', line(NUT))
       .replace('__SOURCES__', ''.join(f'<li><a href="{e(u)}">{e(t)}</a></li>' for t, u in SOURCES)))
assert '__' not in re.sub(r'<script>.*?</script>', '', out, flags=re.S)
assert '{{' not in out
(ROOT / 'tools/dashboards/ni-biomethane-nutrients.html').write_text(out)
print('written', len(out))
