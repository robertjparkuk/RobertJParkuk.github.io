"""Element compendium, batch 2: magnets, fuel cells and the rare earths (scandium,
lanthanum, cerium, niobium, zirconium, neodymium, samarium). Same structure as
featured_batteries.py; merged in featured.py.

Checked 5 December 2026 against:
- HSE EH40/2005 Workplace exposure limits, 4th edition (2020), Table 1 (read on hse.gov.uk).
- CLP Regulation (EC) No 1272/2008, Annex VI Part 3. Only zirconium powder has harmonised
  entries (040-001-00-3, 040-002-00-9). No entry was found for scandium, lanthanum, cerium,
  niobium, neodymium or samarium metals or oxides. The consolidated table read on 5 December 2026
  was a third-party mirror that may predate the latest ATPs: to re-confirm on ECHA before merge.
- UN Model Regulations / ADR 2025 dangerous goods list (ECHA's ADR Table A extract for cerium
  and zirconium).
- MOFCOM/GAC Announcement No. 18 of 2025 (4 April 2025) for samarium and scandium; USGS MCS 2026
  for its status (April controls still in effect; October 2025 controls suspended in November 2025).
"""

CHECKED_B2 = "5 December 2026"
SERIES_B2 = "Magnets, fuel cells and the rare earths"
DATE_B2 = '2026-12-14'

F = {}

def _p(slug): return f'/blog/2026/12/{slug}/'
def _pdf(name): return f'/assets/briefings/elements/{name}-briefing.pdf'

NO_HARM = "No harmonised entry in EU CLP Annex VI, up to and including the 23rd ATP (checked 6 December 2026); this is the list that applies in Northern Ireland. In Great Britain, check the GB MCL List. Suppliers self-classify, and most notify the metal powder as a flammable solid: check the supplier's safety data sheet."

F['Sc'] = dict(
 series=SERIES_B2, batch=2, date=DATE_B2,
 post=_p('scandium-a-pinch-in-the-fuel-cell-the-alloy-and-the-5g-filter'), pdf=_pdf('scandium'),
 env="Scandium is spread thinly through many rocks and almost never concentrated, so it is recovered as a by-product from nickel, titanium, uranium and rare earth processing, and from residues such as bauxite residue (red mud). Per kilogram it is one of the most carbon-intensive materials made, because so much acid and energy go into so little metal; per product, the amounts are tiny.",
 eng="Scandium oxide stabilises zirconia in solid oxide fuel cells, letting oxide ions move faster at lower temperatures. A few tenths of a per cent of scandium makes aluminium alloys stronger, finer-grained and easier to weld, for aerospace, 3D printing and sports goods. Scandium aluminium nitride (AlScN) is a piezoelectric film in radio-frequency filters for phones and 5G.",
 geo="There is no conventional scandium mine yet. Supply is a by-product, led by China, with Russian, Philippine and other sources. The first purpose-built mine, Syerston in New South Wales, reached a final investment decision on 2 November 2026. Scandium is on the EU critical raw materials list but not on the UK critical minerals list.",
 chem="Group 3, period 4: the first transition metal, configuration [Ar] 3d¹ 4s². It gives up all three outer electrons to form Sc³⁺, a small, highly charged ion (74.5 pm) that behaves much like the rare earths, which is why it is counted among them. Sc³⁺ is about the same size as Zr⁴⁺, so it slips into the zirconia lattice; because it carries one charge less, every two scandium ions leave an oxygen gap that an oxide ion can hop into.",
 land="Scandium has no known role in plants or animals. Its link to land is through residues: bauxite residue, titanium-pigment wastes and mine tailings are being studied as scandium sources, which could turn a disposal problem into a resource.",
 future="Solid oxide fuel cells for data centres and as electrolysers making hydrogen; Al–Sc alloys for lighter aircraft and printed parts; AlScN in 5G and 6G filters and in ferroelectric memory; recovery from bauxite residue and titanium wastes; and the first primary mines.",
 safety=dict(
  coshh="COSHH applies to scandium compounds as to any metal dust or salt, though there is no UK exposure limit. The realistic exposures are oxide powder in ceramic and fuel-cell plants and fume or dust from alloy and sputtering-target work.",
  classes=[("Scandium (metal) and scandium oxide", NO_HARM)],
  wels=[("Scandium and its compounds", "No WEL in EH40/2005; apply general dust control (inhalable 10 mg/m³, respirable 4 mg/m³)")],
  un=[("UN3089", "Metal powder, flammable, n.o.s. (fine scandium powder, only where it meets the criteria)", "4.1")],
  risks="Fine scandium metal powder can burn. Scandium salts are irritants; little is known about long-term exposure, so keep dust down and follow the supplier's data sheet.",
 ),
 compounds=dict(
  nature=[("Thortveitite (Sc₂Si₂O₇)", "the rare scandium mineral, found in Norwegian pegmatites"),
          ("Scandium in laterites and tailings", "nickel-cobalt laterites, red mud, titanium wastes")],
  manufacturing=[("Scandium oxide (Sc₂O₃)", "the traded form; dopant in zirconia"),
                 ("Scandia-stabilised zirconia (ScSZ)", "the oxide-ion electrolyte in some solid oxide fuel cells"),
                 ("Al–Sc master alloy (2% Sc)", "the way scandium is added to aluminium"),
                 ("Scandium aluminium nitride (AlScN)", "piezoelectric film in phone RF filters")],
  climate=[("Fuel cells and electrolysers", "power from gas or hydrogen without combustion"),
           ("Lighter aircraft", "less fuel burnt over a life"),
           ("Carbon per kilogram", "among the highest of any material; grams per product")],
 ),
)

