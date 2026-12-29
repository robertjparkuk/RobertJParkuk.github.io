---
title: "Data centres: power, heat and place"
date: 2027-01-06 06:30:00 +0000
image: /assets/social/data-centres.jpg
tags: ["Data centres", "Electricity", "Heat", "Planning", "Water", "Carbon", "Northern Ireland"]
description: "A 300 MW data centre at Kilroot would use about 30% of Northern Ireland's electricity. What data centres are, the power, water and carbon they need, the heat they throw away, and the questions NI councils should ask. A 31-page briefing with two free calculators."
rules_checked: "25 December 2026"
hero_eyebrow: "Data centres · Grid · Heat"
hero_title: "Data centres: <em>power, heat and place</em>."
hero_lead: "Every watt a data centre buys comes out as heat. What a 300 MW site at Kilroot would mean for Northern Ireland's grid, water and councils, and where the heat could go."
hero_until: 2027-01-20T07:30:00Z
---

A data centre is a building that turns electricity into computing, and then into warm air or warm water. The computing is the product. The heat, today, is mostly thrown away. Northern Ireland has no data centre policy, and it has a 300 MW proposal at Kilroot in the grid queue. This briefing sets out what data centres are, what they need, and what NI should decide before the first large one arrives.

**Download the briefing:** [Data centres: power, heat and place (PDF, 31 pages)]({{ '/assets/briefings/data-centres-power-heat-and-place-2026-12.pdf' | relative_url }}), or the [print version]({{ '/assets/briefings/data-centres-power-heat-and-place-2026-12-print.pdf' | relative_url }}), which is light on ink.

**Try the numbers yourself:** the [data centre calculator]({{ '/tools/data-centre-calculator.html' | relative_url }}) turns any site size into GWh, share of NI demand, carbon and water, and the [heat-reuse matcher]({{ '/tools/heat-reuse-matcher.html' | relative_url }}) shows what its heat could warm.

## Power in, heat out

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/power-chain.png' | relative_url }}" alt="How power flows through a data centre: grid, substation, switchgear with diesel or HVO backup generators, UPS batteries, power distribution units and the server racks, with cooling plant taking the heat out. At a PUE of 1.3, of each 1.0 MWh into the site, 0.77 goes to IT equipment, 0.18 to cooling and 0.05 to other uses." loading="lazy"><figcaption>Simplified. Power usage effectiveness (PUE) compares the whole site's electricity with what reaches the IT equipment.</figcaption></figure>

The world's data centres used 485 TWh of electricity in 2025, up 17% in a year. The International Energy Agency expects about 950 TWh by 2030, close to 3% of world electricity ([IEA, April 2026](https://iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions)). Artificial intelligence is the fastest-growing part of that, but not yet the largest.

## The scale for Northern Ireland

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/ni-scale.png' | relative_url }}" alt="Bar chart in GWh a year: Northern Ireland electricity use in the 12 months to September 2026, 8,869; Kilroot proposal at 300 MW full output all year, 2,628; Kilroot at 80% average load, 2,102; Foyle Port campus, 100 MW at 80%, 701; Ireland's data centres in 2025, 7,663." loading="lazy"><figcaption>NI used 8,869 GWh in the 12 months to September 2026 (<a href="https://www.economy-ni.gov.uk/articles/electricity-consumption-and-renewable-generation-statistics">Department for the Economy</a>). Peak 1,498 MW on 8 January 2025 (SONI).</figcaption></figure>

Run flat out for a year, a 300 MW site would use about 30% of the electricity Northern Ireland uses now. The Utility Regulator extended SONI's deadline for a Kilroot grid offer, for a maximum import capacity of 300 MW, in November 2024 ([UR decision, 19 November 2024](https://uregni.gov.uk/publications/ur-decision-soni-condition-25-extension-request-kilroot-data-centre)). Whether an offer was then made, accepted or lapsed is not confirmed as at 25 December 2026. Under NI's "partially deep" charging policy, the customer pays for its connection and nearby reinforcement; deeper upgrades are shared across all bill payers.

