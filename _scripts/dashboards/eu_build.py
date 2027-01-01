"""EU law and the Windsor Framework dashboard. Usage: python3 eu_build.py <repo_root>"""
import sys, os, re, html
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build.py'), encoding='utf-8').read()
exec(src[:src.index('\nD = {}')])  # helpers and CSS only

AS_AT = '1 January 2027'
NIA = 'https://www.niassembly.gov.uk/assembly-business/brexit-and-beyond/eu-law-scrutiny-tracker/'

def cell(c):
    if isinstance(c, tuple):
        t, u = c
        return f'<a href="{esc(u)}" rel="noopener">{esc(t)}</a>'
    return esc(c)

def plain(c): return c[0] if isinstance(c, tuple) else c

def ltable(cols, rows, tag_col=None):
    th = ''.join(f'<th scope="col">{esc(c)}</th>' for c in cols)
    trs = []
    for r in rows:
        tds = []
        for i, c in enumerate(r):
            v = cell(c)
            if i == tag_col:
                t = plain(c); m = re.match(r'(Yes|Partly|No|Possibly|Likely)[:,]?\s*(.*)', t)
                word, rest = (m.group(1), m.group(2)) if m else (t, '')
                cls = {'Yes': 'k-yes', 'Partly': 'k-part', 'No': 'k-no'}.get(word, '')
                v = f'<span class="k-pill {cls}">{esc(word)}</span>' + (f'<br><span class="k-sub">{esc(rest[0].upper() + rest[1:])}</span>' if rest else '')
            tds.append(f'<td>{v}</td>')
        trs.append('<tr>' + ''.join(tds) + '</tr>')
    return f'<div class="k-tablebox"><table class="k-table"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'

def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

def timeline_svg(events, as_at):
    import datetime as _dt
    d0 = _dt.datetime.strptime(as_at, '%d %B %Y'); ds = [(_dt.datetime.strptime(d, '%d %b %Y'), j, t) for d, j, t in events]
    d1 = max(x[0] for x in ds); span = (d1 - d0).days + 20
    W, H, L, R = 1200, 150, 40, 40
    X = lambda d: L + (d - d0).days / span * (W - L - R)
    col = {'NI': '#A61C1C', 'GB': '#1A1A1A', 'UK': '#555555', 'UK–EU': '#14806C'}
    o = [f'<svg class="k-tl" viewBox="0 0 {W} {H}" role="img" aria-label="Timeline of {len(events)} dates from {as_at} to {d1.strftime("%B %Y")}">']
    o.append(f'<line x1="{L}" y1="78" x2="{W-R}" y2="78" stroke="#D9A0A0" stroke-width="2"/>')
    m = _dt.datetime(d0.year, d0.month, 1)
    while m <= d1:
        if m >= d0:
            x = X(m); o.append(f'<line x1="{x:.0f}" y1="72" x2="{x:.0f}" y2="84" stroke="#B9B4B0"/><text x="{x:.0f}" y="100" font-size="12" fill="#6B6B6B" text-anchor="middle">{m.strftime("%b")}{" " + m.strftime("%Y") if m.month == 1 else ""}</text>')
        m = _dt.datetime(m.year + (m.month == 12), 1 if m.month == 12 else m.month + 1, 1)
    for i, (d, j, t) in enumerate(ds):
        x = X(d); c = col.get(j, '#1A1A1A'); up = i % 2 == 0; y = 40 if up else 128
        o.append(f'<line x1="{x:.0f}" y1="78" x2="{x:.0f}" y2="{y + (8 if up else -14)}" stroke="{c}" stroke-width="1"/>')
        o.append(f'<circle cx="{x:.0f}" cy="78" r="6" fill="{c}"><title>{esc(d.strftime("%-d %b %Y"))}: {esc(t)}</title></circle>')
        o.append(f'<text x="{x:.0f}" y="{y}" font-size="13" font-weight="600" fill="{c}" text-anchor="middle">{d.strftime("%-d %b")}</text>')
    o.append(f'<text x="{L}" y="18" font-size="12" fill="#6B6B6B">Red: applies in NI · Green: UK–EU · Black: GB or UK-wide. Hover a dot for the event; the list below has them all.</text></svg>')
    return ''.join(o)

FILTER_JS = """<script>document.querySelectorAll('[data-filter]').forEach(function(i){var t=document.getElementById(i.getAttribute('data-filter'));var n=t.closest('section').querySelector('.k-count');i.addEventListener('input',function(){var q=i.value.toLowerCase();var k=0;t.querySelectorAll('tbody tr').forEach(function(r){var s=r.textContent.toLowerCase().indexOf(q)>-1;r.style.display=s?'':'none';if(s)k++});if(n)n.textContent=q?k+' of '+t.querySelectorAll('tbody tr').length+' rows':''})});</script>"""

def lcard(title, note, body, cols, rows, fname, srcnote):
    csvh = csv_href(cols, [[plain(c) for c in r] for r in rows])
    sid = slug(title); tid = 't-' + sid
    body = body.replace('<table class="k-table">', f'<table class="k-table" id="{tid}">', 1)
    filt = (f'<div class="k-filter"><label for="f-{sid}">Filter</label><input id="f-{sid}" type="search" data-filter="{tid}" placeholder="Type a word: packaging, timber, 2027…" autocomplete="off"><span class="k-count" aria-live="polite"></span></div>')
    return (f'<section class="k-card k-wide" id="{sid}" aria-label="{esc(title)}"><h3>{esc(title)}<a class="k-anchor" href="#{sid}" aria-label="Link to this section">#</a></h3><p class="k-note">{note}</p>{filt}{body}'
            f'<div class="k-actions"><a download="{fname}.csv" href="{csvh}">Download CSV</a></div><p class="k-src">{srcnote}</p></section>')

