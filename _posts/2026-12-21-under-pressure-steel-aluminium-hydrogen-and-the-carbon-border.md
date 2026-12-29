---
title: "Under Pressure: steel, aluminium, hydrogen and the carbon border"
date: 2026-12-21 06:30:00 +0000
tags: ["Elements", "Learn", "CBAM", "UK ETS", "EU ETS", "Steel", "Aluminium", "Hydrogen", "Titanium", "Chromium", "Molybdenum", "Carbon footprint", "Northern Ireland"]
image: /assets/learn/elements/periodic-trends-b3.png
description: "A plain-English paper on the metals and the gas in the carbon border tax: why metals hide in their oxides and what it costs to get them out, the Ellingham chart, blast furnace v. electric arc, the aluminium smelter, the Kroll process, passive oxide films, hydrogen as fuel and reductant, how CBAM counts embedded emissions, and what it means for Northern Ireland."
---

*Every metal in this batch spends most of its life in the ground stuck to oxygen. Pulling it off takes heat, carbon, electricity or hydrogen, and leaves carbon dioxide behind. From 2027 the UK, like the EU, will put a price on that carbon at the border. This paper is about the chemistry under the pressure.*

The title borrows from *Under Pressure*, Queen and David Bowie's 1981 hit. It opens the third batch of the element compendium, *Under pressure: the CBAM metals and hydrogen*. The first batch, opened by [Together in Electric Dreams]({{ '/blog/2026/12/together-in-electric-dreams/' | relative_url }}), covered battery metals; the second, opened by [Opposites Attract]({{ '/blog/2026/12/opposites-attract-magnets-fuel-cells-and-the-rare-earths/' | relative_url }}), the rare earths and magnets. This one covers [hydrogen]({{ '/blog/2026/12/hydrogen-fuel-feedstock-and-the-colour-question/' | relative_url }}), [iron and steel]({{ '/blog/2026/12/iron-and-steel-the-metal-under-the-carbon-border/' | relative_url }}), [aluminium]({{ '/blog/2026/12/aluminium-frozen-electricity-that-can-be-melted-again/' | relative_url }}), [chromium]({{ '/blog/2026/12/chromium-the-shine-on-stainless-and-the-hexavalent-problem/' | relative_url }}), [titanium]({{ '/blog/2026/12/titanium-strong-light-and-mostly-white-paint/' | relative_url }}) and [molybdenum]({{ '/blog/2026/12/molybdenum-the-steel-stiffener-and-the-copper-thief-in-the-field/' | relative_url }}). Hydrogen, iron and steel and aluminium are goods in their own right under both the EU and UK carbon border adjustment mechanisms (CBAM), and so is ferrochrome. Molybdenum and titanium travel inside steel and other products.

<figure class="learn-figure infographic"><img src="{{ '/assets/learn/elements/periodic-trends-b3.svg' | relative_url }}" alt="The periodic table coloured by s, p, d and f blocks, with arrows showing electronegativity rising towards fluorine and atoms growing larger down the groups; hydrogen, aluminium, titanium, chromium, iron and molybdenum outlined in red." loading="lazy"><figcaption>Where the batch sits: hydrogen on its own at the top, aluminium in the p-block, and four transition metals across the d-block.</figcaption></figure>

## 1. Why metals hide in oxides

Most metals on Earth are found as oxides, sulphides, silicates or carbonates. That is not bad luck. The bond between a metal and oxygen releases energy when it forms, so given time, air and water, metals go back to oxide. Rust is iron returning home.