F['La'] = dict(
 series=SERIES_B2, batch=2, date=DATE_B2,
 post=_p('lanthanum-the-catalyst-the-hybrid-battery-and-the-clay-that-locks-up-phosphorus'), pdf=_pdf('lanthanum'),
 env="Lanthanum is a light rare earth mined alongside cerium and neodymium. The environmental burden sits in the mine and the separation plant: acids, solvents and, in monazite and some bastnäsite ores, thorium and uranium residues. In lakes, lanthanum-modified clay is used to lock phosphorus into the sediment and starve algal blooms.",
 eng="Lanthanum stabilises the zeolite catalysts that crack heavy oil into petrol and diesel. It forms the hydrogen-storing alloy in nickel–metal hydride batteries in hybrid cars, makes high-refractive-index optical glass for camera lenses, and in lanthanum strontium manganite forms the air electrode of many solid oxide fuel cells. Lanthanum carbonate is a medicine that binds phosphate in patients with kidney failure.",
 geo="Lanthanum comes from bastnäsite and monazite, the light rare earth ores. Lanthanum and cerium are the bulk of what those ores hold, so both are cheap and plentiful while the magnet metals are scarce: the rare earth 'balance problem'. Rare earths as a group are on the UK critical minerals list; light rare earths are on the EU critical list.",
 chem="The first lanthanide: element 57, configuration [Xe] 5d¹ 6s². Its 4f shell is empty, so La³⁺ is colourless and non-magnetic. It is the largest of the rare earth ions (103 pm), strongly electropositive (Pauling 1.10) and binds hard, oxygen-rich anions such as phosphate very tightly: lanthanum phosphate is one of the least soluble phosphates known.",
 land="Lanthanum has no role in plants or animals. In fresh water, lanthanum-modified bentonite binds phosphate as the mineral rhabdophane and has been used in hundreds of lakes to stop sediment phosphorus fuelling algae. It treats the symptom in the lake, not the source in the catchment.",
 future="Catalysts for cleaner refining and for turning waste plastics and biomass into fuels; lanthanum nickel alloys for hydrogen storage; perovskite air electrodes for fuel cells and electrolysers; new phosphate binders for water; and more uses for a metal the market has too much of.",
 safety=dict(
  coshh="COSHH applies to lanthanum compounds as dusts and salts; there is no UK exposure limit. Lanthanum chloride and nitrate are irritant and the nitrate is an oxidiser.",
  classes=[("Lanthanum (metal), lanthanum oxide and carbonate", NO_HARM)],
  wels=[("Lanthanum and its compounds", "No WEL in EH40/2005; apply general dust control")],
  un=[("UN3208", "Metallic substance, water-reactive, n.o.s. (lanthanum metal powder, only where it meets the criteria)", "4.3"),
      ("UN1477", "Nitrates, inorganic, n.o.s. (lanthanum nitrate)", "5.1")],
  risks="Lanthanum metal tarnishes quickly and its fine powder can ignite and reacts with water to give hydrogen. Swallowed lanthanum salts are poorly absorbed; inhaled rare earth dusts can cause lung changes after long exposure.",
 ),
 compounds=dict(
  nature=[("Bastnäsite ((Ce,La)CO₃F)", "the main light rare earth ore"),
          ("Monazite ((Ce,La,Nd,Th)PO₄)", "a phosphate ore in heavy mineral sands"),
          ("Rhabdophane (LaPO₄·nH₂O)", "the stable phosphate that forms when lanthanum clay locks up phosphorus")],
  manufacturing=[("Lanthanum oxide (La₂O₃)", "optical glass and catalysts"),
                 ("AB₅ hydride alloy (LaNi₅ type)", "the hydrogen store in NiMH batteries, made from lanthanum-rich mischmetal and nickel"),
                 ("Lanthanum strontium manganite (LSM)", "fuel cell air electrode"),
                 ("Lanthanum carbonate", "a phosphate binder (medicine)"),
                 ("Lanthanum-modified bentonite", "lake restoration")],
  climate=[("Hybrid cars", "NiMH batteries"),
           ("Refining catalysts", "more fuel per barrel, less waste"),
           ("Fuel cells", "the air side of the cell")],
 ),
)