# 1. EU law that applies in NI -------------------------------------------------
APPLIES = [
 (('Deforestation Regulation (EU) 2023/1115 (EUDR)', NIA + 'reg20252650/'), 'Forest-risk goods: cattle, cocoa, coffee, palm oil, rubber, soya, wood', 'Food and drink processors; timber, furniture and paper; printers; anyone importing cattle, cocoa, coffee, palm oil, rubber, soya or wood', 'Yes', 'Large and medium firms 30 Dec 2026; micro and small 30 Jun 2027, except wood products already under the EU Timber Regulation (30 Dec 2026). Products added by the delegated act of 13 Jul 2026, including soap and other hygiene products, soluble coffee and frozen cattle tongues: all firms from 30 Dec 2027', 'Amendments 2024/3234 and 2025/2650: no inquiry; no Brake'),
 (('Machinery Regulation (EU) 2023/1230', 'https://commonsbusiness.parliament.uk/Document/106373/Pdf'), 'Machinery', 'Machinery makers, importers and dealers; agricultural and construction equipment', 'Yes', 'Applies 20 Jan 2027, replacing Directive 2006/42', 'Amending act 2026/1744: inquiry report 27 Aug 2026'),
 (('Batteries Regulation (EU) 2023/1542', 'https://www.gov.uk/guidance/eu-batteries-regulations-in-northern-ireland'), 'Batteries', 'Battery and e-bike sellers; electronics; vehicle dealers; waste operators', 'Yes', 'Labels 18 Aug 2026; QR code, passport and removability 18 Feb 2027; due diligence 18 Aug 2027', 'Amendment 2025/1561: no inquiry'),
 (('Packaging and Packaging Waste Regulation (EU) 2025/40 (PPWR)', 'https://www.daera-ni.gov.uk/articles/packaging-and-packaging-waste'), 'Packaging', 'Every business that packs goods for the NI market; food and drink; retail', 'Partly: design, recyclability, labelling, substances and single-use restrictions. Not producer responsibility, deposit return, reuse or recycling targets', 'Applies 12 Aug 2026, phased to 2030 and 2040', 'No inquiry (30 Jan 2025); no Brake'),
 (('CLP revision (EU) 2024/2865', NIA + 'regulation-eu-20252439/'), 'Chemical classification and labelling', 'Chemical makers, formulators, distributors; cleaning products; paints; agri-supplies', 'Yes', 'New label format, advertising and online-sales rules postponed to 1 Jan 2028 by 2025/2439', 'First Stormont Brake case: notified 20 Dec 2024, not applied 20 Jan 2025'),
 (('Construction Products Regulation (EU) 2024/3110', NIA + 'regulation-eu-20243110/'), 'Construction products', 'Builders merchants, manufacturers of construction products, contractors', 'Yes', 'Applies from 8 Jan 2026, alongside 305/2011 until 2040', 'Inquiry report 23 Jan 2025; no Brake'),
 (('Waste Shipments Regulation (EU) 2024/1157', NIA + 'regulation-eu-20241157/'), 'Waste', 'Waste and recycling operators; exporters of plastic, metal and paper waste', 'Yes', 'Most rules from 21 May 2026; plastic waste exports to non-OECD countries banned from 21 Nov 2026', 'Inquiry report 6 Jun 2024'),
 (('F-gas Regulation (EU) 2024/573', NIA + 'regulation-eu-2024573/'), 'F-gases', 'Refrigeration, air-conditioning and heat-pump installers; cold chain; supermarkets', 'Yes', 'In force since 11 Mar 2024; product bans and quota cuts phased in to 2050', 'Notified late; no inquiry decision; no Brake'),
 (('Ecodesign for Sustainable Products Regulation (EU) 2024/1781', NIA + 'regulation-eu-20241781/'), 'Ecodesign', 'Makers and importers of energy-related and consumer products; textiles', 'Yes', 'In force 18 Jul 2024; product rules follow by delegated act', 'No inquiry (11 Jul 2024)'),
 (('General Product Safety Regulation (EU) 2023/988', 'https://www.gov.uk/government/publications/eu-regulation-2023988-on-general-product-safety/eu-regulation-on-general-product-safety-2023988'), 'Consumer product safety', 'Every consumer-product seller and online marketplace supplying NI', 'Yes', 'Since 13 Dec 2024', '—'),
 (('Product Liability Directive (EU) 2024/2853', NIA + 'directive-eu-20242853/'), 'Product liability', 'Manufacturers, importers and online sellers; software and AI products', 'Yes', 'Transposition due 9 Dec 2026', 'Inquiry report 19 Dec 2024'),
 (('Toy Safety Regulation (EU) 2025/2509', NIA + 'reg20252509/'), 'Toys', 'Toy makers, importers and retailers', 'Yes', 'Applies from 1 Aug 2030', 'Inquiry report 22 Jan 2026; Brake window closed 29 Jan 2026 with no notification'),
 (('Detergents and Surfactants Regulation (EU) 2026/405', NIA + 'reg2026405'), 'Chemical products', 'Cleaning-product makers and distributors', 'Yes', 'Adopted 11 Feb 2026', 'Inquiry report 26 Mar 2026'),
 (('Vehicle circularity and end-of-life vehicles (EU) 2026/1738', NIA + 'reg20261738/'), 'Circular economy', 'Vehicle makers, dealers, dismantlers and parts recyclers', 'Yes', 'Adopted 8 Jul 2026', 'Inquiry report 27 Aug 2026'),
 (('Farmers in the food supply chain (EU) 2026/1739', NIA + 'reg20261739/'), 'Agri-food', 'Farmers, processors and retailers in the food supply chain', 'Yes', 'Adopted 8 Jul 2026', 'Inquiry report 27 Aug 2026'),
 (('Union Customs Code recast (EU) 2026/2108', NIA + 'reg20262108/'), 'Customs', 'Every business moving goods into NI from GB or outside the EU; parcel carriers', 'Yes', 'Adopted 16 Sep 2026', 'Inquiry report 22 Oct 2026 found no significant impact on everyday life in NI. Stormont Brake notified by 34 MLAs on 5 Nov 2026; the Secretary of State did not accept the notification (letter published 18 Nov 2026), so the Brake was not applied'),
 (('REACH (EC) 1907/2006', 'https://www.hse.gov.uk/reach/northern-ireland.htm'), 'Chemicals', 'Chemical makers, importers and downstream users', 'Yes: EU REACH in NI, UK REACH in GB', 'Ongoing. To watch: a much wider EU restriction on PFAS. The European Chemicals Agency\'s socio-economic committee adopted its final opinion in November 2026, as reported by the European Compliance Academy (not yet checked on the agency\'s own site). The Commission would propose the restriction next; once adopted it would apply in NI, not in GB', 'Defence amendments (EU) 2026/2382: inquiry report 10 Dec 2026'),
 (('EU Emissions Trading System, Directive 2003/87/EC', 'https://www.daera-ni.gov.uk/articles/emissions-trading-schemes'), 'Carbon pricing', 'Electricity generators in NI', 'Partly: NI electricity generators only. Other NI sites are in the UK ETS', 'Since 1 Jan 2021', '—'),
 (('Single Electricity Market rules (Windsor Framework Article 9 and Annex 4)', 'https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:12020W/TXT'), 'Wholesale electricity', 'Generators, suppliers and large energy users on the all-island market', 'Partly: the all-island wholesale market', 'Ongoing', '—'),
]
NOT_NI = [
 (('EU Carbon Border Adjustment Mechanism (EU) 2023/956', 'https://taxation-customs.ec.europa.eu/document/download/013fa763-5dce-4726-a204-69fec04d5ce2_en?filename=CBAM_Questions+and+Answers.pdf'), 'No', 'Not in Annex 2 of the Windsor Framework. The European Commission\'s CBAM Q&A (15 Oct 2026, Q7.12): "CBAM is not listed in Annex 2 of the Windsor Framework… Therefore, CBAM does not apply to and in the United Kingdom in respect of Northern Ireland." It could be added only by a UK–EU Joint Committee decision under Article 13(4). The UK CBAM covers NI from 1 Jan 2027'),
 ('Corporate Sustainability Reporting Directive (EU) 2022/2464', 'No', 'Not in the Windsor Framework annexes. NI firms are caught only through EU subsidiaries or EU turnover'),
 ('Corporate Sustainability Due Diligence Directive (EU) 2024/1760', 'No', 'Not in the annexes. Reaches NI firms through EU customers'),
 ('Nature Restoration Regulation (EU) 2024/1991', 'No', 'Not in the annexes'),
 (('Water Framework and Habitats Directives', 'https://nihrc.org/publication/detail/nihrc-briefing-on-the-environment-human-rights-and-the-windsor-framework-independent-research-report'), 'No', 'Not in the annexes. NI keeps its own regulations; the NI Human Rights Commission argues Article 2 protects some pre-2021 standards'),
]

