"""Element compendium, batch 1: batteries and storage (lithium, sodium, cobalt,
nickel, manganese, vanadium). Same structure as featured.py.

Checked 4 December 2026 against:
- HSE EH40/2005 Workplace exposure limits, 4th edition (2020), Table 1.
- CLP Regulation (EC) No 1272/2008, Annex VI (harmonised entries), as reported by
  ECHA's C&L Inventory and the Annex VI table; cobalt as updated by the 14th ATP.
- UN Model Regulations / ADR 2025 dangerous goods list.
Where no harmonised CLP entry exists, the text says so. Vanadium pentoxide: Annex VI
entry as replaced by Commission Delegated Regulation (EU) 2022/692 (18th ATP), applying
from 23 November 2023, re-read on EUR-Lex on 4 December 2026.
"""

CHECKED_B1 = "4 December 2026"
SERIES_B1 = "Batteries and storage"

F = {}

F['Li'] = dict(
 series=SERIES_B1, batch=1, date='2026-12-07',
 post='/blog/2026/12/lithium-the-lightest-metal-and-the-heart-of-the-battery/',
 pdf='/assets/briefings/elements/lithium-briefing.pdf',
 env="Lithium itself is of low concern in the environment at the levels found in soil and water. The impacts sit upstream and downstream of the battery: water use where lithium is pumped from salt-lake brines, energy and reagents where hard-rock spodumene is roasted and leached, and fires when lithium batteries are crushed in waste lorries and recycling plants.",
 eng="Lithium-ion cells move lithium ions between a graphite anode and a metal-oxide or phosphate cathode. Lithium is also used in glass and ceramics, lubricating greases and aluminium-lithium alloys for aircraft. Recycling recovers lithium from spent cells, and the EU Batteries Regulation sets recovery targets for it.",
 geo="Lithium is mined from pegmatite rock (spodumene) and pumped from salt-lake brines. Britain's first projects are in Cornwall, from both granite and hot geothermal brines. Lithium is on the UK critical minerals list.",
 chem="Group 1, period 2: an alkali metal with three electrons, two in a closed inner shell and one alone in the outer 2s orbital. That lone electron is easily given up, which makes lithium strongly electropositive (Pauling electronegativity 0.98) and gives it the most negative standard electrode potential of any element, about −3.04 V. The Li⁺ ion is tiny, so it slips in and out of layered crystals: the basis of the lithium-ion battery.",
 land="Lithium is a trace element in soils and plants, not a farm nutrient. On land, the live issue is waste: lithium batteries hidden in household and commercial waste start fires in bin lorries, transfer stations and recycling sites.",
 future="Lithium iron phosphate (LFP) cells for grid storage and cheaper cars; solid-state batteries with lithium-metal anodes; lithium-sulfur cells for aviation and drones; direct lithium extraction from geothermal brines; and closed-loop recycling as the EU recycled-content rules bite from 2031.",
 safety=dict(
  coshh="COSHH applies to lithium compounds. Lithium metal is a laboratory and industrial material; the risk most workplaces meet is a damaged or overheating lithium battery, which needs a fire-risk assessment rather than a COSHH one.",
  classes=[
   ("Lithium (metal)", "Water-react. 1 H260 (in contact with water releases flammable gases which may ignite spontaneously); Skin Corr. 1B H314; EUH014 (reacts violently with water). Harmonised (CLP Annex VI, index 003-001-00-4)."),
   ("Lithium hydroxide, lithium carbonate, lithium chloride", "No harmonised entry in force at 4 December 2026. The draft 24th ATP to CLP (notified to the WTO on 27 November 2025) would classify all three Repr. 1A H360FD (may damage fertility or the unborn child) and Lact. H362; no Official Journal publication was found on 4 December 2026, and a transition period of around 18 months would follow adoption. The GB mandatory classification list has no entry for them either (HSE list, edition 8, checked 4 December 2026). Suppliers classify lithium hydroxide as corrosive. Check ECHA and the supplier's safety data sheet."),
  ],
  wels=[
   ("Lithium hydride", "0.02 mg/m³ STEL (15-minute); no 8-hour limit"),
   ("Lithium hydroxide", "1 mg/m³ STEL (15-minute); no 8-hour limit"),
   ("Lithium metal", "No WEL"),
  ],
  un=[
   ("UN1415", "Lithium", "4.3"),
   ("UN3480", "Lithium ion batteries (including lithium ion polymer batteries)", "9"),
   ("UN3481", "Lithium ion batteries contained in or packed with equipment", "9"),
   ("UN3090", "Lithium metal batteries", "9"),
   ("UN3091", "Lithium metal batteries contained in or packed with equipment", "9"),
  ],
  risks="Lithium metal reacts with water to give hydrogen, which can ignite; it also burns in nitrogen. Damaged lithium-ion cells can go into thermal runaway, releasing flammable and toxic gases including hydrogen fluoride from the electrolyte, and can reignite hours later. Store and charge batteries away from escape routes and combustibles.",
 ),
 compounds=dict(
  nature=[("Spodumene (LiAlSi₂O₆)", "the main hard-rock lithium ore"),
          ("Lithium chloride in brines", "salt lakes in Chile, Argentina and Bolivia; geothermal brines in Cornwall"),
          ("Lepidolite", "a lithium mica in granite")],
  manufacturing=[("Lithium carbonate (Li₂CO₃)", "battery-grade feedstock; also a medicine for bipolar disorder"),
                 ("Lithium hydroxide (LiOH)", "feedstock for nickel-rich cathodes; greases"),
                 ("Lithium cobalt oxide (LiCoO₂)", "the cathode in many phone and laptop cells"),
                 ("Lithium iron phosphate (LiFePO₄)", "the safer, cobalt-free cathode for grid storage"),
                 ("Lithium hexafluorophosphate (LiPF₆)", "the salt in most lithium-ion electrolytes")],
  climate=[("Battery storage", "shifts wind and solar power to when it is needed"),
           ("Embodied carbon", "refining and cathode making carry most of a cell's footprint"),
           ("Recycled lithium", "cuts mining, water use and imports")],
 ),
)

