"""Element compendium, batch 3: the CBAM metals and hydrogen (hydrogen, iron, aluminium,
chromium, titanium, molybdenum). Same structure as featured_magnets.py; merged in featured.py.

Checked 6 December 2026, re-checked 17 December 2026, against:
- HSE EH40/2005 Workplace exposure limits, 4th edition (2020), Table 1 (read on hse.gov.uk).
- CLP Regulation (EC) No 1272/2008, Annex VI, via PubChem's compilation of ECHA data (zirconium
  used as a control in batch 2): harmonised entries for hydrogen (001-001-00-9), aluminium powder
  pyrophoric (013-001-00-6) and stabilised (013-002-00-1), molybdenum trioxide (042-001-00-9).
  No harmonised entry for iron, chromium metal, titanium metal or molybdenum metal. Titanium
  dioxide's Carc. 2 entry was annulled (General Court 23 Nov 2022, upheld by the Court of Justice
  1 Aug 2025, C-71/23 P; Commission notice C/2025/6670, OJ 10 Dec 2025).
- UN Model Regulations / ADR 2025 dangerous goods list (to be re-checked by the safety panel).
- USGS Mineral Commodity Summaries 2026; worldsteel Sustainability Indicators 2025; IEA Global
  Hydrogen Review 2024 and 2025; IAI; IMOA (2024 LCI, via Stainless Steel World, May 2025).
"""

CHECKED_B3 = "17 December 2026"
SERIES_B3 = "Under pressure: the CBAM metals and hydrogen"
DATE_B3 = '2026-12-21'

F = {}

def _p(slug): return f'/blog/2026/12/{slug}/'
def _pdf(name): return f'/assets/briefings/elements/{name}-briefing.pdf'

NO_HARM = "No harmonised entry in EU CLP Annex VI, up to and including the 23rd ATP (checked 17 December 2026); this is the list that applies in Northern Ireland. In Great Britain, check the GB MCL List. Suppliers self-classify: check the supplier's safety data sheet."

F['H'] = dict(
 series=SERIES_B3, batch=3, date=DATE_B3,
 post=_p('hydrogen-fuel-feedstock-and-the-colour-question'), pdf=_pdf('hydrogen'),
 env="Hydrogen burns to water, but almost all of it is still made from natural gas or coal. Unabated gas-based hydrogen emits about 10–12 kg CO₂e per kg, and coal-based 22–26 kg (IEA). Leaked hydrogen also lengthens the life of methane in the air, so leaks matter.",
 eng="Most hydrogen is used where it is made: in oil refineries, and to make ammonia for fertiliser and methanol. Newer uses are fuel-cell buses and trucks, steelmaking by direct reduction, and storage of surplus electricity. It is stored as a compressed gas, a liquid at −253 °C, or carried as ammonia.",
 geo="Hydrogen is the most abundant element in the universe but is found on Earth almost entirely bound in water and hydrocarbons. Natural hydrogen seeps from some rocks and is being explored. Salt beds, like those worked at Kilroot near Carrickfergus, are the kind of rock in which gas can be stored in caverns.",
 chem="Element 1, configuration 1s¹: one proton and one electron. The H–H bond is strong (436 kJ/mol), so making hydrogen takes energy: splitting water takes 39.4 kWh per kg in all (higher heating value), of which at least 32.7 kWh must be electricity. It is the smallest molecule, so it leaks through seals and diffuses into steel, where it can cause embrittlement.",
 land="Hydrogen is in all water and all life. Soil microbes make and consume it, and nitrogen-fixing bacteria in clover root nodules release it as a by-product.",
 future="Steel made with hydrogen instead of coke; ammonia and methanol as shipping fuels; long-duration energy storage in salt caverns; and replacing grey hydrogen in today's fertiliser and refining. The IEA's 2025 review found low-emissions production is still under 1% of the total.",
 safety=dict(
  coshh="DSEAR (in Northern Ireland, the Dangerous Substances and Explosive Atmospheres Regulations (NI) 2003) applies to hydrogen: assess the explosion risk, control ignition sources and classify zones. It is a simple asphyxiant in enclosed spaces.",
  classes=[("Hydrogen", "Flam. Gas 1, H220 (EU CLP Annex VI, index 001-001-00-9). Suppliers add Press. Gas, H280 (compressed) or H281 (refrigerated liquid).")],
  wels=[("Hydrogen", "No WEL in EH40/2005; a simple asphyxiant. Monitor oxygen in enclosed spaces.")],
  un=[("UN1049", "Hydrogen, compressed", "2.1"),
      ("UN1966", "Hydrogen, refrigerated liquid", "2.1")],
  risks="Hydrogen ignites with very little energy over a wide range of mixtures in air (about 4–75%) and burns with an almost invisible flame. It leaks easily and embrittles some steels. Liquid hydrogen causes severe cold burns.",
 ),
 compounds=dict(
  nature=[("Water (H₂O)", "where most of Earth's hydrogen is"),
          ("Methane (CH₄)", "natural gas, today's main feedstock")],
  manufacturing=[("Ammonia (NH₃)", "fertiliser; the largest use of hydrogen"),
                 ("Methanol (CH₃OH)", "chemicals and a candidate shipping fuel"),
                 ("Hydrogen peroxide (H₂O₂)", "bleaching and water treatment")],
  climate=[("Steam methane reforming", "grey hydrogen; 10–12 kg CO₂e/kg"),
           ("Electrolysis", "as clean as the electricity used"),
           ("CBAM", "hydrogen is a CBAM good in both the UK and the EU")],
 ),
)