# 2. Stormont Brake and new acts -------------------------------------------------
BRAKE = [
 ('16 May 2024', ('Joint Committee Decision 2/2024 adds the organic pet food rules (EU) 2023/2419', 'https://www.gov.uk/government/publications/decision-no-22024-of-joint-committee-established-by-the-agreement-on-the-withdrawal-of-the-uk-from-the-eu-adding-a-newly-adopted-union-act-to-annex'), 'Article 13(4) addition'),
 ('20 Dec 2024', ('Stormont Brake notified on the CLP revision (EU) 2024/2865 by 35 MLAs', 'https://www.niassembly.gov.uk/globalassets/documents/speaker/correspondence/sp279_24-lt-to-sos-written-notification-of-stormont-brake.pdf'), 'First use'),
 ('20 Jan 2025', ('Secretary of State declines to apply the Brake: "significant impact" test not met', 'https://www.gov.uk/government/publications/letter-from-the-secretary-of-state-for-northern-ireland-regarding-stormont-brake-decision'), 'Act applies in NI'),
 ('29 Apr 2025', ('Decisions 1–3/2025 add craft geographical indications, parts of the Critical Raw Materials Act, and Ukraine and Moldova trade measures', 'https://assets.publishing.service.gov.uk/media/68920827486754ec2887847a/TS_33.2025_Joint_Committee_Decisions_Withdrawal_Europe.pdf'), 'Article 13(4) additions. The Assembly did not pass a motion on the craft GI act; the UK went ahead'),
 ('4 Sep 2025', ('Lord Murphy\'s independent review of the Windsor Framework published', 'https://assets.publishing.service.gov.uk/media/68b59ad53f3e5483efdba87d/Independent_Review_of_the_Windsor_Framework_by_the_Rt_Hon_Lord_Murphy.pdf'), 'Government response 16 Dec 2025'),
 ('2 Feb 2026', ('Decision 1/2026 adds road-going non-road mobile machinery (EU) 2025/14', 'https://assets.publishing.service.gov.uk/media/69a86867487f0b64a680d4df/TS_10.2026_Decision_No_1.2026_Joint_Committee_Withdrawal_Agreement.pdf'), 'Article 13(4) addition'),
 ('18 Sep 2026', ('Draft decision to add the common chemicals data platform (EU) 2025/2455 sent to the Council', 'https://data.consilium.europa.eu/doc/document/ST-13391-2026-ADD-1/en/pdf'), 'Pending'),
 ('22 Oct 2026', ('Assembly scrutiny committee reports on the Union Customs Code recast, its 15th inquiry', 'https://www.niassembly.gov.uk/contentassets/4fb58dfebc9143458ea140296e39de52/nia-205-22-27-windsor-framework-democratic-scrutiny-committee.pdf'), 'Found no significant impact specific to everyday life in NI, so a Brake condition is not met. Brake window closed 5 Nov 2026'),
 ('4 Nov 2026', ('UK explanatory memorandum: UK intends to agree at the 10 Nov Joint Committee to apply the EU Forced Labour Regulation (EU) 2024/3015 in NI', 'https://assets.publishing.service.gov.uk/media/6aec60d7d548048bba0e7db3/2026-11-04_-_EU_EM_Regulation__EU__2024.3015.pdf'), 'Adopted 10 Nov 2026 as Joint Committee Decision 4/2026 (see below). Under the memorandum it applies in NI from 14 Dec 2027, Article 36 excluded'),
 ('5 Nov 2026', ('Stormont Brake notified on the Union Customs Code recast (EU) 2026/2108 by 34 MLAs (DUP, UUP, TUV and one independent)', 'https://www.niassembly.gov.uk/assembly-business/office-of-the-speaker/correspondence/letter-from-the-speaker-to-the-secretary-of-state-regarding-notification-under-part-3-of-schedule-6b-of-the-northern-ireland-act-1998-stormont-brake/'), 'Second use. Speaker said the notification conditions were met. Not applied: see 18 Nov 2026'),
 ('18 Nov 2026', ('Secretary of State declines to apply the Brake on the Union Customs Code recast: "significant impact" test not met', 'https://www.gov.uk/government/publications/letter-from-the-secretary-of-state-for-northern-ireland-regarding-stormont-brake-decision-2026'), 'Act applies in NI. The letter finds the procedural tests met and the act\'s scope significantly different in part, but says the notification gave no evidence of a significant impact on everyday life liable to persist. It also points to the 10 Nov parcel handling-fee declaration'),
 ('10 Nov 2026', ('Joint Committee adopts Decision 3/2026 (artificial intelligence) and Decision 4/2026 (forced labour), adding new EU acts to the Windsor Framework', 'https://www.gov.uk/government/news/joint-statement-on-the-withdrawal-agreement-joint-committee-10-november-2026'), 'Article 13(4) additions: the Forced Labour Regulation (EU) 2024/3015 and, from the UK\'s 4 Nov memoranda, limited provisions of the AI Act (EU) 2024/1689. A joint declaration treats the EU parcel handling fee like a customs duty, not charged on goods staying in the UK. The chemicals data platform decision was not among those adopted'),
 ('10 Dec 2026', ('Assembly scrutiny committee agrees inquiry reports on two defence-related EU acts, Regulation (EU) 2026/2382 (defence readiness, including defence exemptions in EU REACH, CLP and biocides rules) and Directive (EU) 2026/2383 (intra-EU transfers of defence products and defence procurement)', 'https://www.niassembly.gov.uk/assembly-business/brexit-beyond-newsletters/issue-235--14-december-2026/'), 'Found that each act differs significantly in part but would not have a significant impact on everyday life in NI liable to persist. The committee voted not to hold inquiries into the EU pharmaceutical package, (EU) 2026/2648 and 2026/2649. As reported by the Assembly\'s Brexit and Beyond newsletter, 14 Dec 2026'),
]