- **Making a metal is running that reaction backwards.** You have to supply at least the energy the oxide gave out when it formed, and in practice much more.
- **The Ellingham chart** plots how much energy (strictly, Gibbs free energy) each oxide gives out when it forms, per mole of oxygen, against temperature. The lower an oxide's line, the more tightly the metal holds its oxygen. An element can strip oxygen from any oxide whose line lies above its own at that temperature.
- **Carbon's special trick.** Most oxide lines slope upwards: they become easier to break as temperature rises. The line for carbon burning to carbon monoxide slopes downwards, because two gas molecules are made from one. Above about 720 °C, carbon's line crosses below iron's. That is why a blast furnace works, and why carbon has been the reducing agent of the iron age.
- **Where carbon fails.** Chromium's oxide line is crossed by carbon only above about 1,200 °C, and titanium's only around 1,700 °C, where carbon gives titanium carbide, not metal. Aluminium's lies lower still. Aluminium needs electricity. That is why these metals are so much more carbon- and energy-intensive per kilogram than iron.
- **Hydrogen sits close to iron.** On the chart its line lies just above iron oxide's, yet it reduces iron ore in practice because a stream of hydrogen sweeps the water away and keeps the reaction moving. It cannot reduce aluminium, titanium or chromium oxides.

<figure class="learn-figure infographic"><img src="{{ '/assets/learn/elements/ellingham.svg' | relative_url }}" alt="A simplified Ellingham diagram from 0 to 2,000 degrees C. Lines for forming FeO, water, Cr2O3, TiO2 and Al2O3 slope upwards; the carbon to carbon monoxide line slopes downwards and crosses below iron oxide at about 720 degrees C." loading="lazy"><figcaption>Why carbon can strip iron ore but not bauxite. Rounded, illustrative values for teaching.</figcaption></figure>

## 2. Steel: three routes and a floor