F['Ce'] = dict(
 series=SERIES_B2, batch=2, date=DATE_B2,
 post=_p('cerium-the-cheap-rare-earth-that-cleans-exhausts-and-polishes-glass'), pdf=_pdf('cerium'),
 env="Cerium is the most abundant rare earth and the cheapest. Its environmental benefit is in use: ceria in catalytic converters cuts carbon monoxide, hydrocarbons and nitrogen oxides from petrol cars. Its burden is in the mine and separation plant, shared with every other rare earth in the ore.",
 eng="Cerium oxide stores and releases oxygen inside three-way catalytic converters and diesel particulate filters. It is the standard polishing powder for glass, lenses, phone screens and silicon wafers. Ferrocerium is the 'flint' in lighters and fire-steels. Cerium oxide decolourises glass and blocks ultraviolet light, and doped ceria is an electrolyte and anode material in solid oxide fuel cells.",
 geo="Cerium is the dominant rare earth in bastnäsite and monazite. Because it is mined to get at neodymium and praseodymium, supply runs ahead of demand and the price is low. Rare earths as a group are on the UK critical minerals list; cerium is one of the EU's strategic rare earths for magnets.",
 chem="Element 58, configuration [Xe] 4f¹ 5d¹ 6s². Cerium is the only lanthanide with a stable +4 state in water as well as +3. Ceria (CeO₂) can give up some of its oxygen, turning part of its Ce⁴⁺ to Ce³⁺, and take it back again without the crystal falling apart. That reversible oxygen store is what makes it work in a catalytic converter and as a polish.",
 land="Cerium has no biological role. It is a common trace element in soils, often higher over granites, and Tellus maps it across Northern Ireland. Nanoparticle ceria from diesel additives and polishing slurries is being studied as an emerging contaminant.",
 future="Oxygen-storage catalysts for hydrogen and ammonia engines; ceria-based fuel cell and electrolyser layers; cerium in aluminium and magnesium alloys to use up the surplus; cerium in lower-cost magnets that stretch scarce neodymium.",
 safety=dict(
  coshh="COSHH applies to cerium oxide polishing dust and slurries and to cerium salts. There is no UK exposure limit; control dust at source in glass and lens polishing.",
  classes=[("Cerium (metal), cerium dioxide", NO_HARM)],
  wels=[("Cerium and its compounds", "No WEL in EH40/2005; apply general dust control")],
  un=[("UN1333", "Cerium, slabs, ingots or rods", "4.1"),
      ("UN3078", "Cerium, turnings or gritty powder", "4.3"),
      ("UN1323", "Ferrocerium (stabilised ferrocerium with at least 10% iron is not subject to ADR)", "4.1")],
  risks="Cerium metal is pyrophoric when finely divided: shavings and powder can catch fire in air, which is why ferrocerium sparks. Long exposure to polishing dust has been linked to lung changes.",
 ),
 compounds=dict(
  nature=[("Bastnäsite and monazite", "cerium is usually the largest share of the rare earths"),
          ("Cerianite (CeO₂)", "a rare natural cerium oxide")],
  manufacturing=[("Cerium dioxide (ceria, CeO₂)", "catalyst support, polish, UV blocker"),
                 ("Ferrocerium (mischmetal with iron)", "lighter flints and fire-steels"),
                 ("Mischmetal (mainly cerium and lanthanum)", "alloying addition to steel and magnesium"),
                 ("Gadolinium- or samarium-doped ceria", "fuel cell electrolyte")],
  climate=[("Catalytic converters", "cleaner exhaust from petrol engines"),
           ("Fuel cells", "ceria layers that resist carbon"),
           ("Surplus supply", "mined to reach the magnet metals")],
 ),
)