F['Fe'] = dict(
 series=SERIES_B3, batch=3, date=DATE_B3,
 post=_p('iron-and-steel-the-metal-under-the-carbon-border'), pdf=_pdf('iron'),
 env="Iron and steel production is the largest industrial source of CO₂. The world made 1,849 million tonnes of crude steel in 2025 (worldsteel), at an average of 1.92 t CO₂ per tonne. The blast furnace route emits about 2.34 t CO₂ per tonne; scrap melted in an electric arc furnace about 0.69 t (worldsteel, 2024 data).",
 eng="Steel is iron with a little carbon, and often manganese, chromium, nickel or molybdenum. It is the frame of buildings, bridges, ships, cars, wind turbine towers and pylons. Cast iron (2–4% carbon) makes pipes, manhole covers and engine blocks.",
 geo="Iron is the fourth most abundant element in the crust. Most ore is haematite and magnetite from banded iron formations in Australia and Brazil. In County Antrim, iron ore was worked from at least the 18th century up to the 1920s, and the Geological Survey of Northern Ireland has records of 780 shafts and adits (BGS Earthwise).",
 chem="Element 26, configuration [Ar] 3d⁶ 4s². Iron rusts because oxygen in damp air takes its electrons readily (Fe²⁺/Fe −0.44 V against O₂/H₂O +1.23 V). Pure iron changes crystal structure with temperature: body-centred cubic below 912 °C, face-centred cubic to 1,394 °C. Carbon dissolves far better in the face-centred form, which is why heating and quenching hardens steel.",
 land="Iron is essential to life: haemoglobin carries oxygen in blood and iron enzymes run photosynthesis and nitrogen fixation. Antrim's basalt soils are rich in iron oxides, which give them their red-brown colour. Iron ochre from old mines and drains stains streams orange.",
 future="Hydrogen direct reduction; electric arc furnaces running on clean power and more scrap (Port Talbot's furnace, about 3 Mt a year, is due to be commissioned by the end of 2027); cleaner scrap free of copper; and carbon border prices that reward low-carbon steel.",
 safety=dict(
  coshh="COSHH applies to welding, cutting and grinding fume. HSE's position since 2019 is that all welding fume, including from mild steel, can cause lung cancer, so local exhaust ventilation and, where needed, respiratory protection are expected.",
  classes=[("Iron (metal)", NO_HARM),
           ("Iron oxides", "No harmonised entry. Fine powders can be self-heating; check the supplier's safety data sheet.")],
  wels=[("Iron oxide, fume (as Fe)", "5 mg/m³ LTEL; 10 mg/m³ STEL"),
        ("Iron salts (as Fe)", "1 mg/m³ LTEL; 2 mg/m³ STEL")],
  un=[("UN1376", "Iron oxide, spent, or iron sponge, spent (from coal gas purification)", "4.2"),
      ("—", "Steel and iron in bulk are not dangerous goods. Fine iron powder may be, according to test results.", "")],
  risks="Fine iron powder and grinding dust can burn and, in a cloud, explode. Welding fume is a carcinogen. Molten iron and slag meeting water can explode.",
 ),
 compounds=dict(
  nature=[("Haematite (Fe₂O₃)", "the main iron ore"),
          ("Magnetite (Fe₃O₄)", "magnetic ore"),
          ("Laterite", "Antrim's red interbasaltic iron and bauxite bed")],
  manufacturing=[("Steel", "iron with up to about 2% carbon"),
                 ("Iron(III) chloride", "water treatment; removes phosphorus"),
                 ("Iron oxide pigments", "red, yellow and black")],
  climate=[("Blast furnace route", "about 2.34 t CO₂/t crude steel"),
           ("Scrap electric arc route", "about 0.69 t CO₂/t"),
           ("CBAM", "iron and steel goods are covered by UK and EU CBAM")],
 ),
)

