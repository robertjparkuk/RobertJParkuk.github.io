---
title: "The cold chain: energy, carbon and cyber risk in freezing and chilling food"
date: 2026-12-03 07:30:00 +0000
image: /assets/social/cold-chain.jpg
tags: ["Carbon", "Energy", "F-gas", "Cyber security", "Food", "Northern Ireland"]
description: "Keeping UK food cold produces about 12.9 MtCO2e a year. Where the energy and the leaks are, what a freezer costs to run in NI, the F-gas dates that apply here, and what the autumn 2026 refrigeration hacks mean for NI shops and processors."
excerpt: "Keeping UK food cold produces about 12.9 MtCO2e a year. Where the energy and the leaks are, what a freezer costs to run in NI, the F-gas dates that apply here, and what the autumn 2026 refrigeration hacks mean for NI shops and processors."
---
{%- assign vc_t = site.time | date: '%Y%m%d%H%M' | plus: 0 -%}{%- if vc_t >= 202701050700 -%}{%- assign vc_live = true -%}{%- endif -%}{% if vc_live %}

Keeping UK food cold produced about 12.9 MtCO2e in 2019, roughly 2.8% of UK territorial emissions, and used about 29 TWh of electricity. The biggest single sources are refrigerant leaking from supermarket systems and the electricity used by the fridges and freezers in our homes. This autumn the cold chain also became a target: attackers switched supermarket refrigeration into defrost across Europe.

**Download the briefing:** [The cold chain (PDF, 13 pages, updated January 2027)]({{ '/assets/briefings/cold-chain-briefing-2027-01.pdf' | relative_url }}). The companion [fruit and vegetables report (PDF, 13 pages)]({{ '/assets/briefings/fruit-veg-footprint-nutrition-2026-12.pdf' | relative_url }}) goes with the [dashboard]({{ '/tools/dashboards/fruit-veg-footprint-nutrition.html' | relative_url }}).

*Updated 5 January 2027: new GB refrigerant phase-down dates, January freezer costs, the state of the UK and Irish cyber Bills, and a section on who will ask you about your cold chain. The changes are on one page in front of the PDF.*

## In short