# 3. GB knock-on effects -----------------------------------------------------------
GB = [
 (('Product safety (GPSR)', 'https://www.gov.uk/government/publications/eu-regulation-2023988-on-general-product-safety/eu-regulation-on-general-product-safety-2023988'), 'Selling into NI', 'GB sellers into NI need a responsible person in NI or the EU on the product', 'Since 13 Dec 2024'),
 (('Deforestation (EUDR)', 'https://www.niassembly.gov.uk/assembly-business/brexit-beyond-newsletters/issue-220--29-june-2026/'), 'Selling into NI', 'GB firms moving cattle, soya, wood and other goods to NI must meet EUDR. Defra proposes a GB regime aligned with it', 'NI from 30 Dec 2026; GB proposal 23 Jun 2026'),
 (('Packaging (PPWR)', 'https://www.niassembly.gov.uk/assembly-business/brexit-beyond-newsletters/issue-221--01-september-2026/'), 'Selling into NI', 'Packaging sold in NI must meet EU design and labelling rules; GB has not decided whether to follow', 'NI from 12 Aug 2026'),
 (('UK Internal Market Scheme', 'https://www.economy-ni.gov.uk/articles/uk-internal-market-scheme'), 'Selling into NI', 'Authorised GB traders can declare goods "not at risk" of entering the EU and move them to NI with simplified information instead of a full customs declaration. Whether a shipment is at risk decides how much of this page applies to it', 'Since 30 Sep 2023'),
 (('"Not for EU" labels', 'https://www.gov.wales/written-statement-marking-retail-goods-regulations-2025'), 'GB follows the EU', 'Labels on food sent to NI shops. A reserve power (SI 2025/790) could extend them GB-wide product by product. The Food Standards Agency says the need for the labels will be removed for the vast majority of goods once the UK–EU agri-food agreement applies; keep labelling until then', 'Power made 1 Jul 2025; agreement aimed at 1 Mar 2028'),
 (('Plant health import rules', 'https://www.niassembly.gov.uk/assembly-business/brexit-beyond-newsletters/issue-222--07-september-2026/'), 'GB follows the EU', 'GB rules on tomatoes, peppers and ginger aligned with the EU so goods can still go to NI (SI 2026/458)', 'Debated 2 Sep 2026'),
 (('Chemical labelling (CLP)', 'https://consultations.hse.gov.uk/hse/chemicals-legislative-reform-proposals/results/responsereport-chemicalslegislativereformproposals.pdf'), 'GB follows the EU', 'HSE to change GB CLP so one label works UK-wide, in effect following EU changes', 'Response Feb 2026; law to follow'),
 (('Batteries', 'https://www.niassembly.gov.uk/assembly-business/brexit-beyond-newsletters/issue-224--21-september-2026/'), 'GB follows the EU', 'EU rules in NI; UK to consult on an aligned UK-wide regime', 'NI enforcement approved 15 Sep 2026'),
 (('Agri-food (SPS) agreement', 'https://commission.europa.eu/strategy-and-policy/relations-united-kingdom/eu-uk-trade-and-cooperation-agreement/eu-uk-summit-2026_en'), 'UK–EU agreement', 'GB would follow EU food and plant-health rules as they change, removing most GB-to-NI checks. GB product authorisations could be used in GB until 29 Feb 2028, and GB health and identification marks must change by 1 Mar 2028 (Food Standards Agency board paper, Dec 2026)', 'Negotiations concluded at the summit of 20 Nov 2026; aimed at 1 March 2028 (Joint Statement, paragraph 48). Draft texts published by the European Commission on 26 Nov 2026; they become final only on signature. The European Partnership Bill, introduced on 26 Nov 2026, would let the UK implement it by secondary legislation; it passed Commons second reading on 7 Dec 2026, and its committee stage (Committee of the whole House) has no date yet. Needs signature, ratification and legislation'),
 (('Emissions trading link', 'https://www.consilium.europa.eu/en/press/press-releases/2025/11/13/eu-uk-relations-council-greenlights-negotiations-on-agri-food-deal-and-linking-emissions-trading-systems/'), 'UK–EU agreement', 'Linking UK and EU ETS, with each side exempt from the other\'s CBAM. Negotiations concluded at the summit of 20 Nov 2026, aimed at 1 January 2028. HMRC published draft legislation on 23 Nov 2026 to exempt goods of EU, EEA and Swiss origin from UK CBAM; it is expected to become law after 1 January 2027 and apply back to that date; the EU exemption for UK goods is expected from 1 January 2028. Each needs its own legal act, so plan on UK CBAM applying until regulations are made', 'Aimed at 1 Jan 2028'),
 (('REACH', 'https://www.hse.gov.uk/reach/northern-ireland.htm'), 'Two regimes', 'EU REACH applies in NI, UK REACH in GB. A GB firm cannot hold an EU REACH registration itself: it needs an EU- or NI-based registrant or only representative', 'Ongoing'),
 (('F-gas', 'https://www.daera-ni.gov.uk/articles/fluorinated-greenhouse-gases'), 'Two regimes', 'GB and NI quotas diverge; GB suppliers to NI must meet EU bans', 'Gap widens 1 Jan 2027'),
 (('Machinery and tumble dryers', 'https://commonsbusiness.parliament.uk/Document/106373/Pdf'), 'Two regimes', 'GB continues to recognise CE marking for machinery, so EU-compliant machinery can still be sold in GB. New GB ecodesign rules ban vented and convector tumble dryers from January 2027', 'NI applies the EU Machinery Regulation from 20 Jan 2027'),
 (('Electricity VAT', 'https://www.gov.uk/government/publications/temporary-zero-rate-of-vat-for-domestic-electricity-in-great-britain/temporary-zero-rate-of-vat-in-great-britain-for-domestic-electricity'), 'Two regimes', 'A temporary zero rate of VAT on GB household electricity does not apply in NI, where EU VAT rules on goods apply. The UK is funding NI households instead this winter', '1 Oct 2026 to 30 Jun 2027 (extended by Budget 2026, para 6.210)'),
 (('Parcel and low-value customs duty', 'https://www.niassembly.gov.uk/assembly-business/brexit-beyond-newsletters/issue-221--01-september-2026/'), 'Two regimes', 'A new EU customs duty on low-value parcels applies in NI, but GB-to-NI goods that are not at risk of entering the EU are exempt', 'From 1 Jul 2026'),
]