F['Na'] = dict(
 series=SERIES_B1, batch=1, date='2026-12-07',
 post='/blog/2026/12/sodium-the-salt-that-could-power-the-grid/',
 pdf='/assets/briefings/elements/sodium-briefing.pdf',
 env="Sodium is everywhere in the environment as sodium chloride. Too much of it harms soils and freshwater: road salt and sea spray raise chloride and sodium in streams, and sodium-rich water breaks down soil structure. Drinking water in Northern Ireland has a legal limit for sodium.",
 eng="Sodium-ion batteries work like lithium-ion cells but use sodium, which is cheap and plentiful, and can use aluminium on both electrodes. Molten-sodium batteries (sodium-sulfur and sodium-nickel chloride) are used for grid storage. Sodium metal also cools some fast nuclear reactors, and sodium compounds make glass, soap and paper.",
 geo="Sodium is the sixth most abundant element in the Earth's crust, in feldspars and rock salt, and the main cation in seawater. Rock salt is mined at Kilroot near Carrickfergus, Northern Ireland's salt mine, and much of it is used to grit roads.",
 chem="Group 1, period 3: an alkali metal with one electron in the outer 3s orbital beyond a closed neon-like shell. Like lithium it gives that electron up readily (Pauling electronegativity 0.93), but the Na⁺ ion is bigger (about 102 pm against 76 pm for Li⁺), so it does not fit graphite well. Sodium-ion cells use hard carbon instead. Sodium's standard electrode potential is about −2.71 V, some 0.3 V less than lithium's, which is one reason sodium cells store less energy per kilogram.",
 land="Sodium is a nutrient for animals but not for most crops. Grass with enough sodium is more palatable, and livestock are given salt licks. Excess sodium, from salt water or some industrial effluents, disperses clay soils and slows drainage.",
 future="Sodium-ion batteries for grid storage, home storage and cheaper small cars, avoiding lithium, cobalt and nickel; molten-salt and sodium-metal batteries for long-duration storage; sodium-cooled reactor designs.",
 safety=dict(
  coshh="COSHH applies to sodium compounds such as sodium hydroxide (caustic soda) and sodium hypochlorite (bleach), which are common in dairies, food plants and water treatment. Sodium metal is a specialist material.",
  classes=[
   ("Sodium (metal)", "Water-react. 1 H260; Skin Corr. 1B H314; EUH014. Harmonised (CLP Annex VI, index 011-001-00-0)."),
   ("Sodium hydroxide", "Skin Corr. 1A H314, with lower categories for weaker solutions. Harmonised (CLP Annex VI, index 011-002-00-6); suppliers usually add Met. Corr. 1 H290."),
  ],
  wels=[
   ("Sodium hydroxide", "2 mg/m³ STEL (15-minute); no 8-hour limit"),
   ("Sodium azide (as NaN₃)", "0.1 mg/m³ LTEL; 0.3 mg/m³ STEL; Sk (can be absorbed through skin)"),
   ("Sodium metal", "No WEL"),
  ],
  un=[
   ("UN1428", "Sodium", "4.3"),
   ("UN3292", "Batteries, containing sodium, or cells, containing sodium", "4.3"),
   ("UN3551", "Sodium ion batteries with organic electrolyte (new in ADR 2025)", "9"),
   ("UN3552", "Sodium ion batteries contained in equipment, or packed with equipment, with organic electrolyte (new in ADR 2025)", "9"),
   ("UN1823", "Sodium hydroxide, solid", "8"),
   ("UN1824", "Sodium hydroxide solution", "8"),
  ],
  risks="Sodium metal reacts violently with water, giving hydrogen and caustic soda, and is stored under oil. Caustic soda burns skin and eyes; in dairies and food plants it is a common cause of eye injuries during cleaning.",
 ),
 compounds=dict(
  nature=[("Sodium chloride (NaCl)", "rock salt and sea salt; the main salt in seawater"),
          ("Feldspars (albite)", "common rock-forming minerals"),
          ("Sodium in plants and animals", "nerve signals and fluid balance")],
  manufacturing=[("Sodium hydroxide (NaOH)", "caustic soda: cleaning, paper, alumina refining"),
                 ("Sodium carbonate (Na₂CO₃)", "soda ash for glass making"),
                 ("Sodium hypochlorite (NaOCl)", "bleach and water disinfection"),
                 ("Sodium layered oxides and Prussian white", "sodium-ion battery cathodes"),
                 ("Hard carbon", "the sodium-ion battery anode, made from biomass or resins")],
  climate=[("Sodium-ion storage", "storage without lithium or cobalt"),
           ("Soda ash", "its manufacture releases CO₂"),
           ("Sea salt aerosol", "reflects sunlight and seeds clouds")],
 ),
)