F['Al'] = dict(
 series=SERIES_B3, batch=3, date=DATE_B3,
 post=_p('aluminium-frozen-electricity-that-can-be-melted-again'), pdf=_pdf('aluminium'),
 env="Primary aluminium is made by electrolysis, so its carbon depends mostly on the electricity used. Cradle-to-gate footprints for primary metal run from about 4.5 to 22 t CO₂e per tonne (IAI); primary metal averaged 14.8 t in 2023, and the industry average including recycled metal was 10.04 t. Recycling needs only a small fraction of the energy.",
 eng="Aluminium is light, conducts electricity and heat, and does not rust. It is used for drinks cans, foil, window and door frames, curtain walling, car bodies, aircraft, overhead power lines and heat sinks.",
 geo="Aluminium is the most abundant metal in the crust but is mined almost entirely as bauxite, a tropical weathering product. Four to six tonnes of bauxite give two tonnes of alumina, which give one tonne of aluminium (IAI). Antrim has bauxite in the same interbasaltic bed as its iron ore, formed by tropical weathering about 60 million years ago.",
 chem="Element 13, configuration [Ne] 3s² 3p¹. Aluminium is very reactive (Al³⁺/Al −1.66 V) but is protected by a few nanometres of oxide that re-forms instantly. Alumina is so stable that the metal can only be won by electrolysis: alumina dissolved in molten cryolite at about 960 °C (the Hall–Héroult process).",
 land="Aluminium has no known role in life. In acid soils (below about pH 5) aluminium ions dissolve and damage roots, which is one reason farmers lime. Aluminium sulfate is used to treat drinking water and to strip phosphorus from lakes.",
 future="Inert anodes that give off oxygen instead of CO₂; smelters moving to hydro, solar and wind; more recycled content and alloy-by-alloy scrap sorting; and lighter vehicles.",
 safety=dict(
  coshh="COSHH applies to aluminium dust from grinding and polishing and to welding fume. Combustible dust is also a DSEAR matter.",
  classes=[("Aluminium powder (pyrophoric)", "Pyr. Sol. 1, H250; Water-react. 2, H261 (EU CLP Annex VI, 013-001-00-6)"),
           ("Aluminium powder (stabilised)", "Flam. Sol. 1, H228; Water-react. 2, H261 (EU CLP Annex VI, 013-002-00-1)"),
           ("Aluminium sheet, extrusions and castings", "Not classified as hazardous.")],
  wels=[("Aluminium metal", "10 mg/m³ inhalable; 4 mg/m³ respirable (LTEL)"),
        ("Aluminium oxides", "10 mg/m³ inhalable; 4 mg/m³ respirable (LTEL)")],
  un=[("UN1309", "Aluminium powder, coated", "4.1"),
      ("UN1396", "Aluminium powder, uncoated", "4.3"),
      ("UN3170", "Aluminium smelting or remelting by-products (dross)", "4.3")],
  risks="Fine aluminium dust can explode. Molten aluminium meeting water, including damp scrap or tools, can explode violently. Dross and powder give off flammable hydrogen when wet.",
 ),
 compounds=dict(
  nature=[("Bauxite", "gibbsite, boehmite and diaspore: the ore"),
          ("Feldspars and clays", "most of the crust's aluminium")],
  manufacturing=[("Alumina (Al₂O₃)", "smelter feed, abrasives, ceramics"),
                 ("Aluminium sulfate", "water treatment"),
                 ("Cryolite (Na₃AlF₆)", "the smelter's molten bath")],
  climate=[("Primary smelting", "4.5–22 t CO₂e/t, mostly electricity"),
           ("Perfluorocarbons", "potent gases from anode effects"),
           ("CBAM", "aluminium goods are covered by UK and EU CBAM")],
 ),
)