- **Cost of living:** a freezer lets households buy in bulk, buy reduced stock and throw less away, so it matters most to the households under most pressure. A typical chest freezer uses about 178 kWh a year ([Which?](https://www.which.co.uk/reviews/freezers/article/energy-efficient-freezers)): roughly £61 a year at Power NI's standard rate of 34.15p/kWh including VAT, against £58 at the GB price cap of 32.69p for January to March 2027 (my arithmetic). Before January the GB figure was £47, so most of the gap has gone.
- **Carbon:** about half the cold chain's footprint is electricity and about half is direct: leaked refrigerant (83% of direct emissions) and diesel in lorry fridge units. A leak is Scope 1 if you run the equipment, and Scope 3 if a cold store or haulier runs it for you.
- **Rules:** Northern Ireland follows the EU F-gas Regulation (EU) 2024/573 under the Windsor Framework, so NI shops, processors and kitchens face the EU phase-out dates, which can differ from GB's.
- **Cyber risk:** in October and November 2026 attackers remotely switched supermarket refrigeration into defrost across Europe, with controllers set as high as 50°C. France counts about 700 sites hit and at least 15 fires, and on 9 November 2026 attributed the October attacks to a cyber unit of Iran's Revolutionary Guard, which Iran denies. Thirteen SuperValu stores in the Republic were hit and UK meat processors were also affected.
- **For NI growers:** freezing capacity, not field production, is where Belgium and Serbia beat us. A small, efficient, well-secured freezing operation using natural refrigerants is the missing link for a frozen NI soft-fruit or heritage-veg line.

## At a glance: the UK food cold chain, 2019

| Stage | Electricity (TWh) | Emissions (MtCO2e) |
| --- | --- | --- |
| Farm cooling | 0.4 | 0.14 |
| Processing and freezing | 3.1 | 1.6 |
| Cold stores | 1.3 | 0.4 |
| Transport (diesel fridge units and leaks) | – | 1.7 |
| **Retail** | 6.9 | **4.5** (including 3.0 from leaks) |
| Catering | about 6.7 | 1.9 |
| **Homes** | **10.8** | 2.5 |

Source: Foster, Brown and Evans, [Carbon emissions from refrigeration used in the UK food industry](https://ukerc.ac.uk/publications/carbon-emissions-from-refrigeration-used-in-the-uk-food-industry/download), LSBU for UKERC. Retail is the largest emitter because of refrigerant leaks; homes use the most electricity. Transport combines lorry fridge-unit diesel (about 1.0 MtCO2e) with refrigerant leaks on land and at sea. The stage figures are rounded and sum to about 12.7 MtCO2e; the 12.9 MtCO2e total is the paper's own. Catering's 6.7 TWh is the midpoint of the paper's range of about 4.2 to 9.3 TWh.

## Industrial freezing

Freezing takes more energy over a product's life than most other ways of preserving fruit and vegetables, because the cold has to be kept up for months; in return it keeps nutrients well and cuts waste. The UK's food composition tables give raw frozen peas 22 mg of vitamin C per 100 g against 24 mg for fresh ([CoFID 2021](https://www.gov.uk/government/publications/composition-of-foods-integrated-dataset-cofid)). The energy goes in fast, at the factory, and then slowly, every day the food sits in a store, lorry or cabinet.

- **How it works:** produce is washed, cut and blanched (heated briefly to stop enzymes browning it), then frozen. Chips are part-fried first. The main methods are air blast tunnels; individually quick frozen (IQF) tunnels, where cold air keeps pieces separate (peas, berries, diced veg); plate freezers for blocks; and cryogenic freezing with liquid nitrogen or CO2 for delicate, high-value items. Large plants mostly run on ammonia refrigeration.
- **Energy:** measured data are scarce. Defra-funded work at Bristol estimated UK blast freezing of potato products alone at 218 to 415 GWh a year ([FRPERC sector note](https://grimsby.ac.uk/documents/defra/sectrep-blastfreezing.pdf)); a UK factory case study measured about 47 kWh per tonne just to blast-chill pies from 70°C to 3°C ([FRPERC](https://grimsby.ac.uk/documents/defra/manf-piecoolcasestudy.pdf)). Freezing goes further, below −18°C, and takes more. Plate freezing beef cartons cut energy costs by about 24% against air blast in one study ([Evans, FRPERC](https://grimsby.ac.uk/documents/defra/manf-foodchill&freeze.pdf)).
- **Chips:** frying and drying use gas heat as well as electricity. One equipment maker reports that heat-pump drying cut a large chip plant's gas use by 800,000 m³ a year (a supplier claim, not independently verified).
- **Belgium's edge is scale.** Its frozen vegetable exports run at about 1.3 to 1.4 million tonnes a year ([VLAM, from Eurostat](https://www.vlaanderen.be/vlam/sites/default/files/publications/2026-07/BH%20bevroren%20groenten%202016-2025.pdf)), so its energy and labour per tonne are low.

For a small NI producer the lesson is to freeze in batches when the freezer is full, use plate or IQF equipment sized to the crop, and recover the waste heat for the packhouse or a polytunnel.

## Transport and storage

Cold stores are efficient per tonne because they are big boxes kept closed. The dirty part of the chain is the small diesel engine bolted to the front of most refrigerated trailers.

- **Cold stores:** about 1.3 TWh of electricity and 0.4 MtCO2e in 2019 (LSBU). Frozen stores run at about −22°C to −25°C, mostly on ammonia or CO2 systems.
- **Lorry fridge units (TRUs):** UK diesel units burn about 235 million litres of fuel a year, within a range of 132 to 364 million ([Zemo Partnership, for DfT, February 2024](https://www.zemo.org.uk/news-events/news,zemo-study-highlights-ghg-and-polluting-emissions-from-hgvs-auxiliary-trans_4616.htm)). In Zemo's tests, a pre-2019 unit on a Euro VI truck produced at least twice the NOx and at least five times the particle mass (PM2.5) of the truck's own engine; for post-2019 units the figures were at least 1.5 times and around three times. Zemo puts the national total at about 4.4 kt of NOx, 126 t of PM2.5 and about 590 kt of tailpipe greenhouse gas a year (range 330 to 910 kt). That is well below the roughly 1.0 MtCO2e in the table above, which comes from a different study using a different method; treat the gap as uncertainty. Electric, battery and solar-assisted trailers are now on the market.
- **Leaks on the move:** refrigerant leaks from land transport and marine reefer containers added roughly 0.7 MtCO2e in 2019 (LSBU).
- **Northern Ireland:** almost everything frozen reaches NI by sea, through Belfast, Larne or via Dublin, so ferry reefer power and port plug-in points matter. No NI-specific figure for reefer energy or TRU fuel exists that I could find.

## Retail and hospitality

In a supermarket, refrigeration is the biggest electrical load and the biggest leak.

- **Energy:** refrigeration is 50 to 60% of a supermarket's electricity ([Evans, IOR, 2016](https://cibse.org/media/klwg2btt/20160303_j-evans_supermarket-energy-use-and-greenhouse-gas-emissions.pdf)). A 2024 update puts UK retail refrigeration, convenience stores included, at 3.28 TWh of electricity (about 1% of UK demand) and 2.27 MtCO2e a year ([Lagoeiro et al., IIR 2024](https://iifiir.org/en/fridoc/quantifying-energy-consumption-and-carbon-emissions-from-retail-148911)). That is lower than the 2019 LSBU figure of 6.9 TWh; the two use different methods, so the range is the honest answer.
- **Leaks:** retail produced 56% of the cold chain's refrigerant emissions in 2019 (LSBU). Older systems on R404A, a refrigerant nearly 4,000 times as warming as CO2, are the worst. Open-fronted chilled cabinets also waste energy; doors on fridges cut it sharply.
- **The fix already exists:** CO2 (R744) racks and water-cooled propane cabinets, with waste heat used to warm the store. Waitrose, Colruyt and Asda case studies are in Birmingham's "Clean Cold" review ([University of Birmingham](https://www.birmingham.ac.uk/documents/college-eps/energy/publications/retail-refrigeration.pdf)).
- **Hospitality:** kitchen and bar refrigeration used an estimated 4 to 9 TWh in 2019 and produced about 1.9 MtCO2e (LSBU), but it is the least measured part of the chain. Many units are plug-in, run in hot kitchens and are rarely serviced. For NI's hotels, restaurants and cafes the cheapest wins are door seals, clean condenser coils, not overfilling, and replacing the oldest units first.

## In the home

Home fridges and freezers are the cold chain's largest electricity user, at about 10.8 TWh in 2019 (LSBU), because there are tens of millions of them running all day.

| Appliance | Typical use (kWh a year) | Cost a year in NI at 34.15p/kWh | Cost a year in GB at 32.69p/kWh |
| --- | --- | --- | --- |
| Under-counter freezer | about 132 | about £45 | about £43 |
| Chest freezer | about 178 | about £61 | about £58 |
| Tall freezer | about 212 | about £72 | about £69 |
| Faulty or over-consuming cold appliance | about 730 | about £249 | about £239 |

Use figures from [Which?](https://www.which.co.uk/reviews/freezers/article/energy-efficient-freezers) and, for the faulty appliance, the [DECC cold appliances field trial (2017)](https://assets.publishing.service.gov.uk/media/5a806a5340f0b623026935f9/Cold_appliances_field_trial_report_FINAL_230117__2_.pdf); costs are my arithmetic. The NI column uses Power NI's standard domestic rate from 1 July 2026: 32.52p/kWh before VAT ([Utility Regulator tariff review](https://www.uregni.gov.uk/files/uregni/documents/2026-05/Power%20NI%20Tariff%20Review%20Paper%20-%20July%202026.pdf)), which is 34.15p with 5% VAT. The GB column uses [Ofgem's price cap](https://www.ofgem.gov.uk/news/changes-energy-price-cap-between-1-january-and-31-march-2027) for January to March 2027. No VAT is charged on household electricity in GB for now; NI households still pay 5%. On 25 November 2026 the Utility Regulator said it planned no change to regulated NI tariffs from 1 January 2027. NI has no price cap, but Power NI's tariff is approved by the Utility Regulator; other suppliers' and keypad rates differ, so treat the NI column as a guide.

- **The cost-of-living point:** an old or faulty freezer can cost four times as much to run as a new one. A replacement scheme for low-income households would cut bills, food waste and emissions at once.
- **Practical:** keep it full (fill gaps with bread or ice), defrost when ice passes about 5 mm, keep it out of warm rooms and conservatories, and check the door seals.

## Refrigerants and the rules

Northern Ireland is on the EU's F-gas timetable, which has so far been stricter and faster than GB's. DAERA confirms the EU F-gas Regulation applies directly in NI from 11 March 2024 ([DAERA](https://www.daera-ni.gov.uk/node/41668)).

| From | EU rule under Regulation (EU) 2024/573 (applies in NI) |
| --- | --- |
| 1 Jan 2022 (already in force) | Self-contained commercial fridges and freezers: no HFCs with GWP 150 or more (Annex IV, point 3(b)) |
| 1 Jan 2025 | Self-contained commercial fridges and freezers: no other F-gases with GWP 150 or more (point 3(c)). Any other self-contained refrigeration equipment except chillers: no F-gases with GWP 150 or more, unless needed for safety at the site (point 4). Other refrigeration equipment: no F-gases with GWP 2,500 or more, except equipment cooling below −50°C (point 5(b)). Servicing any refrigeration equipment with new gas of GWP 2,500 or more is banned; reclaimed or recycled gas may be used in existing equipment until 1 Jan 2030; military equipment and equipment cooling below −50°C are exempt (Article 13(3)) |
| 1 Jan 2026 | Domestic fridges and freezers: no F-gases, unless needed for safety at the site (point 2(b)) |
| 1 Jan 2030 | Refrigeration equipment other than chillers: no F-gases with GWP 150 or more, unless needed for safety at the site (point 5(c)) |
| 1 Jan 2032 | Servicing stationary refrigeration equipment (not chillers) with F-gases of GWP 750 or more is banned; reclaimed and recycled gas is exempt (Article 13(5)) |

Source: [Regulation (EU) 2024/573](https://eur-lex.europa.eu/eli/reg/2024/573/2024-02-20/eng/pdf), Annex IV and Article 13, read on EUR-Lex on 1 December 2026. [Implementing Regulation (EU) 2025/33](https://eur-lex.europa.eu/eli/reg_impl/2025/33/oj) let some self-contained catering kit (blast cabinets, artisanal gelato makers, ice makers, frozen drinks dispensers and others) be sold with F-gases of GWP 150 or more from 1 January 2025 to 30 June 2026. That exemption has lapsed, and the [Commission's list of implementing acts](https://climate.ec.europa.eu/areas-action/fluorinated-greenhouse-gases/documentation/f-gas-legislation_en) showed no replacement for this kit as at 1 December 2026.

- **Check your own kit:** the free [F-gas checker](/tools/fgas-checker.html) tells you whether a fridge, freezer or chiller can be sold new or topped up under these rules.
- **In practice:** new kit in NI should run on natural refrigerants: CO2 (R744), propane (R290), isobutane (R600a, already standard in home fridges) or ammonia (R717) in large plants. Each has its own safety rules: ammonia is toxic, propane is flammable, CO2 runs at high pressure.
- **GB is different:** GB has its own F-gas regime. Defra consulted on reforming it from 5 November to 17 December 2025 ([Defra](https://consult.defra.gov.uk/fluorinated-gases-and-ozone-depleting-substances-policy-team/f-gas-regulation-in-great-britain)). The [government's response of 15 December 2026](https://www.gov.uk/government/consultations/amending-the-hydrofluorocarbon-phasedown-schedule/outcome/summary-of-responses-and-government-response) keeps the 2027 limit on HFC supply at 24% of the baseline, then cuts it to 16.2% for 2028 and 2029 and 10.3% for 2030 to 2032, reaching 1.4% by 2048. The new steps start on 1 January 2028, for GB only. NI stays on the EU timetable. NI firms that supply GB or run sites on both sides of the Irish Sea face two sets of rules, a Windsor Framework compliance point.
- **Carbon accounting:** leaked refrigerant is a Scope 1 emission for whoever owns or controls the equipment; if your goods sit in someone else's cold store or lorry, those leaks and the lorry's diesel fall in your Scope 3. Many small firms miss leaks because they only show up as a top-up on the engineer's invoice. NI electricity comes from the all-island Single Electricity Market, so say which grid factor you use for Scope 2. More in [Refrigerant leaks: the carbon you can't see](/learn/refrigerant-leaks/).

## Who will ask you about this?

A supermarket, a food-service buyer or a bank may now ask about your refrigeration. Four facts answer most of them: which refrigerant is in each system, how many kilograms were added last year, who runs the equipment, and whether its controls can be reached from the internet.

One top-up can outweigh a year of electricity. Adding 10 kg of R404A releases about 39 tonnes of CO2e. Blast-chilling 1,000 tonnes of pies, at the 47 kWh a tonne measured above, comes to about 6 tonnes. The [cold chain carbon calculator](/tools/cold-chain-calculator.html) does the sum for your own kit, and [Focus On Your Value Chain](/blog/focus-on-your-value-chain-january-2027/) explains which customer questions you must answer.

If you chill or freeze beef, or use soya or cocoa, the EU deforestation rules also apply in NI. [Where did it grow?](/blog/2026/12/where-did-it-grow-eu-deforestation-rules-northern-ireland/) has the dates.

## When the freezer is hacked

In autumn 2026 someone worked out that the quickest way to spoil a supermarket's stock was not to break in but to log in. Twice in four weeks, attackers reached refrigeration controllers over the internet and switched cabinets to defrost in the small hours. By the time staff arrived, cabinets were warming and some controllers had been set as high as 50°C.

**What happened**

| Date (2026) | Where | What was reported |
| --- | --- | --- |
| Night of 11–12 October | France, with fewer stores in Belgium, Germany, the Netherlands, Portugal, Poland and Spain | Controllers at about 700 French sites hijacked, with at least 15 fires reported; defrost cycles started and target temperatures raised. CERT-FR named Danfoss AK-SM and AK-SC system managers and Copeland and Dixell XWEB supervisors |
| Night of 1–2 November | At least 11 countries, including Sweden, Belgium, Ireland, Luxembourg, Estonia, Finland, the Netherlands, Germany, Romania, Italy and the UK ([Al Jazeera](https://www.aljazeera.com/news/2026/11/4/eu-urges-action-as-germany-romania-and-uk-report-supermarket-cyberattacks)) | Carrefour said 15 of its 700-plus Belgian stores were hit; a handful of Swedish stores, ICA among them, threw away stock; Musgrave confirmed a cyber incident in refrigeration at 13 SuperValu stores in the Republic, which pulled chilled and frozen stock ([Irish Examiner](https://www.irishexaminer.com/news/arid-41932038.html)) |
| 3 November | UK | The UK NCSC said meat processing firms had also been hit, with "minimal" national impact ([Irish News](https://www.irishnews.com/news/uk/uk-meat-processing-firms-hit-amid-fridge-and-freezer-cyber-attacks-VSEECSIFTZK3BDSPLUQW6NZJ2M/)) |

On 9 November 2026 France attributed the October attacks to Shahid Kaveh, a cyber unit of Iran's Islamic Revolutionary Guard Corps, summoned Iran's ambassador and said it would seek European sanctions. Iran rejected the claim ([Al Jazeera](https://www.aljazeera.com/news/2026/11/9/france-accuses-iran-of-cyberattack-on-european-fridges); [The Register](https://www.theregister.com/security/2026/11/09/france-blames-iran-for-supermarket-hack-meltdowns/5308591)). This rests on press reports of the French statement. The November wave has not been publicly attributed.

**How it worked**

Modern stores run all their cabinets from one supervisory controller, which sets temperatures, schedules defrosts and raises alarms. Contractors look after hundreds of stores remotely through the controller's web page, so many were left open to the internet. France's [CERT-FR alert](https://cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-012/), first issued on 12 October 2026 and updated on 13 and 16 October, names Copeland xweb, Danfoss AK-SC, Danfoss AK-SM and Dixell xweb, and puts the problem down to management interfaces exposed to the internet, contrary to good practice. Ireland's NCSC warned on 3 and 13 November that firmware updates, new passwords or "strict mode" alone are not enough for a controller left on the internet. The EU's cyber agencies issued a [joint statement](https://www.enisa.europa.eu/news/joint-statement-on-cyber-incidents-in-refrigeration-systems-across-the-eu) on 4 November.

Separately, researchers have published flaws in Danfoss controllers: Claroty counted 2,765 AK-SM 800A units reachable online in August 2026 ([Claroty Team82](https://blog.claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)); a US CISA advisory on one flaw dates from May 2025 and a firmware fix exists ([CISA ICSA-25-140-03](https://www.cisa.gov/news-events/ics-advisories/icsa-25-140-03)); and Midnight Blue reported six more unpatched flaws in November ([The Hacker News](https://thehackernews.com/2026/11/six-unpatched-danfoss-refrigeration.html)). Danfoss says most units hit were older products no longer receiving security updates. Security analysts report that the French investigation found exposed interfaces and weak or default passwords, not these flaws, were the way in ([SentinelOne](https://www.sentinelone.com/labs/defrost-and-disrupt-an-assessment-of-europe-s-refrigeration-attacks/)). No official account of the method had been published as at 1 December 2026.

**Why it matters beyond the lost stock**

- **Food safety:** in NI, chilled food must be kept at 8°C or below ([Food Hygiene Regulations (Northern Ireland) 2006, Schedule 4](https://www.legislation.gov.uk/nisr/2006/3/schedule/4)). There is a defence where food went above 8°C for an unavoidable reason, such as defrosting or a temporary breakdown of equipment, but only for a limited period consistent with food safety; whether a deliberate attack on the controller counts as unavoidable has not been tested in court. Quick-frozen food must be kept at −18°C or colder, with brief rises to no warmer than −15°C in transport and local distribution and −12°C in retail display cabinets ([Quick-Frozen Foodstuffs (No.2) Regulations (NI) 2007, Schedule 2](https://www.legislation.gov.uk/nisr/2007/110/schedule/2)). If food that may now be unsafe has left your control, EU general food law, which applies in NI under the Windsor Framework, requires you to withdraw it and tell the authorities (Article 19 of Regulation 178/2002): in NI that means your district council and the Food Standards Agency. So the decision rests on temperature records and a HACCP review with the environmental health officer. A slow, partial warm-up is the dangerous case because it may not be noticed.
- **Correlated failure:** one contractor or one controller model can take down hundreds of stores at once. That is a supply and insurance risk, not just an IT one.
- **Carbon and waste:** every tonne of spoiled frozen food throws away the energy used to grow, freeze and ship it.
- **NI exposure:** no NI store had been reported as hit as at 1 December 2026, but Musgrave, which owns SuperValu, also trades in NI, and NI firms may use the same controller makes and contractors. Check yours.

**What operators should do now** (from CERT-FR, ENISA, the Irish and UK NCSCs and the security researchers quoted above)

- List every refrigeration and temperature controller, its model, its firmware and who can reach it remotely.
- Take controllers off the open internet; allow remote access only through a VPN or secure gateway with multi-factor login.
- Change default and shared contractor passwords; update firmware; replace controllers that no longer get updates.
- Separate refrigeration networks from shop and office networks.
- Set safe limits on setpoints and defrost, with an alarm if anyone changes them.
- Fit independent high-temperature alarms (a cheap standalone probe that texts a manager) so a hacked controller cannot hide a warm-up.
- Practise running the plant by hand, so staff can keep it cold if the controller has to be cut off.
- Back up controller settings, and keep the logs before any reset, as evidence.
- Write a short incident plan: who decides, who to call at 2am, and who to report to.
- Check contracts and insurance before cutting a contractor's data link: liability caps, stock-deterioration cover, and cyber and war exclusions now that a state has been named.

Food safety decisions after a warm-up rest with the business and its environmental health officer. Whether a firm must also report the cyber incident depends on where it operates and what it does (position at 25 December 2026):

- **NI and GB:** the [NIS Regulations 2018](https://www.legislation.gov.uk/uksi/2018/506/contents) do not cover food businesses. The [Cyber Security and Resilience Bill](https://bills.parliament.uk/bills/4035), which will amend and extend them, is still before Parliament (no Royal Assent at 18 December 2026) and, as drafted, does not add food or retail; some peers and MPs have argued for retail to be added. So most NI food firms have no duty to report an attack on their refrigeration to a cyber regulator, though reporting to the police and the NCSC is still worthwhile.
- **Personal data:** if customer or staff data was exposed, UK GDPR requires a report to the Information Commissioner within 72 hours unless the breach is unlikely to put people at risk.
- **The Republic:** under the EU's NIS2 Directive, medium and larger food businesses in wholesale distribution or industrial production and processing (not retail) must give an early warning within 24 hours, a notification within 72 hours and a final report within a month ([Directive (EU) 2022/2555](https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng), Article 23 and Annex II). Ireland published its National Cyber Security Bill, which would put NIS2 into Irish law, on 11 December 2026, but had not passed it ([Arthur Cox](https://www.arthurcox.com/knowledge/ireland-publishes-its-national-cyber-security-bill-2026/), secondary); the European Commission referred it to the EU Court of Justice in July 2026. NIS2 does not apply in NI.
- **Food safety reporting is separate:** the withdrawal and notification duty above applies whatever the cause of the warm-up.

This is general information, not legal advice; a food-law or data-protection solicitor should confirm how it applies to your business.

## Small suppliers and NI opportunities

NI's niche growers need a shared, efficient and secure freezing step before they can compete with Belgian chips or Serbian raspberries in the freezer aisle.

- **A shared freezing hub:** one IQF or plate freezer, run on CO2 or propane, shared by soft-fruit and veg growers, with its waste heat going to a packhouse or polytunnel.
- **Start with what exists:** CAFRE's [Food Business Incubation Centre](https://www.cafre.ac.uk/about-us/our-facilities/food-facilities/food-business-incubation-centre-fbic/) at Loughry already offers shared freezer storage and a blast freezer. A grower freezing hub should first ask whether that model can be scaled or copied, then cost the kit, the tonnes a year and the price per kilo against landed Belgian or Serbian product.
- **Replacement for small kitchens, shops and homes:** a simple scheme to replace the oldest plug-in units and home freezers would cut bills and leaks together.
- **Secure by design:** any grant for cold-chain kit should require that controllers are not exposed to the internet and have a supported firmware life.
- **Electric transport refrigeration:** NI's short haul distances suit electric and battery fridge units; port plug-in points at Belfast and Larne would cut diesel reefer running.
- **Carbon reporting:** refrigerant leaks and TRU diesel are Scope 1 if you own or run the kit and Scope 3 if a haulier or cold store does; either way they matter for any NI processor answering supermarket, CSRD or carbon-budget questions.

**The funding gap (checked 1 December 2026):** no NI scheme was open for freezing kit or freezer replacement. The [NISEP 2026-27 schemes](https://www.uregni.gov.uk/files/uregni/documents/2026-04/NISEP%20List%20of%20Schemes%202026-27%20-%20080426.pdf) fund heating, insulation and lighting, not fridges or freezers; Invest NI's [Energy Efficiency Capital Grant](https://investni.com/support-for-business/energy-efficiency-capital-grant) is paused; DAERA's [Sustainable Farming Investment Scheme](https://www.daera-ni.gov.uk/articles/sustainable-farming-investment-scheme) Round 1 is closed, and its list includes a refrigerated produce store but no freezing equipment.

**What we don't know yet:** there is no NI-specific figure for cold-chain energy, and the UK figures above are for 2019.

Which local fruit and vegetables are worth freezing? The new [fruit and vegetable footprint and nutrition dashboard](/tools/dashboards/fruit-veg-footprint-nutrition.html) compares 36 crops that grow here on carbon, run-off, and vitamins and minerals, raw and cooked.

**Is a 2019 figure still right?** Probably not in its split. At the 2026 UK grid factor, 29 TWh of electricity comes to about 3.8 MtCO2e, against about 6 MtCO2e in the study. If use and leaks have not changed much, leaks and diesel are now the larger share. That is my inference, not a published figure.

## Read next

- **Who can ask you what:** [Focus On Your Value Chain](/blog/focus-on-your-value-chain-january-2027/), with the [Who's asking?](/tools/request-sorter.html) and [supplier data sheet](/tools/supplier-data-sheet.html) tools.
- **Refrigerants:** [Two refrigerant rulebooks, one small market](/blog/2026/11/two-refrigerant-rulebooks-one-small-market/), the [Fluorine briefing (PDF, 4 pages)](/assets/briefings/elements/fluorine-briefing.pdf) and [Refrigerant leaks](/learn/refrigerant-leaks/).
- **Food firms:** [Focus on Food & Drink Processing (PDF, 6 pages)](/assets/focus-on-food-drink/2026-10/Focus-on-Food-and-Drink-Processing-24-October-2026.pdf) and the [food and drink dashboard](/tools/dashboards/ni-food-drink-processing.html).
- **What moves it:** [Focus on Transport & Fleet](/blog/focus-on-transport-fleet-november-2026/) and [Northern Ireland's ports](/blog/2026/12/northern-irelands-ports-trade-carbon-people-and-place/).

## Terms used

- **F-gases:** fluorinated greenhouse gases, the synthetic refrigerants (HFCs and others) covered by the F-gas rules.
- **GWP (global warming potential):** how much a gas warms the climate compared with the same mass of CO2 over 100 years.
- **IQF (individually quick frozen):** freezing pieces separately in cold air so they do not clump.
- **TRU (transport refrigeration unit):** the fridge unit on a lorry or trailer, often with its own diesel engine.
- **Scope 1, 2 and 3:** a firm's direct emissions; emissions from the electricity it buys; and emissions in its supply chain.
- **MtCO2e:** million tonnes of carbon dioxide equivalent.

## Sources

- Foster, Brown and Evans, [Carbon emissions from refrigeration used in the UK food industry](https://ukerc.ac.uk/publications/carbon-emissions-from-refrigeration-used-in-the-uk-food-industry/download), LSBU/UKERC (2019 data). The paper's abstract gives 14.1 MtCO2e and 3.5% of UK territorial emissions; its body and sector tables give 12.9 MtCO2e and about 2.8%, used here because the stage figures come from them.
- Lagoeiro et al., [Quantifying energy consumption and carbon emissions from retail refrigeration in the UK](https://iifiir.org/en/fridoc/quantifying-energy-consumption-and-carbon-emissions-from-retail-148911), IIR, 2024.
- J. Evans, [Supermarket energy use and greenhouse gas emissions](https://cibse.org/media/klwg2btt/20160303_j-evans_supermarket-energy-use-and-greenhouse-gas-emissions.pdf), IOR, 2016.
- FRPERC for Defra: [blast freezing sector note](https://grimsby.ac.uk/documents/defra/sectrep-blastfreezing.pdf); [pie blast-chilling case study](https://grimsby.ac.uk/documents/defra/manf-piecoolcasestudy.pdf); [Food chilling and freezing technologies](https://grimsby.ac.uk/documents/defra/manf-foodchill&freeze.pdf).
- Zemo Partnership for DfT, [auxiliary transport refrigeration units](https://www.zemo.org.uk/news-events/news,zemo-study-highlights-ghg-and-polluting-emissions-from-hgvs-auxiliary-trans_4616.htm), February 2024.
- University of Birmingham, [Retail refrigeration: making the transition to clean cold](https://www.birmingham.ac.uk/documents/college-eps/energy/publications/retail-refrigeration.pdf).
- Which?, [energy-efficient freezers](https://www.which.co.uk/reviews/freezers/article/energy-efficient-freezers) (secondary; consumer testing). DECC, [Cold appliances field trial](https://assets.publishing.service.gov.uk/media/5a806a5340f0b623026935f9/Cold_appliances_field_trial_report_FINAL_230117__2_.pdf), 2017. Utility Regulator, [Power NI tariff review, July 2026](https://www.uregni.gov.uk/files/uregni/documents/2026-05/Power%20NI%20Tariff%20Review%20Paper%20-%20July%202026.pdf).
- DAERA, [F-gas regulation in NI](https://www.daera-ni.gov.uk/node/41668); [Regulation (EU) 2024/573](https://eur-lex.europa.eu/eli/reg/2024/573/2024-02-20/eng/pdf); [Implementing Regulation (EU) 2025/33](https://eur-lex.europa.eu/eli/reg_impl/2025/33/oj); Defra, [F-gas regulation in Great Britain consultation](https://consult.defra.gov.uk/fluorinated-gases-and-ozone-depleting-substances-policy-team/f-gas-regulation-in-great-britain).
- VLAM, [Belgian frozen vegetable trade 2016–2025](https://www.vlaanderen.be/vlam/sites/default/files/publications/2026-07/BH%20bevroren%20groenten%202016-2025.pdf) (from Eurostat).
- Food law and incident reporting: [Food Hygiene Regulations (NI) 2006, Schedule 4](https://www.legislation.gov.uk/nisr/2006/3/schedule/4); [Quick-Frozen Foodstuffs (No.2) Regulations (NI) 2007, Schedule 2](https://www.legislation.gov.uk/nisr/2007/110/schedule/2); [Regulation (EC) 178/2002](https://eur-lex.europa.eu/eli/reg/2002/178/oj/eng), Article 19 (the EU version applies in NI); [NIS Regulations 2018](https://www.legislation.gov.uk/uksi/2018/506/contents); [Cyber Security and Resilience Bill](https://bills.parliament.uk/bills/4035) (stage checked 25 December 2026); [Directive (EU) 2022/2555 (NIS2)](https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng); Law Society Gazette Ireland, [Government pledge on delayed cyber bill](https://www.lawsociety.ie/gazette/top-stories/2026/october/government-pledge-on-delayed-cyber-bill/), 7 October 2026 (secondary).
- Cyber: [CERT-FR alert CERTFR-2026-ALE-012](https://cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-012/); [ENISA joint statement, 4 November 2026](https://www.enisa.europa.eu/news/joint-statement-on-cyber-incidents-in-refrigeration-systems-across-the-eu); [CISA ICSA-25-140-03](https://www.cisa.gov/news-events/ics-advisories/icsa-25-140-03); [Claroty Team82](https://blog.claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers); [The Hacker News](https://thehackernews.com/2026/11/six-unpatched-danfoss-refrigeration.html); [SentinelOne](https://www.sentinelone.com/labs/defrost-and-disrupt-an-assessment-of-europe-s-refrigeration-attacks/); news reports from Al Jazeera, The Register, the Irish Examiner and the Irish News as linked above. The French official attribution is cited through press coverage.

*General information, not legal advice.*

*AI was used as an assistive tool to help research, draft and lay out this document from the consultant's research, knowledge and questioning; figures were checked against the official sources listed.*
{% else %}

Keeping UK food cold produced about 12.9 MtCO2e in 2019, roughly 2.8% of UK territorial emissions, and used about 29 TWh of electricity. The biggest single sources are refrigerant leaking from supermarket systems and the electricity used by the fridges and freezers in our homes. This autumn the cold chain also became a target: attackers switched supermarket refrigeration into defrost across Europe.

**Download the briefing:** [The cold chain (PDF, 12 pages)]({{ '/assets/briefings/cold-chain-briefing-2026-12.pdf' | relative_url }}). The companion [fruit and vegetables report (PDF, 13 pages)]({{ '/assets/briefings/fruit-veg-footprint-nutrition-2026-12.pdf' | relative_url }}) goes with the [dashboard]({{ '/tools/dashboards/fruit-veg-footprint-nutrition.html' | relative_url }}).

## In short

- **Cost of living:** a freezer lets households buy in bulk, buy reduced stock and throw less away, so it matters most to the households under most pressure. A typical chest freezer uses about 178 kWh a year ([Which?](https://www.which.co.uk/reviews/freezers/article/energy-efficient-freezers)): roughly £61 a year at Power NI's standard rate of 34.15p/kWh including VAT, against £47 at the GB price cap of 26.32p (my arithmetic).
- **Carbon:** about half the cold chain's footprint is electricity and about half is direct: leaked refrigerant (83% of direct emissions) and diesel in lorry fridge units.
- **Rules:** Northern Ireland follows the EU F-gas Regulation (EU) 2024/573 under the Windsor Framework, so NI shops, processors and kitchens face the EU phase-out dates, which can differ from GB's.
- **Cyber risk:** in October and November 2026 attackers remotely switched supermarket refrigeration into defrost across Europe, with controllers set as high as 50°C. France counts about 700 sites hit and at least 15 fires, and on 9 November 2026 attributed the October attacks to a cyber unit of Iran's Revolutionary Guard, which Iran denies. Thirteen SuperValu stores in the Republic were hit and UK meat processors were also affected.
- **For NI growers:** freezing capacity, not field production, is where Belgium and Serbia beat us. A small, efficient, well-secured freezing operation using natural refrigerants is the missing link for a frozen NI soft-fruit or heritage-veg line.

## At a glance: the UK food cold chain, 2019

| Stage | Electricity (TWh) | Emissions (MtCO2e) |
| --- | --- | --- |
| Farm cooling | 0.4 | 0.14 |
| Processing and freezing | 3.1 | 1.6 |
| Cold stores | 1.3 | 0.4 |
| Transport (diesel fridge units and leaks) | – | 1.7 |
| **Retail** | 6.9 | **4.5** (including 3.0 from leaks) |
| Catering | about 6.7 | 1.9 |
| **Homes** | **10.8** | 2.5 |

Source: Foster, Brown and Evans, [Carbon emissions from refrigeration used in the UK food industry](https://ukerc.ac.uk/publications/carbon-emissions-from-refrigeration-used-in-the-uk-food-industry/download), LSBU for UKERC. Retail is the largest emitter because of refrigerant leaks; homes use the most electricity. Transport combines lorry fridge-unit diesel (about 1.0 MtCO2e) with refrigerant leaks on land and at sea. The stage figures are rounded and sum to about 12.7 MtCO2e; the 12.9 MtCO2e total is the paper's own. Catering's 6.7 TWh is the midpoint of the paper's range of about 4.2 to 9.3 TWh.

## Industrial freezing

Freezing takes more energy over a product's life than most other ways of preserving fruit and vegetables, because the cold has to be kept up for months; in return it keeps nutrients well and cuts waste. The UK's food composition tables give raw frozen peas 22 mg of vitamin C per 100 g against 24 mg for fresh ([CoFID 2021](https://www.gov.uk/government/publications/composition-of-foods-integrated-dataset-cofid)). The energy goes in fast, at the factory, and then slowly, every day the food sits in a store, lorry or cabinet.

- **How it works:** produce is washed, cut and blanched (heated briefly to stop enzymes browning it), then frozen. Chips are part-fried first. The main methods are air blast tunnels; individually quick frozen (IQF) tunnels, where cold air keeps pieces separate (peas, berries, diced veg); plate freezers for blocks; and cryogenic freezing with liquid nitrogen or CO2 for delicate, high-value items. Large plants mostly run on ammonia refrigeration.
- **Energy:** measured data are scarce. Defra-funded work at Bristol estimated UK blast freezing of potato products alone at 218 to 415 GWh a year ([FRPERC sector note](https://grimsby.ac.uk/documents/defra/sectrep-blastfreezing.pdf)); a UK factory case study measured about 47 kWh per tonne just to blast-chill pies from 70°C to 3°C ([FRPERC](https://grimsby.ac.uk/documents/defra/manf-piecoolcasestudy.pdf)). Freezing goes further, below −18°C, and takes more. Plate freezing beef cartons cut energy costs by about 24% against air blast in one study ([Evans, FRPERC](https://grimsby.ac.uk/documents/defra/manf-foodchill&freeze.pdf)).
- **Chips:** frying and drying use gas heat as well as electricity. One equipment maker reports that heat-pump drying cut a large chip plant's gas use by 800,000 m³ a year (a supplier claim, not independently verified).
- **Belgium's edge is scale.** Its frozen vegetable exports run at about 1.3 to 1.4 million tonnes a year ([VLAM, from Eurostat](https://www.vlaanderen.be/vlam/sites/default/files/publications/2026-07/BH%20bevroren%20groenten%202016-2025.pdf)), so its energy and labour per tonne are low.

For a small NI producer the lesson is to freeze in batches when the freezer is full, use plate or IQF equipment sized to the crop, and recover the waste heat for the packhouse or a polytunnel.

## Transport and storage

Cold stores are efficient per tonne because they are big boxes kept closed. The dirty part of the chain is the small diesel engine bolted to the front of most refrigerated trailers.

- **Cold stores:** about 1.3 TWh of electricity and 0.4 MtCO2e in 2019 (LSBU). Frozen stores run at about −22°C to −25°C, mostly on ammonia or CO2 systems.
- **Lorry fridge units (TRUs):** UK diesel units burn about 235 million litres of fuel a year, within a range of 132 to 364 million ([Zemo Partnership, for DfT, February 2024](https://www.zemo.org.uk/news-events/news,zemo-study-highlights-ghg-and-polluting-emissions-from-hgvs-auxiliary-trans_4616.htm)). In Zemo's tests, a pre-2019 unit on a Euro VI truck produced at least twice the NOx and at least five times the particle mass (PM2.5) of the truck's own engine; for post-2019 units the figures were at least 1.5 times and around three times. Zemo puts the national total at about 4.4 kt of NOx, 126 t of PM2.5 and about 590 kt of tailpipe greenhouse gas a year (range 330 to 910 kt). That is well below the roughly 1.0 MtCO2e in the table above, which comes from a different study using a different method; treat the gap as uncertainty. Electric, battery and solar-assisted trailers are now on the market.
- **Leaks on the move:** refrigerant leaks from land transport and marine reefer containers added roughly 0.7 MtCO2e in 2019 (LSBU).
- **Northern Ireland:** almost everything frozen reaches NI by sea, through Belfast, Larne or via Dublin, so ferry reefer power and port plug-in points matter. No NI-specific figure for reefer energy or TRU fuel exists that I could find.

## Retail and hospitality

In a supermarket, refrigeration is the biggest electrical load and the biggest leak.

- **Energy:** refrigeration is 50 to 60% of a supermarket's electricity ([Evans, IOR, 2016](https://cibse.org/media/klwg2btt/20160303_j-evans_supermarket-energy-use-and-greenhouse-gas-emissions.pdf)). A 2024 update puts UK retail refrigeration, convenience stores included, at 3.28 TWh of electricity (about 1% of UK demand) and 2.27 MtCO2e a year ([Lagoeiro et al., IIR 2024](https://iifiir.org/en/fridoc/quantifying-energy-consumption-and-carbon-emissions-from-retail-148911)). That is lower than the 2019 LSBU figure of 6.9 TWh; the two use different methods, so the range is the honest answer.
- **Leaks:** retail produced 56% of the cold chain's refrigerant emissions in 2019 (LSBU). Older systems on R404A, a refrigerant nearly 4,000 times as warming as CO2, are the worst. Open-fronted chilled cabinets also waste energy; doors on fridges cut it sharply.
- **The fix already exists:** CO2 (R744) racks and water-cooled propane cabinets, with waste heat used to warm the store. Waitrose, Colruyt and Asda case studies are in Birmingham's "Clean Cold" review ([University of Birmingham](https://www.birmingham.ac.uk/documents/college-eps/energy/publications/retail-refrigeration.pdf)).
- **Hospitality:** kitchen and bar refrigeration used an estimated 4 to 9 TWh in 2019 and produced about 1.9 MtCO2e (LSBU), but it is the least measured part of the chain. Many units are plug-in, run in hot kitchens and are rarely serviced. For NI's hotels, restaurants and cafes the cheapest wins are door seals, clean condenser coils, not overfilling, and replacing the oldest units first.

## In the home

Home fridges and freezers are the cold chain's largest electricity user, at about 10.8 TWh in 2019 (LSBU), because there are tens of millions of them running all day.

| Appliance | Typical use (kWh a year) | Cost a year in NI at 34.15p/kWh | Cost a year in GB at 26.32p/kWh |
| --- | --- | --- | --- |
| Under-counter freezer | about 132 | about £45 | about £35 |
| Chest freezer | about 178 | about £61 | about £47 |
| Tall freezer | about 212 | about £72 | about £56 |
| Faulty or over-consuming cold appliance | about 730 | about £249 | about £192 |

Use figures from [Which?](https://www.which.co.uk/reviews/freezers/article/energy-efficient-freezers) and, for the faulty appliance, the [DECC cold appliances field trial (2017)](https://assets.publishing.service.gov.uk/media/5a806a5340f0b623026935f9/Cold_appliances_field_trial_report_FINAL_230117__2_.pdf); costs are my arithmetic. The NI column uses Power NI's standard domestic rate from 1 July 2026: 32.52p/kWh before VAT ([Utility Regulator tariff review](https://www.uregni.gov.uk/files/uregni/documents/2026-05/Power%20NI%20Tariff%20Review%20Paper%20-%20July%202026.pdf)), which is 34.15p with 5% VAT. The GB column uses the price cap for October to December 2026. NI has no price cap, but Power NI's tariff is approved by the Utility Regulator; other suppliers' and keypad rates differ, so treat the NI column as a guide.

- **The cost-of-living point:** an old or faulty freezer can cost four times as much to run as a new one. A replacement scheme for low-income households would cut bills, food waste and emissions at once.
- **Practical:** keep it full (fill gaps with bread or ice), defrost when ice passes about 5 mm, keep it out of warm rooms and conservatories, and check the door seals.

## Refrigerants and the rules

Northern Ireland is on the EU's F-gas timetable, which has so far been stricter and faster than GB's. DAERA confirms the EU F-gas Regulation applies directly in NI from 11 March 2024 ([DAERA](https://www.daera-ni.gov.uk/node/41668)).

| From | EU rule under Regulation (EU) 2024/573 (applies in NI) |
| --- | --- |
| 1 Jan 2022 (already in force) | Self-contained commercial fridges and freezers: no HFCs with GWP 150 or more (Annex IV, point 3(b)) |
| 1 Jan 2025 | Self-contained commercial fridges and freezers: no other F-gases with GWP 150 or more (point 3(c)). Any other self-contained refrigeration equipment except chillers: no F-gases with GWP 150 or more, unless needed for safety at the site (point 4). Other refrigeration equipment: no F-gases with GWP 2,500 or more, except equipment cooling below −50°C (point 5(b)). Servicing any refrigeration equipment with new gas of GWP 2,500 or more is banned; reclaimed or recycled gas may be used in existing equipment until 1 Jan 2030; military equipment and equipment cooling below −50°C are exempt (Article 13(3)) |
| 1 Jan 2026 | Domestic fridges and freezers: no F-gases, unless needed for safety at the site (point 2(b)) |
| 1 Jan 2030 | Refrigeration equipment other than chillers: no F-gases with GWP 150 or more, unless needed for safety at the site (point 5(c)) |
| 1 Jan 2032 | Servicing stationary refrigeration equipment (not chillers) with F-gases of GWP 750 or more is banned; reclaimed and recycled gas is exempt (Article 13(5)) |

Source: [Regulation (EU) 2024/573](https://eur-lex.europa.eu/eli/reg/2024/573/2024-02-20/eng/pdf), Annex IV and Article 13, read on EUR-Lex on 1 December 2026. [Implementing Regulation (EU) 2025/33](https://eur-lex.europa.eu/eli/reg_impl/2025/33/oj) let some self-contained catering kit (blast cabinets, artisanal gelato makers, ice makers, frozen drinks dispensers and others) be sold with F-gases of GWP 150 or more from 1 January 2025 to 30 June 2026. That exemption has lapsed, and the [Commission's list of implementing acts](https://climate.ec.europa.eu/areas-action/fluorinated-greenhouse-gases/documentation/f-gas-legislation_en) showed no replacement for this kit as at 1 December 2026.

- **Check your own kit:** the free [F-gas checker](/tools/fgas-checker.html) tells you whether a fridge, freezer or chiller can be sold new or topped up under these rules.
- **In practice:** new kit in NI should run on natural refrigerants: CO2 (R744), propane (R290), isobutane (R600a, already standard in home fridges) or ammonia (R717) in large plants. Each has its own safety rules: ammonia is toxic, propane is flammable, CO2 runs at high pressure.
- **GB is different:** GB has its own F-gas regime. Defra consulted on reforming it from 5 November to 17 December 2025 ([Defra](https://consult.defra.gov.uk/fluorinated-gases-and-ozone-depleting-substances-policy-team/f-gas-regulation-in-great-britain)) and reportedly said on 15 May 2026 that it would not legislate in 2026 to change the phase-down steps due from 1 January 2027 (from trade press; confirm on GOV.UK before relying on it). NI firms that supply GB or run sites on both sides of the Irish Sea face two sets of rules, a Windsor Framework compliance point.
- **Carbon accounting:** leaked refrigerant is a Scope 1 emission for whoever owns or controls the equipment; if your goods sit in someone else's cold store or lorry, those leaks and the lorry's diesel fall in your Scope 3. Many small firms miss leaks because they only show up as a top-up on the engineer's invoice. NI electricity comes from the all-island Single Electricity Market, so say which grid factor you use for Scope 2. More in [Refrigerant leaks: the carbon you can't see](/learn/refrigerant-leaks/).

## When the freezer is hacked

In autumn 2026 someone worked out that the quickest way to spoil a supermarket's stock was not to break in but to log in. Twice in four weeks, attackers reached refrigeration controllers over the internet and switched cabinets to defrost in the small hours. By the time staff arrived, cabinets were warming and some controllers had been set as high as 50°C.

**What happened**

| Date (2026) | Where | What was reported |
| --- | --- | --- |
| Night of 11–12 October | France, with fewer stores in Belgium, Germany, the Netherlands, Portugal, Poland and Spain | Controllers at about 700 French sites hijacked, with at least 15 fires reported; defrost cycles started and target temperatures raised. CERT-FR named Danfoss AK-SM and AK-SC system managers and Copeland and Dixell XWEB supervisors |
| Night of 1–2 November | At least 11 countries, including Sweden, Belgium, Ireland, Luxembourg, Estonia, Finland, the Netherlands, Germany, Romania, Italy and the UK ([Al Jazeera](https://www.aljazeera.com/news/2026/11/4/eu-urges-action-as-germany-romania-and-uk-report-supermarket-cyberattacks)) | Carrefour said 15 of its 700-plus Belgian stores were hit; a handful of Swedish stores, ICA among them, threw away stock; Musgrave confirmed a cyber incident in refrigeration at 13 SuperValu stores in the Republic, which pulled chilled and frozen stock ([Irish Examiner](https://www.irishexaminer.com/news/arid-41932038.html)) |
| 3 November | UK | The UK NCSC said meat processing firms had also been hit, with "minimal" national impact ([Irish News](https://www.irishnews.com/news/uk/uk-meat-processing-firms-hit-amid-fridge-and-freezer-cyber-attacks-VSEECSIFTZK3BDSPLUQW6NZJ2M/)) |

On 9 November 2026 France attributed the October attacks to Shahid Kaveh, a cyber unit of Iran's Islamic Revolutionary Guard Corps, summoned Iran's ambassador and said it would seek European sanctions. Iran rejected the claim ([Al Jazeera](https://www.aljazeera.com/news/2026/11/9/france-accuses-iran-of-cyberattack-on-european-fridges); [The Register](https://www.theregister.com/security/2026/11/09/france-blames-iran-for-supermarket-hack-meltdowns/5308591)). This rests on press reports of the French statement. The November wave has not been publicly attributed.

**How it worked**

Modern stores run all their cabinets from one supervisory controller, which sets temperatures, schedules defrosts and raises alarms. Contractors look after hundreds of stores remotely through the controller's web page, so many were left open to the internet. France's [CERT-FR alert](https://cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-012/), first issued on 12 October 2026 and updated on 13 and 16 October, names Copeland xweb, Danfoss AK-SC, Danfoss AK-SM and Dixell xweb, and puts the problem down to management interfaces exposed to the internet, contrary to good practice. Ireland's NCSC warned on 3 and 13 November that firmware updates, new passwords or "strict mode" alone are not enough for a controller left on the internet. The EU's cyber agencies issued a [joint statement](https://www.enisa.europa.eu/news/joint-statement-on-cyber-incidents-in-refrigeration-systems-across-the-eu) on 4 November.

Separately, researchers have published flaws in Danfoss controllers: Claroty counted 2,765 AK-SM 800A units reachable online in August 2026 ([Claroty Team82](https://blog.claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers)); a US CISA advisory on one flaw dates from May 2025 and a firmware fix exists ([CISA ICSA-25-140-03](https://www.cisa.gov/news-events/ics-advisories/icsa-25-140-03)); and Midnight Blue reported six more unpatched flaws in November ([The Hacker News](https://thehackernews.com/2026/11/six-unpatched-danfoss-refrigeration.html)). Danfoss says most units hit were older products no longer receiving security updates. Security analysts report that the French investigation found exposed interfaces and weak or default passwords, not these flaws, were the way in ([SentinelOne](https://www.sentinelone.com/labs/defrost-and-disrupt-an-assessment-of-europe-s-refrigeration-attacks/)). No official account of the method had been published as at 1 December 2026.

**Why it matters beyond the lost stock**

- **Food safety:** in NI, chilled food must be kept at 8°C or below ([Food Hygiene Regulations (Northern Ireland) 2006, Schedule 4](https://www.legislation.gov.uk/nisr/2006/3/schedule/4)). There is a defence where food went above 8°C for an unavoidable reason, such as defrosting or a temporary breakdown of equipment, but only for a limited period consistent with food safety; whether a deliberate attack on the controller counts as unavoidable has not been tested in court. Quick-frozen food must be kept at −18°C or colder, with brief rises to no warmer than −15°C in transport and local distribution and −12°C in retail display cabinets ([Quick-Frozen Foodstuffs (No.2) Regulations (NI) 2007, Schedule 2](https://www.legislation.gov.uk/nisr/2007/110/schedule/2)). If food that may now be unsafe has left your control, EU general food law, which applies in NI under the Windsor Framework, requires you to withdraw it and tell the authorities (Article 19 of Regulation 178/2002): in NI that means your district council and the Food Standards Agency. So the decision rests on temperature records and a HACCP review with the environmental health officer. A slow, partial warm-up is the dangerous case because it may not be noticed.
- **Correlated failure:** one contractor or one controller model can take down hundreds of stores at once. That is a supply and insurance risk, not just an IT one.
- **Carbon and waste:** every tonne of spoiled frozen food throws away the energy used to grow, freeze and ship it.
- **NI exposure:** no NI store had been reported as hit as at 1 December 2026, but Musgrave, which owns SuperValu, also trades in NI, and NI firms may use the same controller makes and contractors. Check yours.

**What operators should do now** (from CERT-FR, ENISA, the Irish and UK NCSCs and the security researchers quoted above)

- List every refrigeration and temperature controller, its model, its firmware and who can reach it remotely.
- Take controllers off the open internet; allow remote access only through a VPN or secure gateway with multi-factor login.
- Change default and shared contractor passwords; update firmware; replace controllers that no longer get updates.
- Separate refrigeration networks from shop and office networks.
- Set safe limits on setpoints and defrost, with an alarm if anyone changes them.
- Fit independent high-temperature alarms (a cheap standalone probe that texts a manager) so a hacked controller cannot hide a warm-up.
- Practise running the plant by hand, so staff can keep it cold if the controller has to be cut off.
- Back up controller settings, and keep the logs before any reset, as evidence.
- Write a short incident plan: who decides, who to call at 2am, and who to report to.
- Check contracts and insurance before cutting a contractor's data link: liability caps, stock-deterioration cover, and cyber and war exclusions now that a state has been named.

Food safety decisions after a warm-up rest with the business and its environmental health officer. Whether a firm must also report the cyber incident depends on where it operates and what it does (position at 2 December 2026):

- **NI and GB:** the [NIS Regulations 2018](https://www.legislation.gov.uk/uksi/2018/506/contents) do not cover food businesses. The [Cyber Security and Resilience Bill](https://bills.parliament.uk/bills/4035), which will amend and extend them, is still before Parliament (no Royal Assent at 2 December 2026) and, as drafted, does not add food or retail; some peers and MPs have argued for retail to be added. So most NI food firms have no duty to report an attack on their refrigeration to a cyber regulator, though reporting to the police and the NCSC is still worthwhile.
- **Personal data:** if customer or staff data was exposed, UK GDPR requires a report to the Information Commissioner within 72 hours unless the breach is unlikely to put people at risk.
- **The Republic:** under the EU's NIS2 Directive, medium and larger food businesses in wholesale distribution or industrial production and processing (not retail) must give an early warning within 24 hours, a notification within 72 hours and a final report within a month ([Directive (EU) 2022/2555](https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng), Article 23 and Annex II). Ireland had not yet passed its National Cyber Security Bill to put NIS2 into Irish law; the European Commission referred it to the EU Court of Justice in July 2026. NIS2 does not apply in NI.
- **Food safety reporting is separate:** the withdrawal and notification duty above applies whatever the cause of the warm-up.

This is general information, not legal advice; a food-law or data-protection solicitor should confirm how it applies to your business.

## Small suppliers and NI opportunities

NI's niche growers need a shared, efficient and secure freezing step before they can compete with Belgian chips or Serbian raspberries in the freezer aisle.

- **A shared freezing hub:** one IQF or plate freezer, run on CO2 or propane, shared by soft-fruit and veg growers, with its waste heat going to a packhouse or polytunnel.
- **Start with what exists:** CAFRE's [Food Business Incubation Centre](https://www.cafre.ac.uk/about-us/our-facilities/food-facilities/food-business-incubation-centre-fbic/) at Loughry already offers shared freezer storage and a blast freezer. A grower freezing hub should first ask whether that model can be scaled or copied, then cost the kit, the tonnes a year and the price per kilo against landed Belgian or Serbian product.
- **Replacement for small kitchens, shops and homes:** a simple scheme to replace the oldest plug-in units and home freezers would cut bills and leaks together.
- **Secure by design:** any grant for cold-chain kit should require that controllers are not exposed to the internet and have a supported firmware life.
- **Electric transport refrigeration:** NI's short haul distances suit electric and battery fridge units; port plug-in points at Belfast and Larne would cut diesel reefer running.
- **Carbon reporting:** refrigerant leaks and TRU diesel are Scope 1 if you own or run the kit and Scope 3 if a haulier or cold store does; either way they matter for any NI processor answering supermarket, CSRD or carbon-budget questions.

**The funding gap (checked 1 December 2026):** no NI scheme was open for freezing kit or freezer replacement. The [NISEP 2026-27 schemes](https://www.uregni.gov.uk/files/uregni/documents/2026-04/NISEP%20List%20of%20Schemes%202026-27%20-%20080426.pdf) fund heating, insulation and lighting, not fridges or freezers; Invest NI's [Energy Efficiency Capital Grant](https://investni.com/support-for-business/energy-efficiency-capital-grant) is paused; DAERA's [Sustainable Farming Investment Scheme](https://www.daera-ni.gov.uk/articles/sustainable-farming-investment-scheme) Round 1 is closed, and its list includes a refrigerated produce store but no freezing equipment.

**What we don't know yet:** there is no NI-specific figure for cold-chain energy, and the UK figures above are for 2019.

Which local fruit and vegetables are worth freezing? The new [fruit and vegetable footprint and nutrition dashboard](/tools/dashboards/fruit-veg-footprint-nutrition.html) compares 36 crops that grow here on carbon, run-off, and vitamins and minerals, raw and cooked.

## Terms used

- **F-gases:** fluorinated greenhouse gases, the synthetic refrigerants (HFCs and others) covered by the F-gas rules.
- **GWP (global warming potential):** how much a gas warms the climate compared with the same mass of CO2 over 100 years.
- **IQF (individually quick frozen):** freezing pieces separately in cold air so they do not clump.
- **TRU (transport refrigeration unit):** the fridge unit on a lorry or trailer, often with its own diesel engine.
- **Scope 1, 2 and 3:** a firm's direct emissions; emissions from the electricity it buys; and emissions in its supply chain.
- **MtCO2e:** million tonnes of carbon dioxide equivalent.

## Sources

- Foster, Brown and Evans, [Carbon emissions from refrigeration used in the UK food industry](https://ukerc.ac.uk/publications/carbon-emissions-from-refrigeration-used-in-the-uk-food-industry/download), LSBU/UKERC (2019 data). The paper's abstract gives 14.1 MtCO2e and 3.5% of UK territorial emissions; its body and sector tables give 12.9 MtCO2e and about 2.8%, used here because the stage figures come from them.
- Lagoeiro et al., [Quantifying energy consumption and carbon emissions from retail refrigeration in the UK](https://iifiir.org/en/fridoc/quantifying-energy-consumption-and-carbon-emissions-from-retail-148911), IIR, 2024.
- J. Evans, [Supermarket energy use and greenhouse gas emissions](https://cibse.org/media/klwg2btt/20160303_j-evans_supermarket-energy-use-and-greenhouse-gas-emissions.pdf), IOR, 2016.
- FRPERC for Defra: [blast freezing sector note](https://grimsby.ac.uk/documents/defra/sectrep-blastfreezing.pdf); [pie blast-chilling case study](https://grimsby.ac.uk/documents/defra/manf-piecoolcasestudy.pdf); [Food chilling and freezing technologies](https://grimsby.ac.uk/documents/defra/manf-foodchill&freeze.pdf).
- Zemo Partnership for DfT, [auxiliary transport refrigeration units](https://www.zemo.org.uk/news-events/news,zemo-study-highlights-ghg-and-polluting-emissions-from-hgvs-auxiliary-trans_4616.htm), February 2024.
- University of Birmingham, [Retail refrigeration: making the transition to clean cold](https://www.birmingham.ac.uk/documents/college-eps/energy/publications/retail-refrigeration.pdf).
- Which?, [energy-efficient freezers](https://www.which.co.uk/reviews/freezers/article/energy-efficient-freezers) (secondary; consumer testing). DECC, [Cold appliances field trial](https://assets.publishing.service.gov.uk/media/5a806a5340f0b623026935f9/Cold_appliances_field_trial_report_FINAL_230117__2_.pdf), 2017. Utility Regulator, [Power NI tariff review, July 2026](https://www.uregni.gov.uk/files/uregni/documents/2026-05/Power%20NI%20Tariff%20Review%20Paper%20-%20July%202026.pdf).
- DAERA, [F-gas regulation in NI](https://www.daera-ni.gov.uk/node/41668); [Regulation (EU) 2024/573](https://eur-lex.europa.eu/eli/reg/2024/573/2024-02-20/eng/pdf); [Implementing Regulation (EU) 2025/33](https://eur-lex.europa.eu/eli/reg_impl/2025/33/oj); Defra, [F-gas regulation in Great Britain consultation](https://consult.defra.gov.uk/fluorinated-gases-and-ozone-depleting-substances-policy-team/f-gas-regulation-in-great-britain).
- VLAM, [Belgian frozen vegetable trade 2016–2025](https://www.vlaanderen.be/vlam/sites/default/files/publications/2026-07/BH%20bevroren%20groenten%202016-2025.pdf) (from Eurostat).
- Food law and incident reporting: [Food Hygiene Regulations (NI) 2006, Schedule 4](https://www.legislation.gov.uk/nisr/2006/3/schedule/4); [Quick-Frozen Foodstuffs (No.2) Regulations (NI) 2007, Schedule 2](https://www.legislation.gov.uk/nisr/2007/110/schedule/2); [Regulation (EC) 178/2002](https://eur-lex.europa.eu/eli/reg/2002/178/oj/eng), Article 19 (the EU version applies in NI); [NIS Regulations 2018](https://www.legislation.gov.uk/uksi/2018/506/contents); [Cyber Security and Resilience Bill](https://bills.parliament.uk/bills/4035) (stage checked 2 December 2026); [Directive (EU) 2022/2555 (NIS2)](https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng); Law Society Gazette Ireland, [Government pledge on delayed cyber bill](https://www.lawsociety.ie/gazette/top-stories/2026/october/government-pledge-on-delayed-cyber-bill/), 7 October 2026 (secondary).
- Cyber: [CERT-FR alert CERTFR-2026-ALE-012](https://cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-012/); [ENISA joint statement, 4 November 2026](https://www.enisa.europa.eu/news/joint-statement-on-cyber-incidents-in-refrigeration-systems-across-the-eu); [CISA ICSA-25-140-03](https://www.cisa.gov/news-events/ics-advisories/icsa-25-140-03); [Claroty Team82](https://blog.claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers); [The Hacker News](https://thehackernews.com/2026/11/six-unpatched-danfoss-refrigeration.html); [SentinelOne](https://www.sentinelone.com/labs/defrost-and-disrupt-an-assessment-of-europe-s-refrigeration-attacks/); news reports from Al Jazeera, The Register, the Irish Examiner and the Irish News as linked above. The French official attribution is cited through press coverage.

*General information, not legal advice.*

*AI was used as an assistive tool to help research, draft and lay out this document from the consultant's research, knowledge and questioning; figures were checked against the official sources listed.*
{% endif %}