# 4. Open consultations --------------------------------------------------------------
HYS = 'https://ec.europa.eu/info/law/better-regulation/have-your-say/initiatives/'
CONS = [
 ('6 Jan 2027', ('Exemptions from extended producer responsibility under the Urban Wastewater Treatment Directive: call for evidence', 'https://environment.ec.europa.eu/news/commission-seeks-views-urban-wastewater-epr-exemptions-2026-11-30_en'), 'European Commission', 'No', 'Decides which medicines and cosmetics producers can be exempt from paying for micropollutant removal. The directive is not in the Windsor Framework, but NI producers supplying Ireland or the EU may be affected'),
 ('11 Jan 2027', ('Environmental Footprint methods, 2026 update: call for evidence', 'https://environment.ec.europa.eu/news/commission-seeks-input-environmental-footprint-methods-2026-12-16_en'), 'European Commission', 'Possibly', 'Revises the Product and Organisation Environmental Footprint methods (Recommendation (EU) 2021/2279), which are guidance rather than law. A separate targeted consultation closes 12 Feb 2027. The Commission says the call for evidence may be extended in early January'),
 ('13 Jan 2027', ('Plastic packaging with bio-based feedstock', HYS + '19498-Plastic-packaging-containing-biobased-feedstock-EU-rules/public-consultation_en'), 'European Commission', 'Likely', 'Packaging product rules apply in NI'),
 ('14 Jan 2027', ('Guidelines on single-use packaging restrictions that apply from 2030: call for evidence', 'https://environment.ec.europa.eu/news/eu-seeks-evidence-2030-single-use-packaging-restrictions-2026-12-18_en'), 'European Commission', 'Yes', 'Covers the PPWR Annex V bans (single-use plastic grouped packaging, fresh produce under 1.5 kg, condiment and toiletry portions, very lightweight carrier bags). PPWR single-use restrictions apply in NI. The Commission says the deadline will be extended once all language versions are out in early January'),
 ('20 Jan 2027', ('UK CBAM: adding refinery products', 'https://www.gov.uk/government/consultations/carbon-border-adjustment-mechanism-cbam-a-consultation-on-sectoral-scope-expansion-to-include-refinery-products'), 'UK: HM Treasury and HMRC', 'No', 'UK law, not the Windsor Framework. NI has no refinery, so all its fuels are imported, much of them from Ireland'),
 ('27 Jan 2027', ('European Heatwave Plan: call for evidence', 'https://environment.ec.europa.eu/news/commission-seeks-feedback-prepare-european-heatwave-plan-2026-12-22_en'), 'European Commission', 'No', 'Non-legislative plan on heatwave warnings and preparedness, due for adoption in spring 2027. Climate adaptation and public health are not in the Windsor Framework'),
 ('9 Feb 2027', ('Ecodesign requirements on product repairability: call for evidence and consultation', 'https://environment.ec.europa.eu/news/commission-launches-consultation-easier-product-repairs-2026-11-03_en'), 'European Commission', 'Yes', 'Ecodesign for Sustainable Products Regulation applies in NI'),
]

# 5. Coming up -------------------------------------------------------------------------
NEXT = [  # date, jurisdiction, what
 ('20 Jan 2027', 'NI', 'EU Machinery Regulation applies'),
 ('18 Feb 2027', 'NI', 'Battery passport, QR code and removability rules'),
 ('30 Jun 2027', 'GB', 'Temporary zero rate of VAT on household electricity ends (extended from 31 March by Budget 2026)'),
 ('30 Jun 2027', 'NI', 'EU deforestation rules apply to micro and small firms'),
 ('14 Dec 2027', 'NI', 'EU Forced Labour Regulation applies (Joint Committee Decision 4/2026)'),
 ('30 Dec 2027', 'NI', 'EU deforestation rules apply to products added in July 2026, such as soap and soluble coffee, for all firms'),
 ('1 Jan 2028', 'NI', 'New CLP label format, advertising and online-sales rules apply'),
]