F['Nb'] = dict(
 series=SERIES_B2, batch=2, date=DATE_B2,
 post=_p('niobium-a-pinch-in-the-steel-the-mri-magnet-and-the-fast-charging-battery'), pdf=_pdf('niobium'),
 env="Almost all niobium comes from a few large pyrochlore mines in Brazil, with Canada a distant second. Production is concentrated but its footprint per kilogram is modest. The environmental gain is downstream: a few hundred grams of niobium per tonne makes steel stronger, so less steel does the same job.",
 eng="Most niobium is added to steel as ferroniobium to make high-strength low-alloy steel for car bodies, pipelines, bridges and buildings. Nickel superalloys for jet engines use it too. Niobium–titanium wire carries current without resistance in the superconducting magnets of MRI scanners and particle accelerators. Niobium oxides are anode materials for fast-charging lithium-ion cells.",
 geo="Brazil mined about 93% of the world's niobium in 2025, mostly at Araxá in Minas Gerais, with Canada (Niobec, Quebec) about 5% (USGS). Niobium was ranked the most critical mineral in the UK's 2024 Criticality Assessment and is on the EU critical list.",
 chem="Group 5, period 5, below vanadium: configuration [Kr] 4d⁴ 5s¹. Niobium has a very high affinity for carbon and nitrogen. In steel it forms tiny niobium carbonitride particles that pin grain boundaries, so the steel ends up with a finer grain, which makes it both stronger and tougher. In the +5 state its oxides have open crystal structures that lithium ions can enter and leave quickly.",
 land="Niobium has no biological role and is not a soil nutrient. In Northern Ireland it appears in Tellus data as a trace element. Its land link is indirect: lighter steel in machinery, buildings and pipes.",
 future="Niobium-oxide anodes for batteries that charge in minutes and last many thousands of cycles; Nb₃Sn and NbTi superconductors for fusion and MRI; lighter, stronger steels for electric-car bodies and hydrogen pipelines; niobium in heat-resistant alloys.",
 safety=dict(
  coshh="COSHH applies to niobium dust and fume in alloy making, powder metallurgy and machining. There is no UK exposure limit.",
  classes=[("Niobium (metal), niobium pentoxide, ferroniobium", NO_HARM)],
  wels=[("Niobium and its compounds", "No WEL in EH40/2005; apply general dust control")],
  un=[("UN3089", "Metal powder, flammable, n.o.s. (fine niobium powder, only where it meets the criteria)", "4.1")],
  risks="Bulk niobium is inert and used in medical implants. Fine powder can burn. Pyrochlore ores can carry thorium and uranium, so mine and concentrate handling may need radiation controls.",
 ),
 compounds=dict(
  nature=[("Pyrochlore ((Na,Ca)₂Nb₂O₆(OH,F))", "the main niobium ore"),
          ("Columbite ((Fe,Mn)Nb₂O₆)", "with tantalite in coltan")],
  manufacturing=[("Ferroniobium (about 66% Nb)", "added to steel"),
                 ("Niobium pentoxide (Nb₂O₅)", "optical glass, capacitors, battery anodes"),
                 ("Niobium–titanium (NbTi)", "MRI magnet wire"),
                 ("Mixed niobium oxides (e.g. TiNb₂O₇, XNO)", "fast-charging anodes")],
  climate=[("Lighter steel", "less steel, less CO₂ for the same strength"),
           ("Fast-charging batteries", "buses, trains, industrial vehicles"),
           ("Fusion magnets", "superconducting coils")],
 ),
)