## One island grid, and Great Britain's

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/allisland-map.png' | relative_url }}" alt="Map of the island of Ireland with Great Britain: NI peak 1,498 MW and about 1,450 MW of wind; Ireland peak 6,024 MW and data centres at 959 MVA in 2024; Moyle interconnector 500 MW to Scotland; East–West 500 MW and Greenlink 504 MW to Wales; Celtic 700 MW to France from late 2028; the North–South Interconnector due October 2031; LirIC 700 MW proposed." loading="lazy"><figcaption>Sources: SONI and EirGrid, All-Island Resource Adequacy Assessment 2026–2035; interconnector owners. Schematic positions.</figcaption></figure>

Northern Ireland's electricity is part of one island market, the Single Electricity Market, balanced by cables to Great Britain. A large data centre anywhere on the island affects prices and security of supply everywhere on it. SONI's adequacy study finds NI within its security standard to 2031 and short of it from 2032, needing up to 120 MW more by 2035 in the base case and up to 320 MW in the secure case. A 300 MW data centre is about the size of that whole gap. The North–South Interconnector, which would lift transfers from about 300 MW to about 1,200 MW, is now expected in October 2031. More on that in [The price of a separate grid]({{ '/blog/2026/11/the-price-of-a-separate-grid/' | relative_url }}) and [Ireland, Europe's weak flank]({{ '/blog/2026/11/ireland-europes-weak-flank/' | relative_url }}).

In Great Britain, NESO expects 5.2 GW of data centre demand by 2030, against about 72.8 GW of connection requests to 2039.

## Wind turned down, and why a big new load matters

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/dispatch-down.png' | relative_url }}" alt="Bar chart of wind energy turned down in 2025: Northern Ireland 22.0%, Ireland 11.4%, all-island 13.4%, split into constraint (local network limits) and curtailment (system-wide limits)." loading="lazy"><figcaption>Source: EirGrid and SONI, annual renewable constraint and curtailment report for 2025.</figcaption></figure>

In 2025, 22% of the wind energy Northern Ireland could have produced was turned down, mostly because the local network could not carry it. A data centre in the right place could soak up some of that. In the wrong place, it adds demand faster than renewables, and the renewable share falls: a 300 MW site at 80% load would take NI from 50% renewable to about 40%, against a legal target of 80% by 2030.

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/dilution.png' | relative_url }}" alt="Bar chart with the same 4,435 GWh of renewable electricity in each bar: NI today, 8,869 GWh of use and 50% renewable; plus Kilroot at 80% load, 10,971 GWh and 40%; plus the Foyle Port site as well, 11,672 GWh and 38%." loading="lazy"><figcaption>Author's calculation from DfE consumption statistics (12 months to September 2026). Try other sizes in the data centre calculator.</figcaption></figure>

## What happened in Ireland

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/ireland-series.png' | relative_url }}" alt="Line chart: data centres' share of Ireland's metered electricity rose from 5% in 2015 to 23% in 2025." loading="lazy"><figcaption>Source: <a href="https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/keyfindings/">CSO, Data Centres Metered Electricity Consumption 2025</a>.</figcaption></figure>

Data centres used 23% of Ireland's metered electricity in 2025: 7,663 GWh. Since December 2025, a new data centre there must bring its own power, and match at least 80% of its demand with new renewable generation ([CRU, 12 December 2025](https://www.cru.ie/about-us/news/new-electricity-connection-policy-for-data-centre/)).

## Where the sites are

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/ni-map.png' | relative_url }}" alt="Map of Northern Ireland showing the proposed 300 MW Kilroot data centre, the permitted 100 MW Foyle Port site, sites at Ballykelly and Coleraine, public sector data centres in Belfast, the Moyle interconnector to Scotland, the planned North–South Interconnector and the Kelvin subsea cable to North America." loading="lazy"><figcaption>Sites compiled from a secondary tracker (Data Centre Map, read 14 December 2026) and the UR decision. Check each against the council planning portal before quoting.</figcaption></figure>

Kilroot power station already draws cooling water from Belfast Lough ([DAERA marine licence ML2020011](https://www.daera-ni.gov.uk/publications/marine-licence-ml2020011-kilroot-power-station)). The briefing looks at sea cooling elsewhere, from Finland and Orkney to a 24 MW wind-powered subsea site off Shanghai, and at what it would take on the Antrim coast.

## The heat is a resource

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/heat-ladder.png' | relative_url }}" alt="Heat ladder: an air-cooled data centre gives heat at about 30 °C and a liquid-cooled AI data centre at about 55 °C, against an advanced modular reactor at about 750 °C. Uses from soil warming, digesters, greenhouses and fish farms at the bottom, through pools, drying and district heating, to industrial steam and hydrogen at the top. A heat pump lifts data centre heat to 70 to 75 °C for district heating." loading="lazy"><figcaption>Approximate temperatures. A heat pump can lift low-grade heat to district-heating temperatures.</figcaption></figure>

In Odense, a Meta data centre heats about 12,000 homes ([Ramboll project page](https://www.ramboll.com/en-us/technology/projects/energy/meta-surplus-heat-to-district-heating), secondary). In Tallaght, Amazon's heats council and university buildings ([SEAI case study](https://www.seai.ie/case-studies/tallaght-district-heating)). The lesson is the one advanced modular reactors teach: put the heat user next to the source from day one. In Northern Ireland, the near-term users are farm digesters, horticulture, drying and leisure centres, not city heat networks.

## Heat, biomethane and the farm

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/heat-biomethane-loop.png' | relative_url }}" alt="Loop diagram: a liquid-cooled data centre sends heat at 40 to 60 °C to a heat pump, which serves homes, pools and hospitals and a biomethane hub. Farms send slurry to the hub and take back digestate. The hub injects biomethane into the gas grid, which can fuel the data centre's backup engines." loading="lazy"><figcaption>Schematic. Temperatures are typical industry values.</figcaption></figure>

Northern Ireland's biomethane plans and a data centre's heat fit together better than most pairings. The new hubs that upgrade farm biogas for the gas grid have no engine to keep their digesters warm, and need heat at 50 to 60 °C; liquid-cooled data centre heat, lifted by a heat pump, matches that. In return, gas engines running on grid gas, backed by biomethane certificates, could replace some of the diesel kept for backup. Scale matters: one 100 MW site running its engines 2,000 hours a year would burn about 500 GWh of gas, close to a tenth of Ireland's whole 2030 biomethane target. Read with [Robert J. Park's biomethane consultation response]({{ '/public-sector/consultation-responses/biomethane-strategy/' | relative_url }}), the [slurry-to-gas calculator]({{ '/tools/slurry-to-gas.html' | relative_url }}) and the [NI biomethane and nutrients dashboard]({{ '/tools/dashboards/ni-biomethane-nutrients.html' | relative_url }}).

## Who decides, and how

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/decide.png' | relative_url }}" alt="Flowchart of a data centre planning decision in Northern Ireland: pre-application notice for major development (5,000 square metres or 1 hectare), 12 weeks of community consultation, application with statements, council decision with conditions and a section 76 agreement, then building control and permits. Statutory consultees feed in. The Department for Infrastructure decides if on-site generation is 30 MW or more, or if it calls the application in. Parallel consents: generator permit, discharge consent, abstraction licence, marine licence, generating consent. The SONI grid offer sits outside planning." loading="lazy"><figcaption>Thresholds: Planning (Development Management) Regulations (NI) 2015. Whether dispatchable on-site plant counts as a generating station is for DfI to confirm. Not legal advice.</figcaption></figure>

Most data centre applications in Northern Ireland would be decided by the council, without a regional policy to lean on. Councils can secure some things by condition, more by a section 76 agreement, and a community fund only by negotiation. See [Eleven councils, no complete plan]({{ '/blog/2026/11/eleven-councils-no-complete-plan/' | relative_url }}) for how NI's councils' local development plans differ.

## Demand to 2035

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/forecasts.png' | relative_url }}" alt="Four small bar charts, each on its own scale. World (IEA): 415 TWh in 2024, 485 in 2025, 950 by 2030. Great Britain (NESO): 5.2 GW of data centre demand in 2030, range 3.7 to 6.3, against 72.8 GW of requests to 2039. Ireland (EirGrid): 959 MVA in 2024, 1,870 MVA by 2035 in the median case. Northern Ireland, author's scenarios for 2035: 0.1, 0.7 or 2.7 TWh a year." loading="lazy"><figcaption>World: IEA, 16 April 2026. GB: NESO. Ireland: EirGrid and SONI, AIRAA 2026–2035. NI: author's scenarios.</figcaption></figure>

Every official forecast rises. Data centres use about 1.5% of the world's electricity now and about 3% by 2030 (IEA). In Ireland they are at 23% and heading for about 30% by 2030. Northern Ireland has nothing connected at transmission level today, and the author's scenarios run from almost nothing to nearly a third of demand by 2035, depending on one or two decisions. That spread is the case for a policy now.

## The rules are moving

<figure class="learn-figure infographic"><img src="{{ '/assets/briefings/data-centres/rules-timeline.png' | relative_url }}" alt="Timeline from 2024 to 2027: UK makes data centres critical national infrastructure (12 September 2024); UR extends the Kilroot offer deadline (19 November 2024); Oxfordshire AI Growth Zone (April 2025); EU waste-heat duty applies (11 October 2025); Ireland's own-power rule (12 December 2025); Shanghai subsea data centre operating (May 2026); EU rating scheme proposed (21 September 2026); England's draft national policy statement (October 2026); its scrutiny ends (17 February 2027); EU minimum standards proposal planned for the second quarter of 2027." loading="lazy"><figcaption>Statuses as at 25 December 2026.</figcaption></figure>

- **EU:** data centres of 500 kW or more report energy, water and heat each year under the Energy Efficiency Directive ([Delegated Regulation (EU) 2024/1364](https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj)). Whether that reaches Northern Ireland under the Windsor Framework is not settled; take specialist advice.
- **England:** a [draft national policy statement for data centres](https://assets.publishing.service.gov.uk/media/6ae37e6183b993d8d93eb7d4/draft-national-policy-statement-for-data-centres.pdf), laid on 28 October 2026 with consultation closing on 8 January 2027, covers sites of 100 MW or more, with a PUE expectation of 1.3. It applies in England only.
- **Northern Ireland:** no data centre policy. Councils decide most applications without that frame. NI's fourth carbon budget (77% below baseline) was made on 24 November 2026, and a large new electricity load makes it harder to meet; see [Northern Ireland's fourth carbon budget]({{ '/blog/2026/12/northern-irelands-fourth-carbon-budget-what-was-set-and-what-happens-next/' | relative_url }}).

## The rest of the briefing

- How data centres are designed and connected, including subsea cables to NI and data sovereignty.
- Water use (WUE) and NI Water in dry summers.
- Carbon: grid electricity, backup diesel generators and their permits, and the embodied carbon in buildings and servers.
- The elements inside a server, e-waste and critical minerals.
- AI's share of demand against ordinary cloud work.
- Jobs and rates income for councils.
- Three demand scenarios for NI and nine predictions, each marked with a confidence level and labelled as the author's view.
- Questions for councils and NI parties to ask before the first large application is decided, an almanac and full sources.

*Statuses checked 25 December 2026, after two review panels. Forecasts and predictions are the author's and are labelled as such. Figures from companies about their own sites are their own. General information, not legal, planning or tax advice. AI was used as an assistive tool to help research, draft and lay out this document from the consultant's research, knowledge and questioning; figures were checked against the official sources listed.*

*Need a hand? Book a free first call: [robert@robertjpark.co.uk](mailto:robert@robertjpark.co.uk) or 07450 349480.*