CHANGES = [  # newest first: date, what changed
 ('1 Jan 2027', 'Reviewed changes: How to read this page now says Lithuania holds the Council Presidency from 1 January to 30 June 2027, after Ireland.'),
 ('1 Jan 2027', 'Weekly check. No consultation on the list has closed. Removed two passed dates from Coming up (EU deforestation rules for large and medium firms, 30 December 2026; UK CBAM start, 1 January 2027). The countdown tiles now count down to the EU Machinery Regulation (20 January 2027), the battery passport rules (18 February 2027) and the deforestation rules for micro and small firms (30 June 2027). "As at" date updated.'),
 ('25 Dec 2026', 'Changes from the December quarterly review: added the later deforestation-rule products (30 December 2027) to the law table and Coming up; what the agri-food agreement would mean for "Not for EU" labels, GB authorisations and health marks; and the proposed EU-wide PFAS restriction as an item to watch in the REACH row.'),
 ('25 Dec 2026', 'Reviewed changes: added the Assembly scrutiny committee\'s 10 December reports on two defence-related EU acts (2026/2382 and 2026/2383) to the Brake table, and updated the consultations note to match. Added three European Commission calls for evidence: Environmental Footprint methods (closes 11 January 2027), guidelines on the 2030 single-use packaging restrictions (closes 14 January 2027) and the European Heatwave Plan (closes 27 January 2027).'),
 ('25 Dec 2026', 'Weekly check. No consultation on the list closed this week and no date in Coming up has passed, so both and the countdown tiles are unchanged. "As at" date updated.'),
 ('18 Dec 2026', 'Weekly check. Removed two consultations that closed this week: the European Commission consultation on minimum performance standards for data centres (14 December) and Uisce Éireann\'s National Wastewater and Drainage Plan (17 December). No date in Coming up has passed, so it and the countdown tiles are unchanged. "As at" date updated.'),
 ('11 Dec 2026', 'Reviewed changes: agri-food row now says the European Partnership Bill passed its Commons second reading on 7 December; its committee stage has no date yet.'),
 ('11 Dec 2026', 'Weekly check. Removed the CRU consultation on the Gas Networks Ireland Network Development Plan, which closed on 9 December. Removed three passed dates from Coming up (European Partnership Bill second reading, 7 December; Product Liability Directive transposition date, 9 December; Environment Council, 11 December). The Product Liability Directive tile now counts down to the EU Machinery Regulation, 20 January 2027. "As at" date updated.'),
 ('4 Dec 2026', 'Reviewed changes: agri-food row now links to the European Commission\'s draft agreement texts (26 November) and mentions the European Partnership Bill; emissions trading row now says HMRC has published draft legislation for the UK CBAM exemption for EU, EEA and Swiss-origin goods, to apply back to 1 January 2027 once law. Added the Bill\'s Commons second reading (7 December) to Coming up, and the European Commission call for evidence on urban wastewater producer-responsibility exemptions (closes 6 January 2027).'),
 ('4 Dec 2026', 'Weekly check. No consultation on the list closed this week and no date in Coming up has passed, so both are unchanged. "As at" date updated.'),
 ('27 Nov 2026', 'Weekly check. Removed the European Commission call for evidence on a new EU hydrogen strategy, which closed on 23 November. Removed two passed dates from Coming up (UK–EU summit, 20 November; plastic waste export ban, 21 November). The summit tile now counts down to the Product Liability Directive date, 9 December. "As at" date updated.'),
 ('21 Nov 2026', 'Updated for the UK–EU summit of 20 November 2026: the agri-food and emissions trading rows, the summit tile and the timeline now give the outcome. Neither agreement is law yet.'),
 ('20 Nov 2026', 'Reviewed changes: the Secretary of State did not accept the Stormont Brake notification on the Union Customs Code recast (letter published 18 November), so the Brake was not applied (Brake table, law row and glossary updated). Consultations note now mentions the Assembly scrutiny committee\'s calls for views on two defence-related EU acts.'),
 ('20 Nov 2026', 'Weekly check. Removed three consultations that closed on 16, 19 and 20 November (European Commission battery passport access rights; CRU electricity network tariff structure review, phase 1; CRU draft Transmission Development Plan 2026–2035). "As at" date updated.'),
 ('18 Nov 2026', 'Correction: the GB zero rate of VAT on household electricity now ends on 30 June 2027, not 31 March, after Budget 2026 (para 6.210) extended it to 1 July 2027.'),
 ('13 Nov 2026', 'Review corrections of 11 November merged with this week\'s check. HMRC\'s request for feedback on its CBAM monitoring, reporting and verification guidance closes today, 13 November, so it is not in the open list; the refinery products consultation (closes 20 Jan 2027) is.'),
 ('13 Nov 2026', 'Reviewed changes: added the 10 November Joint Committee, which adopted decisions adding the EU Forced Labour Regulation and limited AI Act provisions to the Windsor Framework and agreed a declaration on parcel handling fees. Forced labour row updated from pending to adopted; its NI start date, 14 December 2027, added to Coming up. Added the European Commission consultation on ecodesign repairability requirements (closes 9 Feb 2027).'),
 ('13 Nov 2026', 'Weekly check. Removed three European Commission consultations that closed on 10 and 11 November or close today, 13 November (gas transmission capacity network code, animal disease contingency plans, nitrates RENURE for liquid digestates). Removed the passed 10 November Joint Committee meeting from Coming up. "As at" date updated.'),
 ('11 Nov 2026', 'Review corrections. CBAM row now quotes the European Commission\'s CBAM Q&A (Q7.12) and says how CBAM could be added in NI (Article 13(4)). Agri-food and emissions trading rows filed under a new "UK–EU agreement" kind; the emissions trading row says what a summit agreement would and would not change. Summit tile and Coming up list electricity alongside SPS and emissions trading; added the 11 December Environment Council. Added the Council Presidency to How to read this page. Added two UK CBAM consultations (HMRC guidance feedback, closes 13 Nov; refinery products, closes 20 Jan 2027). Removed the 10 November Joint Committee meeting from Coming up (outcome to be added once published) and a gas network code consultation that closed on 10 November. Chemical labelling row no longer says it is the only Brake case.'),
 ('6 Nov 2026', 'Reviewed changes: Stormont Brake notified on 5 November on the Union Customs Code recast, its second use (Brake table, law row and glossary updated; Secretary of State\'s decision awaited). Added the UK\'s stated intention to agree to apply the EU Forced Labour Regulation in NI, and the 10 November Joint Committee meeting to Coming up. Updated the agri-food and emissions trading rows with the state of the draft agreements before the 20 November summit. Added the CRU consultation on the Gas Networks Ireland Network Development Plan (closes 9 Dec).'),
 ('6 Nov 2026', 'Weekly check. Removed three European Commission consultations that closed on 3 and 4 November or close today, 6 November (EU ETS and Market Stability Reserve review, VAT and the circular economy, methane reporting templates). Removed the passed 5 November Brake deadline from Coming up; its countdown tile now counts down to UK CBAM on 1 January 2027. "As at" date updated.'),
 ('30 Oct 2026', 'Reviewed changes: Union Customs Code recast rows now give the scrutiny committee\'s finding (no significant impact on everyday life in NI) and link to its report. Added two consultations: the European Commission call for evidence on a new EU hydrogen strategy (closes 23 Nov) and Uisce Éireann\'s National Wastewater and Drainage Plan (closes 17 Dec).'),
 ('30 Oct 2026', 'Weekly check. Removed seven consultations that closed between 26 and 30 October (five European Commission, two Irish Government). Countdown tiles and the "as at" date updated. No other changes published this week.'),
 ('25 Oct 2026', 'Published. Same evening: nine corrections after an independent fact-check (Customs Code Brake window to 5 Nov; plastic-waste export ban 21 Nov; EUDR wood-product date; VAT cut is temporary; REACH, machinery and single electricity market rows reworded; two weak sources replaced; one unverified consultation removed). Added: who each law affects, the kind of each GB effect, the UK Internal Market Scheme, parcel duty, the Murphy review, a glossary, filters and this log.'),
]
GLOSSARY = [
 ('Windsor Framework', 'The 2023 UK–EU agreement that replaced the Northern Ireland Protocol. Its annexes list the EU laws on goods, customs, VAT on goods, animal and plant health, state aid and the electricity market that apply in NI.'),
 ('Dynamic alignment (Article 13(3))', 'When the EU amends or replaces a listed law, the new version applies in NI automatically, unless the Stormont Brake is used.'),
 ('New EU acts (Article 13(4))', 'An EU law that is new, not a replacement, applies in NI only if the UK and EU add it by a Joint Committee decision, normally after the Assembly passes an applicability motion.'),
 ('Stormont Brake', 'Thirty MLAs from at least two parties can notify the UK Government that an amended or replacement EU law should not apply in NI. It must be a last resort, and the change must be significantly different and affect everyday life. The Secretary of State decides. Used on chemical labelling in December 2024 and on the Union Customs Code recast in November 2026; not applied either time.'),
 ('Council Presidency', 'Lithuania holds the Presidency of the Council of the EU from 1 January to 30 June 2027, taking over from Ireland, so it chairs member states\' work on EU laws in that period. The European Commission negotiates the UK–EU emissions trading link for the EU.'),
 ('Democratic Scrutiny Committee', 'The Assembly committee that examines each amending or replacement EU act and can hold an inquiry. Its reports and the Brake deadlines are on the Assembly\'s EU law scrutiny tracker.'),
 ('UK Internal Market Scheme and "not at risk" goods', 'Authorised traders moving goods from GB to NI that will not enter the EU use simplified information instead of a customs declaration. Whether goods are "at risk" decides how much EU customs law bites on a shipment.'),
 ('NI Retail Movement Scheme', 'The simplified route for prepacked food and drink moving from GB to NI shops and caterers. Goods carry "Not for EU" labels.'),
]