F['Zr'] = dict(
 series=SERIES_B2, batch=2, date=DATE_B2,
 post=_p('zirconium-the-metal-neutrons-ignore-and-the-ceramic-in-fuel-cells-and-teeth'), pdf=_pdf('zirconium'),
 env="Zirconium comes from zircon sand dug from coastal heavy mineral deposits alongside titanium minerals. Zircon itself has a low footprint; metal making does not. Zircon carries traces of uranium and thorium, so its dust and some residues are naturally radioactive and handled under radiation rules.",
 eng="Most zircon goes into ceramic tiles and sanitaryware as an opacifier, into foundry sand and into refractories. Zirconium metal clads nuclear fuel because neutrons pass through it. Zirconia is the ceramic of dental crowns, oxygen sensors in car exhausts and the electrolyte of solid oxide fuel cells.",
 geo="Australia, South Africa and Mozambique mine most zircon; China is the main buyer and processor (USGS). Zirconium is not on the UK critical minerals list; hafnium, separated from it, is.",
 chem="Group 4, period 5, below titanium: configuration [Kr] 4d² 5s². Zirconium and hafnium are near-twins in size and chemistry, so they are always found together and are hard to separate. Yet zirconium barely absorbs slow neutrons (0.185 barn) while hafnium absorbs about 560 times more (104 barns). Zirconia (ZrO₂) is stabilised in its cubic form by adding yttria or scandia, which leaves oxygen gaps that let oxide ions move.",
 land="Zirconium has no biological role and is very insoluble. Zircon is a durable mineral grain in Northern Ireland's soils and sands and a favourite of geologists, because its crystals record the age of the rocks they came from.",
 future="Accident-tolerant coated zirconium cladding for reactors and small modular reactors; zirconia electrolytes for fuel cells and electrolysers; zirconium in hydrogen-storage and lithium-battery coatings; tougher dental and medical ceramics.",
 safety=dict(
  coshh="COSHH applies to zirconium compounds; EH40 sets a limit as zirconium. Zircon flour and sand can contain crystalline silica and natural radionuclides, so foundries and tile plants assess both.",
  classes=[("Zirconium powder (pyrophoric)", "Pyr. Sol. 1 H250 (catches fire spontaneously if exposed to air); Water-react. 1 H260. Harmonised (CLP Annex VI, index 040-001-00-3)."),
           ("Zirconium powder, dry (non-pyrophoric)", "Self-heat. 1 H251 (self-heating; may catch fire). Harmonised (CLP Annex VI, index 040-002-00-9)."),
           ("Zirconium (massive), zircon, zirconia", "No harmonised entry. Check the supplier's safety data sheet.")],
  wels=[("Zirconium compounds (as Zr)", "5 mg/m³ LTEL; 10 mg/m³ STEL")],
  un=[("UN1358", "Zirconium powder, wetted with not less than 25% water", "4.1"),
      ("UN2008", "Zirconium powder, dry", "4.2"),
      ("UN2009", "Zirconium, dry, finished sheets, strip or coiled wire (thinner than 18 µm)", "4.2"),
      ("UN2858", "Zirconium, dry, coiled wire, finished metal sheets, strip (18 to 254 µm thick)", "4.1"),
      ("UN1932", "Zirconium scrap", "4.2")],
  risks="Zirconium powder and fine swarf are a serious fire and explosion hazard and burn fiercely; do not use water on burning zirconium. Massive zirconium and zirconia are inert, which is why they are used in the body.",
 ),
 compounds=dict(
  nature=[("Zircon (ZrSiO₄)", "the main ore and a geological clock"),
          ("Baddeleyite (ZrO₂)", "a natural zirconia")],
  manufacturing=[("Zircaloy", "nuclear fuel cladding"),
                 ("Yttria- or scandia-stabilised zirconia", "fuel cell electrolyte, oxygen sensors, dental crowns"),
                 ("Zirconium silicate opacifier", "white glazes on tiles and toilets"),
                 ("Zirconium oxychloride and chemicals", "paint driers, antiperspirants, catalysts")],
  climate=[("Nuclear power", "cladding that lets neutrons through"),
           ("Fuel cells and electrolysers", "the oxide-ion electrolyte"),
           ("Exhaust sensors", "keep engines and catalysts running cleanly")],
 ),
)