F['Co'] = dict(
 series=SERIES_B1, batch=1, date='2026-12-07',
 post='/blog/2026/12/cobalt-the-blue-metal-in-batteries-blades-and-b12/',
 pdf='/assets/briefings/elements/cobalt-briefing.pdf',
 env="Cobalt is an essential trace element for ruminants, yet its dust and soluble salts are toxic to people and to aquatic life. Most of the world's mined cobalt comes from copper-cobalt deposits in the Democratic Republic of the Congo, where artisanal mining, child labour and pollution are well documented. The EU Batteries Regulation requires due diligence on cobalt supply chains.",
 eng="Cobalt stabilises layered cathodes in lithium-ion batteries (lithium cobalt oxide and nickel-manganese-cobalt, NMC). It also makes superalloys for jet-engine blades, hardmetal cutting tools (tungsten carbide bound with cobalt), magnets and catalysts. Battery makers are cutting cobalt content to reduce cost and supply risk.",
 geo="Cobalt is mostly a by-product of copper and nickel mining. It is on the UK critical minerals list.",
 chem="Group 9, period 4: a transition metal whose outer electrons are in the 3d and 4s orbitals (configuration [Ar] 3d⁷ 4s²). Partly filled d orbitals give cobalt several oxidation states (+2, +3, +4 in batteries), strong colours and magnetism. Cobalt(II) compounds give the deep 'cobalt blue' of glass and pottery. In a battery cathode, cobalt changes between +3 and +4 as lithium leaves and returns, holding the layered crystal together.",
 land="Grazing sheep and cattle need cobalt to make vitamin B12 in the rumen. On cobalt-deficient land, lambs fail to thrive ('pine'), so farmers supplement cobalt or give B12. Too much cobalt is also harmful, so supplementation follows soil, blood or liver tests.",
 future="Low-cobalt and cobalt-free cathodes (LFP, high-manganese and sodium-ion chemistries); recycling cobalt from spent batteries to meet the EU minimum recycled content (16% from August 2031); traceable supply under due diligence rules.",
 safety=dict(
  coshh="COSHH applies. Cobalt is a respiratory and skin sensitiser and the metal is now classed as a presumed human carcinogen, so exposure to cobalt dust in grinding, hardmetal work and battery recycling must be prevented or kept as low as reasonably practicable.",
  classes=[
   ("Cobalt (metal)", "Carc. 1B H350; Muta. 2 H341; Repr. 1B H360F; Resp. Sens. 1 H334; Skin Sens. 1 H317; Aquatic Chronic 4 H413. Harmonised (CLP Annex VI, index 027-001-00-9, as updated by the 14th ATP)."),
   ("Cobalt sulfate, cobalt dichloride", "Carc. 1B H350i (by inhalation); Muta. 2 H341; Repr. 1B H360F; Acute Tox. 4 H302; Resp. Sens. 1 H334; Skin Sens. 1 H317; very toxic to aquatic life. Harmonised (CLP Annex VI)."),
  ],
  wels=[
   ("Cobalt and cobalt compounds (as Co)", "0.1 mg/m³ LTEL. Carc (cobalt dichloride and sulphate), Sen"),
  ],
  un=[
   ("UN3077", "Environmentally hazardous substance, solid, n.o.s. (for example cobalt salts)", "9"),
   ("UN3089", "Metal powder, flammable, n.o.s. (fine cobalt powder, where it meets the criteria)", "4.1"),
   ("UN3480", "Lithium ion batteries (NMC and LCO cells)", "9"),
  ],
  risks="Cobalt dust causes asthma and 'hard metal lung disease'; soluble cobalt salts are carcinogenic by inhalation. Fine cobalt powder can burn. Swallowed in large amounts, cobalt damages the heart and thyroid.",
 ),
 compounds=dict(
  nature=[("Cobaltite and carrollite", "cobalt-bearing sulfide ores"),
          ("Cobalt in copper-cobalt ores", "the Central African Copperbelt"),
          ("Vitamin B12 (cobalamin)", "the only vitamin with a metal atom at its centre")],
  manufacturing=[("Lithium cobalt oxide (LiCoO₂)", "cathode for phones and laptops"),
                 ("Nickel-manganese-cobalt oxide (NMC)", "cathode for many electric cars"),
                 ("Cobalt sulfate", "battery chemical feedstock"),
                 ("Cobalt-chromium alloys", "hip and knee implants"),
                 ("Cobalt blue (CoAl₂O₄)", "pigment for glass and ceramics")],
  climate=[("Electric cars", "cobalt in NMC cells"),
           ("Mining footprint", "high-energy processing, much of it in China"),
           ("Recycling", "recovers cobalt from spent cells")],
 ),
)