EXTRA = """
.k-pill.k-yes{border-color:var(--color-ok);color:var(--color-ok)} .k-pill.k-part{border-color:#B7791F;color:#8A5A12}
.k-pill.k-no{border-color:var(--color-fg-muted)} .k-tablebox{max-height:none;overflow-x:auto} .k-table td{vertical-align:top}
.k-time{list-style:none;margin:0;padding:0} .k-time li{display:grid;grid-template-columns:7.5em 1fr;gap:12px;padding:8px 0;border-top:1px solid var(--color-border-line)}
.k-time li:first-child{border-top:0} .k-time b{color:var(--color-accent,#A61C1C)}
.k-filter{display:flex;gap:8px;align-items:center;margin:0 0 10px;font-size:14px} .k-filter input{flex:1;max-width:360px;padding:6px 10px;border:1px solid var(--color-border-line);border-radius:6px;font:inherit;background:var(--color-bg,#fff);color:inherit}
.k-anchor{font-size:12px;color:var(--color-fg-muted);text-decoration:none;margin-left:8px} .k-card h3:hover .k-anchor{color:var(--color-accent,#A61C1C)}
.k-tl{width:100%;height:auto;display:block;margin:6px 0 2px} .k-juris{display:inline-block;min-width:3.4em;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--color-fg-muted);margin-right:8px}
.k-glos dt{font-weight:600;margin-top:10px} .k-glos dd{margin:2px 0 0}
.k-log li{margin:0 0 6px}
.k-cta{background:var(--color-accent,#A61C1C);color:#fff;border-radius:8px;padding:18px 22px} .k-cta a{color:#fff;font-weight:600} .k-cta p{margin:0 0 6px}
@media print{.site-top nav,.k-filter,.k-actions,.k-anchor,.k-cta{display:none!important}.k-card{break-inside:avoid;border:1px solid #ccc}.k-tablebox{overflow:visible}body{font-size:11px}}
"""

def page_eu(tiles, cards):
    url = 'https://robertjpark.co.uk/tools/dashboards/eu-law-windsor-framework.html'
    title = 'EU law and the Windsor Framework dashboard'
    desc = 'Which EU laws apply in Northern Ireland under the Windsor Framework, Stormont Brake cases, effects on Great Britain, and open Irish and European Commission consultations.'
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://robertjpark.co.uk/assets/og-image.jpg">
<link rel="icon" type="image/svg+xml" href="/assets/tools-mark.svg">
<link rel="stylesheet" href="/assets/fonts/fonts.css">
<style>{HEAD_CSS}</style>
<style>{K_CSS}{EXTRA_CSS}{EXTRA}</style>
</head>
<body>
<header class="site-top">
  <a class="brand" href="/" aria-label="Robert J. Park home"><picture style="display:flex"><source srcset="/assets/tools-mark-reverse.svg" media="(prefers-color-scheme: dark)"><img src="/assets/tools-mark.svg" alt="" width="30" height="30"></picture>Robert J. <b>Park</b> · Dashboards</a>
  <nav aria-label="Main"><a href="/">Home</a><a href="/services/">Services</a><a href="/tools/">Tools</a><a href="/dashboards/">Dashboards</a><a href="/blog/">Blog</a><a href="/contact/">Contact</a></nav>