F['Nd'] = dict(
 series=SERIES_B2, batch=2, date=DATE_B2,
 post=_p('neodymium-the-magnet-in-the-wind-turbine-and-the-electric-motor'), pdf=_pdf('neodymium'),
 env="Neodymium is the heart of the strongest permanent magnets. Its burden is mining and separation: rare earth ores are split into single elements by hundreds of solvent-extraction stages, using acids and energy and leaving radioactive residues in some ores. Recycling magnets from scrap cuts that burden sharply.",
 eng="Neodymium–iron–boron (NdFeB) magnets drive electric-car motors, direct-drive wind turbines, hard drives, speakers, e-bikes, pumps and robots. Praseodymium is usually blended in, and dysprosium or terbium are added where a magnet must work hot. Neodymium also colours glass violet and is the active ion in Nd:YAG lasers.",
 geo="China mined about 69% of the world's rare earths in 2025 (USGS), and around 60% of magnet rare earths in 2024, but refined 91% and made 94% of sintered magnets (IEA). Rare earths as a group are on the UK critical minerals list; neodymium is an EU strategic raw material.",
 chem="Element 60, configuration [Xe] 4f⁴ 6s². Neodymium's 4f electrons sit deep inside the atom and keep their spins lined up, giving each atom a large magnetic moment. In Nd₂Fe₁₄B, iron supplies most of the magnetism and neodymium locks its direction to the crystal (magnetic anisotropy), so the magnet resists being demagnetised. Its weakness is heat: Nd₂Fe₁₄B loses its magnetism at its Curie temperature of about 310 °C and weakens well before that.",
 land="Neodymium has no biological role. On land the link is the wind farm: geared turbines use little rare earth magnet, while large direct-drive turbines, mostly offshore, use a lot (JRC). Belfast hosts one of Europe's first plants that recovers separated rare earths from scrap magnets.",
 future="More direct-drive offshore turbines and electric drivetrains; magnet-to-magnet recycling by hydrogen processing; separated rare earths recycled from scrap in Belfast; designs that use less dysprosium; and motors that avoid rare earths altogether.",
 safety=dict(
  coshh="COSHH applies to rare earth dusts in magnet grinding and recycling. There is no UK exposure limit for neodymium. Strong magnets are also a mechanical hazard.",
  classes=[("Neodymium (metal), neodymium oxide", NO_HARM),
           ("NdFeB magnet alloy", "No harmonised entry. Check the supplier's safety data sheet.")],
  wels=[("Neodymium and its compounds", "No WEL in EH40/2005; apply general dust control")],
  un=[("UN3089 / UN3189 / UN1383", "Metal powder, flammable, n.o.s. (4.1); metal powder, self-heating, n.o.s. or pyrophoric metal, n.o.s. (4.2): NdFeB swarf or powder, according to test results", "4.1 or 4.2"),
      ("UN2807", "Magnetized material (air transport only under IATA rules; not regulated by road under ADR)", "9")],
  risks="Large NdFeB magnets snap together with enough force to break fingers and can be swallowed by children with serious results. Grinding swarf can be pyrophoric or self-heating and must be kept wet or under inert gas.",
 ),
 compounds=dict(
  nature=[("Monazite and bastnäsite", "neodymium is typically a modest share of the rare earths"),
          ("Ion-adsorption clays", "southern China and Myanmar")],
  manufacturing=[("Nd₂Fe₁₄B", "the magnet phase"),
                 ("Neodymium–praseodymium (NdPr) oxide", "the traded feedstock for magnets"),
                 ("Nd:YAG", "lasers for cutting, medicine and ranging"),
                 ("Neodymium glass", "violet glass; welding goggles")],
  climate=[("Wind turbines", "direct-drive generators"),
           ("Electric vehicles", "traction motors"),
           ("Recycling", "can cut a magnet's footprint by more than 80%")],
 ),
)