F['Cr'] = dict(
 series=SERIES_B3, batch=3, date=DATE_B3,
 post=_p('chromium-the-shine-on-stainless-and-the-hexavalent-problem'), pdf=_pdf('chromium'),
 env="Most chromium becomes ferrochrome, smelted in electric furnaces in South Africa, Kazakhstan, India and China; the carbon depends on the power grid and the coke used. The chromium industry's 2021 study put the global average at about 10 t CO₂e per tonne of chromium contained in ferrochrome (ICDA, as cited by Outokumpu). Hexavalent chromium is a carcinogen and a water pollutant.",
 eng="About four-fifths of chromium goes into stainless steel, which needs at least 10.5% chromium to form its protective film; grade 304 has 18%. Chromium is also used for hard and decorative chrome plating, leather tanning, pigments, refractories and superalloys.",
 geo="Chromite (FeCr₂O₄) is the only ore. World output was about 51 million tonnes in 2025, 45% from South Africa's Bushveld Complex (USGS, as tabulated by Brazil's ANM). Antrim's basalt soils carry naturally high chromium, a background that site investigations must allow for.",
 chem="Element 24, configuration [Ar] 3d⁵ 4s¹. Chromium(III) is stable and of low toxicity; chromium(VI), as chromate and dichromate, is a strong oxidant, soluble and carcinogenic. On stainless steel, chromium forms a film of Cr₂O₃ a few nanometres thick that heals itself if scratched.",
 land="Chromium(III) is common in soils and binds tightly. Chromium(VI) from plating, tanning or chromate wood preservatives is mobile in groundwater. Remediation often reduces Cr(VI) to Cr(III) in place.",
 future="Trivalent chrome plating replacing hexavalent; an EU restriction to replace the slow authorisation system for Cr(VI) (proposed 2025; ECHA's committees' final opinion went to the Commission on 8 December 2026; the Commission drafts the restriction and member states vote); more stainless scrap recycling; and lower-carbon ferrochrome.",
 safety=dict(
  coshh="COSHH applies, with extra duties for chromium(VI): it is a carcinogen, so exposure must be reduced as low as reasonably practicable, with health surveillance where exposure is significant. REACH authorisation applies to Cr(VI) uses in Northern Ireland (EU REACH) and Great Britain (UK REACH).",
  classes=[("Chromium (metal)", NO_HARM),
           ("Chromium trioxide (CrO₃) and other Cr(VI) compounds", "Harmonised as carcinogens: chromium trioxide is Carc. 1A H350 and Muta. 1B H340, with oxidiser, acute toxicity, corrosion and sensitisation classes (EU CLP Annex VI). Check the entry for the specific compound.")],
  wels=[("Chromium metal, Cr(II) and Cr(III) compounds (as Cr)", "0.5 mg/m³ LTEL"),
        ("Chromium(VI) compounds (as Cr)", "0.01 mg/m³ LTEL, including process-generated fume such as welding (the transitional 0.025 mg/m³ ended 17 January 2025). Carc, Sen")],
  un=[("UN1463", "Chromium trioxide, anhydrous", "5.1 (6.1, 8)"),
      ("—", "Chromium metal and ferrochrome lumps are not dangerous goods.", "")],
  risks="Welding and cutting stainless steel produces chromium(VI) fume. Chromic acid and chromates burn skin, cause asthma and dermatitis, and cause cancer. Chromium(VI) waste must be handled as hazardous.",
 ),
 compounds=dict(
  nature=[("Chromite (FeCr₂O₄)", "the only commercial ore"),
          ("Crocoite (PbCrO₄)", "where chromium was first found")],
  manufacturing=[("Ferrochrome", "the alloy fed to stainless steelmaking"),
                 ("Chromium(III) sulfate", "leather tanning"),
                 ("Chromium trioxide", "hard chrome plating (Cr(VI))"),
                 ("Chromium(III) oxide", "green pigment, refractories")],
  climate=[("Ferrochrome smelting", "about 10 t CO₂e per tonne of chromium, grid-dependent"),
           ("Stainless steel", "CBAM covers stainless steel as iron and steel goods"),
           ("Long-lived steel", "corrosion resistance means less replacement")],
 ),
)