F['Ni'] = dict(
 series=SERIES_B1, batch=1, date='2026-12-07',
 post='/blog/2026/12/nickel-stainless-steel-long-range-batteries-and-an-itchy-rash/',
 pdf='/assets/briefings/elements/nickel-briefing.pdf',
 env="Nickel occurs naturally in soils and water, especially over basalt and other mafic rocks. Soluble nickel compounds are toxic to aquatic life, and nickel mining and processing, particularly from laterite ores in Indonesia, carry heavy carbon and deforestation footprints. Drinking water in Northern Ireland has a legal limit for nickel.",
 eng="Most nickel goes into stainless steel. A growing share goes into nickel-rich battery cathodes (NMC and NCA), which store more energy per kilogram, giving electric cars longer range. Nickel is also used in plating, superalloys, coins and catalysts, and in older nickel-cadmium and nickel-metal hydride batteries.",
 geo="Nickel is mined from sulfide ores (Canada, Russia, Australia) and laterites (Indonesia, the Philippines, New Caledonia). It is on the UK critical minerals list (rated critical in the 2024 BGS assessment). The Antrim basalts carry more nickel than average crust, a background level to bear in mind when testing soils.",
 chem="Group 10, period 4: a transition metal with configuration [Ar] 3d⁸ 4s². Its d electrons let it switch between +2, +3 and +4 in a battery cathode, and give green colours to nickel(II) salts. Nickel resists corrosion because a thin oxide film protects its surface, which is why it is the backbone of stainless steel. Nickel is also magnetic, one of only three elements that are at room temperature.",
 land="Plants need tiny amounts of nickel for the enzyme urease. On serpentine and some basalt soils, natural nickel can be high. Sewage sludge and some industrial wastes add nickel, so its spreading on land is controlled.",
 future="High-nickel cathodes for long-range cars and trucks; nickel-hydrogen and nickel-iron batteries for long-life storage; nickel catalysts for electrolysers making hydrogen; recycling to meet the EU minimum recycled content (6% from August 2031).",
 safety=dict(
  coshh="COSHH applies. Nickel is the most common cause of contact allergy in Europe, so skin contact matters as much as breathing dust or fume; nickel compounds in welding fume and plating are carcinogens.",
  classes=[
   ("Nickel (metal)", "Carc. 2 H351; STOT RE 1 H372; Skin Sens. 1 H317. Harmonised (CLP Annex VI); nickel powder also Aquatic Chronic 3 H412."),
   ("Nickel sulfate", "Carc. 1A H350i (by inhalation); Muta. 2 H341; Repr. 1B H360D; STOT RE 1 H372; Resp. Sens. 1 H334; Skin Sens. 1 H317; harmful if swallowed or inhaled; very toxic to aquatic life. Harmonised (CLP Annex VI)."),
   ("Nickel oxides", "Carc. 1A H350i (by inhalation); STOT RE 1 H372; Skin Sens. 1 H317. Harmonised (CLP Annex VI)."),
  ],
  wels=[
   ("Nickel, water-soluble compounds (as Ni)", "0.1 mg/m³ LTEL. Sk, Carc (nickel oxides and sulphides), Sen (nickel sulphate)"),
   ("Nickel and water-insoluble nickel compounds (as Ni)", "0.5 mg/m³ LTEL. Sk, Carc (nickel oxides and sulphides), Sen (nickel sulphate)"),
   ("Tetracarbonylnickel (as Ni)", "0.24 mg/m³ STEL"),
  ],
  un=[
   ("UN1259", "Nickel tetracarbonyl", "6.1 (3)"),
   ("UN3077", "Environmentally hazardous substance, solid, n.o.s. (for example nickel sulphate)", "9"),
   ("UN2881", "Metal catalyst, dry (for example Raney nickel)", "4.2"),
  ],
  risks="Nickel allergy from jewellery, buckles and tools is lifelong once acquired. Nickel tetracarbonyl, a gas met only in specialist refining, is one of the most toxic industrial chemicals. Fine nickel catalysts can ignite in air.",
 ),
 compounds=dict(
  nature=[("Pentlandite ((Fe,Ni)₉S₈)", "the main nickel sulfide ore"),
          ("Garnierite and limonite", "laterite ores in the tropics"),
          ("Nickel in meteorites", "iron-nickel alloy from space")],
  manufacturing=[("Stainless steel (typically 8–10% Ni)", "food plants, dairies, kitchens"),
                 ("Nickel sulfate (NiSO₄)", "battery chemical and electroplating"),
                 ("NMC and NCA cathodes", "nickel-rich lithium-ion cells"),
                 ("Nickel-metal hydride (NiMH)", "hybrid-car and rechargeable AA batteries"),
                 ("Nickel catalysts", "hydrogenating fats; electrolysers")],
  climate=[("Long-range batteries", "more energy per kilogram"),
           ("Laterite processing", "coal-powered smelting in Indonesia carries a high footprint"),
           ("Stainless steel", "long-lived, recyclable infrastructure")],
 ),
)