F['Sm'] = dict(
 series=SERIES_B2, batch=2, date=DATE_B2,
 post=_p('samarium-the-magnet-that-keeps-its-strength-when-hot'), pdf=_pdf('samarium'),
 env="Samarium is a light-to-middle rare earth, mined with the others. Its main magnet partner, cobalt, carries much of the footprint of a samarium–cobalt magnet. Samarium itself is cheap but now export-controlled from China.",
 eng="Samarium–cobalt magnets keep their strength at temperatures that would weaken neodymium magnets, and resist corrosion, so they are used in aerospace actuators, missiles, high-speed motors, sensors and some medical devices. Samarium-153 is a radiopharmaceutical used to relieve bone pain from cancer. Samarium-149 builds up in nuclear fuel as a strong neutron absorber.",
 geo="Samarium is a small share of most rare earth ores. China leads mining and separation, and since 4 April 2025 has required export licences for samarium, its oxides and alloys and samarium–cobalt magnet materials (MOFCOM/GAC Announcement No. 18 of 2025). Rare earths are on the UK critical minerals list; samarium is an EU strategic raw material.",
 chem="Element 62, configuration [Xe] 4f⁶ 6s². In SmCo₅ and Sm₂Co₁₇, samarium supplies a very strong crystal anisotropy while cobalt supplies the magnetism and a Curie temperature far above neodymium magnets', so the magnetic direction stays fixed even when hot. Samarium also absorbs slow neutrons strongly: natural samarium about 5,900 barns, and samarium-149 about 42,000.",
 land="Samarium has no biological role. Its isotopes are a geological clock: samarium-147 decays to neodymium-143 with a half-life of about 106 billion years, and the samarium–neodymium method dates rocks and traces where sediments came from.",
 future="High-temperature motors for more-electric aircraft and defence; magnets for sensors in harsh settings; samarium-doped ceria in fuel cells; and recycling of samarium–cobalt swarf and parts as export controls bite.",
 safety=dict(
  coshh="COSHH applies to samarium and cobalt dusts in magnet manufacture and grinding. Cobalt is the bigger hazard: it is a presumed carcinogen and a sensitiser with an EH40 limit.",
  classes=[("Samarium (metal), samarium oxide", NO_HARM),
           ("Samarium–cobalt alloy", "Classify for its cobalt content: cobalt metal is Carc. 1B H350, Muta. 2 H341, Repr. 1B H360F, Resp. Sens. 1 H334, Skin Sens. 1 H317 (EU CLP Annex VI, 14th ATP, applying in Northern Ireland; in Great Britain check the GB mandatory classification list).")],
  wels=[("Cobalt and cobalt compounds (as Co)", "0.1 mg/m³ LTEL. Carc (cobalt dichloride and sulfate), Sen"),
        ("Samarium", "No WEL in EH40/2005")],
  un=[("UN3089 / UN3189", "Metal powder, flammable, n.o.s. (4.1) or metal powder, self-heating, n.o.s. (4.2): SmCo swarf, according to test results", "4.1 or 4.2"),
      ("UN2807", "Magnetized material (air transport only under IATA rules)", "9")],
  risks="Samarium–cobalt swarf can ignite. Magnets are brittle and can shatter, throwing sharp fragments. Cobalt dust is the main health risk.",
 ),
 compounds=dict(
  nature=[("Monazite and bastnäsite", "samarium is a small share of the rare earths"),
          ("Samarskite", "the mineral samarium is named after")],
  manufacturing=[("SmCo₅ and Sm₂Co₁₇", "high-temperature permanent magnets"),
                 ("Samarium oxide (Sm₂O₃)", "magnet feedstock, glass, catalysts"),
                 ("Samarium-153 lexidronam", "radiopharmaceutical for bone pain"),
                 ("Samarium-doped ceria", "fuel cell electrolyte")],
  climate=[("More-electric aircraft", "magnets that work hot"),
           ("Nuclear fuel", "samarium-149 is a neutron poison reactors must allow for"),
           ("Export controls", "supply risk since April 2025")],
 ),
)