F['Ti'] = dict(
 series=SERIES_B3, batch=3, date=DATE_B3,
 post=_p('titanium-strong-light-and-mostly-white-paint'), pdf=_pdf('titanium'),
 env="Titanium metal is energy-hungry: the Kroll process chlorinates the ore and reduces it with magnesium in batches. Most titanium is never metal at all: it is titanium dioxide pigment, with world capacity of about 9.9 million tonnes against about 370,000 tonnes of titanium sponge in 2025 (USGS).",
 eng="Titanium metal is as strong as many steels at a little under 60% of the weight and resists seawater and body fluids. It is used in aircraft frames and engines, chemical plant, desalination, hip and dental implants, and sports goods. Titanium dioxide whitens paint, plastics, paper, sunscreen and toothpaste.",
 geo="Titanium is the ninth most abundant element in the crust. It is mined as ilmenite (FeTiO₃) and rutile (TiO₂), mostly from beach and dune sands. China produced about a third of the world's ilmenite in 2025, followed by Mozambique and South Africa (USGS).",
 chem="Element 22, configuration [Ar] 3d² 4s². Titanium is reactive (Ti²⁺/Ti about −1.63 V) but covered by a tight TiO₂ film. It cannot be made by carbon reduction because it forms carbides and dissolves oxygen and nitrogen, so the oxide is chlorinated to TiCl₄, which is reduced by molten magnesium at about 800–850 °C.",
 land="Titanium has no known role in life and is very insoluble in soils. TiO₂ is so stable that soil scientists use titanium as an immobile tracer to measure how much soil has weathered or eroded.",
 future="Cheaper electrochemical routes from oxide straight to metal; titanium powder for 3D printing of aircraft and medical parts; recycling of turnings; and photocatalytic TiO₂ coatings.",
 safety=dict(
  coshh="COSHH applies to TiO₂ dust in paint and plastics making and to fine titanium powder and machining swarf, which is also a fire and DSEAR matter.",
  classes=[("Titanium (metal)", NO_HARM),
           ("Titanium dioxide", "No harmonised classification. The EU's listing of TiO₂ powder (Delegated Regulation (EU) 2020/217) as a suspected carcinogen by inhalation (Carc. 2, H351) was annulled by the General Court in November 2022, upheld by the Court of Justice on 1 August 2025.")],
  wels=[("Titanium dioxide", "10 mg/m³ total inhalable; 4 mg/m³ respirable (LTEL)"),
        ("Titanium metal", "No specific WEL; apply the general limits for dust")],
  un=[("UN2546", "Titanium powder, dry", "4.2"),
      ("UN1352", "Titanium powder, wetted with not less than 25% water", "4.1"),
      ("UN2878", "Titanium sponge granules or powders", "4.1")],
  risks="Titanium powder, fines and swarf burn fiercely and cannot be put out with water or CO₂; use dry sand or a class D extinguisher. Molten titanium reacts with almost everything.",
 ),
 compounds=dict(
  nature=[("Ilmenite (FeTiO₃)", "the main ore"),
          ("Rutile (TiO₂)", "high-grade ore and a gemstone inclusion")],
  manufacturing=[("Titanium dioxide pigment", "white paint, plastics, paper"),
                 ("Titanium tetrachloride (TiCl₄)", "the Kroll process intermediate"),
                 ("Ti-6Al-4V", "the workhorse aerospace and implant alloy")],
  climate=[("Kroll titanium", "an energy-intensive metal per kg"),
           ("Lightweighting", "lighter aircraft burn less fuel"),
           ("Not in CBAM", "titanium and ferrotitanium are not CBAM goods")],
 ),
)