F['Mn'] = dict(
 series=SERIES_B1, batch=1, date='2026-12-07',
 post='/blog/2026/12/manganese-the-quiet-metal-in-steel-soil-and-batteries/',
 pdf='/assets/briefings/elements/manganese-briefing.pdf',
 env="Manganese is a natural part of soils and waters. In Northern Ireland's upland and peaty catchments, dissolved manganese and iron are common in raw water and must be removed at treatment works, or they stain laundry and fittings black. Manganese in welding fume and dust affects the nervous system.",
 eng="About 90% of manganese goes into steel, where it removes sulfur and oxygen and adds strength. It is the cathode in ordinary alkaline batteries (manganese dioxide) and in lithium-ion chemistries such as lithium manganese oxide, NMC and lithium manganese iron phosphate (LMFP). Manganese-rich cathodes are a cheaper route away from cobalt.",
 geo="Manganese ore comes mainly from South Africa, Gabon and Australia. Manganese nodules on the deep-sea floor hold vast amounts, but mining them is contested. Manganese is on the UK critical minerals list.",
 chem="Group 7, period 4: a transition metal with configuration [Ar] 3d⁵ 4s². A half-filled d shell gives manganese the widest range of oxidation states of the first-row metals, from +2 to +7: pale pink Mn²⁺, black MnO₂ (+4) and deep purple permanganate (+7). That flexibility is why manganese is useful in batteries and as an oxidant in water treatment.",
 land="Manganese is an essential plant nutrient. Deficiency shows on limed, light and high-organic-matter soils as interveinal yellowing, especially in cereals, potatoes and sugar beet; waterlogged acid soils can release too much. In livestock, manganese is a trace mineral in feed.",
 future="Manganese-rich and cobalt-free lithium-ion cathodes (LMFP, lithium-rich manganese); sodium-ion cathodes using manganese; manganese in zinc-manganese and aqueous grid batteries; high-purity manganese sulfate refining.",
 safety=dict(
  coshh="COSHH applies, particularly to welding fume, which contains manganese. HSE treats mild steel welding fume as a carcinogen, and manganese in it can cause a Parkinson-like illness after long exposure.",
  classes=[
   ("Manganese (metal)", "No harmonised CLP entry. Check the supplier's safety data sheet."),
   ("Manganese dioxide", "Acute Tox. 4 H302 (harmful if swallowed); Acute Tox. 4 H332 (harmful if inhaled). Harmonised (CLP Annex VI, index 025-001-00-3)."),
  ],
  wels=[
   ("Manganese and its inorganic compounds (as Mn)", "0.2 mg/m³ LTEL (inhalable fraction); 0.05 mg/m³ LTEL (respirable fraction)"),
  ],
  un=[
   ("UN1490", "Potassium permanganate", "5.1"),
   ("UN3480", "Lithium ion batteries (LMO, NMC and LMFP cells)", "9"),
  ],
  risks="Long-term inhalation of manganese fume or dust can cause manganism, with tremor and mood changes. Ordinary alkaline (zinc-manganese dioxide) cells are not normally dangerous goods in transport. Potassium permanganate is a strong oxidiser that can start fires with organic material and stains skin brown.",
 ),
 compounds=dict(
  nature=[("Pyrolusite (MnO₂)", "the main manganese ore"),
          ("Manganese oxides in soil", "dark coatings and nodules in wet soils"),
          ("Deep-sea manganese nodules", "also rich in nickel, cobalt and copper")],
  manufacturing=[("Ferromanganese and silicomanganese", "alloys added to steel"),
                 ("Electrolytic manganese dioxide (EMD)", "alkaline battery cathodes"),
                 ("Manganese sulfate (MnSO₄)", "battery feedstock and fertiliser"),
                 ("Lithium manganese oxide (LiMn₂O₄)", "power-tool and some car cells"),
                 ("Potassium permanganate (KMnO₄)", "water treatment and disinfection")],
  climate=[("Cobalt-free cathodes", "lower cost and supply risk"),
           ("Steel", "manganese is in almost every tonne"),
           ("Alloy smelting", "electricity-intensive")],
 ),
)