About 1.85 billion tonnes of steel were made in 2025. Roughly 70% came from blast furnaces, where coke reduces iron ore and a basic oxygen furnace then burns off the excess carbon. Most of the rest came from electric arc furnaces melting scrap or directly reduced iron ([IEA](https://www.iea.org/reports/breakthrough-agenda-report-2025/steel)).

- **Carbon per tonne by route (2024):** blast furnace–basic oxygen 2.34 t CO₂; direct reduced iron–electric arc 1.47; scrap–electric arc 0.69; world average 1.92 ([worldsteel, Sustainability Indicators 2025](https://worldsteel.org/wp-content/uploads/Sustainability-Indicators-2025.pdf)).
- **The floor.** Even a perfect blast furnace releases at least 1.18 t CO₂ per tonne of iron, because that is the carbon that leaves with the oxygen (Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂). Real furnaces emit about twice that.
- **The hydrogen route** swaps the CO₂ for water and needs about 54 kg of hydrogen per tonne of iron, made with clean electricity to be worth it.
- **Scrap is the cheapest cut.** Melting steel that has already been made avoids the reduction altogether. The limit is how much scrap there is, and how clean.

<figure class="learn-figure infographic"><img src="{{ '/assets/learn/elements/steel-routes.svg' | relative_url }}" alt="Bar chart: blast furnace and basic oxygen 2.34 t CO2 per tonne of crude steel; direct reduced iron and electric arc 1.47; scrap and electric arc 0.69; world average 1.92. Below, the chemistry floor of at least 1.18 t CO2 per tonne of iron with carbon, or about 54 kg of hydrogen." loading="lazy"><figcaption>The route decides the carbon. worldsteel 2024 data; stoichiometry by the author.</figcaption></figure>

## 3. Aluminium: electricity in a bath of molten salt

Aluminium oxide is so stable that no furnace can reduce it with carbon. Since 1886 the answer has been electrolysis: alumina dissolved in molten cryolite at about 960 °C, a heavy direct current, carbon anodes that burn away, and molten aluminium collecting at the bottom (the Hall–Héroult cell).

- **The anodes give at least 1.22 t CO₂ per tonne** of aluminium (2 Al₂O₃ + 3 C → 4 Al + 3 CO₂).
- **The electricity gives the rest,** and how much depends on the grid. The International Aluminium Institute reports primary metal at 14.8 t CO₂e per tonne in 2023 (10.04 t averaged with recycled metal), with most primary metal between about 4.5 and 22 t depending on the smelter's power ([IAI FAQs](https://international-aluminium.org/landing/aluminium-carbon-footprint-faqs/); [IAI](https://international-aluminium.org/global-aluminium-industry-greenhouse-gas-emissions-intensity-reduction-continues-with-total-emissions-below-2020-peak)).
- **Recycling is the big lever.** Remelting scrap skips the electrolysis, needing only a small fraction of the energy.

<figure class="learn-figure infographic"><img src="{{ '/assets/learn/elements/smelter-cell.svg' | relative_url }}" alt="A Hall-Heroult cell: carbon anodes in molten cryolite with dissolved alumina at about 960 degrees C; molten aluminium collecting on the cathode; CO2 given off at the anodes." loading="lazy"><figcaption>The aluminium smelter cell. The anodes set a floor of 1.22 t CO₂ per tonne; the electricity sets the rest.</figcaption></figure>

## 4. Titanium and chromium: the hard cases

- **Titanium** is made by turning ore into titanium tetrachloride with chlorine and coke, then reducing it with molten magnesium (the Kroll process). It is slow, batch and energy-hungry; one widely cited study put it at about 36 kg CO₂e per kg, a figure we have not been able to verify against current data. Most titanium ore never becomes metal: it becomes white titanium dioxide pigment. See [titanium]({{ '/blog/2026/12/titanium-strong-light-and-mostly-white-paint/' | relative_url }}).
- **Chromium** for steel is smelted with carbon to ferrochrome in electric furnaces at high temperature. The industry has reported about 10 t CO₂e per tonne of chromium contained in ferrochrome (ICDA, 2021, via Outokumpu; secondary). Most of it goes into stainless steel. See [chromium]({{ '/blog/2026/12/chromium-the-shine-on-stainless-and-the-hexavalent-problem/' | relative_url }}).
- **Molybdenum** comes from its own mines in China and the United States and, elsewhere, mostly as a by-product of copper mines; it is roasted to oxide, and IMOA's 2024 data put it at about 3.8 to 7.4 kg CO₂e per kg of product. See [molybdenum]({{ '/blog/2026/12/molybdenum-the-steel-stiffener-and-the-copper-thief-in-the-field/' | relative_url }}).

## 5. Crystals and skins: what makes these metals useful

- **Iron changes crystal with heat.** Below 912 °C pure iron is body-centred cubic; above it, face-centred cubic, which can dissolve far more carbon. Heating steel into the face-centred form and cooling it fast traps carbon in a hard, strained structure. That is how a blacksmith hardens a blade, and how a steelworks makes a rail.
- **Three metals grow their own armour.** Chromium in stainless steel, aluminium and titanium each grow an oxide film a few nanometres thick that seals the metal from air and water and heals itself if scratched. Molybdenum makes the stainless film tougher against salt.
- **The irony:** the same strong bond to oxygen that makes these metals so costly to extract is what makes their oxide skins so protective once they are made.

<figure class="learn-figure infographic"><img src="{{ '/assets/learn/elements/iron-phases.svg' | relative_url }}" alt="A temperature scale from 20 to 1,600 degrees C showing iron's body-centred cubic form up to 912 degrees, face-centred cubic to 1,394, and back to body-centred cubic to the melting point at 1,538, with sketches of the two cells." loading="lazy"><figcaption>Iron's change of crystal is what makes heat treatment possible.</figcaption></figure>

<figure class="learn-figure infographic"><img src="{{ '/assets/learn/elements/passive-films.svg' | relative_url }}" alt="Three panels showing the thin oxide films on stainless steel (chromium oxide), aluminium (aluminium oxide) and titanium (titanium dioxide)." loading="lazy"><figcaption>Three metals that protect themselves.</figcaption></figure>

## 6. Hydrogen: fuel, feedstock and reductant

Almost 100 million tonnes of hydrogen were made in 2024, nearly all from natural gas and coal, and less than 1% by low-emissions routes ([IEA, Global Hydrogen Review 2025](https://www.iea.org/reports/global-hydrogen-review-2025/production-highlights-2)). It is used to refine oil and make ammonia and methanol.

- **Its footprint depends on how it is made:** about 10 to 12 kg CO₂e per kg from unabated gas, 22 to 26 from coal ([IEA, Global Hydrogen Review 2024](https://www.iea.org/reports/global-hydrogen-review-2024/ghg-emissions-of-hydrogen-and-its-derivatives)). The UK Low Carbon Hydrogen Standard sets a threshold of 20 g CO₂e per MJ, about 2.4 kg per kg ([DESNZ, version 4, January 2026](https://www.gov.uk/government/publications/uk-low-carbon-hydrogen-standard-emissions-reporting-and-sustainability-criteria)).
- **Electrolysis is only as clean as its electricity.** At about 52 kWh per kilogram, meeting the UK threshold from electricity alone needs power under about 46 g CO₂e per kWh.
- **As a reductant,** hydrogen can replace coke in ironmaking. That is the biggest prize, and the biggest demand for clean electricity.

<figure class="learn-figure infographic"><img src="{{ '/assets/learn/elements/hydrogen-carbon.svg' | relative_url }}" alt="Bar chart of kg CO2e per kg hydrogen: coal 22 to 26; gas 10 to 12; electrolysis on a 200 to 240 g per kWh grid about 10 to 12; UK low-carbon threshold about 2.4." loading="lazy"><figcaption>Hydrogen is only as clean as the way it is made.</figcaption></figure>

## 7. Who supplies them

<figure class="learn-figure infographic"><img src="{{ '/assets/learn/elements/supply-shares-b3.svg' | relative_url }}" alt="Horizontal bars of the leading supplier's share: titanium sponge China 70%; primary aluminium China 61%; titanium dioxide pigment capacity China 61%; chromite ore South Africa 45%; molybdenum China 37%; and the blast furnace route's 70% share of world steel." loading="lazy"><figcaption>One country leads most of these supply chains. USGS 2025 estimates; IEA for steel.</figcaption></figure>

- **China** smelts about 61% of the world's primary aluminium and makes about 70% of titanium sponge (USGS, 2025 estimates).
- **South Africa** mines about 45% of chromite (USGS 2025 estimates, from a secondary table of the USGS data).
- **Molybdenum** is spread more widely: China and the United States mine it in its own right, and Chile and Peru recover it from copper mines.

## 8. Carbon footprints, and how CBAM counts them

<figure class="learn-figure infographic"><img src="{{ '/assets/learn/elements/carbon-footprints-b3.svg' | relative_url }}" alt="Bar chart, logarithmic, of cradle-to-gate kg CO2e per kg: crude steel scrap EAF 0.69 and blast furnace 2.34; technical molybdenum oxide 3.79 and ferromolybdenum 7.41 per kg product; aluminium all including recycled 10.0, primary 14.8; chromium via ferrochrome about 10 per kg chromium; hydrogen from gas 10 to 12; primary aluminium 4.5 to 22; hydrogen from coal 22 to 26; titanium sponge about 36 (2007 study, unverified)." loading="lazy"><figcaption>Carbon per kilogram across the batch spans nearly two orders of magnitude.</figcaption></figure>

A carbon footprint on a datasheet and the "embedded emissions" in CBAM are not the same thing.

- **What CBAM counts.** Both mechanisms charge on the emissions embedded in the goods: the direct emissions of making them and, for some goods, of their precursors (for steel, the iron; for aluminium products, the unwrought metal). Indirect emissions from electricity are counted only for cement and fertilisers in the EU; UK CBAM charges direct emissions only, with indirect emissions delayed until 2029 at the earliest ([HM Treasury factsheet](https://www.gov.uk/government/publications/factsheet-carbon-border-adjustment-mechanism-cbam/factsheet-carbon-border-adjustment-mechanism)).
- **So aluminium's big electricity footprint is largely outside CBAM**, for now. A smelter on coal power and one on hydro can face a similar CBAM charge per tonne, though their full footprints differ several-fold.
- **Default values.** Where an importer cannot get verified actual data from the producer, default values apply. The EU's defaults, set by Commission Implementing Regulation (EU) 2025/2621, carry mark-ups that rise from 2026 to 2028 to push importers towards actual data (S&P Global, secondary). In the UK, default values are set by the government and may be amended by HM Treasury ([HMRC policy summary](https://www.gov.uk/government/publications/carbon-border-adjustment-mechanism-cbam-policy-summary/carbon-border-adjustment-mechanism-cbam-policy-summary), updated 23 November 2026), and the rules for calculating embedded emissions are in the [Carbon Border Adjustment Mechanism (Emissions and Verification) Regulations 2026](https://www.legislation.gov.uk/uksi/2026/995/contents) (SI 2026/995), made under the Finance Act 2026.
- **Carbon price relief.** Both mechanisms deduct a carbon price already paid in the country of origin, if it can be evidenced.

## 9. Two carbon borders and Northern Ireland

<figure class="learn-figure infographic"><img src="{{ '/assets/learn/elements/cbam-uk-eu.svg' | relative_url }}" alt="A two-column table comparing EU and UK CBAM: start dates, sectors, thresholds, indirect emissions, how the price is set, and Northern Ireland." loading="lazy"><figcaption>EU and UK CBAM side by side, as at 17 December 2026. Simplified.</figcaption></figure>

- **EU CBAM** entered its definitive period on 1 January 2026. Importers of more than 50 tonnes a year of steel, aluminium, cement and fertilisers are covered (hydrogen and electricity have no such threshold); certificates for 2026 imports go on sale from 1 February 2027 ([Regulation (EU) 2025/2083](https://eur-lex.europa.eu/eli/reg/2025/2083/oj)). On 1 December 2026 the Parliament and the Council provisionally agreed to extend EU CBAM to 417 steel- and aluminium-intensive downstream products from 1 January 2028, amending the Commission's proposal [COM(2025) 989](https://data.consilium.europa.eu/doc/document/ST-16973-2025-INIT/en/pdf) of 17 December 2025. The deal still needs formal adoption, so it is not yet law (Akin, [EU agrees to extend CBAM to 417 downstream steel and aluminium products](https://www.akingump.com/en/insights/alerts/eu-agrees-to-extend-cbam-to-417-downstream-steel-and-aluminium-products), December 2026; secondary).
- **UK CBAM** applies to aluminium, cement, fertiliser, hydrogen, and iron and steel imported from 1 January 2027, with a £50,000 registration threshold over twelve months. HMRC says registration opens on 1 January 2028; records must be kept from 1 January 2027 ([HMRC](https://www.gov.uk/government/collections/check-if-youll-need-to-register-for-carbon-border-adjustment-mechanism-cbam)).
- **UK–EU linking:** the UK intends to exempt goods originating in the EU, the EEA and Switzerland from UK CBAM from 1 January 2027, with legislation expected after that date and applied retrospectively ([HMRC policy summary](https://www.gov.uk/government/publications/carbon-border-adjustment-mechanism-cbam-policy-summary/carbon-border-adjustment-mechanism-cbam-policy-summary), updated 23 November 2026; DESNZ linking explainer, 20 November 2026). The EU exemption for UK goods is expected from 1 January 2028. Neither is law until regulations are made.
- **Northern Ireland sits across both.** UK CBAM applies throughout the UK. Under the Windsor Framework, Northern Ireland also applies parts of EU customs and goods law. How each mechanism bites on a given movement of goods into Northern Ireland, and in particular whether a load from the Republic of Ireland is a UK CBAM import, is a customs question. We flag it rather than answer it: take advice from a customs specialist.

## 10. What it means for Northern Ireland

- **Fabricators and engineers** are the front line. They import steel sections, plate, stainless sheet, tube, fixings and aluminium extrusions, much of it from outside the UK. See [Bolts, brackets and tanks]({{ '/blog/2026/12/bolts-brackets-and-tanks-when-a-fabricator-is-a-cbam-importer/' | relative_url }}).
- **Farmers buy CBAM goods too,** as fertiliser, and the price of nitrogen follows the price and carbon of hydrogen.
- **The value is in the data.** A fabricator who knows its suppliers' routes and verified emissions can choose lower-carbon steel, pass the numbers to customers who need them for their own reporting, and keep CBAM costs down. One who does not will pay default values.
- **Antrim's geology and Larne's industry** carry the history: iron ore and bauxite were worked from the beds between the basalt flows into the 20th century, and the British Aluminium Company refined alumina at Larne from Christmas Day 1895 until April 1947, for its smelter at Foyers (HSTM Network Ireland; secondary).

## What this means

- **For importers:** list every CBAM good you bring into the UK from outside, by supplier, origin and value. Records start with 1 January 2027 imports.
- **For buyers:** ask for the production route and verified embedded emissions, not just a "green" label.
- **For carbon accountants:** a footprint and CBAM's embedded emissions use different boundaries; know which one a figure is.
- **For policy-makers:** the cheapest tonne of carbon in metals is the one never made, through scrap, recycling and keeping materials in use.

## Further reading on this site

- [Iron and steel: from ore to offcut]({{ '/blog/2026/12/iron-and-steel-from-ore-to-offcut/' | relative_url }})
- [Hydrogen: fuel, feedstock and the colour question]({{ '/blog/2026/12/hydrogen-fuel-feedstock-and-the-colour-question/' | relative_url }})
- [Iron and steel: the metal under the carbon border]({{ '/blog/2026/12/iron-and-steel-the-metal-under-the-carbon-border/' | relative_url }})
- [Aluminium: frozen electricity that can be melted again]({{ '/blog/2026/12/aluminium-frozen-electricity-that-can-be-melted-again/' | relative_url }})
- [Chromium: the shine on stainless and the hexavalent problem]({{ '/blog/2026/12/chromium-the-shine-on-stainless-and-the-hexavalent-problem/' | relative_url }})
- [Titanium: strong, light and mostly white paint]({{ '/blog/2026/12/titanium-strong-light-and-mostly-white-paint/' | relative_url }})
- [Molybdenum: the steel stiffener and the copper thief in the field]({{ '/blog/2026/12/molybdenum-the-steel-stiffener-and-the-copper-thief-in-the-field/' | relative_url }})
- [The 2027 CBAM horizon: the transition for Northern Ireland's goods]({{ '/blog/2026/11/the-2027-cbam-horizon/' | relative_url }})
- [Carbon borders as industrial policy: CBAM, the ETS and UK manufacturing]({{ '/blog/2026/11/carbon-borders-as-industrial-policy-cbam-the-ets-and-reindustrialising-britain/' | relative_url }})
- [Bolts, brackets and tanks: when a Northern Ireland fabricator is a CBAM importer]({{ '/blog/2026/12/bolts-brackets-and-tanks-when-a-fabricator-is-a-cbam-importer/' | relative_url }})
- [CBAM and CSRD: what Northern Ireland manufacturers actually need to know]({{ '/blog/2026/10/cbam-and-csrd-for-ni-manufacturers/' | relative_url }})
- [The carbon deal: who pays, who gains, and what Northern Ireland loses]({{ '/blog/2026/11/the-carbon-deal-what-changes-for-northern-ireland-and-great-britain/' | relative_url }})
- [The 2028 ETS horizon: what linking the UK and EU carbon markets means for Northern Ireland]({{ '/blog/2026/11/the-2028-ets-horizon/' | relative_url }})
- [Focus on Metals & Manufacturing: 5 November 2026]({{ '/blog/2026/11/focus-on-metals-manufacturing-november-2026/' | relative_url }})
- [Focus on Engineering & Fabrication: 3 December 2026]({{ '/blog/2026/12/focus-on-engineering-fabrication-december-2026/' | relative_url }})
- [Focus on Quarrying, Cement & Minerals: 4 December 2026]({{ '/blog/2026/12/focus-on-quarrying-cement-minerals-december-2026/' | relative_url }})
- [Carbon: the element we count]({{ '/blog/2026/11/carbon-the-element-we-count/' | relative_url }})
- [Together in Electric Dreams: batteries, magnets and the electric age]({{ '/blog/2026/12/together-in-electric-dreams/' | relative_url }})
- [A briefing on every element: the interactive periodic table]({{ '/blog/2026/11/a-briefing-on-every-element/' | relative_url }}) and [the table itself]({{ '/tools/periodic-table.html' | relative_url }})

## Almanac

- **Anode.** The electrode where oxidation happens. In a discharging battery it is the negative terminal (graphite in most lithium-ion cells); in an electrolysis cell such as an aluminium smelter it is the positive one.
- **Basic oxygen furnace (BOF).** The vessel in which oxygen is blown through molten blast-furnace iron, with some scrap, to burn off excess carbon and make steel.
- **Blast furnace.** A tall shaft furnace in which coke burns to carbon monoxide that reduces iron ore to molten iron.
- **Carbon price relief.** A deduction from a CBAM charge for a carbon price already paid where the goods were made, if it can be evidenced.
- **Cathode.** The electrode where reduction happens. In a discharging battery it is the positive terminal; in an electrolysis cell such as an aluminium smelter it is the negative one, where the metal forms.
- **CBAM.** Carbon border adjustment mechanism: a charge on the carbon embedded in certain imported goods so they face a carbon price like domestic producers. The EU definitive period began on 1 January 2026; UK CBAM applies to imports from 1 January 2027.
- **Chromium(VI).** Chromium in its +6 oxidation state, as chromates and chromium trioxide: a strong oxidiser, soluble in water, and a human carcinogen.
- **CO₂e.** Carbon dioxide equivalent: greenhouse gases expressed as the amount of CO₂ with the same warming effect over 100 years.
- **Cradle to gate.** A life-cycle boundary that counts everything from extraction to the factory gate, but not use or disposal.
- **Cryolite.** Sodium aluminium fluoride, Na₃AlF₆. Molten, it dissolves alumina in an aluminium smelter cell at about 960 °C.
- **Default values (CBAM).** Emission figures set by the authorities for each kind of CBAM good, used when an importer cannot obtain verified actual data from the producer.
- **Direct reduced iron (DRI).** Iron made by taking the oxygen out of ore pellets with gas or hydrogen while they stay solid, then usually melted in an electric arc furnace.
- **Electric arc furnace (EAF).** A furnace that melts scrap steel or direct reduced iron with an electric arc between graphite electrodes.
- **Electronegativity.** How strongly an atom pulls electrons towards itself in a bond. On the Pauling scale caesium is lowest (0.79) and fluorine highest (3.98).
- **Ellingham diagram.** A chart of the free energy of forming metal oxides against temperature. It shows which reducing agent can take the oxygen from which oxide, and above what temperature.
- **Embedded emissions.** In CBAM, the greenhouse gases released in making a good (and, for some goods, its precursors), counted per tonne of product.
- **Ferroalloy.** An alloy of iron with a high share of another element, such as chromium or molybdenum, used to add that element to steel.
- **Hall–Héroult process.** The electrolysis of alumina dissolved in molten cryolite with carbon anodes, used to make all primary aluminium since 1886.
- **Heat treatment.** Heating and cooling a metal in a set way to change its crystal structure and so its hardness, strength or toughness.
- **Indirect emissions.** Emissions from generating the electricity a process uses. In EU CBAM they are counted only for cement and fertilisers; UK CBAM leaves them out until 2029 at the earliest.
- **Kroll process.** The batch process that makes titanium metal: titanium tetrachloride reduced by molten magnesium in a sealed retort, giving titanium sponge.
- **Low Carbon Hydrogen Standard.** The UK government standard for counting hydrogen's production emissions; hydrogen qualifies as low carbon at no more than 20 g CO₂e per MJ (lower heating value).
- **Passive film.** A very thin oxide layer that forms on a metal surface and protects it from further corrosion.
- **Rare earth elements.** The fifteen lanthanides plus scandium and yttrium. Light rare earths run from lanthanum to samarium or europium; heavy ones from gadolinium to lutetium, with yttrium.
- **Reducing agent.** A substance that takes oxygen from, or gives electrons to, another, such as carbon monoxide or hydrogen reducing iron ore.
- **s, p, d and f blocks.** Regions of the periodic table named after the sub-shell being filled: s (2 electrons), p (6), d (10) and f (14).
- **Standard electrode potential.** The voltage of a half-reaction against hydrogen under standard conditions. The more negative it is, the more readily the metal gives up electrons.
- **Stoichiometry.** The arithmetic of a balanced chemical equation: how many moles, and so how many grams, of each substance react and form.
- **UK ETS.** The UK Emissions Trading Scheme, the cap-and-trade carbon market for heavy industry, power and aviation; its price underpins the UK CBAM rate.
- **Windsor Framework.** The 2023 UK–EU arrangement under which some EU rules, including the Batteries Regulation and CLP, apply in Northern Ireland.

## Sources

- worldsteel, [Sustainability Indicators 2025](https://worldsteel.org/wp-content/uploads/Sustainability-Indicators-2025.pdf); worldsteel, [World Steel in Figures 2026](https://worldsteel.org/wp-content/uploads/World-Steel-in-Figures-2026.pdf).
- IEA, [Breakthrough Agenda Report 2025: steel](https://www.iea.org/reports/breakthrough-agenda-report-2025/steel); IEA, [Global Hydrogen Review 2025](https://www.iea.org/reports/global-hydrogen-review-2025).
- International Aluminium Institute, [GHG emissions intensity, 2023 data](https://international-aluminium.org/global-aluminium-industry-greenhouse-gas-emissions-intensity-reduction-continues-with-total-emissions-below-2020-peak); IAI, [Low-carbon aluminium factsheet](https://international-aluminium.org/landing/low-carbon-aluminium-factsheet/).
- U.S. Geological Survey, [Mineral Commodity Summaries 2026](https://pubs.usgs.gov/publication/mcs2026): aluminum, chromium, molybdenum and titanium chapters (February 2026).
- Department for Energy Security and Net Zero, [UK Low Carbon Hydrogen Standard](https://www.gov.uk/government/publications/uk-low-carbon-hydrogen-standard-emissions-reporting-and-sustainability-criteria), version 4 (January 2026).
- HMRC, [Check if you'll need to register for CBAM](https://www.gov.uk/government/collections/check-if-youll-need-to-register-for-carbon-border-adjustment-mechanism-cbam) (16 July 2026); HM Treasury, [Factsheet: carbon border adjustment mechanism](https://www.gov.uk/government/publications/factsheet-carbon-border-adjustment-mechanism-cbam/factsheet-carbon-border-adjustment-mechanism); HMRC, [CBAM policy summary](https://www.gov.uk/government/publications/carbon-border-adjustment-mechanism-cbam-policy-summary/carbon-border-adjustment-mechanism-cbam-policy-summary).
- [Regulation (EU) 2023/956](https://eur-lex.europa.eu/eli/reg/2023/956/oj) (CBAM); [Regulation (EU) 2025/2083](https://eur-lex.europa.eu/eli/reg/2025/2083/oj) (CBAM simplification).
- IMOA 2024 life cycle inventory, as reported by [Stainless Steel World](https://stainless-steel-world.net/?p=291607) (secondary); T. E. Norgate et al., [Assessing the environmental impact of metal production processes](https://doi.org/10.1016/j.jclepro.2006.06.018), *Journal of Cleaner Production* (2007).
- British Geological Survey, [Bulk minerals, mineral resources, Northern Ireland](https://earthwise.bgs.ac.uk/index.php/Bulk_minerals,_mineral_resources,_Northern_Ireland) (Earthwise).

Regulatory statements checked 17 December 2026.

---

*Robert J. Park is an environment, carbon and public affairs consultant based in Larne, Northern Ireland. Download [*Under Pressure* (PDF)]({{ '/assets/briefings/elements/under-pressure.pdf' | relative_url }}), or the [print version (PDF)]({{ '/assets/briefings/elements/under-pressure-print.pdf' | relative_url }}). This is part of the *Under pressure: the CBAM metals and hydrogen* batch (6 briefings and an opening paper) in the element compendium, a growing library on what each element does, how it is used now and how it is likely to be used; every briefing is linked from the [interactive periodic table]({{ '/tools/periodic-table.html' | relative_url }}). This is general information as at 17 December 2026, not legal, tax, customs, safety or agronomic advice. AI was used as an assistive tool to help research, draft and lay out this document from the consultant's research, knowledge and questioning; figures were checked against the official sources listed.*