F['Mo'] = dict(
 series=SERIES_B3, batch=3, date=DATE_B3,
 post=_p('molybdenum-the-steel-stiffener-and-the-copper-thief-in-the-field'), pdf=_pdf('molybdenum'),
 env="Outside China and the United States, molybdenum is mostly a by-product of copper mining, so its footprint is shared with copper. The molybdenum industry's 2024 inventory puts technical molybdenum oxide at 3.79 kg CO₂e per kg of product and ferromolybdenum at 7.41 kg (IMOA, as reported in May 2025).",
 eng="Most molybdenum strengthens steel: high-strength and tool steels, and stainless steels such as grade 316, where 2–3% molybdenum resists pitting by chlorides in seawater and road salt. It is also used in catalysts that remove sulphur from fuels, molybdenum disulfide lubricant, and electronics.",
 geo="Molybdenite (MoS₂) is the main ore. World output was about 260,000 tonnes in 2025, led by China (97,000 t), Chile, the United States and Peru (USGS). Only China and the US also run primary molybdenum mines; elsewhere it is a by-product of copper.",
 chem="Element 42, configuration [Kr] 4d⁵ 5s¹. Molybdenum melts at 2,623 °C and keeps its strength when hot. In steel it slows softening and, in stainless steel, strengthens the passive film. MoS₂ is a layered solid, like graphite, whose sheets slide over each other.",
 land="Molybdenum is essential for life in tiny amounts: it sits at the heart of nitrogenase, the enzyme that lets bacteria in clover nodules fix nitrogen. Too much in pasture ties up copper in the rumen, so cattle and sheep on high-molybdenum ground show copper deficiency even when the grass has enough copper. Liming raises molybdenum uptake.",
 future="Duplex and super-austenitic stainless steels for offshore wind and desalination; molybdenum sulphide catalysts for making hydrogen; and secure supply of molybdenum-99, which decays to technetium-99m, the most widely used medical imaging isotope.",
 safety=dict(
  coshh="COSHH applies to molybdenum oxide and compound dusts in catalyst, pigment and alloy handling.",
  classes=[("Molybdenum (metal)", NO_HARM),
           ("Molybdenum trioxide (MoO₃)", "Carc. 2, H351; Eye Irrit. 2, H319; STOT SE 3, H335 (EU CLP Annex VI, 042-001-00-9)")],
  wels=[("Molybdenum compounds, soluble (as Mo)", "5 mg/m³ LTEL; 10 mg/m³ STEL"),
        ("Molybdenum compounds, insoluble (as Mo)", "10 mg/m³ LTEL; 20 mg/m³ STEL")],
  un=[("—", "Molybdenum metal, molybdenite concentrate and technical oxide are not listed by name as dangerous goods; check the supplier's safety data sheet.", "")],
  risks="Molybdenum trioxide dust irritates eyes and airways and is a suspected carcinogen. Spent molybdenum catalysts can be self-heating and must be handled as hazardous waste.",
 ),
 compounds=dict(
  nature=[("Molybdenite (MoS₂)", "the main ore"),
          ("Wulfenite (PbMoO₄)", "orange crystals prized by collectors")],
  manufacturing=[("Technical molybdenum oxide", "the traded feed for steelmakers"),
                 ("Ferromolybdenum", "the alloy added to steel"),
                 ("Cobalt–molybdenum catalysts", "remove sulphur from fuels"),
                 ("Molybdenum disulphide", "dry lubricant")],
  climate=[("Stainless 316", "molybdenum lets steel last in salt water"),
           ("Nitrogenase", "molybdenum enzyme behind clover's free nitrogen"),
           ("Medical isotopes", "molybdenum-99 to technetium-99m")],
 ),
)

# Physical data for the atom cards (same sources as batches 1 and 2: Pauling; Cordero et al. 2008;
# Shannon 1976, 6-coordinate high spin; standard potentials at 25 °C, CRC Handbook).
PHYS3 = {
 'H':  dict(config='1s¹', shells=[1], block='s', en=2.20, rcov=31, ion='H⁺', rion=0, e0=0.00, couple='H⁺/H₂', ionlabel='Common ion',
            iontext='Common ion: H⁺, a bare proton. In water it is always carried by water molecules, as H₃O⁺.'),
 'Fe': dict(config='[Ar] 3d⁶ 4s²', shells=[2, 8, 14, 2], block='d', en=1.83, rcov=132, ion='Fe²⁺', rion=78, e0=-0.44, couple='Fe²⁺/Fe', ionlabel='Common ion', iontext='Common ions: Fe²⁺ (about 78 pm) and Fe³⁺ (65 pm) (Shannon, 6-coordinate, high spin); rust is mostly iron(III).'),
 'Al': dict(config='[Ne] 3s² 3p¹', shells=[2, 8, 3], block='p', en=1.61, rcov=121, ion='Al³⁺', rion=54, e0=-1.66, couple='Al³⁺/Al', ionlabel='Common ion'),
 'Cr': dict(config='[Ar] 3d⁵ 4s¹', shells=[2, 8, 13, 1], block='d', en=1.66, rcov=139, ion='Cr³⁺', rion=62, e0=-0.74, couple='Cr³⁺/Cr', ionlabel='Common ion'),
 'Ti': dict(config='[Ar] 3d² 4s²', shells=[2, 8, 10, 2], block='d', en=1.54, rcov=160, ion='Ti⁴⁺', rion=61, e0=-1.63, couple='Ti²⁺/Ti', ionlabel='Common ion', iontext='Usual oxidation state +4, as in TiO₂; titanium(IV) is not found as a free ion in water.'),
 'Mo': dict(config='[Kr] 4d⁵ 5s¹', shells=[2, 8, 18, 13, 1], block='d', en=2.16, rcov=154, ion='Mo⁶⁺', rion=59, e0=-0.20, couple='Mo³⁺/Mo', ionlabel='Common ion', iontext='Usual oxidation state +6, as in MoO₃ and the molybdate ion MoO₄²⁻.'),
}