F['V'] = dict(
 series=SERIES_B1, batch=1, date='2026-12-07',
 post='/blog/2026/12/vanadium-four-colours-one-element-and-the-flow-battery/',
 pdf='/assets/briefings/elements/vanadium-briefing.pdf',
 env="Vanadium is released mainly by burning heavy fuel oil and some coals, and by processing steel slags. Vanadium pentoxide dust harms the lungs. In the environment, vanadium is a trace element; the main questions are dust at plants handling it and the leaching of vanadium from slags.",
 eng="Most vanadium strengthens steel: a small addition makes high-strength rebar and pipeline steel. Its newer use is the vanadium redox flow battery, which stores energy in tanks of vanadium solution and can run for decades with little loss of capacity, suiting long-duration grid storage. Vanadium also goes into titanium alloys for aircraft and catalysts for sulfuric acid.",
 geo="Most vanadium comes from vanadium-bearing magnetite (titanomagnetite) and from steel slags, mainly in China, Russia, South Africa and Brazil. Vanadium is on the UK critical minerals list.",
 chem="Group 5, period 4: a transition metal with configuration [Ar] 3d³ 4s². Vanadium is unusual in having four stable oxidation states in water, each with its own colour: violet V²⁺, green V³⁺, blue VO²⁺ (+4) and yellow VO₂⁺ (+5). A flow battery uses two of these pairs, one in each tank, so both sides hold the same element and cannot contaminate each other.",
 land="Vanadium is not a recognised plant nutrient. Some soils over basic rocks hold more, and steel slag used as an aggregate or soil conditioner can leach vanadium, so its use on land should be checked against its leaching tests.",
 future="Vanadium flow batteries for four-hour-plus and multi-day storage beside wind farms and grid substations; vanadium recovered from slags and spent catalysts; vanadium-titanium alloys; lower-cost electrolyte leasing models.",
 safety=dict(
  coshh="COSHH applies, especially to vanadium pentoxide dust in catalyst handling, boiler cleaning (oil-fired plant ash) and flow-battery electrolyte production.",
  classes=[
   ("Vanadium (metal)", "No harmonised CLP entry. Check the supplier's safety data sheet."),
   ("Vanadium pentoxide", "Carc. 1B H350 (may cause cancer); Muta. 2 H341; Repr. 2 H361fd; Lact. H362; Acute Tox. 2 H330 (fatal if inhaled); Acute Tox. 3 H301; STOT SE 3 H335; STOT RE 1 H372; Aquatic Chronic 2 H411. Signal word Danger. Harmonised (CLP Annex VI, index 023-001-00-8), as replaced by Delegated Regulation (EU) 2022/692, applying from 23 November 2023. The GB mandatory classification list carries the same entry (Secretary of State decision 23 September 2023, in legal effect 20 October 2023, compliance from 20 April 2025)."),
  ],
  wels=[
   ("Vanadium pentoxide", "0.05 mg/m³ LTEL"),
  ],
  un=[
   ("UN2862", "Vanadium pentoxide, non-fused form", "6.1"),
   ("UN2931", "Vanadyl sulphate", "6.1"),
   ("UN2443", "Vanadium oxytrichloride", "8"),
  ],
  risks="Vanadium pentoxide dust irritates the eyes and lungs and causes a green-black tongue and bronchitis in exposed workers ('boilermaker's bronchitis'). Flow-battery electrolyte is a sulfuric acid solution and must be handled as a corrosive.",
 ),
 compounds=dict(
  nature=[("Vanadinite (Pb₅(VO₄)₃Cl)", "a striking red lead-vanadium mineral"),
          ("Titanomagnetite", "iron ore carrying vanadium"),
          ("Vanadium in crude oil", "ends up in fuel-oil ash")],
  manufacturing=[("Ferrovanadium", "alloy added to high-strength steel"),
                 ("Vanadium pentoxide (V₂O₅)", "sulfuric acid catalyst; battery feedstock"),
                 ("Vanadyl sulfate (VOSO₄)", "flow-battery electrolyte"),
                 ("Ti-6Al-4V", "the workhorse titanium alloy for aircraft and implants")],
  climate=[("Long-duration storage", "flow batteries for wind and solar"),
           ("Lighter, stronger steel", "less steel for the same job"),
           ("Slag recovery", "turns a waste into a resource")],
 ),
)