# Physical data for the atom cards (same sources as batch 1: Pauling; Cordero et al. 2008;
# Shannon 1976, 6-coordinate; standard potentials at 25 °C, CRC Handbook).
PHYS2 = {
 'Sc': dict(config='[Ar] 3d¹ 4s²', shells=[2, 8, 9, 2], block='d', en=1.36, rcov=170, ion='Sc³⁺', rion=75, e0=-2.08, couple='Sc³⁺/Sc', ionlabel='Common ion'),
 'La': dict(config='[Xe] 5d¹ 6s²', shells=[2, 8, 18, 18, 9, 2], block='f', en=1.10, rcov=207, ion='La³⁺', rion=103, e0=-2.38, couple='La³⁺/La', ionlabel='Common ion'),
 'Ce': dict(config='[Xe] 4f¹ 5d¹ 6s²', shells=[2, 8, 18, 19, 9, 2], block='f', en=1.12, rcov=204, ion='Ce³⁺ / Ce⁴⁺', rion=101, e0=-2.34, couple='Ce³⁺/Ce', ionlabel='Common ion'),
 'Nb': dict(config='[Kr] 4d⁴ 5s¹', shells=[2, 8, 18, 12, 1], block='d', en=1.6, rcov=164, ion='Nb⁵⁺', rion=64, e0=-1.10, couple='Nb³⁺/Nb', ionlabel='Common ion'),
 'Zr': dict(config='[Kr] 4d² 5s²', shells=[2, 8, 18, 10, 2], block='d', en=1.33, rcov=175, ion='Zr⁴⁺', rion=72, e0=-1.45, couple='Zr⁴⁺/Zr', ionlabel='Common ion'),
 'Nd': dict(config='[Xe] 4f⁴ 6s²', shells=[2, 8, 18, 22, 8, 2], block='f', en=1.14, rcov=201, ion='Nd³⁺', rion=98, e0=-2.32, couple='Nd³⁺/Nd', ionlabel='Common ion'),
 'Sm': dict(config='[Xe] 4f⁶ 6s²', shells=[2, 8, 18, 24, 8, 2], block='f', en=1.17, rcov=198, ion='Sm³⁺', rion=96, e0=-2.30, couple='Sm³⁺/Sm', ionlabel='Common ion'),
}