</header>
<main id="dash-root">
<div class="k-wrap">
<header class="k-head"><h1>EU law and the Windsor Framework</h1>
<p>Which EU laws apply in Northern Ireland, where the Stormont Brake has been tried, how NI rules reach businesses in Great Britain, and which Irish and European Commission consultations are open. As at {AS_AT}. Short of time? <a href="/tools/which-eu-rules-apply.html">Answer three questions</a> to see only the rules that apply to you.</p></header>
<div class="k-tiles">{''.join(tiles)}</div>
<h2 class="k-h2">The tracker</h2>
<div class="k-grid">{''.join(cards)}</div>
<h2 class="k-h2">What changed</h2>
<section class="k-card" id="what-changed"><ul class="k-log">{''.join(f'<li><b>{esc(d)}:</b> {esc(t)}</li>' for d, t in CHANGES)}</ul><p class="k-note">Updated every Friday by 5pm. Each update is logged here.</p></section>
<h2 class="k-h2">How to read this page</h2>
<section class="k-card" id="glossary"><dl class="k-glos">{''.join(f'<dt>{esc(a)}</dt><dd>{esc(b)}</dd>' for a, b in GLOSSARY)}</dl><p class="k-src">Sources: <a href="https://www.niassembly.gov.uk/assembly-business/committees/2022-2027/windsor-framework-democratic-scrutiny-committee/useful-resources/the-stormont-brake/" rel="noopener">The Stormont Brake (NI Assembly)</a>; <a href="https://www.economy-ni.gov.uk/articles/uk-internal-market-scheme" rel="noopener">UK Internal Market Scheme (Department for the Economy)</a>; <a href="https://www.gov.uk/government/publications/retail-movement-scheme-how-the-scheme-will-work/retail-movement-scheme-how-the-scheme-will-work" rel="noopener">Retail Movement Scheme (GOV.UK)</a>; <a href="https://am.lrv.lt/en/news/lithuania-to-take-the-helm-of-the-council-of-the-eu-in-2027-what-environmental-policy-work-lies-ahead-2tZd" rel="noopener">Lithuanian Ministry of Environment on its Council Presidency</a>.</p></section>
<section class="k-cta"><p><strong>Caught between the two rulebooks?</strong></p><p>I help Northern Ireland businesses work out which rules apply to what they make and where it goes, respond to consultations, and build a compliance register from pages like this one. <a href="/contact/">Get in touch</a> or see <a href="/services/">what I do</a>.</p></section>
<h2 class="k-h2">About this page</h2>
<section class="k-card"><p class="k-note">A dated snapshot, checked on 1 January 2027 against the NI Assembly's EU law scrutiny tracker and Brexit and Beyond newsletters, GOV.UK, DAERA, the Council of the EU, the European Commission and gov.ie. "Not in the annexes" rows are my reading of the Windsor Framework annexes, not legal advice. Every link is to an official source except where a row says "as reported by"; the NI Assembly's Brexit and Beyond newsletter is used where a GOV.UK page could not be opened. Commission close dates are usually midnight Brussels time; check the consultation page before you rely on one. Nothing on this page is fetched or sent, and every table can be downloaded as CSV.</p></section>
<p class="k-foot">More dashboards: <a href="/dashboards/">all dashboards</a>. Related: <a href="/tools/which-eu-rules-apply.html">Which EU rules apply to me?</a> · <a href="/tools/dashboards/cbam-exposure-tracker.html">CBAM Exposure Tracker</a>.</p>
</div>
</main>
<footer class="site-foot">Robert J. Park · Environment · Carbon · Public Affairs · Northern Ireland. Checked on {AS_AT}. <a href="/contact/">Contact</a> · <a href="/privacy/">Privacy</a><p class="ai-note" style="margin:.6em 0 0">AI was used as an assistive tool to help research, draft and lay out this document from the consultant's research, knowledge and questioning; figures were checked against the official sources listed.</p></footer>
{FILTER_JS}
</body>
</html>
'''

import datetime as _dt
_asat = _dt.datetime.strptime(AS_AT, '%d %B %Y')
_days = lambda d: (_dt.datetime.strptime(d, '%d %b %Y') - _asat).days
_open_ni = sum(1 for c in CONS if plain(c[3]).split(':')[0] in ('Yes', 'Partly', 'Likely'))
tiles = [
 tile('Days to the EU Machinery Regulation', str(_days('20 Jan 2027')), '20 Jan 2027: new EU machinery rules apply in NI', 'k-bad'),
 tile('Days to the battery passport rules', str(_days('18 Feb 2027')), '18 Feb 2027: QR code, passport and removability rules in NI'),
 tile('Days to deforestation rules for small firms', str(_days('30 Jun 2027')), '30 Jun 2027: EU deforestation rules reach micro and small firms'),
 tile('Consultations you can act on', f'{_open_ni} of {len(CONS)}', 'Open now, where the EU law applies in NI'),
]
c1 = ['EU law', 'Topic', 'Who it affects', 'Applies in NI?', 'Key dates for NI', 'Assembly scrutiny or Brake']
c2 = ['EU law', 'Applies in NI?', 'Why']
c3 = ['Date', 'Event', 'Outcome']
c4 = ['Issue', 'Kind of effect', 'What it means in GB', 'Key date']
c5 = ['Closes', 'Consultation', 'Body', 'Windsor Framework scope', 'Why it matters for NI']
time_html = timeline_svg(NEXT, AS_AT) + '<ul class="k-time">' + ''.join(f'<li><b>{esc(d)}</b><span><span class="k-juris">{esc(j)}</span>{esc(t)}</span></li>' for d, j, t in NEXT) + '</ul>'
cards = [
 f'<section class="k-card k-wide" id="coming-up" aria-label="Coming up"><h3>Coming up<a class="k-anchor" href="#coming-up" aria-label="Link to this section">#</a></h3><p class="k-note">Dates that change what applies, and where. NI means an EU rule reaching Northern Ireland under the Windsor Framework.</p>{time_html}<p class="k-src">Sources: the tables below.</p></section>',
 lcard('EU law that applies in Northern Ireland', 'Selected laws for environment, carbon, products and goods. Each name links to the Assembly tracker or the official guidance.', ltable(c1, APPLIES, tag_col=3), c1, APPLIES, 'eu-law-applying-in-ni', 'Sources: NI Assembly EU law scrutiny tracker; GOV.UK; DAERA; HSE. Deforestation dates: <a href="https://www.gov.uk/guidance/moving-exporting-or-placing-deforestation-free-products-on-the-market-in-northern-ireland" rel="noopener">Defra guidance for Northern Ireland</a> (updated 11 Nov 2026). PFAS opinion: <a href="https://www.gmp-compliance.org/gmp-news/pfas-ban-echa-committee-adopts-final-opinion" rel="noopener">European Compliance Academy</a> (secondary source).'),
 lcard('Often assumed, but not applying in NI', 'These are not in the Windsor Framework annexes, though NI firms can still be caught through EU customers.', ltable(c2, NOT_NI, tag_col=1), c2, NOT_NI, 'eu-law-not-applying-in-ni', 'Sources: House of Commons Library; NI Human Rights Commission; Windsor Framework annexes.'),
 lcard('Stormont Brake and new EU acts', 'Every Brake case, every Joint Committee decision adding a new EU act under Article 13(4), and the main oversight events, oldest first.', ltable(c3, BRAKE), c3, BRAKE, 'stormont-brake-and-new-acts', 'Sources: NI Assembly; GOV.UK; Council of the EU.'),
 lcard('How NI rules reach Great Britain', 'Four kinds of effect: GB firms must meet EU rules to sell into NI; GB rules are moved towards the EU to keep goods flowing; the UK and EU agree to align in a field; or GB and NI run two regimes and firms carry both.', ltable(c4, GB, tag_col=1), c4, GB, 'gb-effects-of-windsor-framework', 'Sources: NI Assembly Brexit and Beyond; GOV.UK; HSE; Welsh Government; Council of the EU; European Commission; NI Business Info. <a href="https://www.gov.uk/government/publications/draft-legislation-exemption-for-eu-eea-and-swiss-origin-goods-from-cbam" rel="noopener">HMRC draft legislation on the CBAM exemption for EU, EEA and Swiss-origin goods</a> (23 Nov 2026); <a href="https://bills.parliament.uk/bills/4337" rel="noopener">European Partnership Bill</a> (UK Parliament); <a href="https://www.gov.uk/government/publications/food-standards-agency-december-2026-board-meeting/programme-update-uk-eu-sps-agreement-december-2026" rel="noopener">Food Standards Agency board paper on the SPS agreement</a> (Dec 2026).'),
 lcard('Open consultations: European Commission, Ireland and UK CBAM', 'Open on 1 January 2027, soonest first. "Yes" means the EU law in question applies in NI, so NI businesses have a direct stake. The UK CBAM consultation is UK law, which covers NI.', ltable(c5, CONS, tag_col=3), c5, CONS, 'open-consultations-eu-ireland', 'Sources: European Commission Have your say; gov.ie; CRU; Uisce Éireann; GOV.UK. The NI Assembly scrutiny committee\'s calls for views on two defence-related EU acts, (EU) 2026/2382 and (EU) 2026/2383, have closed; it reported on both on 10 December (<a href="https://www.niassembly.gov.uk/assembly-business/brexit-beyond-newsletters/issue-235--14-december-2026/" rel="noopener">Brexit and Beyond, 14 Dec</a>). The EU ETS and Market Stability Reserve review closed on 3 November.'),
]
out = page_eu(tiles, cards)
open(os.path.join(ROOT, 'tools/dashboards/eu-law-windsor-framework.html'), 'w', encoding='utf-8').write(out)
print(len(out))