# Physical data for the atom cards. Standard reference values:
# Pauling electronegativity; covalent radius (Cordero et al., Dalton Trans. 2008,
# low-spin values for Mn and Co); Shannon ionic radius (6-coordinate, high spin
# where it applies); standard electrode potential at 25 °C for M(n+)/M.
PHYS = {
 'Li': dict(config='[He] 2s¹', shells=[2, 1], block='s', en=0.98, rcov=128, ion='Li⁺', rion=76, e0=-3.04, couple='Li⁺/Li'),
 'Na': dict(config='[Ne] 3s¹', shells=[2, 8, 1], block='s', en=0.93, rcov=166, ion='Na⁺', rion=102, e0=-2.71, couple='Na⁺/Na'),
 'Co': dict(config='[Ar] 3d⁷ 4s²', shells=[2, 8, 15, 2], block='d', en=1.88, rcov=126, ion='Co²⁺', rion=75, e0=-0.28, couple='Co²⁺/Co'),
 'Ni': dict(config='[Ar] 3d⁸ 4s²', shells=[2, 8, 16, 2], block='d', en=1.91, rcov=124, ion='Ni²⁺', rion=69, e0=-0.26, couple='Ni²⁺/Ni'),
 'Mn': dict(config='[Ar] 3d⁵ 4s²', shells=[2, 8, 13, 2], block='d', en=1.55, rcov=139, ion='Mn²⁺', rion=83, e0=-1.18, couple='Mn²⁺/Mn'),
 'V':  dict(config='[Ar] 3d³ 4s²', shells=[2, 8, 11, 2], block='d', en=1.63, rcov=153, ion='V³⁺', rion=64, e0=-1.18, couple='V²⁺/V'),
}
