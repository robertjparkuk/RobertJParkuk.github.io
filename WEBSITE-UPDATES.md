# Website updates

This file logs every change to the Robert J. Park website. It lives in the root of the repo and is kept off the public site by `_config.yml`. Add a new entry at the top each time something goes live.

- **Repo:** https://github.com/robertjparkuk/RobertJParkuk.github.io (Jekyll on GitHub Pages, branch `main`, folder `/`)
- **Live address:** https://robertjpark.co.uk (robertjparkuk.github.io redirects)
- **Other guides:** `README.md` covers set-up and the domain; `HOW-TO-POST.md` covers blog posts

## Versioning

Versions take the form `v0.MINOR.PATCH` until the custom domain is live, then `v1.0.0`.

- **MINOR:** a new page, tool or section.
- **PATCH:** fixes, fact updates and wording changes.

Each release gets a branch named after it (e.g. `v0.2.0-tools`), merged into `main` once checked.

## How a page is built here

- **Pages and posts** (`.md` files with front matter at the top) use the site layout, with header, navigation and footer.
- **Tools** (`tools/*.html`, `puzzles/*.html`, `guides/*.html`) are self-contained HTML files with no front matter, so Jekyll copies them as they are. Each one carries its own branding, and its brand line links back to the home page. Run `python3 _scripts/tools_brand.py .` after adding or editing one; list it in `_data/tools.yml` and take its picture with `python3 _scripts/tools_thumbs.py . <slug>`.
- **`_snippets/`** holds copy-and-paste code for links and embeds. Jekyll doesn't publish folders whose names start with an underscore.

---

## Changelog

### v0.120.2 — 2 January 2027 (pull request, for Robert to approve): legal work is separate (PATCH)

- **Who I work with**, "Who you contract with": a third exception. A solicitor is never a subcontractor; the client instructs them directly, with their own engagement letter and invoice. No solicitor is named.
- **Services**: one matching sentence beside the line on subcontractors.

### v0.120.1 — 1 January 2027 (pull request, for Robert to merge): NI Consultations Monitor weekly refresh of 1 January (PATCH)

- `data/dashboards/ni-consultations/consultations.json`: 3 consultations added (C486–C488; 486 in all): DfI Kenbane Crescent, Ballymena (Abandonment) Order 2027 (high; published 22 Dec 2026, closing date unconfirmed); NIEA radiation fees and charges scheme (closes 11 Feb 2027); DfE biomass fuel quality and maintenance requirements for the closure of the NI Non-Domestic RHI Scheme (published 17 Dec 2026, closing date unconfirmed). C454 Derry and Strabane draft revised Policy HOU 13 (HMOs) moved from upcoming to open (1 Dec 2026 to 26 Jan 2027, verified). 6 rolled to closed – awaiting response by closing date (C004, C393, C397, C432, C433, C481). No new responses found in 9 checks. C471 note records a conflict on the survey page (22 Jan in text, 8 Feb in date field).
- `_scripts/dashboards/consultations_build.py`: AS_AT set to 1 January 2027 and a CHANGES line added; page and CSV rebuilt (68 open, 18 closing in the next 14 days, 6 open with high relevance).
- Not checked: the DfI, DfE and most other department pages, GOV.UK/Defra/MHCLG lists and 10 response checks on gov.uk and NI department sites could not be opened by the run; Belfast's Your Say page gave no content; NI Citizen Space open pages 3 to 5 unread.

### v0.120.0 — 1 January 2027 (pull request, for Robert to merge before 20 January): Did it fly? Airfreight fruit and vegetables (MINOR)

- New briefing post dated 20 January 2027, 07:30, with screen and print PDFs (10 pages), four figures, a share card, `/go/airfreight/` (LinkedIn) and `/go/airfreight-x/` (X), and a home-page slide until 3 February. It stays off the blog until its date, then needs a deploy that morning. The v0.119.0 hold step keeps the PDFs off the site until then.
- Evidence as at 1 January 2027. Re-check just before 20 January: Belfast International's point-of-entry status, the Retail Movement Scheme product list, and the EU aviation proposal of 17 July 2026.

### v0.119.0 — 31 December 2026 (pull request, for Robert to decide): early PDFs wait for their dates (MINOR)

- Jekyll hides a future-dated post but publishes its PDFs at once. The deploy workflow now runs `_scripts/early_files/hold.py` before the build, which leaves those PDFs out until the post is due. The first build after the date publishes both together. Nothing is removed from the repo.
- `_data/early_holds.json` lists anything else to hold. It holds the Young Explorer Mud pack (page and PDFs) until 11 January 2027.
- Mining, in its own commit so it can be dropped: the Gold in the hills PDFs, the Ore-to-Object Calculator and its card wait until 13 January 2027, 06:30. The Island Minerals Map stays up without its links to the PDF until then.
- A PDF that a public page already links to is never held. If the step fails, the site still deploys, as before.
- To see what is held today, run `python3 _scripts/early_files/hold.py`. It changes nothing.

### v0.118.1 — 1 January 2027 (pull request, for Robert to merge on or after 1 January): UK CBAM wording now it has started (PATCH)

- "UK CBAM starts" now reads "started" on the CBAM Desk, the app page, the UK CBAM Countdown, four other tools and three dashboards. Advice to act "before January" is reworded.
- The countdown page lists the live January to March 2027 rates as published on 17 December 2026. Its UK dates were rechecked against GOV.UK on 31 December 2026; the EU dates keep their 11 November check date.
- The EU, EEA and Swiss exemption was still draft legislation on GOV.UK on 31 December 2026, so the wording stays "intends to". Dated posts and issues are unchanged.

### v0.118.0 — 29 December 2026 (pull request, for Robert to merge): new front page (MINOR)

- The headline now has two half-disc photographs set out like the brand mark; they change with each headline. Labelled tabs replace the dots. The five-slide rule, expiry dates, pause button and launch gates are unchanged. Picture pairs: `_data/hero_photos.yml`; pictures: `assets/home/`.
- New "Which rules reach you?" picker: six kinds of product, UK side and EU side, from `_data/two_regimes.yml`. Its facts come from `/tools/which-eu-rules-apply.html`, `/services/` and the UK CBAM post. **When that tool is updated, check this file and move its date.**
- New "One meter, three carbon figures" slider, on the Carbon Ready Reckoner's own factors (DESNZ 2026; SEM residual mix 341 g/kWh; Utility Regulator Fuel Mix Disclosure 2024). Update both together.
- "What I do" becomes "What I can help with", and says paid work has not started while a launch gate is shut (panel comment, 28 December). "Latest thinking" and "Latest from the blog" are now one section. Tools are shown by their own screens; the countdown tile is gone because it ends on 1 January.
- The CBAM slide that ends on 1 January has a shorter lead with the same facts.
- Every page: the header is two rows on wide screens (logo and search, then the menu) instead of three.
- Home-only styles and script: `assets/home.css`, `assets/js/home.js`. Offline cache moved to v3.

### v0.117.0 — 29 December 2026 (pull request, for Robert to merge before 9 January): Cardboard and paper, with four tools (MINOR)

- New briefing post dated 9 January 2027, 07:30: "Cardboard and paper: where fibre beats plastic, and where it does not", with screen and print PDFs (34 pages), seven figures, a share card, `/go/cardboard/` (LinkedIn) and `/go/cardboard-x/` (X), and a home-page slide until 23 January. It stays off the blog until its date, then needs a deploy that morning.
- New page `/tools/cardboard-tools.html`: film or sleeve calculator, fibre explorer, box footprint and timeline. Its card on the Tools page appears from 9 January 07:30 (`from:` in `_data/tools.yml`). The page and PDFs open by direct address once merged.
- Evidence as at 29 December 2026. Re-check just before 9 January: the Commission's guidelines consultation on multipack film (closes 14 January) and the EU deforestation rules, which apply from 30 December 2026.

### v0.116.1 — 29 December 2026 (pull request, for Robert to merge before 13 January): mining briefing after a second two-panel review, and the Ore-to-Object Calculator (PATCH)

- Robert, 29 Dec: "Do a full 2-panel review of these publications ... include in there the use of the mined materials and what happens from the waste from the mine, or indeed the mine itself when it's exhausted."
- Briefing now 26 pages (screen and print PDFs replaced). New pages: What the metal becomes; After the mine: waste, water and closure; What old mines become.
- Corrected: post-closure monitoring is 15 years, not five (Dalradian statement of case, October 2024), bond cited at £20m; timeline now runs to 2070; contents table and page references fixed.
- Post: two new sections and two new infographics (gold uses, waste flow); timeline image replaced; description and /go/mining links say 26 pages. Island Minerals Map: Curraghinalt status adds the closure plan.
- New tool on Robert's choice (29 Dec): Ore-to-Object Calculator (`/tools/ore-to-object.html`). It shows the rock and tailings behind a gold ring, coin, 1 kg or Good Delivery bar, a silver coin or copper cable, at Curraghinalt's grade or world averages, with recycled shares. Listed under Maps and trackers and linked from the mining post.

### v0.116.0 — 29 December 2026 (pull request, for Robert to merge): Focus on Your Value Chain, January 2027, with three tools (MINOR)

- New issue dated 5 January 2027, 07:00: "Who is asking, what you must answer, and what you may be able to refuse". Web page, screen and print PDFs (14 pages), postcards, `/go/value-chain/` and `/go/value-chain-x/`, a home-page slide until 19 January, and the link on the Focus On schedule. It stays hidden from the blog until its date.
- Three new browser-only tools: Who's asking? (`/tools/request-sorter.html`), Supplier data sheet (`/tools/supplier-data-sheet.html`) and Cold chain carbon calculator (`/tools/cold-chain-calculator.html`). Their cards on the Tools page and their links to the issue appear from 5 January 07:00 (`from:` in `_data/tools.yml`).
- The cold chain briefing post switches to its updated text at the same time, with a 13-page PDF (`cold-chain-briefing-2027-01.pdf`). After 5 January the old text in the `{% else %}` half of the post can be deleted.
- "One data set, many requests" gains a dated note on whether a Northern Ireland supplier can enforce the EU cap, also from 5 January.
- Re-check just before 5 January: HMRC's draft exemption for EU-origin goods, Ireland's progress on the EU cap, and the Cyber Security and Resilience Bill.

### v0.115.0 — 29 December 2026 (pull request, for Robert to merge): Terra Firma 06, Mud, and its Young Explorer pack (MINOR)

- New briefing `/terra-firma/mud/`, dated 11 January 2027, 07:00, with 22 figures and screen and print PDFs. It stays off the blog and the Terra Firma list until its date, then needs a deploy that morning.
- New schools pack `/young-explorer/mud/`, twelve activities, screen and print PDFs. The pack page, PDFs and short links open by direct address once merged; the Young Explorer list shows the pack from 11 January.
- Short links `/go/mud/` (LinkedIn) and `/go/mud-x/` (X), share cards, and the schedule entry in `_data/terra_firma.yml`.
- Carries the "assistive tool" AI statement chosen on 29 December 2026.
- Facts checked to 29 December 2026. Re-check just before 11 January: the DAERA consultations closing 14 and 15 January, the offshore fishing decision and the Landfill Tax change.

### v0.114.1 — 29 December 2026 (pull request, for Robert to merge before 4 January): one AI statement everywhere (PATCH)

- New site-wide rule (Robert, 29 December 2026). Every briefing, series issue, tool and PDF now says, word for word: "AI was used as an assistive tool to help research, draft and lay out this document from the consultant's research, knowledge and questioning; figures were checked against the official sources listed." Tool pages say "tool" instead of "document". It replaces the lines of 21 and 26 November 2026.
- 181 PDFs updated in place: 155 had an earlier line and 26 had none. Page counts, links and all other text are unchanged. Focus on Agriculture for 4 January is included.
- Web pages: the line is replaced wherever an earlier one stood, and added to the older tools, dashboards, guides, puzzles and Focus On pages that had none. The post, Learn, digest and deck layouts now add it to any page that does not carry it (`ai_statement` in `_config.yml`).
- `HOW-TO-POST.md`, `HOW-TO-LEARN.md` and the build scripts carry the new line.
- Not changed: consultation responses, which stay as submitted, and the made-up sample bills and site plans.

### v0.114.0 — 29 December 2026 (pull request, for Robert to merge): Focus on Agriculture, January 2027 (MINOR)

- New issue dated 4 January 2027, 07:00: "Shut the gate: keeping disease off the farm". Web page, screen and print PDFs, chart, share card, `/go/agri-jan/` and `/go/agri-jan-x/`, and the link on the Focus On schedule. It stays hidden from the blog until its date.
- Figures checked to 29 December 2026. Re-check bird flu, bluetongue, foot and mouth, the Nutrients Action Programme and TB testing just before 4 January.
- Home-page slide until 18 January 2027.

### v0.113.0 — 27 December 2026 (pull request, for Robert to merge): Farm Gate Checker, for everyone (MINOR)

- The Farm Gate Checker now says it is for everyone: pet owners, countryside lovers, smallholders, large farms and everyone in between. Two new choices, "Dogs or cats" and "No animals: I walk, visit or live nearby", have their own rules and questions, sourced from nidirect, DAERA, GOV.UK and AFBI (checked 27 December 2026).
- Friendlier wording throughout: ideas and places to start instead of jobs and orders. Legal duties are still marked as law.
- Four one-tap examples for people who are just looking, and an "Email a suggestion" section that opens the visitor's own email app, addressed to robert@robertjpark.co.uk. Nothing is stored or sent by the page.
- New share image and thumbnail; Tools page and site index text updated.
### v0.112.2 — 29 December 2026 (pull request, for Robert to merge before 1 January): weekly review panel fixes of 28 December (PATCH)

- **HMRC's 3 December reply on goods from the Republic, the wordings v0.111.3 missed.** Pages that still said HMRC "has not yet published guidance", "not yet confirmed by HMRC" or "guidance does not yet cover the case" now give HMRC's position (no regulations excluding Union goods entering NI; who the importer is depends on the circumstances), with "a customs question" kept: Services, Working with me, the sample review, Embodied v embedded, the iron and steel post (21 Dec), CBAM and CSRD (16 Oct note), Carbon borders as industrial policy, UK CBAM Countdown, Incoterms, Which EU rules apply (also drops "often the Northern Ireland buyer"), CBAM Exposure Tracker (table row and data; "usually you" replaced with HMRC's wording), NI Regulatory Horizon item H010 (JSON, CSV and HTML, by hand), and the Metals Focus On page (dated update note). Twelve dates to Easter no longer says steel from a Dublin merchant "can still count"; the CBAM checklist's origin line now calls it a customs question.
- **Focus on Engineering PDF (3 December):** re-rendered from the current page so its "Bought from Ireland or the EU" box matches HMRC's 3 December reply (was "HMRC has not confirmed it"). Still 7 pages; footer kept.
- **Terms:** "Every job starts with a written quotation, which holds for 90 days" now shows only when both `pi_cover` and `aml_supervised` are true (LAUNCH-GATES.md updated).
- **Fourth carbon budget:** the NI carbon budgets dashboard now shows it as set (SR 2026/202, 77%, made 24 November 2026), with the Regulations added to its sources; `_scripts/dashboards/budgets_build.py` matches.
- **Biomethane consultation (closed 15 December):** marked closed on Slurry to gas (now links to Robert's response), the biomethane and nutrients dashboard (tile, dates table and description) and Focus on Agriculture, December.
- **EPR fees:** the Waste Bill post now gives the Year 2 fees PackUK and Defra confirmed on 25 November 2026 (plastic £467 green, £505 amber, £606 red per tonne).
- Not changed (for Robert): the neutrality set, the poultry post's third-party allegation, the nitrogen page's EU CBAM date, the Christmas decorations VAT date, the sample review's steel saving at October's rate, the ports post's fixed-link figures, and the home page and Which EU rules apply paid-work lines.

### v0.112.1 — 26 December 2026 (pull request, for Robert to merge): Island Minerals Map, HMRC wording (PATCH)

- Two lines on goods from the Republic still said HMRC "has not yet answered". They now match the v0.111.3 correction.

### v0.112.0 — 25 December 2026 (pull request, for Robert to merge): Farm Gate Checker (MINOR)

- New tool `/tools/farm-gate-checker.html` (rules, questions and date sums in `assets/js/farm-gate-checker.js`), the companion to Focus on Agriculture, January 2027 (farm biosecurity). Four parts: what to do about a sick animal, with signs and the DAERA number; the rules for the animals you tick, each labelled law, DAERA policy or advice, with its source; a farm walk that prints a job list; and date helpers for TB pregnancy examinations, isolation, BVD holds and slurry.
- No score and no "safe" result. Nothing is stored or sent. Entries likely to change carry a recheck date, after which the page tells the reader to check DAERA (bird housing: 31 January 2027).
- Added to the Tools page and the site index, with thumbnail and share image.
- To re-check: DAERA's pages differ on whether the 41-week BVD hold runs from removal of the last positive or 21 days later. The tool shows both.

### v0.111.4 — 26 December 2026: Saints or Sinners: Brazil, correction on HMRC's regional method (PATCH)

- Post and both PDFs (page 5): HMRC credits regional trade by where the importing business's employees are, not by the importer's address. Dated correction note added to the post. No figures changed.
- Source: HMRC, Regional trade in goods statistics methodology, section 2.5.

### v0.111.2 — 25 December 2026 (pull request, for Robert to merge): NI Consultations Monitor weekly refresh of 25 December (PATCH)

- `data/dashboards/ni-consultations/consultations.json`: 7 consultations added (C479–C485; 483 in all): DAERA draft fourth River Basin Management Plan 2028–2033 (high, closes 21 Jun 2027); DfI E-Scooter Policy call for evidence (closes 2 Mar 2027); DfI Parking Places (Disabled Persons' Vehicles) (Amendment) Order 2027 (closes 31 Dec 2026); Irish Language Commissioner draft standards of best practice (closes 22 Mar 2027); DfC Eligible Loan Deduction Scheme (upcoming, 13 Jan to 6 Apr 2027); Ards and North Down renaming of Marine Gardens, Bangor, and naming of the Portavogie War Memorial square (both close 17 Jan 2027; dates unverified). 14 rolled to closed – awaiting response by closing date (C005–C010, C391, C396, C398, C402, C413, C439, C458, C476). 3 responses recorded: C066 heat networks (DfE, 9 Dec 2026), C260 protection of the water environment (DAERA, 10 Apr 2026) and C301 NICCAP3 (DAERA, 30 Oct 2025). C007 opening date added (28 Sep 2026).
- `_scripts/dashboards/consultations_build.py`: AS_AT set to 25 December 2026 and a CHANGES line added; page and CSV rebuilt (70 open, 14 closing in the next 14 days, 5 open with high relevance).
- Not checked: Belfast, Armagh Banbridge and Craigavon, Fermanagh and Omagh, Newry Mourne and Down, Mid and East Antrim and Derry and Strabane council pages, the full NI Citizen Space finder and GOV.UK/Defra/MHCLG lists could not be opened by the run.

### v0.111.1 — 24 December 2026: Twelve Predictions, Day 12 disclosure line shortened (PATCH)

- Disclosure line shortened, at Robert's request, in the Day 12 post and its screen and print PDFs.

### v0.111.3 — 25 December 2026 (pull request, for Robert to merge before 1 January): HMRC's 3 December reply on goods from the Republic (PATCH)

- Replaced "HMRC has not yet answered" with the position already on the CBAM Desk: HM Treasury had made no regulations excluding Union goods entering Northern Ireland, and who the importer is depends on the circumstances. Whether a load counts is still described as a customs question.
- Changed in the 1 January post (UK CBAM has started), the December and January CBAM slides on the home page, and Bolts, brackets and tanks.
- Same correction in CBAM and CSRD (16 October), The 2027 CBAM horizon, Focus on Construction and Focus on Timber (pages, screen and print PDFs), Focus on Engineering (page), the CBAM Exposure Tracker and the Friday Scramble page.
- Left as published: the PDFs of Focus on Engineering (3 December) and Friday Scramble issue 1 (18 December), and the 5 November note in Focus on Metals.

### v0.111.0 — 24 December 2026 (merged 24 December, PR #231): Twelve Predictions, Days 2 to 12 (MINOR)

*Robert, 24 December 2026 (WORK), approved Day 2, Days 3 to 6 and Days 7 to 12, each as "merge and post".*

- Eleven posts, dated 00:01 on 26 December 2026 to 5 January 2027. Each stays unpublished until its date, then needs a deploy after midnight.
- Each has a screen and a print PDF in `assets/briefings/twelve-predictions/`, a share image in `assets/social/`, and short links `/go/12p-<slug>/` and `/go/12p-<slug>-x/`. The PDFs are reachable by direct address before their day, but no page links to them until then.
- Dated facts to re-check before their day: Day 2 (electric car mandate response), Day 11 (clean power target), Day 12 (stage of the European Partnership Bill).

### v0.110.0 — 24 December 2026 (merged 24 December, PR #230): Twelve Predictions, series page and Day 1 (MINOR)

*Robert, 24 December 2026 (WORK): "lets get the twelve prediction out on schedule".*

- New series page `/twelve-predictions/`, driven by `_data/twelve_predictions.yml`: twelve pieces, one a day, 25 December 2026 to 5 January 2027. Links each piece once its post is live, shows its lead odds, and says how the set will be marked at Christmas 2027.
- New post for 25 December, 00:01, *Belfast's ticket to the Moon* (Space), with a 6-page PDF (screen and print), share image and home-page slide until 6 January.
- Short links `/go/12p/`, `/go/12p-x/` (series), `/go/12p-space/`, `/go/12p-space-x/` (Day 1). Site index updated.
- Facts checked on 24 December 2026. Secondary sources are labelled in the piece. Not found: any record of the NASA Authorization Act 2026 being signed.

### v0.108.0 — 23 December 2026 (pull request, for Robert to merge): Gold in the hills, the mining briefing

*Robert, 15 December 2026 (WORK): asked for a briefing on mining in Northern Ireland and the Republic, with a feature on the Dalradian mine and its neighbour across the border. 23 December 2026: "Lets finish off ... mining".*

- New post *Gold in the hills: mining on the island of Ireland*, dated Wed 13 January 2027 06:30, with a 22-page briefing (screen and print PDFs) and a headline slide until 27 January 2027.
- Five infographics in `assets/briefings/mining/` (map, process, routes, metal flow, timeline), share image `assets/social/gold-in-the-hills.jpg`.
- Short links `/go/mining/` (LinkedIn) and `/go/mining-x/` (X).
- All 46 sources tested on 16 December 2026; planning status re-checked 23 December 2026 (PAC page unchanged since 12 November; reports due by end February 2028).
- 25 December 2026, after a two-panel review (Robert, 25 Dec: "Do a deep 2-panel review"): briefing now 22 pages. Corrected the grade (reserve 6.45 g/t, not an implied 12.5), Pallas Green, Conroy's trends, cobalt, the copper/CBAM note and who decides (Executive test from the 2024 Islandmagee ruling); added the Wheaton stream, a page on what the island digs and its growth areas, a page on which minerals cross the carbon border (Q1 2027 rates), a who-decides flow, and cross-links to Terra Firma, contaminated land and Focus on Quarrying. Six new infographics.
- 26 December 2026: new tool, Island Minerals Map (/tools/island-minerals-map.html), on Robert's choice: 19 mines, quarries, cement works, prospects, critical minerals areas and storage sites, North and South, each with minerals, status, CBAM status and links. Listed under Maps and trackers.

### v0.107.2 — 23 December 2026 (pull request, for Robert to merge): the rest of the site moved to HMRC's January to March 2027 CBAM rates (PATCH)

- HMRC's Q1 2027 UK CBAM rates (17 December 2026): iron and steel £10.33, aluminium £10.43, cement £9.36, fertiliser £1.55, hydrogen £9.85 per tCO2e. These replace October's illustrative rates (£9.69, £9.79, £8.78, £1.45, £9.24) wherever the site presents a rate as current.
- Recalculated on the new rates: CBAM Desk worked examples (coil £14,059, CAN £3.29/t), sample review (total about £17,350), UK CBAM Countdown, CBAM Exposure Tracker (headline card, comparison table, worked example, fertiliser row, callout, sources), NI Engineering and Fabrication dashboard (rate bars and CSV), NI Regulatory Horizon item H011 (JSON, CSV and HTML, by hand), Cost Watch reference values and note, Focus on Quarrying page, chart, stub and PDF (clinker £13.41/t), Iron and steel briefing post and both PDFs (plate about £30/t; worked example £9,114), Bolts, brackets and tanks (coil about £34/t; fixings £27 to £72), Focus on Agriculture December news line.
- Older dated pieces kept as published, with an "Update, 23 December 2026" note giving the new rates and adjusted headline figures: CBAM and CSRD for NI manufacturers (16 Oct), Focus on Agriculture November, Fertiliser (9 Nov), The carbon deal (21 Nov), Carbon borders as industrial policy (24 Nov).
- Sources pointing to HMRC's 16 October illustrative-rates page stay where they document October's figures.

### v0.107.1 — 23 December 2026 (pull request, for Robert to merge before 29 December): Focus on Construction moved to HMRC's January to March 2027 CBAM rates, and the "UK CBAM has started" slide and post for 1 January

- HMRC published the UK CBAM rates for 1 January to 31 March 2027 on 17 December (GOV.UK, "Rates for the Carbon Border Adjustment Mechanism (CBAM)"): iron and steel £10.33, aluminium £10.43, cement £9.36 per tCO2e. The 29 December issue used October's illustrative rates (£9.69, £9.79, £8.78).
- `blog/focus-on-construction-cbam-december-2026/`: every per-tonne figure, chart, table and the worked example recalculated. Headline figures now about £31 a tonne of rebar (was £29) and £66 a tonne of a steel structure (was £62); worked example about £14,200 (was £13,300). Timeline, captions and sources updated.
- Screen and print PDFs and `01-chart.png` rebuilt; stub post text and chart alt text updated.
- The scheduled LinkedIn and X posts for 29 December still say £29 and £62 and need editing separately.
- New home-page slide 2 from 1 January 2027 to 31 January 2027, "The carbon border has started", replacing the Republic-origin slide that ends at midnight on 31 December. No prices; the button follows the launch gates.
- New post `_posts/2027-01-01-uk-cbam-has-started.md` (00:30 on 1 January, live at the 01:00 build): what applies from 1 January, the January to March rates, what is still draft (EU-origin exemption; Republic-to-NI loads), four things to do in January. Status checked on GOV.UK 23 December 2026.

### v0.107.0 — 22 December 2026 (pull request, for Robert to merge): EU deforestation briefing and checker

*Robert, 21 December 2026 (WORK): "We need a briefing on and tool for the eu deforestation regulation".*

- New tool `/tools/eudr-checker.html` (logic and product list in `assets/js/eudr-checker.js`): product or code search across Annex I of Regulation (EU) 2023/1115 as amended to 18 September 2026, route, firm size, country risk and production date. Returns role, start date, enforcer, to-do list and a supplier request. Runs in the browser only.
- New post *Where did it grow? The EU deforestation rules and Northern Ireland*, with an 11-page briefing (screen and print PDFs) and a headline slide until 5 January 2027.
- Short links `/go/eudr/` and `/go/eudr-x/`, share image, tools grid card.
- `tools/esg-regime-tracker.html`: the EUDR row said "proposed"; it is now "phasing in", with current dates and a GOV.UK source.
- Not found as at 21 December 2026, and said so on the page: regulations setting NI penalties; any DAERA offer to file declarations for small producers. Check both when the page is next updated.

### v0.106.1 — 18 December 2026 (pull request, for Robert to merge): NI Consultations Monitor weekly refresh of 18 December (PATCH)

- `data/dashboards/ni-consultations/consultations.json`: 15 consultations rolled to closed – awaiting response by closing date (C011–C013, C384, C404, C411, C434, C436, C441, C444, C445, C450, C451, C457, C469); 476 in all. No consultations added, no responses recorded and no dates corrected: for the second week running the scheduled run could not open any web page (every fetch was refused), so nothing new could be verified.
- `_scripts/dashboards/consultations_build.py`: AS_AT set to 18 December 2026 and a CHANGES line added; page and CSV rebuilt (78 open, 21 closing in the next 14 days, 7 open with high relevance).

### v0.106.0 — 18 December 2026 (pull request, for Robert to merge before 08:00): The Friday Scramble, issue 1

*Robert, 18 December 2026 (WORK): "lets create something - the Friday Scamble - something i can put to them, a one pager on everythiung interesting not just carbon, phosphoris or cbam. bita contexted" · "one page on the website i can post the link, including new, fun and work" · "soft sell" · "infograph and icon heavy".*

- New page `/friday-scramble/` (`friday-scramble/index.md`): branded masthead; four-number stat strip; New (European Partnership Bill, UK–EU SPS agreement, hereditary peers, Bank Rate, EU Council presidency, ETA for residents of Ireland, youth scheme, UK CBAM); Work (this week's live posts and Learn pages); Public affairs (policy series, consultation responses, law reform, consultations monitor, Regulatory Horizon, EU law dashboard); Tools (Which EU rules apply, NI plastics and packaging dashboard, circular economy reality check); Fun (candle, Newgrange solstice, Young Explorer, word of the week, Ryder Cup, quiz); dated timeline; soft sell to the free first call. Every status claim dated and linked to its source. No prices.

### v0.105.0 — 17 December 2026 (pull request, for Robert to merge; publishes 21 December; first built 6 December as v0.84.0): element compendium, batch 3, Under pressure: the CBAM metals and hydrogen

*Robert, 6 December 2026 (WORK): "Start batch 3 now and in the pane let me have a colum to comment in to add scope or thoughts. Same style as other element briefigs with lots on infograms and visuals, with the chemiustry, physics and sources".*

- **New paper:** *Under Pressure: steel, aluminium, hydrogen and the carbon border* (`/blog/2026/12/under-pressure-steel-aluminium-hydrogen-and-the-carbon-border/`). Why metals sit in oxides and what it costs to get them out (Ellingham chart); steel routes and the chemistry floor; the aluminium smelter; titanium and chromium; crystals and passive films; hydrogen; supply; carbon footprints and how CBAM counts embedded emissions; UK and EU CBAM and Northern Ireland. Screen and print PDFs.
- **Six new element briefings, dated 21 December:** hydrogen, iron and steel, aluminium, chromium, titanium and molybdenum, in the batch 2 format (worked examples, demand, carbon footprint table, NI angle, rules as at 6 December 2026, safety, compounds, almanac). Screen and print PDFs.
- **Infographics** in `assets/learn/elements/`: periodic trends with batch 3 outlined (SVG and PNG), a simplified Ellingham diagram, steel routes, the Hall–Héroult cell, hydrogen carbon by route, iron's crystal phases, passive oxide films, carbon per kilogram, UK and EU CBAM side by side, supply concentration, and six atom cards.
- **Deep pages** for the six elements now link their briefings; **almanac** gains 27 terms (CBAM, embedded emissions, default values, Ellingham diagram, Kroll and Hall–Héroult processes, martensite and others).
- **Interactive periodic table:** batch 3 grouped as its own series; the lede names the new paper.
- **Short links:** `/go/hydrogen/`, `/go/iron/`, `/go/aluminium/`, `/go/chromium/`, `/go/titanium/`, `/go/molybdenum/`, `/go/under-pressure/`.

- **Re-checked 17 December 2026:** every regulatory statement dated 6 December. Changed: chromium(VI) restriction (ECHA delivered the RAC and SEAC opinion to the Commission on 8 December 2026); *Under Pressure* now notes the provisional EU deal of 1 December 2026 to extend CBAM to 417 downstream products from 2028 (not yet law). No change: UK CBAM (HMRC), UK–EU linking (still draft legislation), LCHS (version 4), EH40 (2020 edition), CLP (23rd ATP). Iron briefing now links to *Iron and steel: from ore to offcut* (same day). Titanium 35.7 kg CO2e/kg still flagged unverified.
### v0.104.3 — 17 December 2026 (pull request, for Robert to merge): Circular Economy Act now proposed

*Robert, 17 December 2026 (WORK): Go ahead on card x-elwatch-20261216-1, raised by the weekly element watch.*

- `guides/circular-economy.html` and `guides/e-waste.html` said the EU Circular Economy Act proposal was "expected 11 Nov 2026". The Commission adopted the package on 15 December 2026 (COM(2026) 1162, COM(2026) 1164, a new WEEE Regulation and an Extractive Waste amendment). The stat, the timeline entry, the e-waste rules row and both source lists now say so, and that it is a proposal, not law.

### v0.104.2 — 16 December 2026 (pull request, for Robert to merge): headline slides keep turning under the mouse

- The home-page headline slides no longer pause while the mouse pointer rests on them, which made them look stuck. The Pause button and keyboard focus still stop them, and they stay paused for visitors who set "reduce motion".

### v0.104.1 — 16 December 2026 (pull request, for Robert to merge): booking form sends to hello@

- The /book/ form now addresses its email (and the copy-and-paste fallback) to hello@robertjpark.co.uk, set by the new `booking_email` in `_config.yml`. hello@ reaches the robert@ mailbox, where a rule can file enquiries. Other contact details are unchanged.

### v0.104.0 — 16 December 2026 (merged 16 Dec): booking form

*Robert, 16 December 2026 (WORK): "Right, let's create a booking form then", after the whole-site review found no booking route.*

- New page **/book/**: "Book a free first call", with what the 30-minute call covers, and a short form (name, organisation, email, optional phone, topic, when suits, Teams/phone/in person, what's prompted it). `?topic=cbam` and similar preselect the topic.
- The site stays static and keeps its privacy promise: with `booking_form_action` empty in `_config.yml`, the form sends nothing itself. It writes the request into an email to robert@ in the visitor's own email app and shows the same text to copy if no app opens. Setting `booking_form_action` to a form service later posts the form there instead (update privacy.md first).
- "Book a free call" button added to the header (all pages), the home hero (replacing "Start a conversation"), Contact (top), CBAM Desk (top line and closing button, with the CBAM topic preselected), Services, Public sector, the Carbon Ready app page, the box at the foot of every post, and the Site index.
- privacy.md: the "no forms" line now explains what the booking form does.
- Free first call only: no price or priced product added; launch gates unchanged.

### v0.93.4 — 16 December 2026 (merged 00:05 on 16 Dec, as Robert chose on 15 Dec): insurance in place

*Robert, 15 December 2026 (WORK): "Note the insurance cover update the gates", with the Hiscox policy schedule PL-PSC10004119495/00.*

- **`pi_cover` switched on** in `_config.yml`. Hiscox Business Insurance for Robert J Park Consultancy: professional indemnity (sustainability and environmental) £2m in the aggregate, public and products liability £10m, legal protection £500k and crisis containment £25k, from 16 December 2026, continuing cover.
- **What changes on the site (16 December, at the overnight rebuild):** Robert, 15 December: *"We now need to fully update the website replacing the insurance holds with a statement insurance is in place."* Every hold that waited on insurance now says the insurance is in place, and the only remaining hold is anti-money-laundering supervision:
  - "Opening shortly" banners on Services and Public sector: "My professional indemnity and public liability insurance is in place. Paid work starts once my anti-money-laundering supervision is in place."
  - CBAM Desk booking note, the sample Readiness Review, Policy and law reform, Consultation responses, the two inline Services lines and Terms now name AML supervision only.
  - Terms has a new **Insurance** section saying professional indemnity and public liability insurance is held, with details given to clients when a contract is being agreed. Limits are deliberately not published: the Hiscox wording (Your obligations, 2.c) says not to reveal the amount of cover except when negotiating a contract, when required by law, or with Hiscox's consent.
  - Site footer on every page: "Professional indemnity and public liability insurance held."
  - Working with me names public liability as well as professional indemnity.
  - Site report reader (static page): the held wording in `_scripts/launch_gates_registry.json` and the page itself carry the same insurance-in-place line.
  - Still no price, quotation, tender or framework wording: all of that needs `aml_supervised`, which stays `false`.
- `LAUNCH-GATES.md` records the clearance and notes that tender portal registrations no longer wait for PI cover.

### v0.103.0 — 15 December 2026 (pull request, for Robert to merge): Science in season, five short briefings timed to Royal Institution talks

*Robert, 15 December 2026 (WORK): "create all of these into short, branded with the split circle posts and briefings for the website, for X, and for LinkedIn."*

- Five four-page PDF briefings (screen and print) in `assets/briefings/science-in-season/`, split-circle cover, built from `Work-files/science-in-season/build/build.py` in the project files: 01 Two Irish women who changed science (Lonsdale, Bell Burnell); 02 Bees, farms and the pollinator plan; 03 Space weather and the NI grid; 04 The metals that matter (platinum group metals); 05 Building small (molecular machines and Robert's sea-urchin calcite work).
- Five posts, future-dated so each goes live the week of its Ri event: Mon 11 Jan, Mon 18 Jan, Mon 15 Feb, Mon 8 Mar and Mon 26 Apr 2027, 07:30. No hero fields, so the home-page slides are unchanged.
- Social cards in `assets/social/science-in-season-0N-*.jpg`. Short links with UTM tags: `/go/women/`, `/go/bees/`, `/go/spaceweather/`, `/go/platinum/`, `/go/buildingsmall/`, each with an `-x` version.
- Each piece links to and credits the Royal Institution event and says it is not connected with the Ri. No Ri images.
### v0.102.0 — 15 December 2026 (pull request, for Robert to merge): deck fixes from two panels, single cards, a revolving deck on the home page, and the future technology of the week

*Robert, 15 December 2026 (WORK): "Get a couple of panels to run through them ... we've got a future technologies tool. And I wanted to showcase a few of those over the coming year in a schedule. So they just pop up ... we'll update that probably once a quarter ... make each card on this deck into a smaller single card, which then goes on either an X post or a LinkedIn, or indeed is on a revolving deck of cards on the front of the website."*

- **Panel fixes** (science panel 19 points; engineering and NI panel 27): 48 text edits and 3 score changes across the cards, then the deck page and all three PDFs rebuilt. Examples: IDDP-2 measured 426°C (not "nearly 600°C"); oxygen bubbles off in molten oxide electrolysis; TTEP UK&I (formerly EPUKI) owns Ballylumford and Kilroot, and Coolkeeragh is added; 7 Steel UK (formerly Celsa); Port Talbot EAF now late 2028 to early 2029; Cranfield's hydrogen Islander dropped; NI oil heating 63% (NISRA 2025/26); natural gas reached Belfast from 1996; fertiliser card now carries the "intends to exempt EU-origin goods" line. Reports in `Work-files/tech-deck/panels/`.
- **Single cards:** one page per card at `/deck/<card>/` (58 pages: the card, the back, sources, previous and next), each with its own 1200×627 share image in `assets/learn/deck/` so a LinkedIn or X link shows that card.
- **Home page:** a revolving deck between the free tools and "A different take on ESG". It deals a new card every 8 seconds, with Pause and "Deal another card" buttons; no motion for visitors who ask for reduced motion. Cards read from `_data/tech_deck_cards.json` and `assets/learn/technology-deck.json`.
- **Future technology of the week:** a small card slides into the corner of every page once a week, showing one item from the future technologies map with a link to its article (and its deck card where there is one). "Not now" folds it to a tab; × hides it until the next week. Schedule in `_data/futuretech_showcase.yml` (built by `Work-files/tech-deck/build/showcase.py`): 21 and 28 December, then 52 weeks of 2027, one item from each of the 13 sub-maps every quarter. Review dates: Q1 by 18 Dec, Q2 by 19 Mar, Q3 by 18 Jun, Q4 by 17 Sep. Privacy page lists its one local-storage key.

### v0.101.0 — 15 December 2026 (merged 15 Dec on Robert's "merge 210"): the technology deck

*Robert, 15 December 2026 (WORK): "We must do short articles about all of the future technology ... A bit like a deck of cards ... old tech that we're using now, the tech which is kind of like coming online now based on the old tech, future tech ... and then horizontal tech ... possibly a couple of jokers." Then: "Build as proposed, but also add in water and PFAS ... launch it on the 29th of December."*

- **New tool** `tools/technology-deck.html`: 58 cards. Fourteen jobs as ranks (Ace to King, plus a Knight for Clean water and PFAS), four suits as time (♠ In use, ♣ Arriving, ♦ Next, ♥ Horizon) and two jokers (fusion, solar geoengineering). Each card: hook, four scores, likely-online date, where it is now, when, who, what it means for NI, sources and a last-checked date (15 December 2026). Filter by suit or job; every card has its own link (e.g. `#steel-next`).
- Built by `Work-files/tech-deck/build/build.py` from one Python file per rank (`cards/*.py`); sources from the matching future technologies map article are added automatically. Re-run after editing a card. `pdf.py` builds the PDFs.
- **PDFs** in `assets/learn/`: `technology-deck.pdf` (branded booklet, 31 pp, timeline and score chart per job), `technology-deck-booklet-print.pdf` (light print version) and `technology-deck-print.pdf` (print-and-cut cards, 63 × 88 mm, nine to a sheet, with two simple games).
- **Links both ways:** the future technologies map now opens an item from `#item-N` and shows "In the technology deck" on articles with a card; element deep dives show the deck ranks that link to them (`_data/tech_deck.yml`, generated, read by `_layouts/page.html`).
- Listed on /tools/ (thumbnail `assets/tools/technology-deck.jpg`) and on /learn/ under Future technologies. Short links `/go/deck` (LinkedIn) and `/go/deck-x` (X) with their own card tags; share image `assets/learn/technology-deck.png`.
- Launch: Tue 29 December 2026, posts at 16:00 (Focus On Construction posts at 10:30 that day); then one job a week on Tuesdays to 6 April 2027.

### v0.100.0 — 15 December 2026 (pull request, for Robert to merge): "The business case for…" series and its 00 listing post

*Robert, 15 December 2026 (WORK): "Let's launch the business case for series… every 2 weeks from now until the end of June."*

- New post `_posts/2026-12-18-the-business-case-for-asking-a-better-question.md` (00), dated Fri 18 Dec 2026 08:00, category `business-case`, hero slide to 8 Jan 2027 08:00.
- New series page `/business-case/` reading `_data/business_case.yml` (00 to 13, Fridays 8 Jan to 25 Jun 2027). A piece shows as "coming" until a post with the matching `series_no` is live. Move a piece by editing the YAML.
- Short links `/go/business-case/` (LinkedIn) and `/go/business-case-x/` (X), with UTM tags.
- Site index lists the series and labels its posts.
- `deploy.yml`: Friday deploys at 07:02 and 08:02 UTC, so an 08:00 UK post goes live at 08:02 in both GMT and BST. Summer posts should carry `+0100` in their date.

### v0.99.3 — 15 December 2026 (merged 15 Dec on Robert's "merge 209"): Saints or Sinners, issue 1: Brazil

*Robert, 15 December 2026 (WORK): "Saints or Sinners, the Brazil plot. Let's go with that one, with an Argentina section ... So let's flick that one open."*

- New post `_posts/2026-12-23-saints-or-sinners-brazil-and-the-soya-that-isnt.md`, dated 23 December 07:30, with hero fields to 6 January. Four chains (value, politics, regulation, environment), the NI end from HMRC 2025 trade data, an Argentina section (feed, and a nil result for fertiliser), a split verdict and what to do. Secondary sources and open customs questions are flagged in the text.
- Briefing PDFs (10 pages, screen and print) in `assets/briefings/`; two diagrams in `assets/briefings/saints-or-sinners/`.
- Short links `/go/brazil/` (LinkedIn) and `/go/brazil-x/` (X) with a social card `assets/social/saints-or-sinners-brazil.jpg`.

### v0.99.2 — 15 December 2026 (merged 15 Dec 20:34 on Robert's yes): news piece on NI's fourth carbon budget; "The Act that outran its plan" updated

*Robert, 15 December 2026 (WORK): "we'll do a news article, as it were, for the carbon budget for Northern Ireland as well, and how that compares to previous ones, and when this carbon budget starts and ends, and how it's going to be reported, targeted, and amended as we go forward."*

- New post, dated 16 December 12:00 (brought forward to 15 December 20:40 in v0.99.3, so the X post can go out tonight; Robert chose this on 15 December): "Northern Ireland's fourth carbon budget: what was set, and what happens next". SR 2026/202 (77%, made 24 November 2026) against budgets one to three; start and end dates; the Act's reporting checks (ss.38, 39, 40, 43, 44, read on legislation.gov.uk); carrying between budgets (s.28) and amendment (s.54); consultation results (DAERA, 9 February 2026). No hero fields, so the headline slides are unchanged.
- "The Act that outran its plan": dated update line; the fourth budget is now shown as set (late) in the summary, the then-and-now table, the who-decides table and recommendation 2; description and `last_modified_at` updated.
- Learn, "What is a carbon budget?": links to the new post.
- Flow diagram "From the carbon budget to you" (`assets/learn/ni-budget-to-you.svg`, drawn by `batch_f_budgets_trading.py`) beside the post's "What it means for you" section (Robert, 15 Dec 20:30: "a bit of a flow diagram that ... runs alongside what it means for you").

### v0.99.1 — 15 December 2026: policy series page catches up; two carbon pieces refreshed

*Robert, 15 December 2026 (WORK): "Make recommendations on the missed two policy series", then "Both: PR and Brazil pilot".*

- `policy-series.md`: the description, lead, fallback line and theme paragraph still said "fifteen published, two more to follow shortly". Both held pieces (Irish Sea carbon bill; Carbon borders as industrial policy) went live on 24 November. Now: eighteen pieces, all live, seven themes (adds population and the economy for "Fewer births, longer lives", 10 December). "What is coming" renamed "The themes".
- "Carbon borders as industrial policy": `last_modified_at` 15 December; HMRC's draft legislation of 23 November (page updated 9 December) added: exemption intended for EU, EEA and Swiss-origin goods imported from 1 January 2027, outside the £50,000 threshold, Royal Assent expected after 1 January so retrospective once enacted, may change. Still "intends to"; no "exempt" as settled. UK CBAM row: quarterly rates published from 1 January 2027; the first not yet out (GOV.UK rates page, updated 9 December). "Not yet concluded or in force" corrected to "not yet signed or in force". Two GOV.UK sources added. Party rows not rechecked; still dated 11 November, and the piece now says so.
- "The Irish Sea carbon bill": `last_modified_at` 15 December; a "Read alongside" line links the NI ports discussion paper (live 16 December 06:30; the link resolves from then).

### v0.94.0 — 15 December 2026 (merged on Robert's yes, 15 Dec 20:12): Learn explainers on carbon budgets and carbon trading

*Robert, 15 December 2026 (WORK): "We need a new paper in learn about what a carbon budget is! Critically it's missing!" and "And carbon trading".*

- New explainer `/learn/what-is-a-carbon-budget/` (Carbon basics, order 22): the global 1.5 °C budget (about 130 GtCO₂ from 1 January 2026, IGCC 2025), the UK's seven budgets (seventh set at 535 MtCO₂e by SI 2026/695, 25 June 2026), NI's four (fourth set at 77% by SR 2026/202, made 24 November 2026), how budgets are set and tested, NI's position against the first budget, three sector examples.
- New explainer `/learn/what-is-carbon-trading/` (Claims, credits and markets, order 23): cap and trade, UK ETS and EU ETS side by side, NI under the Windsor Framework (EU ETS for electricity only), linking from 2028 on the DESNZ explainer's terms, voluntary credits against allowances, three sector examples.
- Eight new diagrams in `assets/learn/`, drawn by `_scripts/learn/batch_f_budgets_trading.py`.
- `learn.md` description now names carbon budgets and carbon trading.
- Not changed, needs a follow-up: "The Act that outran its plan" (9 November, updated 16 November) still says the fourth NI carbon budget has not been set. It was made on 24 November 2026 (SR 2026/202).

### v0.99.0 — 15 December 2026 (pull request, for Robert to merge before 07:00 on 17 December): Terra Firma 03 to 05 and Young Explorer packs expanded after Robert's review

*Robert, 15 December 2026 (WORK): make them all lose the massive split circle on the front page; make sure the Young Explorer packs have a printable PDF; get a panel to review each issue and add life cycles, pollution, clean-up, radar, watercourse ownership, penalties, Larne Lough and its mills, abstraction, watercress, Christmas tree species, Ballyboley, woods and hedges, hedge law, adverse possession, invasive species, clippings, hedge laying, wildlife, berries, hedgehogs and gorse fires.*

- All 12 PDFs rebuilt (screen and print): the large split circle is gone from the covers (small logo kept; the mark stays on the back page). Print copies use outline-only figures with no dark fills.
- Terra Firma 03 What Lies Beneath (25 pp): life of a contaminated site, typical pollution and waste crime figures, how contaminants behave underground, the investigation toolkit, radar and geophysics, remediation methods, links to watercourses.
- Terra Firma 04 Burns, Sheughs and Rivers (21 pp): who owns a watercourse, temporary watercourses, penalties and recent cases, abstraction, growing watercress, Larne Lough and its burns, the old mills of the Larne area.
- Terra Firma 05 Woods, Hedges and the Christmas Tree (23 pp): Christmas tree species and Ballyboley, feeding old trees to animals, holly and ivy, woods and their uses, planting a hedge (fuchsia's origin), hedge law and adverse possession (general information, see a solicitor), cutting and clippings, hedge laying, wildlife and rewilding, the DAERA invasive species consultation (closes noon 14 January 2027), gorse and wildfire.
- Young Explorer packs: 13, 13 and 14 activities (was 10 each), new safety notes and "Did you know?" items.
- 30 new infographics (95 across the six documents), in `assets/terra-firma/2026-12/`.
- Panel points that could not be checked against a source were cut or softened; open items are listed in each briefing's "Known limits".

### v0.98.1 — 15 December 2026 (pull request, for Robert to merge): postcards as the share images for Focus on 9 to 11

*Robert, 15 December 2026 (WORK): "You could also put those on the blog page itself. So then X grabs the image as a thumbnail."*

- The three Focus on blog pages and their six /go/ short links now carry the 1200×627 QR postcard as `og:image` and `twitter:image`, so X and LinkedIn show the postcard as the link card. The /go/ pages had no card tags before, so X would have shown a bare link.
- The three blog posts show the tall postcard above "Related tools and Learn pages", and their `image:` is now the postcard.
- Builder (`common.py`) gained a `share=` image for the card, kept separate from the chart.

### v0.98.0 — 15 December 2026 (merged on Robert's yes, 15 Dec 19:02): Focus on issues 9 to 11 (Plastics, Timber, Construction CBAM), re-dated

*Robert, 15 December 2026 (WORK): "Build focus on plastics, construction and timber."*

- **Re-dated** (the 15, 17 and 22 December slots slipped): Plastics, Rubber & Packaging **Fri 18 Dec**; Timber, Furniture & Forestry short note **Wed 23 Dec** (a week before the EUDR starts on 30 Dec); Construction & Building: CBAM on construction products **Tue 29 Dec** (after HMRC's Q1 2027 rates, due by 31 Dec). All posts 07:00 UTC. `_data/focus_on.yml` updated with dates and links; the Quarrying page's "follows on 17 December" now says 29 December (its PDF still says 17 December).
- **Issue 9, Plastics, Rubber & Packaging:** stub post, full page `blog/focus-on-plastics-rubber-packaging-december-2026/`, 6-page PDF (screen and print-ready) and chart in `assets/focus-on-plastics/2026-12/`. PackUK 2026–27 modulated EPR fees (25 Nov 2026), Plastic Packaging Tax and the April 2027 mass-balance and pre-consumer changes, the EU PPWR in NI (from 12 Aug 2026), DRS from 1 Oct 2027.
- **New dashboard:** `tools/dashboards/ni-plastics-packaging.html` with an EPR and Plastic Packaging Tax calculator; card in `_data/dashboards.yml`; thumb `assets/dashboards/ni-plastics-packaging.jpg`.
- **Issue 10, Timber, Furniture & Forestry (short note):** EUDR in NI from 30 Dec 2026 (GOV.UK, 11 Nov 2026), operator, downstream and trader roles after Regulation (EU) 2025/2650, GB-to-NI movements, OPSS as competent authority, Defra's GB consultation. 5-page PDF (screen and print-ready) in `assets/focus-on-timber/2026-12/`. No dashboard (full issue in 2027).
- **Issue 11, Construction & Building: CBAM on construction products:** HMRC default values for rebar, sections, structures, bolts, aluminium windows and cement, times the illustrative rates; NISRA QCE01 (Q2 2026), QEJOBS01 (Sept 2026) and NIETS03 purchases. 5-page PDF (screen and print-ready) in `assets/focus-on-construction/2026-12/`. Links the existing construction dashboard.
- **Infographics added 15 Dec (Robert: "lots and lots of infographics"):** packaging chain, NI v GB rules, worked-cost bars and a PPT test (Plastics); scope tiles, operator test, four routes and due diligence contents (Timber); charge chain, worked example, CBAM import test and supplier questions (Construction). Print-ready PDFs have no solid dark blocks; the split-circle mark is in every page footer.
- **Expanded on Robert's first read (15 Dec):** Plastics, now 14 pages: Plastic Packaging Tax history, receipts (£283m to £250m) and behaviour change (HMRC evaluation, 28 Oct 2026), and that it is not ring-fenced; what RAM is; the seven plastics codes; composite packs (cans, tubes, pumps, pouches); medical items; PFAS explained; rubber history, chemistry, recycling and sources (ONS trade data; Ukraine is not a source); the Windsor Framework both ways. Timber, now a full 9-page issue: types of timber, timber in homes, electricity poles and creosote (NI and GB rules differ), home-grown v imported (Canada), CBAM (timber not covered), recycling grades, the Sitka life cycle. Construction, now 9 pages: a CBAM table item by item from screws to piling rigs (HMRC scope list, 30 Sep 2026), rebar, frames and windows, the Ireland share of imports, 1976 v 2026. Each has a Christmas-table box. Fixes from two expert panels applied.
- **Publishing round (Robert, 15 Dec, 19:02: "we're good to publish each one of them"):** Timber life cycle adds the NI replanting duty (Forestry Act (NI) 2010 ss. 15, 18, 22, 24) and how EPDs count timber carbon (EN 15804 modules); Plastics puts our healthcare-waste question to the BSO in the paper; each stub post gains a "Related tools and Learn pages" list; Timber PDF now 10 pages.
- **Postcards:** `assets/postcards/focus-on-{plastics,timber,construction}-2026-12-*` (1080×1350 and 1200×627) with the brand QR code to `/go/<issue>-x/`. Photos: Adobe Stock (licensed), Robert's own young tree, and Gérard Griffay on Unsplash.
- **Short links:** `/go/plastics/`, `/go/plastics-x/`, `/go/timber/`, `/go/timber-x/`, `/go/construction-cbam/`, `/go/construction-cbam-x/` (UTM-tagged for LinkedIn and X).
- No hero fields: none of the three posts takes a home-page slide, so the existing slides (glass, steel, trees) are not displaced.
- The full pages under `blog/` are static and go live when merged, as with earlier issues; the stub posts appear on their dates.
- **Before 29 Dec:** if HMRC has published the Q1 2027 CBAM rates, update the Construction figures (they use the 16 Oct illustrative rates and say so).
### v0.97.0 — 15 December 2026 (pull request, for Robert to merge): Cost Watch dashboard, phase 1 (electricity, gas, carbon, currency)

*Robert, 15 December 2026 (WORK): "We need to build an electricity price dashboard … help customers negotiate or renew contracts"; on the feasibility note: "One hub page", "Automatic", forward curve "Yes" (priced separately).*

- New dashboard `tools/dashboards/cost-watch.html`, listed on /dashboards/: SEM day-ahead price for NI (monthly since October 2018, daily for 90 days), a renewal check showing where the last 30 days sit in the three-year range, GB gas System Average Price, EU ETS auction clearing prices, HMRC's illustrative UK CBAM rates, and the pound against the euro and dollar.
- Data: `_scripts/costwatch/fetch_costwatch.py` writes `data/costwatch/costwatch.json` from SEMO (day-ahead result files), Ember (SEM history before December 2025, CC BY 4.0), ONS (gas SAP, OGL), EEX (EUA auctions) and the Bank of England (XUDLERS, XUDLUSS). Hand-kept values (CBAM rates, NI CfD status) are in `data/costwatch/reference.json`.
- Refresh: the nightly deploy fetches the figures into the build, like Climate now. **No commits are added**: each night starts from the live copy, so history builds up on the site. A failed source keeps its last values and is marked stale. The PR check tries the feeds but never fails on them.
- Not included yet: forward prices (paid feeds only), daily UK ETS prices (ICE terms), NI retail prices by business size (Utility Regulator, twice yearly). Water, waste, materials, travel, freight and post follow in phases 2 and 3.
- "Why is the price where it is?" panel (Robert, 15 Dec: "mention about why the price is high … note that Northern Ireland's under EU ETS"): last 30 days against a year ago for SEM, GB gas, EU carbon and the pound; a rough gas-plant running cost; NI generators in the EU ETS under the Windsor Framework, every other NI installation in the UK ETS (DAERA, checked 15 Dec 2026).
- No prices for advice, no supplier or FX referral links; the page offers the free first call only.

### v0.95.0 — 15 December 2026: Terra Firma 03, 04 and 05 with Young Explorer packs

*Robert, 15 December 2026 (WORK): "Build terra firma issues 03 and 04. Build issue 05. Build all slipped young explorer 03, 04, 05 with them."*

- **Terra Firma 03, What Lies Beneath** (post dated Thu 17 Dec 07:00): contaminated land, Mobuoy, the never-commenced Part III, who pays, LCRM and remediation, buying and building, PFAS, oil tanks, radon and groundwater, six questions for DAERA. Text from the panel-reviewed draft of 4–5 December; Part III status and DAERA's project page re-read 15 December. Fifteen infographics.
- **Terra Firma 04, Burns, Sheughs and Rivers** (Fri 18 Dec 07:00): designated and undesignated watercourses, Schedule 6 consent, flooding (45,000 properties at risk; autumn 2023 floods), river status 2024, pollution incidents 2025, Lough Neagh, sewage and septic tanks, building near water, six questions for DfI and DAERA. Sixteen infographics.
- **Terra Firma 05, Woods, Hedges and the Christmas Tree** (Sat 19 Dec 07:00): real versus artificial tree carbon (Carbon Trust via BCTGA, labelled secondary), woodland cover and targets, hedges and the NI and Republic rules, ash dieback, deer, holly and ivy, six questions for DAERA. Points forward to *Roots and branches* (22 Dec). Fifteen infographics.
- **Young Explorer 03, 04 and 05**: ten boxed activities each, safety notes, curriculum links, words to know, questions. Pages go live on merge but are listed on /young-explorer/ only from each issue's date (the pack list now checks the date).
- **Young Explorer infographics**: 8, 7 and 10 diagrams inside the activity boxes (filter bottle, culvert, bug hunt, roof rain sum, tree height, rings, hedge age and more).
- **PDFs** (Robert, 15 Dec: "branded with a split circle … print-ready copy, no big dark features … lots and lots of infographics"): screen and print versions of all six in `assets/terra-firma/`, each with a split-circle back page. Print versions use separate outline-only figures with no solid dark areas; share cards in `assets/creatives/` and `_data/creatives.yml`.
- **Schedule**: `_data/terra_firma.yml` re-dated (03 from 9 to 17 Dec, 04 from 14 to 18 Dec, 05 from 18 to 19 Dec) and marked published with links; each shows under "Coming up" until its date.
- **Short links**: /go/beneath/, /go/burns/, /go/xmastree/ (LinkedIn) and -x versions for X.
- No hero slides added. No prices. Contact line uses the free first call only.

### v0.93.5 — 15 December 2026 (merged 17 December on Robert's yes): CBAM Desk carries HMRC's 3 December answers

*Robert, 14 December 2026 (WORK): yes to the CBAM Desk update from HMRC's CBAM policy team reply of 3 December 2026 (Master List card x-hmrc-cbam-reply-20261203).*

- **CBAM Desk, "Bring CBAM goods into NI from Ireland or the EU?"** Replaced "I asked HMRC ... and will publish the answer here" with HMRC's four answers, each dated: no section 144(10) regulations excluding Union goods entering NI; the importer under section 146(4) depends on the circumstances; the £50,000 value follows regulation 3 of the CBAM (Administrative Provisions) Regulations 2026, not automatically the customs value; NI to GB under section 144(6) is imported on entry to GB. Keeps the customs-question wording and "intends to exempt", not "exempt". `rules_checked` moved to 14 December 2026.
### v0.93.3 — 10 December 2026 (merged 15 December on Robert's yes): native trees briefing, panel fixes and new pages

*Robert, 10 December 2026 (WORK): "hard review from panels"; "heather, bracken, ferns, gorse etc?"; "Adding a section, how are these used in industry?"*

- Replaced both PDFs (now 33 pages). Three-reviewer panel fixes: only NI has the lowest woodland cover in these islands (England 10% is below the Republic's 11.6%); hedge-law table corrected (Republic GAEC 8 and EIA screening; NI cutting ban is a farm-scheme rule, not statute; England and Wales Hedgerows Regulations described accurately); Japanese knotweed on NI Schedule 9 since 1985; Republic rhododendron listing (S.I. 477/2011); carbon-budget sums (54%, 1,199 ha); Balcas figure is group-wide; "five deer species" reduced to three established; strawberry tree at Lough Gill; black poplar seed from female trees; internal workflow notes removed; ask wording ("asks 4 and 5 need legislation").
- Settled: the EU Nature Restoration Regulation does not apply in NI (not in Windsor Framework Annex 2).
- New pages: heather, bracken, gorse and ferns (with a "garden or wild" note on rhododendron); what these plants are used for in farming, manufacturing and energy.
- Post text: "lowest in these islands" now applies to NI only; hurley import share and NRP date wording aligned with the PDF; page count 33.
- The scheduled LinkedIn post (22 December) repeats "the lowest in these islands" for both; it needs replacing before it goes out.

### v0.93.2 — 14 December 2026 (pull request, for Robert to merge): weekly review panel fixes

*Robert, 14 December 2026 (WORK): "build the fixes", on the 14 December review panel (pane https://claude.ai/artifact/GwrcYnm2uKpBxuUDFzDm1F; Master List card x-website-panel-20261214). The niobium EU CBAM line was already fixed in v0.93.1.*

- **Republic-to-NI loads as a customs question.** Dropped "on my reading … they do" and similar wording; each page now says whether a load from Ireland or the EU into NI is a UK CBAM import is a customs question HMRC has not yet answered (Finance Act 2026 s.144(5)(a)), and to take customs advice: home page, CBAM and CSRD post (update box and import line), 2027 CBAM horizon (In brief, UK CBAM line, cases 1, 2 and 6), carbon deal post, Bolts and brackets, sample review (text, table, registration line), embodied v embedded, Construction post, Countdown (also fixes a comma splice), Exposure Tracker (short version and table row), save-local-agriculture ("outside the EU" removed), CBAM Desk (caveat first).
- **Carbon price relief.** Bolts and brackets now matches the 2027 horizon: relief for EU CBAM paid is not settled under SI 2026/809.
- **Launch gates.** "Opening shortly" note at the top of Services and Public sector; the sample review's full-review link and the CBAM Desk's "quoted in writing, holds 90 days" line now depend on both switches; the Site report reader's land-work call to action offers the free first call (registry entry added); the footer shows "All prices exclude VAT" only once both switches are true (VAT number unchanged). LAUNCH-GATES.md updated.
- **Figures and dates.** Public investment on the drains post and public realm dashboard: the OBR March 2020 figures are now labelled as net fixed capital formation, with the wider PSNI figures (about 8% in the 1960s, about 2.1% since 2010-11, about 2.5% in 2023-24; OBR, August 2024). Fracking Repeal Bill Final Stage completed 30 November 2026 (Assembly bill page, read 14 December). ESOS phase 4 post: net zero element postponed to Phase 5, matching the 2 November post. Catholic dashboard emissions note now says tonnes; the Catholic post no longer says most NI manufacturers out-emit the Vatican. Public sector: "four more to follow" removed.

### v0.93.0 — 12 December 2026 (pull request, for Robert to merge): Learn explainer on the chemistry of a candle, timed for the Ri's show on 19 December

*Robert, 12 December 2026 (WORK): "Must curate a theme to coincide with the RI in our series of briefing or learn."*

- **New Learn explainer:** `_learn/chemistry-of-a-candle.md`, at /learn/chemistry-of-a-candle/ (theme Carbon basics, order 21). Faraday's flame, soot, paraffin versus soy and beeswax, about 3 kg of CO₂ per kg of wax, fossil versus biogenic carbon, product rules in NI, three examples, common mistakes and sources (checked 12 Dec 2026).
- **Royal Institution:** a dated box links to and credits the Ri's *Chemistry of a candle* (Sat 19 Dec 2026) and *O Chemis-tree* (Mon 21 Dec). No Ri images; no implied partnership.
- **Three diagrams** in `assets/learn/`: `candle-flame.svg`, `candle-two-carbons.svg`, `candle-co2-per-candle.svg`, drawn by `_scripts/learn/batch_e_candle.py`.
- Learn pages have no publish date, so the explainer goes live when this is merged. Aim: merge by Fri 18 Dec, with the LinkedIn and X posts that day.

### v0.92.2 — 11 December 2026 (pull request, for Robert to merge): NI Consultations Monitor weekly refresh of 11 December (PATCH)

- `data/dashboards/ni-consultations/consultations.json`: 12 consultations rolled to closed – awaiting response by closing date (C014–C017, C343, C389, C400, C405, C416, C424, C430, C452); 476 in all. No consultations added, no responses recorded and no dates corrected: this week's scheduled run could not open any web page (every fetch was refused), so nothing new could be verified.
- `_scripts/dashboards/consultations_build.py`: AS_AT set to 11 December 2026 and a CHANGES line added; page and CSV rebuilt (93 open, 29 closing in the next 14 days, 12 open with high relevance).

### v0.92.1 — 11 December 2026 (pull request, for Robert to merge): fix the Focus on Agriculture (December) blog listing

*Robert, 11 December 2026 (WORK): "There's an error on the blog page for focus on agriculture fix it."*

- **Blog listing showed CSS code.** `_posts/2026-12-10-focus-on-agriculture-december-2026.html` is a full HTML page (`layout: null`). Jekyll's automatic excerpt stopped inside its `<style>` block, so `/blog/` showed "@font-face{font-family:'Fraunces'…" as the summary. Added an `excerpt:` line (same text as `description:`). Same fix on `_posts/2026-12-15-terra-firma-supplement-digestate-and-the-soil.html`, which would have done the same on 15 December. Rule for any future `layout: null` post: give it an `excerpt:`.
- **Hub-and-spoke diagram.** The label "→ fertiliser products out of the catchment" ran over the dashed line and touched the Food-waste plant box; now on two lines clear of both. Web page only; the PDFs are unchanged.

### v0.92.0 — 10 December 2026 (merged 10 December 22:30 on Robert's yes): native trees briefing, post scheduled for 22 December

*Robert, 10 December 2026 (WORK): "So let's get this paper ready to publish."*

- New post `_posts/2026-12-22-roots-and-branches-the-islands-native-trees.md`, dated Tuesday 22 December 2026 06:30, so the morning build publishes it before the LinkedIn post (10:30) and X post (10:35). Policy and public relations series; all-island.
- PDF briefing (31 pages) in screen and print versions: `assets/briefings/roots-and-branches-native-trees-2026-12.pdf` and `-print.pdf`. Five infographics in `assets/briefings/trees/`; social card `assets/social/native-trees.jpg` (Robert's own photo of an east Antrim hedge, already on the site in the briefing).
- Short links `/go/trees/` (LinkedIn) and `/go/trees-x/` (X), with UTM tags; live on merge so preview cards work before the post goes live.
- Hero fields: slide from 22 Dec 06:30 until 5 Jan 2027 07:30. Under the two-newest rule, steel (21 Dec) and trees (22 Dec) hold the two post slides from 22 Dec; Glass after plastic drops off that day. Not tagged CBAM, so no price button; no prices; launch gates unchanged.
- Statuses checked 10 December 2026. One open point flagged in the PDF: whether the EU Nature Restoration Regulation applies in NI.

### v0.91.0 — 10 December 2026 (merged on Robert's yes: "post both and schedulke", WORK, 10 December 2026 22:01): Northern Ireland's ports discussion paper, post scheduled for 16 December

*Robert, 10 December 2026 (WORK): "schedule both after being made ready to post with blogs and posts on Linkedin and X".*

- New post `_posts/2026-12-16-northern-irelands-ports-trade-carbon-people-and-place.md`, dated 16 Dec 06:30 so the morning build publishes it before the LinkedIn post (10:30) and X post (10:35).
- PDF briefing (25 pages) in screen and print versions: `assets/briefings/ni-ports-2026-12.pdf` and `-print.pdf`. Figures in `assets/ports/2026-12/`; social card `assets/social/ni-ports.jpg`.
- Short links `/go/ports/` (LinkedIn) and `/go/ports-x/` (X), with UTM tags.
- Hero fields: slide from 16 Dec 06:30 until 30 Dec 07:30. Under the two-newest rule it takes the Opposites Attract slide's place from 16 Dec; Glass after plastic (17 Dec) and steel (21 Dec, PR 183) follow as planned. Not tagged CBAM, so no price button; launch gates unchanged.
- Numbered v0.91.0: the fertility paper is v0.89.0 and steel (PR 183) is v0.90.0 and v0.90.1. Backup before merge: website-backups/robertjpark-site-backup-2026-12-10-pre184.bundle.

### v0.90.0 — 10 December 2026 (merged on Robert's yes, 10 December 22:01): Iron and steel briefing, post scheduled for 21 December

*Robert, 10 December 2026 (WORK): "schedule both after being made ready to post with blogs and posts on Linkedin and X".*

- **Post** `_posts/2026-12-21-iron-and-steel-from-ore-to-offcut.md`, dated Monday 21 December 2026 06:30 (live at the first site build after that), with hero fields to 4 January 2027. Five infographics in `assets/briefings/steel/`, social card `assets/social/iron-and-steel.jpg` (photo: Gérard Griffay, Unsplash, already used on the site).
- **PDFs** `assets/briefings/iron-and-steel-from-ore-to-offcut-2026-12.pdf` (22 pages, screen) and `-print.pdf`. Statuses checked 10 December 2026; panel review (five lenses, 30 findings) applied.
- **Short links** `/go/steel/` (LinkedIn) and `/go/steel-x/` (X): live on merge so the social preview cards work before the post goes live; they redirect to the post with UTM tags.
- No prices; free first call only (launch gates not cleared).

### v0.90.1 — 10 December 2026 (merged on Robert's yes): commodity code fix, hot-rolled coil

*Robert, 10 December 2026 (WORK): "yes fix it".*

- **Bolts, brackets and tanks (1 December post).** CN 7208 10 00 is hot-rolled coil *with patterns in relief* (chequer coil), not plain coil. The "What it costs" example now uses plain hot-rolled coil, not pickled, 4.75 to 10 mm (CN 7208 37 00): HMRC default 3.314 tCO2e/t, about £32 a tonne at the illustrative £9.69 (was 2.722 and £26). Range for other hot-rolled coil codes added (2.649 to 3.778). Dated correction note added at the foot. Source: HMRC iron and steel default values (published 16 October 2026, updated 19 November 2026).
- **CBAM Exposure Tracker.** The worked example keeps its figures, but now names the product correctly as patterned (chequer) hot-rolled coil and gives the range for plain coil codes.

### v0.89.0 — 10 December 2026 (pull request, for Robert to merge): policy series paper on fertility and population

*Robert, 10 December 2026 (WORK): "4. yes" (prepare the fertility paper as a policy series pull request).*

- **New paper:** `guides/fewer-births-longer-lives.html`, a self-contained page: fertility, mortality and disease from 1750, UN WPP 2024 projections to 2100 (downloaded 10 December 2026) and an illustrative extension to 2150; pensions and migration (OBR July 2026, COR June 2026, German pension report November 2025); the shift of population to Africa; East Asia; the young economies, AI and climate; gold, money and space; ESG reading; Northern Ireland and Ireland; a 34-row tracker. Uses the self-hosted brand fonts and logo. Not run through `tools_brand.py`, which would swap Fraunces in the masthead.
- **New policy series post** dated 11 December 2026 12:00, new theme "Population and the economy", linking to the paper. No hero fields, so the home-page slides are unchanged.
- **Site index:** paper listed under Guides in `_data/static_pages.yml`.
- The Policy series page intro still counts seventeen pieces in six themes; not changed here.

### v0.88.0 — 9 December 2026 (pull request, for Robert to merge): reviewer-panel fixes

*Robert, 9 December 2026 (WORK): "yes buiuld them" (the fixes from the 30 November and 7 December reviewer panels).*

- **CBAM wording.** Every page that described the EU-origin carve-out now says the UK *intends to* exempt goods of EU, EEA and Swiss origin from 1 January 2027 (HMRC draft legislation, 23 November 2026) and that it is not law yet. Whether a load from the Republic into NI is a UK CBAM import is put as a customs question, not stated as fact. Pages: home slide 2, CBAM Desk, Services, CBAM Exposure Tracker, UK CBAM countdown, NI Food and Drink dashboard, the embodied vs embedded carbon Learn page and seven posts.
- **Regulatory Horizon, product liability (H005).** Status moved from confirmed to expected and the wording now says no NI implementing regulations were found on legislation.gov.uk (checked 28 November 2026). JSON, CSV and page edited by hand (tile now 49 in force or confirmed; December 2026 bar 3 firm, 5 soft).
- **Launch gates.** Tender, framework and quotation wording now needs both `pi_cover` and `aml_supervised`. The "priced per job" lines on Services, the paid public affairs line on Policy and law reform, the response-drafting offer on Consultation responses and the quotation line on Terms are gated the same way, with a free-first-call line until both clear. LAUNCH-GATES.md updated. CBAM Desk description, lead and section heading no longer say "fixed-price" while booking is closed (the #fixed-price-services anchor is kept).
- **Dates.** NI Assembly and council elections corrected to Thursday 6 May 2027 (ESG regime tracker, joined-up wheel). Biomethane business case response marked closed (3 December). ESOS post marks the 5 December 2026 progress update as passed. Sausage trade dashboard: SPS agreement concluded, aimed at 1 March 2028, not law yet.

### v0.87.1 — 9 December 2026 (pull request, for Robert to merge): headline slides for 10 to 31 December

*Robert, 9 December 2026 (WORK): "we need to bring the website up to date and its pull requests and any work concluding."*

- The Irish Sea slide expires on 11 December 07:30 and no later post carried a hero title, so the home page would have dropped to four slides. Hero fields added to three dated posts already on `main`; each slide appears only once its post is live:
  - **Focus on Agriculture, December** (from 10 Dec 07:00, until the biomethane consultation closes, 15 Dec 17:00).
  - **Opposites Attract** (from 14 Dec 06:30, until 28 Dec 07:30).
  - **Glass after plastic** (from 17 Dec 06:30, until 31 Dec 07:30).
- With the two-newest rule this keeps five slides every day from 10 to 31 December. None is tagged CBAM, so no price button; launch gates unchanged.

### v0.87.0 — 9 December 2026 (merged on Robert's yes): Glass after plastic briefing, glass tools, post scheduled for 17 December

*Robert, 9 December 2026 00:43 (WORK): "I'm happy with Glass now. So we can go ahead and do the pull request, do the LinkedIn, do the website, and do the X posts." Posts go out on Thursday 17 December at 08:00.*

*Robert, 9 December 2026 00:08 (WORK): "I'm happy for this to be scheduled both on LinkedIn, the website with a blog piece, and an announcement on X. I probably keep the two, plastics and glass, separate in terms of publishing."*

- **Glass after plastic** (`_posts/2026-12-17-glass-after-plastic.md`, permalink `/blog/2026/12/glass-after-plastic/`), dated 17 December 06:30 so it appears at the first rebuild that morning. Six infographics in `assets/briefings/glass/`; social card `assets/social/glass-after-plastic.jpg`.
- **Briefing PDFs** in `assets/briefings/`: `glass-after-plastic-2026-12.pdf` (screen, 27 pages, links) and `glass-after-plastic-2026-12-print.pdf` (print, light). Evidence as at 6 December 2026; pages 14 to 20 (life cycle of glass, the future of glass, etching and CBAM) as at 9 December 2026, added at Robert's request of 9 December 00:24 and 00:26. Unsplash photographs credited (Jan Canty, Danny Greenberg, Sue Winston).
- **Glass tools** (`tools/glass-tools.html`): furnace carbon calculator, see-through solar window calculator (measured Belfast sunlight, CIBSE Guide A) and sector explorer. Free first call only; no prices. Card in `_data/tools.yml`, thumbnail `assets/tools/glass-tools.jpg`.
- **Short links** `/go/glass/` (LinkedIn) and `/go/glass-x/` (X), with preview cards.
- Note: the PDFs and the tools page are reachable from the merge; the post and its links appear on 17 December.

### v0.86.1 — 9 December 2026: fixed addresses for the two new tools

- `tools/slurry-to-gas.html` and `tools/dashboards/ni-biomethane-nutrients.html` now set `permalink` in their front matter. Without it the site's pretty permalinks published them at `/tools/slurry-to-gas/` and `/tools/dashboards/ni-biomethane-nutrients/`, so every `.html` link returned 404 (found on the live check after v0.86.0).

### v0.86.0 — 9 December 2026: Focus on Agriculture (December, biomethane), NI Biomethane and Nutrients dashboard, Slurry to Gas calculator, Terra Firma supplement Digestate and the Soil

*Robert, 8 December 2026 23:45 (WORK, Focus On chat): "Build the final screen and print PDFs and the web page. Then update the site. Happy to merge now."*

- **Focus on Agriculture, December 2026** (`_posts/2026-12-10-focus-on-agriculture-december-2026.html`, permalink `/blog/focus-on-agriculture-december-2026/`): biomethane lead (consultation, chemistry, economics, nutrients and the NAP, case studies, peat), the rest of the farm this month, numbers, dates, almanac, 35 sources. Screen and print PDFs in `assets/focus-on-agriculture/2026-12/`. Dated 10 December 07:00, so it goes live at the 07:35 build that day. NAP status as at 9 December, with Robert's disclosure line.
- **NI Biomethane and Nutrients dashboard** (`tools/dashboards/ni-biomethane-nutrients.html`, built by `_scripts/dashboards/biomethane_build.py`): countdown, support-rate slider, injection sites, phosphorus surplus 1991–2024, NAP status, GB and Ireland comparison, dates, sources. Charts drawn as SVG so the page reads without JavaScript.
- **Slurry to Gas calculator** (`tools/slurry-to-gas.html`): dairy slurry only; AFBI Hillsborough figures; working shown; first-estimate wording; free first call link; no prices.
- Both tools carry front matter (`layout: null`) so their links to the December issue appear only from 10 December 07:00 (`site.time`).
- **Terra Firma supplement: Digestate and the Soil** (`_posts/2026-12-15-terra-firma-supplement-digestate-and-the-soil.html`, permalink `/terra-firma/digestate-and-the-soil/`), dated 15 December 07:30, the day the biomethane consultation closes. Screen and print PDFs in `assets/terra-firma/`.
- `terra-firma.md`: an issue marked published now shows under Published only once its date has come; until then it stays under Coming up.
- `_data/focus_on.yml` (December issue linked), `_data/terra_firma.yml` (supplement S1), `_data/tools.yml`, `_data/dashboards.yml` (cards and thumbnails).

### v0.84.1 — 6 December 2026 (pull request, for Robert to merge): X version of the SPS short link

*Robert, 6 December 2026 (WORK), on a short link for the Twelve Predictions teaser posts: "Yes prepare it".*

- New short link `/go/sps-x/` to the SPS deal post, tagged for X (`utm_source=x`), with Open Graph and X card tags so the preview image shows.
- `/go/sps/` (LinkedIn) keeps its address and tracking tag and gains the same preview tags.
- For the teaser posts of Tue 8 and Thu 10 December 2026 (Master List cards x-12p-teaser-tue-20261208 and x-12p-teaser-thu-20261210). No page content changed.
### v0.84.0 — 6 December 2026 (pull request, for Robert to merge): panel fixes of 23 and 30 November, and who you contract with

*Robert, 6 December 2026 (WORK): "On the website - build it!"*

- **One dated CBAM line.** Every "no country is exempt" or "EU included" line now says the UK intends to exempt goods of EU, EEA and Swiss origin from 1 January 2027, that HMRC published draft legislation on 23 November 2026, and that it is not law yet (GOV.UK, read 5 December 2026). Pages: CBAM Desk, the 2027 CBAM and 2028 ETS horizon posts, the carbon-deal and twelve-dates posts, the bolts post, the metals and construction briefings and dashboards, the Regulatory Horizon (page, JSON and CSV), the ESG Regime Tracker and the Incoterms Chooser.
- **Republic to NI is a customs question.** Statements that goods entering Northern Ireland from the Republic are UK CBAM imports are now marked as my reading and sent to a customs adviser: Working with me ("safe to state" list), the sample review, the 2027 horizon post, the Regulatory Horizon, the ESG tracker, the Incoterms Chooser, the metals dashboard and the home slide.
- **Gates.** Quotation, tender, framework and consortium wording on the home page, Contact, Public sector, Services and Working with me is held behind `pi_cover`. The home card link reads "Free first call on the CBAM Desk" until both gates clear, and Services no longer says "fixed-price" while they are shut. The home card says "Public affairs" rather than "Lobbying". `LAUNCH-GATES.md` updated.
- **Who you contract with** (decision of 24 November 2026): new section on Working with me and a line on Services. You contract with Robert, who engages the specialists as subcontractors; two exceptions, multi-party and subcontractor.
- **Corrections.** Mobuoy: the sentencing of 6 June 2025 is now shown, citing [2025] NICC 13 (judiciaryni.uk). Zinc: the Tara mine is in County Meath, not Northern Ireland.
- **Checked and left as they are.** SF6 lifetime of 1,000 years (the page cites IPCC AR6 Table 7.SM.7, whose GWP values it uses; not re-read today). EUDR and small timber firms on 30 December 2026 (European Commission, 13 July 2026: micro and small operators already under the EU Timber Regulation apply from 30 December 2026). FuelEU Maritime line (no error found).
- **Footer VAT line:** already fixed in v0.80.0.
- **Not in this release:** the sausage dashboard's "mid-2027", the ESG tracker's other rows, the two guides, the antimony and gallium pages, the fracking Bill status, the cross-page figures, the neutrality set and website terms.

### v0.83.0 — 5 December 2026 (pull request, for Robert to merge): element compendium, batch 2, Magnets, fuel cells and the rare earths

*Robert, 5 December 2026 (WORK): "Yes start batch 2 here. Full worked examples of use and future use/demand. Carbon footprints and sources. Same style as Batch 1".*

- **New paper:** *Opposites Attract: magnets, fuel cells and the rare earths* (`/blog/2026/12/opposites-attract-magnets-fuel-cells-and-the-rare-earths/`). It covers what a rare earth is, the lanthanide contraction and the balance problem; magnetism from electron spin to coercivity and Curie temperature; solid oxide fuel cells; microalloying with niobium and scandium; neutron absorption; supply concentration and China's export controls; carbon footprints and the allocation trap; and Northern Ireland. Screen and print PDFs.
- **Seven new element briefings, dated 14 December:** scandium, lanthanum, cerium, niobium, zirconium, neodymium and samarium. New sections compared with batch 1: worked examples with the sums shown, demand now and next, and a carbon footprint table with sources and allocation basis. Each also has the chemistry and physics, an atom card, safety (CLP, EH40, UN numbers), compounds, future uses and an almanac. Screen and print PDFs.
- **Infographics** in `assets/learn/elements/`: periodic trends with batch 2 outlined (SVG and PNG), the rare earth row with 2025 oxide prices, a solid oxide fuel cell, neutron absorption, rare earths in a wind turbine, supply concentration, carbon per kilogram, and seven atom cards.
- **Deep pages:** new pages for lanthanum, cerium and samarium; scandium, zirconium, niobium and neodymium deep pages now link their briefings. 62 of 118 deep pages are up.
- **Interactive periodic table:** batch 2 grouped as its own series, with briefing, PDF and print-PDF links; the lede names the new paper.
- **Scripts:** new `featured_magnets.py` (batch 2 data, `CHECKED_B2`, `SERIES_B2`, `PHYS2`), `graphics_magnets.py` and `deep_d.py`; `featured.py` merges batch 2; `build_posts.py`, `build_pdfs.py` and `graphics.py` take `--batch 2` so earlier batches are not rebuilt; the almanac gains 32 terms.
- **Short links:** `/go/scandium/`, `/go/lanthanum/`, `/go/cerium/`, `/go/niobium/`, `/go/zirconium/`, `/go/neodymium/`, `/go/samarium/` and `/go/opposites-attract/`.
- **Checked 5 December 2026:** USGS Mineral Commodity Summaries 2026; IEA rare earths (2026); JRC wind turbine material intensities; EH40/2005 (4th edition) on hse.gov.uk; CLP Annex VI (only zirconium powder has harmonised entries in this batch); ADR 2025 entries for cerium and zirconium; MOFCOM/GAC Announcement No. 18 of 2025 status as reported by USGS; Regulation (EU) 2024/1252; GOV.UK critical minerals technical annex.

### v0.82.0 — 4 December 2026 (pull request, for Robert to merge): element compendium, batch 1, Batteries and storage

*Robert, 4 December 2026 (WORK): "Do it in the batches. One pull request."; the paper's title per Robert at 21:50: "it should be together in Electric Dreams".*

- **New paper:** *Together in Electric Dreams: batteries, magnets and the electric age* (`/blog/2026/12/together-in-electric-dreams/`). It covers electrons, shells, electronegativity and size; how batteries work; single-use against rechargeable; magnetism and electromagnetic radiation; induction, from the hob and the cast-iron pan to wireless charging, contactless cards and foundries; and the battery rules in Northern Ireland. Screen and print PDFs.
- **Six new element briefings, dated 7 December:** lithium, sodium, cobalt, nickel, manganese and vanadium. Each has the chemistry and physics, an atom card, safety (CLP, EH40, UN numbers), compounds, future uses and an almanac. Screen and print PDFs.
- **Infographics** in `assets/learn/elements/`: periodic trends (the linking graphic), electronegativity against size, lithium-ion cell, vanadium colours and flow battery, cell voltages, the electromagnetic spectrum, induction hob, electric-age timeline, and six atom cards.
- **Interactive periodic table:** the 14 briefed elements are now grouped by series, with links to each briefing, PDF and print PDF. The elements data has `series` and `pdf_print` fields, and the deep pages link the online briefing.
- **Scripts generalised:** `featured.py` merges batch files; `build_posts.py`, `build_pdfs.py` and `build_table.py` work from `F` rather than a hard-coded eight. New: `graphics.py` and `almanac.py`.
- **Panel review (4 December 2026, before merge):** four panels (chemistry, law and safety, house style, NI relevance) reviewed the paper and all six briefings, and their fixes are applied. Vanadium pentoxide is now shown as Carc. 1B under Delegated Regulation (EU) 2022/692, applying from 23 November 2023. GB regime is named. Passport scope and due diligence threshold are stated. The cobalt colour and cycle-life text and the nickel/stainless passive-film text are corrected, and manganese oxidation states fixed. NI drinking-water terms corrected, DfI Roads named as gritter, UN3552 added and UN3028 removed. Critical minerals now cite the GOV.UK technical annex. Each briefing has a wider almanac and links to related posts.
- **Short links:** `/go/lithium/`, `/go/sodium/`, `/go/cobalt/`, `/go/nickel/`, `/go/manganese/`, `/go/vanadium/` and `/go/electric-dreams/`.
### v0.81.1 — 4 December 2026: NI Consultations Monitor weekly refresh of 4 December (PATCH)

- `data/dashboards/ni-consultations/consultations.json`: 8 consultations added (C471–C478; 476 in all). One is high relevance (Ards & North Down A21 Comber to Newtownards greenway pre-application consultation, closes 22 Jan), three medium (Utility Regulator fuel security licence modifications, closes 29 Jan, and domestic consumers on non-domestic energy contracts, closes 1 Feb; HMRC Plastic Packaging Tax chemical recycling draft legislation, closes 21 Dec), four low. 11 rolled to closed – awaiting response (C018–C021, C394, C395, C399, C414, C422, C423, C435). 1 response recorded (C172 DfI 2026 Speed Limit Review response report). Closing dates corrected for C024 (DfE biomethane RFI, 3 Dec) and C460 (DoJ magistrates' sentencing jurisdiction, 18 Feb 2027).
- `_scripts/dashboards/consultations_build.py`: AS_AT set to 4 December 2026 and a CHANGES line added; page and CSV rebuilt (105 open, 30 closing in the next 14 days, 13 open with high relevance).
- Most council consultation pages and the GOV.UK open-consultations list could not be opened by this week's run, so coverage of new council and UK Government consultations is partial.

### v0.81.0 — 3 December 2026 (merged 20:00 as scheduled): Terra Firma 02, The Living Skin

*Robert, 2 December 2026 (WORK, Terra Firma chat): "schedule the pull for 8pm Thursday".*

- New post `/terra-firma/the-living-skin/` (dated 3 Dec 2026 20:00) for World Soil Day: sections 1–10 plus Annexes A–D (Can soil burn?, glossary, soil and the law, almanac), 14 brand figures in `assets/terra-firma/2026-12/`.
- New Young Explorer page `/young-explorer/the-living-skin/`: twelve boxed activities, safety box, curriculum links.
- PDFs in two editions from now on (global rule): screen and print. New: Terra Firma 02 and Young Explorer 02 (screen and print). Rebuilt with the split-circle branding, 8 pt minimum figure text and fixed figure numbering: Terra Firma 00 and 01 and Young Explorer 01 (screen), with new print versions; Terra Firma 01 gains an almanac.
- Print buttons added to the 00 and 01 posts and the Young Explorer 01 page.
- `_data/terra_firma.yml`: issue 02 published.
- Short link `/go/soil` with preview tags; social cards in `assets/creatives/2026-12-terra-firma-02-the-living-skin/` and `…young-explorer-02-the-living-skin/`.

### v0.80.0 — 2 December 2026: VAT registration live; cold chain PDFs; food-law and cyber review; swede and turnip

- **VAT:** `vat_registered: true` and new `vat_number: "533 9743 66"` in `_config.yml` (HMRC letter of 21 November 2026, effective 1 October 2026). Footer and Terms now show the VAT registration number and "All prices exclude VAT, which is charged at the prevailing rate"; the CBAM Desk terms switch automatically. Schema gains `vatID` (GB533974366). LAUNCH-GATES.md records the gate as cleared. PI and AML gates unchanged, so prices stay hidden.
- **Cold chain post:** food-safety and cyber-reporting passages rewritten after a review against primary sources (Food Hygiene Regulations (NI) 2006 Sch. 4; Quick-Frozen Foodstuffs (No.2) Regulations (NI) 2007 Sch. 2; Regulation 178/2002 Art. 19; NIS Regulations 2018; Cyber Security and Resilience Bill stage; NIS2 Art. 23 and Annex II). New download line linking both PDFs.
- **PDFs:** `assets/briefings/cold-chain-briefing-2026-12.pdf` (12 pp) and `assets/briefings/fruit-veg-footprint-nutrition-2026-12.pdf` (13 pp), final versions dated 2 December 2026.
- **Fruit and veg dashboard:** new "Swede or turnip? The names and the varieties" box (swede is the NI "turnip"; varieties of each, from RHS and Teagasc), a link to it and to the PDF under the title; the Reposition card now reads "Swede, which most people in NI call a turnip".

### v0.79.2 — 2 December 2026: v0.38.0 and v0.39.0 merged, services switched off

*Robert, 2 December 2026 (WORK chat): "a" — merge both as built, with the readers and the digest switched off until set up.*

- **Switched off:** `READER_BASE` and `BILL_API` stay empty, so the Carbon Jigsaw shows no bill reader and the two new tools offer no upload. New `_config.yml` switches `readers_live: false` and `digest_live: false`: the privacy page shows its document-reader and weekly-digest sections only when one is set to true. Privacy page dated 2 December 2026, otherwise as on main (app and Peat Checker wording kept).
- **Workflows:** the Friday digest and monthly chemical-list schedules are commented out (run by hand from the Actions tab, or uncomment to switch on). The digest needs the `ANTHROPIC_API_KEY` secret first.
- **Tools grid:** Safety Data Sheet Checker (UK list loaded; EU list to follow) and Site Report Reader (invented example only) added to `_data/tools.yml` with thumbnails. The weekly digest gets a card once `digest_live` is on.
- To switch the readers on: deploy `workers/bill-reader/` (README there), set the address in the three tools, then set `readers_live: true`.

### v0.79.1 — 2 December 2026 (built 17 November): Safety Data Sheet Checker and Site Report Reader

*Robert's instruction, 17 Nov 05:28: "Start both safety and land." Builds on v0.37.0 and v0.38.0 (merge those first). Awaiting Robert's merge.*

**Safety Data Sheet Checker** (`tools/sds-checker.html`)
- Type or paste CAS numbers (works now, no AI), or upload a safety data sheet once `READER_BASE` is set. Checks each substance against the EU REACH Candidate List (applies in NI) and the UK REACH Candidate List (GB), marks "NI only" and "GB only" differences, and flags known or possible PFAS, F-gases (EU 2024/573 in NI) and CBAM chemicals (from the site's own CBAM lookup). Validates CAS check digits. Explains the Article 31, 33 and 7(2) duties that apply under both regimes. Flags a safety data sheet issued before the latest list update. Opens on an invented example.
- Lists: `_scripts/chem/build_lists.py` writes `data/chem/svhc-uk.json`, `svhc-eu.json` and `lists.json`. The UK list downloads from HSE (357 rows, latest additions 19 October 2026). ECHA blocks automated downloads, so the EU list needs the Excel export saved by hand as `data/chem/sources/echa-candidate-list.xlsx` (steps in that folder's README). Until then the page says the EU list isn't loaded.
- `.github/workflows/chem-lists.yml`: monthly HSE refresh (opens a PR); rebuilds and commits to the branch on any PR that changes the source file or builder.

**Site Report Reader** (`tools/site-report-reader.html`)
- Upload a desk study, site investigation, risk assessment, remediation strategy or verification report (PDF, up to 20 MB) once `READER_BASE` is set. Returns a one-page summary: report details, site history, contaminants, pollutant linkages with the report's own risk ratings, investigation, results above screening values, ground gas, groundwater, conclusions, recommendations, remediation, guidance cited and limitations. Location is town and council area only; no names or street addresses. Rule-based "Questions to ask", including the NI position that Part III of the 1997 Order is not commenced. Opens on an invented example site.

**Worker** (`workers/bill-reader/`): new `/sds` (Haiku) and `/site` (Sonnet) routes with their own schemas and prompts, separate daily limits (site reports 3 a day), one shared monthly cap. README updated.

**Privacy page**: the bill reader section becomes "The document readers" (anchor `#readers`; `#bill-reader` still works), covering all three. Carbon Jigsaw privacy line updates itself when the bill reader is switched on.

**Tools page**: entries for both new tools.

**Brand** (Robert's instruction, 17 Nov 17:49: "use my brand"): both new tools follow the Robert J. Park Brand design system. Supplied logo files in the header (full lockup, compact on phones) over a rule-red hairline; DejaVu Sans throughout, now self-hosted as `assets/fonts/dejavu-sans.woff` and `dejavu-sans-bold.woff` (Latin subset, licence alongside, declared in `fonts.css`); brand-red, ink and ink-muted only, light theme only; section headings with the round red bullet; tables with ink header rows and zebra rows; one highlight panel per page; numbered dots for the site reader's questions; status shown in words (Listed / Not listed, risk ratings as written) with the key item in brand-red bold, so no greens, ambers or coloured pills; footer "Robert J. Park · Larne, Northern Ireland".

### v0.79.0 — 2 December 2026 (built 17 November): bill reader, weekly digest, privacy update

*Robert's instruction, 17 Nov 05:15: "Update privacy policy. Do the bill scanner. Do the weekly regulatory digest." Builds on v0.37.0 (merge that first). Awaiting Robert's merge.*

**Bill reader (Carbon Jigsaw)** — off until switched on
- `workers/bill-reader/`: Cloudflare Worker that sends one bill (photo or PDF) to Claude (`claude-haiku-5-5`) and returns only the figures: kWh, litres, m³, billing period, supplier. Checks the page's origin, caps 5 bills per visitor a day (salted IP hash, deleted after 2 days) and 1,000 a month, 4 MB limit, logging off, stores nothing. Set-up steps in `workers/bill-reader/README.md`.
- `tools/carbon-jigsaw.html`: "Read it from a photo or PDF of my bill" on the Electricity, Natural gas, Oil and LPG, and Water pieces. Needs a consent tick for each bill; photos are shrunk to 1,600 px in the browser first. Fills the fields, matches the supplier to the NI fuel mix list, works out months from the billing period, adds oil dockets to the running total, and refuses a bill uploaded to the wrong piece. Hidden until `BILL_API` is set near the top of the script.
- `workers` excluded from the Jekyll build.

**Weekly digest**
- `_scripts/digest/build_digest.py`: one edition per sector from `horizon.json` and `consultations.json`. Claude (`claude-sonnet-5-5`) picks and words up to six coming items and five consultations; every date, link and source comes from the data, and any sentence with a number not in its source item is replaced by the source text. `--dry-run` builds without Claude.
- `.github/workflows/weekly-digest.yml`: Fridays 16:35 UTC; opens a pull request `digest/YYYY-MM-DD` for review. Needs repo secret `ANTHROPIC_API_KEY` and "Allow GitHub Actions to create and approve pull requests".
- Sectors in `_data/digest_sectors.json` (eight). New `digest` collection (`/digest/:name/`), layout `_layouts/digest.html`, index `digest.md` (`/digest/`), and an RSS feed per sector at `/digest/<sector>.xml`.
- Email: `digest_signup_url` in `_config.yml`, empty for now. When set, sign-up links appear on the digest pages and the email section of the privacy page switches on.
- `tools.md`: Weekly digest entry.

**Privacy page**
- Rewritten lead and short version; new sections on the bill reader (what goes where, Cloudflare, Anthropic's 30-day deletion and no training, US processing, consent as lawful basis, cover personal details first) and the weekly digest (conditional email section). Updated 17 November 2026.

### v0.37.0 — 17 November 2026: NI market-based electricity in the Carbon Jigsaw

### v0.78.0 — 2 December 2026: Tools page as a grid with pictures (merged on Robert's 'merge all')

*Merged 2 December 2026 on Robert's "merge all". Brought up to date with main: the six tools added since 17 November (Carbon Ready Reckoner, F-gas checker, Quarry Restoration Chooser, Peat Checker, the periodic table and the future technologies map) are now cards in `_data/tools.yml`, all 24 thumbnails were retaken, and the app line is back on the page. This release's header changes to the tool, puzzle and guide pages were dropped in favour of the v0.76.1 split-circle headers already on main. `_scripts/tools_thumbs.py` accepts `CHROME_PATH`.*

*Robert's instruction, 17 Nov 05:09: update every place in the Tools section where the brand is needed, including the circle and the font; lay Tools out like the Dashboards grid, with a static picture for each. Awaiting Robert's merge.*

**Changed**
- `tools.md`: rebuilt on the Dashboards card grid (same `dash-*` styles): 19 cards in five groups (Check where you stand, CBAM, Maps and trackers, Puzzles and quizzes, Guides), each with a 640×400 picture, summary, dated or typed meta line and its extra links (sample bills, site plans, worksheet). Cards are listed in the new `_data/tools.yml`. The lead no longer says "Facts are as at 18 October 2026"; dates now sit on each card where the tool states one.
- All 16 standalone pages listed on Tools (`tools/*.html`, `tools/farm-data-checker/`, `puzzles/*.html`, `guides/*.html`): the half-filled circle and the jigsaw in the brand line replaced by the real split-circle mark (red outer arc and rule, ink inner arc; reverse red #E0484A and white in dark mode); favicon now the brand mark (three pages had none); tool red #B3121B → brand red #A61C1C, ink #1B1817 → #1A1A1A, dark-mode red #E5484D → #E0484A; headings in Source Sans 3 bold, as on the main site, instead of Fraunces. The farm checker already carried the full logo, so only its heading font changed.
- `tools/carbon-jigsaw.html`: the jigsaw logo's dark half now follows the text colour, so it shows in dark mode.
- `tools/which-eu-rules-apply.html`: question panels and result cards were white in dark mode; they now use the page background.
- `_scripts/dashboards/eu_rules_tool.py`: runs its output through `tools_brand.apply()` and carries the dark-mode panel fix, so the Friday rebuild keeps both.

**Added**
- `_scripts/tools_brand.py`: applies and checks the brand on every page listed on Tools; stops if the jigsaw mark, Fraunces or #B3121B is left. Safe to run again.
- `_scripts/tools_thumbs.py`: takes the Tools pictures from `_data/tools.yml` (1280×800 light mode, saved at 640×400). Jekyll pages are shot from a close preview of the page layout.
- `assets/tools/`: 18 pictures. The Dashboards card reuses the CBAM Exposure Tracker picture.

**Not changed (for a later decision)**
- The dashboards in `tools/dashboards/` and the home-page tool tiles still use the jigsaw mark, #B3121B and Fraunces headings. `tools_brand.apply()` can be added to the dashboard builders in the same way if wanted.

**Checked**
- Jekyll is not installable in this workspace (RubyGems blocked), so the grid was checked from a faithful preview with the real style sheet at 1280px and 390px: no horizontal scroll. The PR check builds the real page.
- Every tool page in light and dark mode after the change; regenerating the EU rules tool gives the same file. No personal number, github.io address, Google Fonts or outside script added.

### v0.77.3 — 2 December 2026: NI market-based electricity in the Carbon Jigsaw

*Robert's instruction, 17 Nov 05:04 ("Build it"): a Scope 2 checker using NI supplier fuel mix figures, added to the Carbon Jigsaw. Awaiting Robert's merge.*

- `tools/carbon-jigsaw.html`: the Electricity piece now asks who supplies your electricity (the eight NI suppliers in the Utility Regulator's 2024 Fuel Mix Disclosure, plus "Other or don't know", which uses the all-island average of 163 g/kWh). It shows a market-based figure next to the location-based DESNZ figure, the difference, and what a 100% renewable supplier would change. The Scope 2 tile in the results shows both.
- New "Why two electricity figures?" note: location- versus market-based, why NI uses the all-island grid, CO₂-only and certificate caveats, link to the report.
- Replaces the old "backed by renewable certificates?" question. Worked example now uses Power NI (256 g/kWh): market-based 56.7 t against 29.0 t location-based.
- Supplier figures sit in one `FMD` block at the top of the script. **Annual update:** when the UR publishes the 2025 report (expected late 2026), change `year`, `published`, `url`, `allIsland` and the supplier list, and the 2024 wording in the page footnote.
- Source: Utility Regulator, *Fuel Mix Disclosure and CO2 Emissions 2024* (Nov 2025), Table 2 and section 4.3.
- `tools.md`: Carbon Jigsaw description mentions market-based electricity.

### v0.77.2 — 2 December 2026: EU law dashboard weekly housekeeping of 27 November (PATCH, merged on Robert's 'merge all')

- `tools/dashboards/eu-law-windsor-framework.html` and `tools/which-eu-rules-apply.html`: as at 27 November 2026; past dates rolled off the "Coming up" timeline. Rebuilt with `_scripts/dashboards/eu_build.py` after merging main, so the dark-mode mark (v0.76.1) and the 26 November SPS text note are kept.

### v0.77.1 — 2 December 2026: NI Consultations Monitor weekly refresh of 27 November (PATCH, merged on Robert's 'merge all')

- `data/dashboards/ni-consultations/consultations.json`: 13 consultations added (C458–C470; 468 in all), 3 rolled to closed – awaiting response (C022, C381, C421), and 3 responses recorded (C223 DfI Road Maintenance Strategy; C127 DAERA animal welfare reforms; C092 DAERA draft Air Quality (Amendment) Regulations).
- `_scripts/dashboards/consultations_build.py`: AS_AT set to 27 November 2026 and a CHANGES line added; page and CSV rebuilt (108 open, 27 closing in the next 14 days, 13 open with high relevance).
- Council pages could not be opened by this week's run, so no new council consultations were added.

### v0.77.0 — 2 December 2026: cold chain post, fruit and veg dashboard, F-gas checker, refrigerant leaks

*Robert, 1–2 December 2026 (WORK, cold chain chat): approved for publication.*

- **New post** `_posts/2026-12-03-the-cold-chain-energy-carbon-and-cyber-risk.md` (dated 3 December 2026, 07:30), with social image `assets/social/cold-chain.jpg`.
- **New dashboard** `/tools/dashboards/fruit-veg-footprint-nutrition.html`: 36 NI crops, with carbon, run-off, land, water, phosphate and potash offtake, and nutrition raw and cooked. Adds the section "What Northern Ireland could, and should, be growing" (Defra Family Food NI trends, hospitality and home kitchen). Data in `data/dashboards/fruit-veg/crops.json`, built by `_scripts/dashboards/fruit_veg_build.py` from the CSVs in `_scripts/dashboards/fruit_veg/`. Card added to `_data/dashboards.yml`; thumbnail `assets/dashboards/fruit-veg-footprint-nutrition.jpg`.
- **New tool** `/tools/fgas-checker.html`: F-gas checker for NI (Regulation (EU) 2024/573, Annex IV points 2–7 and Article 13), with a GB note. Listed in `tools.md`.
- **New Learn page** `/learn/refrigerant-leaks/` with three diagrams in `assets/learn/`.
- **Social preview images** (1200×630) in `assets/social/` for the post, dashboard, checker and Learn page.
- **Short links** `/go/coldchain/`, `/go/fruitveg/`, `/go/fgas/`, `/go/leaks/` and their `-x` versions (UTM-tagged). Each carries its own Open Graph and X card tags, so LinkedIn and X show a preview image even before a dated post goes live.
- Both new HTML pages use the split-circle mark with the dark-mode reverse, as in v0.76.1.

### v0.76.1 — 2 December 2026: split-circle mark on tools, dashboards and puzzles

- **`assets/tools-mark.svg`:** redrawn as the brand split circle (from `assets/brand/mark.svg`, centred in a square), replacing the jigsaw piece. The tool tiles on the home page and Tools page, favicons, puzzles, guides and the 21 Nov post pick it up without edits.
- **New `assets/tools-mark-reverse.svg`:** red and white version for dark mode.
- **Dark-mode headers:** the 21 dashboards (including the new Engineering & Fabrication dashboard), UK CBAM Countdown and the six dashboard build scripts in `_scripts/dashboards/` now show the reverse mark in dark mode (a `<picture>` element), so it stays visible. The Carbon Ready Reckoner is light-only and keeps the standard mark.
- No content, data or layout changes.

### v0.76.0 — 30 November 2026: Focus on schedule page

*Robert, 30 November 2026 (WORK, Focus On chat): extend the Focus on run to June 2027, add Horticulture, and publish the schedule.*

- New page `/focus-on/` (`focus-on.md`) listing every Focus on issue and the forward schedule to June 2027, grouped by month. An issue shows "Out now" with a link once its date has passed and it has a `link`; otherwise "Coming". The page updates itself at each site build.
- New data file `_data/focus_on.yml` (68 entries: 9 published, 59 scheduled). Edit this file to move or add issues.
- Not yet in the site index: add it when `_scripts/site_index/build.py` is next run.
### v0.75.0 — 29 November 2026: Focus on Quarrying, Cement & Minerals (goes live 4 December) and the Quarry Restoration Chooser

*Robert, 29 November 2026 (WORK, Focus On chat): yes to the PR. Merge on the morning of 4 December, after v0.74.0: the full page, PDF and tool are static files and go live as soon as they are merged; the post stub is future-dated to 4 Dec 08:00.*

- New post `_posts/2026-12-04-focus-on-quarrying-cement-minerals-december-2026.md` (issue 8), full briefing `blog/focus-on-quarrying-cement-minerals-december-2026/index.html`, PDF and chart in `assets/focus-on-quarrying/2026-12/`. Figures checked to 29 November 2026 (DfE Annual Mineral Statement 2024, NISRA, HMRC CBAM rates and default values, UK ETS Registry, HMRC Aggregates Levy rates).
- New tool `tools/quarry-restoration.html` and entry on `/tools/`.
- Short link `/go/quarrying/` for the LinkedIn and X posts (Master List card x-li-quarrying-20261204).

### v0.74.0 — 29 November 2026: Focus on Engineering & Fabrication (goes live 3 December)

*Robert, 29 November 2026 (WORK, Focus On chat): yes to the PR. Merge on the morning of 3 December: the full page, PDF and dashboard are static files and go live as soon as they are merged; the post stub is future-dated to 3 Dec 08:00.*

- New post `_posts/2026-12-03-focus-on-engineering-fabrication-december-2026.md` (issue 7), full briefing `blog/focus-on-engineering-fabrication-december-2026/index.html`, PDF and chart in `assets/focus-on-engineering/2026-12/`. Built by `/home/claude/focus/build` scripts (focuslib); figures checked to 29 November 2026 against NISRA BRES 2024, NIETS 2025, HMRC Regional Trade Statistics and HMRC CBAM guidance.
- New dashboard `tools/dashboards/ni-engineering-fabrication.html`, card in `_data/dashboards.yml`, thumbnail `assets/dashboards/ni-engineering-fabrication.jpg`.
- Short link `/go/engineering/` for the LinkedIn and X posts (Master List card x-li-fabricator-20261203).
- Firms named only from public records (government, regulator or contract notice), neutral wording, at Robert's instruction of 29 November.
- Backup before this batch: full-history git bundle made 29 November 2026 (431 commits).


### v0.73.0 — 1 December 2026: Terra Firma launch (issues 00 and 01), Young Explorer section

- **New post:** `_posts/2026-12-01-terra-firma-peat-and-the-bog.md` at `/terra-firma/peat-and-the-bog/`. The full briefing with five figures (peat by the numbers, the peat cycle, the share of land, carbon and emissions, wet versus drained peat, the policy timeline).
- **New post:** `_posts/2026-12-01-terra-firma-the-language-of-land.md` at `/terra-firma/the-language-of-land/`. Learn explainer with four figures and an expanded section 7, "Find your own: tools and links", which lists official look-up tools checked on 1 December 2026.
- **New section:** `young-explorer.md` at `/young-explorer/` lists every pack from `_data/terra_firma.yml`, and gives teachers hello@robertjpark.co.uk as their contact. **New page:** `young-explorer/peat-and-the-bog.md`, the first pack, with four figures.
- **PDFs:** `assets/terra-firma/`: the briefing, the Young Explorer pack and The Language of Land, built to the brand manual (ink cover, Fraunces masthead, mark at 12 mm, 20 mm margins, ink/red/grey figures with sources).
- **Figures:** `assets/terra-firma/2026-12/*.png` (2x), with alt text on every use.
- **Schedule data:** issues 00 and 01 marked published, with `url`, `pdf`, `young_explorer_url` and `young_explorer_pdf`. `/terra-firma/` now shows "Read online", "Briefing (PDF)" and "Young Explorer pack" buttons for published issues, and links to Young Explorer and the Peat Checker.
- **Learn:** the Terra Firma block now links to both issues and the pack.
- **Share cards:** `assets/creatives/2026-12-*` (made with `make_cards.py`, which now has "Terra Firma" and "Young Explorer" kickers). `_data/creatives.yml` updated.
- **Postcards:** `assets/postcards/terra-firma-peat-*`, `terra-firma-landwords-*` and `young-explorer-peat-*` (1080×1350 and 1200×627), each with the circular QR code. The peat and Young Explorer cards use soft illustrations in the brand greys with one red accent (a bog landscape with cotton grass; a dig through time to 1912); the Language of Land card uses Robert's own east Antrim photo. **Short links:** `/go/peat/`, `/go/landwords/`, `/go/youngexplorer/`.
- The Peat Checker link (`/tools/peat-checker.html`) goes live with PR #161 (v0.72.0).

### v0.72.0 — 1 December 2026: Peat Checker

*Robert, 1 December 2026 (WORK chat, Terra Firma): "a peat checker to see if a land has peat on it and if it does what part of the cycle it's in, and a land map of where are most likely as a heat map".*

- **New tool:** `tools/peat-checker.html`. (1) A heat map of the share of each 5 km square mapped as peatland habitat, with optional bog and fen outlines; (2) a point check by postcode, location or map click (on mapped peatland, or how many areas lie within 1 km); (3) a field checklist that places a site in one of seven stages of the peat cycle (forming, holding, drying out, cut over, converted, losing ground, recovering), with what is happening and what helps.
- **Data:** live queries to DAERA/NIEA "Priority Habitats – Peatland" (NI Peatland Survey 1988), ArcGIS FeatureServer, OGL. Not stored on this site. Caveat shown: 1970s–80s habitat mapping, not peat soils or depth; drained lowland peat may not show.
- **Privacy:** nothing outside the site is contacted until the reader presses "Load the map". `privacy.md` now records this as the one exception (DAERA via ArcGIS Online, OpenStreetMap tiles, postcodes.io).
- **Library:** Leaflet 1.9.4 served from `assets/vendor/leaflet-1.9.4/` (BSD-2-Clause licence included), not from a CDN.
- **`tools.md`:** new entry before the Land Repair Helix.
- **Tested** with mocked service responses (map, heat squares, postcode, outlines, stage checklist; no script errors). Not yet tested against the live DAERA service from a browser: check on the PR before merging.

### v0.71.0 — 30 November 2026: Terra Firma publishing schedule

*Robert, 30 November 2026 (WORK chat): "a schedule that we will publish to website readers can see what's coming up and when" for the Terra Firma land briefings.*

- **New page:** `terra-firma.md` at `/terra-firma/`. It introduces the series and the Young Explorer packs, then lists the coming issues in a table (date, title, what it covers). Published issues move to a "Published" list with links.
- **Data:** `_data/terra_firma.yml` holds the schedule, with 19 entries: the Learn explainer, five briefings before Christmas, then one every other Monday from 11 January to 28 June 2027. To publish an issue, set `status: published` and add `url` (and `young_explorer_url`).
- **`learn.md`:** a short "Terra Firma: briefings on land" section at the top links to the schedule.
- No prices or priced products; launch gates unaffected.
### v0.70.6 — 30 November 2026: Services page brought into line with the price gate and the CBAM wording rule

*Found by the Site Index panel review, 30 November 2026 (WORK chat).*

- **`services.md`, public affairs:** the £1,100 a day guide rate was shown although `pi_cover` and `aml_supervised` are both false. It is now behind the same test as every other price; until both are true the line says only that disbursements are charged at cost.
- **`services.md`, CBAM:** "goods arriving in Northern Ireland from Ireland or the rest of the EU count as UK CBAM imports" was stated as fact. It now says "may count", gives it as Robert's reading of Finance Act 2026 s.144, not yet confirmed by HMRC, and says a customs adviser should confirm it, matching the CBAM Desk and "Who I work with" pages.
- **`cbam-desk.md`, opening box:** "Opening shortly: … at the prices below" pointed at prices that v0.70.3 hid. It now says "See what each covers; prices will be published when booking opens."
### v0.70.5 — 30 November 2026: "Site index" link on the standalone tool, dashboard and puzzle pages

*Robert, 30 November 2026 (WORK chat), answering whether the Site index link should go on the pages with their own headers: "Yes".*

- **Dashboards (20) and the Carbon Ready Reckoner:** "Site index" added at the end of the main navigation, after Contact.
- **Standalone tools and puzzles (13), whose headers have no navigation:** a small underlined "Site index" link sits under the brand mark. It uses the page's own text colour, so it reads in light and dark themes.
- **Christmas decorations dashboard:** added to its breadcrumb line.
- Every self-contained page under `tools/`, `tools/dashboards/` and `puzzles/` now links to the Site index.

### v0.70.4 — 30 November 2026: who emitted the world's CO2, on Climate now

*Robert, 29 November 2026 (WORK chat "Marketing, Branding and Creatives"): a dynamic, colourful graphic on Climate now showing each country's share of global emissions from 1750 to today, with the total growing over time. Draft approved 29 Nov ("add it").*

- **`tools/dashboards/climate-now.html`:** new section "Who emitted the world's CO2, 1750 to 2025", placed before "What Treasury collects". It has an animated stacked chart of fossil CO2 by country, a circle drawn to scale with the year's total and split by country, a ranked legend, and captions at the turning points (US overtakes the UK 1888–90; China overtakes the US 2006). Controls: Play/Pause, a year slider, "Each year" or "Total since 1750", and "Tonnes" or "Share". Motion is slower when reduced motion is set.
- **Data:** `data/dashboards/global-emissions/series.json`, built by `_scripts/dashboards/global_emissions_build.py` from Our World in Data's co2-data file (Global Carbon Budget 2026). Checked on 29 Nov 2026 against the Global Carbon Project's own "National fossil carbon emissions v2026" file: 18 spot checks from 1850 to 2025 match. 1750–1849 come from OWID's extension of the series and are labelled as such.
- **"Why?" link** (Robert, 30 Nov 00:02): when the chart reaches 2025, the caption ending "Britain's early start still counts in the running total" gets a "Why?" link to a new section, and a second link to the CO₂e and GWP explainer, which covers how long each gas lasts and how strongly it warms.
- **`_learn/was-it-the-sun.md`:** new section "The fingerprint in the carbon itself" (`#fossil-fingerprint`). Covers the carbon-14 dilution (Suess effect), the fall in carbon-13 and the fall in oxygen, the IPCC AR6 "unequivocal" finding, and why the running total matters. Sources: IPCC AR6 WG1 Ch. 5 and Graven, Keeling and Rogelj 2020. Suess 1955 is cited from memory and flagged to verify. Checked date moved to 30 Nov.
- Not yet on the site: a thumbnail or postcard for this chart.

### v0.70.3 — 29 November 2026: CBAM Desk prices hidden until both launch gates clear

*Robert, 29 November 2026 (WORK chat "Marketing, Branding and Creatives"): "yes hide the price ladder on CBAM desk" (Master List card x-cbam-desk-prices-gate-20261129).*

- **`cbam-desk.md`:** the five service headings, the unit sentence and the £550 credit line now show figures only when `pi_cover` and `aml_supervised` are both true in `_config.yml`. Until then the headings carry no price, the "Opening for booking shortly" note says fixed prices will be published when booking opens, and the free first call stays bookable. The descriptions of each service are unchanged.
- **`services.md`:** the carbon inventory price line (Project and Carbon Journey) was gated on `pi_cover` alone; it now needs both gates, like every other price on the site.
- **Not changed:** the worked liability examples (HMRC illustrative rates and default values) and the £50,000 UK threshold, which are regulatory figures, not prices. When both gates are set to true, the full price ladder returns with no further edit.

### v0.70.2 — 29 November 2026: summit line on the three CBAM Desk sub-pages

- `cbam-desk/checklist.md`, `cbam-desk/is-it-a-cbam-good.md`, `cbam-desk/sample-review.md`: a dated note under the opening paragraph. The UK intends to exempt EU, EEA and Swiss-origin goods from 1 January 2027 (HMRC draft legislation, 23 November 2026, checked on GOV.UK 29 November 2026); not law until enacted; Republic-to-NI loads flagged as a customs question. The sample review's 12-month plan row is updated to match, and the sample notes that its Dutch fertiliser line would fall away if the exemption is enacted as drafted.
- `rules_checked` dates left as they were: only the exemption line was rechecked.

### v0.70.1 — 29 November 2026: "Site index" link beside the search box

*Robert, 29 November 2026 (WORK chat "Marketing, Branding and Creatives"): on each page, next to the search box, add a link to the Site index.*

- **Header:** `_layouts/default.html` now shows a "Site index" link straight after the Search button, on every page that uses the site layout.
- **Styles:** `assets/style.css`, class `.site-index-link`.
- **Not changed:** the self-contained tool, puzzle and dashboard pages, which have their own headers and no search box. The footer links to the Site index and Search remain.

### v0.70.0 — 29 November 2026: electricity prices since 1986

*Robert, 29 November 2026 (WORK chat "Marketing, Branding and Creatives"): a tracker of pence per kWh for NI and GB from 1986 in real terms, with grid usage; check Hansard for 1986–1997; show 1986–89 as dashed estimates; make clear the prices are in today's money.*

- **New dashboard:** `tools/dashboards/electricity-prices.html`. Typical household price per kWh, standing charge included, for Northern Ireland, England and Wales, and Scotland, 1986–2025.
  - Shown in today's money (2026 prices) by default, with a switch to cash at the time.
  - Also shows UK electricity use (DUKES 5.1.2), a table of every figure, and a dated sources and method note.
  - Deflator: GDP deflator at market prices, HM Treasury October 2026 (ONS outturn to 2025, OBR forecast for 2026). The page explains why this measure was chosen over CPI or RPI.
- **Data:** `data/dashboards/electricity-prices/series.json`, built by `_scripts/dashboards/electricity_prices_build.py`. Every input in the script is copied from a named source.
  - 1990–2025: DESNZ QEP table 2.2.2 bills, divided by the assumed consumption.
  - 1986–1989: estimates from Hansard (written answers of 27 February 1987, 17 October 1989, 13 March 1990 and 3 November 1994), shown dashed.
- **Images:**
  - Thumbnail `assets/dashboards/electricity-prices.jpg`, from `_scripts/creatives/electricity_chart_image.py`.
  - The dashboard is listed under Climate now in `_data/dashboards.yml`.
- **Short link:** `go/power` redirects to the dashboard with UTM `postcard-power`. The postcard (1080x1350 and 1200x627, with the brand QR) is on the Mac in Creatives - Claude/Postcards.
- **Not yet sourced:** a Northern Ireland electricity-use series back to 1986.
### v0.69.0 — 29 November 2026: COP31 in plain English (post, briefing PDF, four infographics)

*Robert, 29 November 2026 (WORK chat): apply all 16 COP31 review panels, rebuild tonight, one PR; Robert merges. Master List card x-cop31-plain-english (panels x-cop31-panel-01 to -16).*

- **Post** `_posts/2026-11-29-cop31-in-plain-english.md`, published Sunday 29 November 2026 22:30 on Robert's instruction in chat (was due with Monday's noon rebuild). Free first call and CBAM Desk only (launch gates closed); no prices. "Book a free first call" button near the top; links to the CBAM Desk, Is it a CBAM good?, the UK CBAM Countdown and Learn; infographics open full size when tapped. No home-page hero fields, so the current slides are not displaced.
- **Briefing PDF** `assets/briefings/2026-11-cop31-in-plain-english-briefing.pdf` (6 pages, A4), built from the post by `_scripts/briefings/cop31/build_pdf.py`. "Talk it through" box sits before the Sources.
- **Infographics** in `assets/briefings/cop31/`, drawn by `_scripts/briefings/cop31/graphics.py`: then and now (Paris 2015 v Antalya 2026); timeline 1992–2028 (Belém 2025 shown as agreement reached; Copenhagen 2009 and Antalya 2026 as no deal); four scenarios ("Rules change" label, rule 42 caveat); road to COP33 (UK and EU CBAM dates above the line, UN talks below).
- **Share cards** for the PDF in `assets/creatives/2026-11-cop31-in-plain-english-briefing/`; `_data/creatives.yml` updated by `make_cards.py`.
- **Checked 29 November 2026:** decision 1/CMA.7 overshoot wording (UNFCCC); US exit from the UNFCCC on 27 February 2027 (C.N.102.2026); HMRC household-impact line (TIIN); DESNZ £3.8bn linking gain and price convergence (methodology note, 19 May 2025); OECD US$115.9bn for 2022; WMO 1.44°C and 1.48°C. EU CBAM dates (certificates 1 February 2027, first declaration 30 September 2027, 50-tonne threshold) from ICAP and law-firm summaries of Regulation (EU) 2025/2083; the EUR-Lex text itself was not opened.

### v0.68.1 — 29 November 2026: rules dashboards rechecked

*Robert, 29 November 2026 (WORK chat "Marketing, Branding and Creatives"): check the rules dashboards first.*

- **NI Regulatory Horizon** rebuilt as at 29 November 2026. The Joint Committee of 10 November is marked held. Decision 4/2026 confirms the EU Forced Labour Regulation applies in NI from 14 December 2027, and that row is now confirmed. The EU act on carbon prices paid abroad is law (Implementing Regulation (EU) 2026/2498, OJ 16 November 2026); only the certificate-sales act is still awaited. The UK CBAM exemption for EU, EEA and Swiss goods row cites HMRC's draft regulations of 23 November (not yet law). The summit row notes that the SPS and ETS texts were published on 26 November (House of Commons Library).
- **CBAM Exposure Tracker**: EU rules check dated 29 November 2026; the linking agreement texts noted as published on 26 November.
- **EU law and the Windsor Framework**: SPS and ETS texts noted as published on 26 November.
- `_data/dashboards.yml` "as at" lines updated for all three.

### v0.68.0 — 29 November 2026: Site index and search

*Robert, 29 November 2026 (WORK chat "Marketing, Branding and Creatives"): asked for a Site Index showing the whole structure, and a search box.*

- **Site index** at `/site-index/` (`site-index.md`): main pages; every briefing and paper PDF, grouped by type; Focus On issues; dashboards; tools; puzzles and guides; Learn explainers by theme; the elements; every blog post by month. It is built from the site's own data, so new content appears without editing the page.
- **Search** at `/search/` (`search.md`, `search.json`): searches titles, summaries and text of posts, Learn explainers, pages, elements, tools, dashboards and PDFs, entirely in the browser (no outside service, no tracking). There is a search box in the header on every page, and "Site index" and "Search" are in the footer.
- `_scripts/site_index/build.py` lists the self-contained HTML pages (tools, puzzles, dashboards, guides, Focus On issues) in `_data/static_pages.yml`; the deploy workflow reruns it before each build.
- PR check: confirms `search.json` is valid and the site index has content.

### v0.67.0 — 29 November 2026: share cards for every PDF, Climate now dashboard, nightly data feed, the Library

*Robert, 29 November 2026 (WORK chat "Marketing, Branding and Creatives"): yes to the thumbnail look and sizes, the 1am data refresh, a GB grid figure alongside NI, Treasury environmental tax receipts, and the sweep for a register.*

- **Share cards.** `_scripts/creatives/make_cards.py` renders page 1 of each of the 46 published PDFs into three branded JPEG cards (1200×627 for LinkedIn link previews and og:image; 1080×1080; 1080×1350) in `assets/creatives/<slug>/`, listed in `_data/creatives.yml`. Each post that links a PDF gains `card:`. Its `image:` (the share image) now points to the card where it was a generic photo, missing, or an SVG (LinkedIn does not show SVG); bespoke share cards and charts are kept (26 posts).
- **Climate now** (`tools/dashboards/climate-now.html`): NI and GB grid carbon intensity, Mauna Loa CO2, ERA5 global temperature, NI/UK/world carbon budgets, HMRC monthly environmental tax receipts and annual totals. Hand-checked figures in `data/live/kpis.json` (checked 29 Nov 2026); nightly figures in `data/live/latest.json`. Added to `_data/dashboards.yml`.
- **Deployment moves to GitHub Actions** (`.github/workflows/deploy.yml`): the site is built and deployed by Actions, with `_scripts/live/fetch_live.py` run before each build (nightly at 01:00 UTC and at the old scheduled-post times). No commits are made by the refresh. `publish-scheduled-posts.yml` is removed; its times are in the new workflow. **After merging, set Settings › Pages › Source to "GitHub Actions" and run "Deploy site" once.**
- **PR check** now reports (never fails on) whether each live feed answers.
- **The Library** (`_data/library.yml`): draft register of 105 items (posts, PDFs without a post, dashboards) with suggested sectors and regimes, for checking. Not yet shown on any page.

### v0.66.3 — 28 November 2026: home-page headline, Irish Sea slide replaced

*Robert, 28 November 2026 (Master List chat): yes to replacing the Irish Sea carbon bill slide before it expires on 2 December.*

- `_posts/2026-11-27-the-irish-sea-nuclear-fish-and-power.md`: `hero_eyebrow`, `hero_title`, `hero_lead` and `hero_until` (11 December 2026, 07:30) added, so the newest piece takes a "recent piece" slot. The home page shows the two newest unexpired pieces, so this replaces "The Irish Sea carbon bill" (24 November) now; "Carbon borders as industrial policy" keeps the other slot to 7 December. Lead wording taken from the post. No price button (not a CBAM post).

### v0.66.2 — 27 November 2026: X @RJPConsultingNI across the site

- `_config.yml`: `twitter.username` and `social.links` so jekyll-seo-tag emits twitter:site and sameAs for LinkedIn and X (the footer, contact page and home-page schema already carried X).
- `_layouts/post.html`: a follow line for @RJPConsultingNI under every post's call to action.
- Contact lines on five Focus On full pages, four tools and two guides now include X @RJPConsultingNI. (The Metals page's contact block comes from the launch-gate registry and was left alone.)
- `HOW-TO-POST.md`: contact-line rule including X.
- PDF build scripts (elements, Christmas decorations): contact lines include X for the next rebuild; published PDFs unchanged.

### v0.66.1 — 27 November 2026: launch-gate fix on the fabricator post

- `_posts/2026-12-01-bolts-brackets-and-tanks-…`: closing line said the CBAM Desk "offers fixed-price help". PI cover and AML supervision are not yet in place, so it now offers the free first call only.

### v0.66.0 — 27 November 2026: The Irish Sea: nuclear, fish and power

*Robert, 27 November 2026: "Ready to publish. First on the website with blog post now."*

- New post `_posts/2026-11-27-the-irish-sea-nuclear-fish-and-power.md` at `/blog/2026/11/the-irish-sea-nuclear-fish-and-power/`: summary of findings, our view on small and advanced modular reactors, what to do, related work.
- Branded PDF: `assets/briefings/2026-11-the-irish-sea-nuclear-fish-and-power-briefing.pdf` (22 pages, v5, after a final review panel).
- Photo: `assets/photos/foyle-fishing-boat.jpg` (K. Mitch Hodge, Unsplash, credited in the caption).
- Sources read 25–27 November 2026: MMO Sea Fisheries Statistics 2025 tables, DESNZ NI subnational electricity 2024, RIFE 31, NI Assembly questions and Official Report, GOV.UK, HMRC, DAERA, NIHE/BRE, NISRA and others listed in the PDF.

### v0.65.1 — 26 November 2026: AI statement (PATCH)

*Robert, 26 November 2026: "Go with B as a global rule and update any website policy to reflect this."*

- Every "Created with assistive technology including AI and re-checked against the official sources listed." line now reads "AI was used to lay out this document and to generate leads from the consultant's research, knowledge and questioning; figures were checked against the official sources listed." Changed in 21 posts, 61 element pages, the Carbon Ready Reckoner, the periodic table, Future Technologies, `/app/` and the PDF builders (`_scripts/elements/`, `_scripts/briefings/sps-deal/`, `_scripts/briefings/crown-dependencies/`), so the next build carries the new line.
- `HOW-TO-POST.md` and `HOW-TO-LEARN.md` now require the statement word for word.
- Not changed: PDFs already published keep the old line until they are rebuilt; the v0.45.1 entry below stays as the record of the earlier rule. The site has no separate AI policy page.

### v0.65.0 — 26 November 2026: The slurry vote, 56 to 14 (Focus on Agriculture)

*Robert, 26 November 2026: analyse the Assembly's vote on the UUP slurry motion and the Alliance response, check every fact, compare Wales, Ireland, the UK and the EU, brand the PDF from the Brand Manual, link my phosphorus, Lough Neagh, biomethane, pig and poultry pieces, and publish. "I support a better way."*

- New post `_posts/2026-11-26-the-slurry-vote-56-to-14.md` at `/blog/2026/11/the-slurry-vote-56-to-14/`: the motion and the Minister's answers, the farming case, the evidence, how neighbours handle closed periods, Lough Neagh, a party-by-party table, and "A better way" (Robert's position).
- Branded PDF: `assets/focus-on-agriculture/2026-11-slurry-vote/the-slurry-vote-56-to-14-briefing.pdf` (10 pages), built from the Brand Manual artifact (reverse lockup and split-circle cover, Fraunces, Source Sans 3, Source Serif 4, IBM Plex Mono); linked from the top and foot of the post.
- Six figures in the same folder (vote, AFBI modelling, closed-period timeline, flexibility spectrum, Lough Neagh phosphorus sources, phosphorus surplus flow) and a 1600 × 900 share card used as the post image and for X.
- Sources read 25 and 26 November 2026: the full Official Report of the 24 November debate with division lists (Ayes 56, Noes 14: 13 Alliance and People Before Profit); the Alliance, UUP and Farming Life statements in full; PBP and Green Party NI sites (no statement). Facts and comparators checked by three review agents and a fourth fresh-eyes sub-edit; all were AI.
- Not changed: the Focus on Agriculture November issue, dashboards and the Regulatory Horizon.

### v0.64.0 — 25 November 2026: Overseas Territories and carbon (for review)

*Robert, 25 November 2026: "In a similar manner prepare a briefing on the Overseas Territories."*

- New post `_posts/2026-11-25-overseas-territories-and-carbon.md`, branded PDF `assets/briefings/2026-11-overseas-territories-and-carbon-briefing.pdf` (built by `_scripts/briefings/overseas-territories/build_pdf.py`), short link `/go/territories/`.
- Covers: UK ETS shipping today and under the 2028 linking terms; UK ETS aviation (Gibraltar only, SI 2020/1265 Schedule 1); Gibraltar's agreement with the EU (signed 14 July 2026, provisionally applied; carbon pricing duty read in the Commission's proposal text, COM(2026) 91); the EU transhipment-port list (East Port Said and Tanger Med only); the Sovereign Base Areas; UK CBAM (Finance Act 2026 s.144); one academic point on routes.
- Sources read 25 November 2026 by an AI role-played specialist panel and listed in the post. Not confirmed, and said so in the post: entry into force of the Gibraltar agreement; final article numbering; real UK to territory services of 5,000 gross tonnage and above; any carbon price in other territories. Hansard and the parliamentary libraries would not open on the day.

### v0.63.1 — 25 November 2026: corrections to the Crown Dependencies briefing after two review panels

*Robert, 25 November 2026: put the briefing and the Lords note through two panels, one of them parliamentary libraries, and wait for their updates. Both panels were role-played by AI.*

- Citation corrected: the maritime rules are in Schedule 2A to the Greenhouse Gas Emissions Trading Scheme Order 2020, inserted by SI 2026/392; the voyage test is paragraph 7(2)(c).
- UK ETS Authority's July 2025 position now quoted in its own words ("may consider this in future, particularly if risks of gaming are realised"; no evidence then that gaming would follow), and extended to Overseas Territories as the response does. The main response's record of a respondent raising an Isle of Man stop is added.
- "Other UK islands" for the Scottish exemption. EU island relief: cruise ships excluded.
- Larne–Douglas: the start date is removed (the operator's page gives none) and a line added that ship tonnages have not been checked from the registers.
- Stopover table: a Great Britain to Ireland row added so the government's parity argument is visible; the distance percentages are cut; "I do not suggest any operator is doing or planning this" added.
- Context added: the Authority's membership and the Assembly's vote of 10 March 2026 (49 to 30).
- Search description no longer says a stop at Douglas "matters for Larne and Belfast freight".
- PDF rebuilt.


### v0.63.0 — 24 November 2026: Crown Dependencies, ferries and carbon

*Robert, 24 November 2026: write up the Crown Dependencies CBAM and ETS position as a briefing, add the stopover and warehousing or free port scenarios, and update the CBAM and ETS pages.*

- New post `_posts/2026-11-24-crown-dependencies-ferries-and-carbon.md`: UK ETS, EU ETS and UK CBAM for the Isle of Man, Jersey and Guernsey; the 2028 linking terms; the Douglas and Channel Islands stopover table; island warehouses and free zones; what is not settled. Short link `/go/islands/`.
- Sources read 24 November 2026: SI 2026/392 Schedule 2A (paras 3, 5, 6, 7, 15); UK ETS Authority interim response (July 2025) and main response (25 November 2025); DESNZ linking explainer (20 November 2026); HMRC CBAM policy summary (updated 23 November 2026); Finance Act 2026 ss.144 to 146; Directive (EU) 2023/959; Regulation (EU) 2023/956 Annex III (original text); Jersey Customs Directive 17; Steam Packet Larne page.
- Robert, 24 November 2026: the Douglas call is to be presented as an academic point, because the rule is expected to change. The section is headed and framed that way.
- Isle of Man free zone: gov.im page on international trade read on 24 November 2026 (duty and tax suspension regimes with customs approval); House of Commons Library CDP-2018-0211 records a free port on the island in 2018; current designation not confirmed.
- Branded PDF: `assets/briefings/2026-11-crown-dependencies-ferries-and-carbon-briefing.pdf` (3 pages), built from the post by `_scripts/briefings/crown-dependencies/build_pdf.py` with the logo and fonts in `assets/`; linked from the top of the post.
- Distances in the post are straight-line figures calculated for it, labelled as such. Vessel tonnages are not stated because only secondary sources were found.
- Two specialist panels (customs; maritime) were role-played by AI on 24 November 2026; their unverified points are listed in the post under "What is not settled" and in the project doc.
- CBAM Desk: new "Isle of Man, Jersey and Guernsey" line under What's changing.
- 2028 ETS horizon: islands bullet added to the GB–NI ferry case. Irish Sea carbon bill: Larne–Douglas bullet added.
- Not changed: the Exposure Tracker tables, the Transport dashboard and the Regulatory Horizon (script-built or duplicated in embedded data).

### v0.62.1 — 24 November 2026: Install button fixed on /app/

*Robert, 24 November 2026: "Install on this device button doesn't work."*

- Cause: the button was meant to stay hidden until the browser offered an install prompt, but the site's `.btn` style overrode the `hidden` attribute, so it showed everywhere and did nothing on iPhone, iPad and Safari, which never offer that prompt.
- Fix (`app.md`, `assets/js/app.js`): the button now always does something. Where the browser offers an install prompt (Chrome and Edge) it opens it. Everywhere else it shows the steps for that device (iPhone and iPad: Share, then Add to Home Screen; Mac Safari: File, then Add to Dock). It hides itself once the app is installed and opened from the home screen.
- `sw.js` cache name bumped to `carbon-ready-v2` so devices pick up the new script.

### v0.62.0 — 24 November 2026: Carbon Ready – Two Regimes web app; CBAM wording dated 24 November

*Robert's decisions in WORK chat, 24 November 2026, after the five-panel app review (project doc `Work-files/mobile-app-five-panel-review-2026-11-24.md`).*

- New page `/app/` (`app.md`): "Carbon Ready – Two Regimes", a launcher for seven tools (Is it a CBAM good?, UK CBAM Countdown, CBAM data checklist, CBAM Exposure Tracker, Carbon Ready Reckoner, Which EU rules apply to me?, Incoterms Chooser), a dated rules box, install instructions, and the free first call as the only call to action. No prices.
- Installable and offline: `manifest.webmanifest`, `sw.js` (same-origin only; pages are fetched fresh when online and served from the device only when offline), `assets/js/app.js`, icons in `assets/app/` made from `assets/brand/mark.png`. `_layouts/default.html` links the manifest and sets the theme colour. No third-party requests, no analytics, no data leaves the device.
- Privacy: new section on the installable web app and on keyboard dictation; date updated. Tools page: a line linking to `/app/`.
- CBAM wording, checked against GOV.UK on 24 November 2026: HMRC published draft legislation for the EU, EEA and Swiss-origin exemption on 23 November 2026 and updated its CBAM policy summary the same day. Royal Assent is expected after 1 January 2027, with retrospective effect; not law yet. Dated update added to the CBAM Desk, the CBAM Exposure Tracker (summit paragraph, three table cells, and the embedded data), both home-page CBAM slides, Working with me, and the 21 November carbon-deal post. The Tracker now reads "UK rules checked 24 November 2026; EU rules checked 11 November 2026".
- Not changed here: `tools/uk-cbam-countdown.html` (updated in v0.61.0), the Regulatory Horizon and EU law dashboards (built from data files; `horizon.json` line 60 still says "until exempting regulations are made"), Services, the checklist, the sample review and the Incoterms Chooser.
- To come in later pull requests: two-regime readiness check, threshold running total, on-device bill and invoice reading, full test of the Carbon Ready Reckoner.

### v0.61.0 — 24 November 2026: Countdown customs wording, Larne correction, policy pair published

*Robert's answers on the Master List, 24 November 2026 (cards x-cop31-panel-09, x-larne-dac-corrections, x-policy-series-yesno).*

- UK CBAM Countdown: the page no longer states as fact that goods arriving in NI from Ireland or the EU are UK CBAM imports. It now says this is a customs question and repeats that the UK intends to exempt EU-origin goods from 1 January 2027 (not law). Three lines and the footer changed.
- Larne direct air capture piece: dated update that the 1,500 tonne plant did not go ahead (CO2CirculAir to Robert, 23 November 2026).
- Policy series: "The Irish Sea carbon bill" and "Carbon borders as industrial policy" switched on and dated 24 November 2026. Their summit lines were updated on 21 November (PR 76). Facts otherwise checked to 30 October 2026, as each piece says.
- Launch gates unchanged: `pi_cover`, `aml_supervised` and `vat_registered` all false.

### v0.60.0 — 23 November 2026: trust and terms (decisions 01–04)

*Robert's decisions, 23 November 2026, in the website decisions doc.*

- VAT: footer and CBAM Desk read the `vat_registered` switch. While false: "Prices exclude VAT. VAT registration is in process." (Robert's wording.)
- Footer on every page: trading name (Robert J Park Consultancy), sole trader, business address, ICO registration ZC306378, link to the new Terms and complaints page. New `_config.yml` keys: `trading_name`, `address`, `ico`.
- New `terms.md` at /terms/: business clients only, quotations and letters of engagement, scope of advice, complaints route. Linked from the footer and the contact page.
- About: CIPR since 2017; "Internal audit modules, Chartered Institute of Internal Auditors, 2023"; "published papers (2002 and 2004)" without a count. FRSA and IoD confirmed current.
- Working with: Associates section removed (recruitment shelved).
- Privacy: ICO registration number; the Carbon Ready Reckoner and Future Technologies added to the storage table; date updated.
- CBAM Desk: rules checked 23 November 2026 (EU certificate sales from 1 February 2027 rechecked on the Commission's site); a "Bookable now / Opening shortly" box and an "NI metal fabricator? Your three questions" panel at the top; search description no longer shows held prices; duplicate check line removed; "the template version is free" now reads "being prepared".

### v0.59.0 — 23 November 2026: NI carbon budgets tracker

*Robert, 23 November 2026: "build the carbon budgets".*

- New `tools/dashboards/ni-carbon-budgets.html`, built by `_scripts/dashboards/budgets_build.py` in the house dashboard style. It covers the budget ladder (levels derived from DAERA's 2024 net figure of 18.4 Mt and its 29.4% fall), emissions by sector and the change since the base year, and the dated status of each duty under the Act. The fourth budget was consulted on at 77%; no regulations had been found as at 23 November 2026.
- Listed on /dashboards/ under "Rules and deadlines".
- To follow: a year-by-year series and a council panel, from DAERA's inventory and local-authority tables (the XLSX files).

### v0.58.0 — 23 November 2026: publishing block on unchecked claims

*Robert, 22 November 2026 (Q6), confirmed 23 November: "Add."*

- `.github/workflows/pr-check.yml`: a new step fails the check if the built site (future-dated posts included) contains a draft marker such as `[verify`, `[confirm`, `[link the`, `[number to add`, `[source]` or `Draft note:`. Drafts in `_drafts/` are never built, so they can keep their markers.

### v0.57.1 — 23 November 2026: council waste dashboard made visible

*Robert, 23 November 2026: "Merge 121. Dashboard to be made visible."*

- `tools/dashboards/ni-council-waste.html`: noindex removed and the draft notice taken out; rebuilt by `waste_build.py`.
- `_data/dashboards.yml`: listed under "Public realm and the economy", with a new 640×400 thumbnail.
- `services.md`: "(draft)" removed from the link.

### v0.57.0 — 23 November 2026: Land, water and waste; council waste dashboard (draft)

*Robert, 23 November 2026: "Show me the Land water waste service area and the dashboard - ensure the branding is used!"*

- `services.md`: "Water, waste and packaging" and "Contaminated land" merged into one **Land, water and waste** section, third in the list, led by land. The delivery table keeps both models: land led by Robert with a multidisciplinary team; water, waste and packaging collaborative.
- New `tools/dashboards/ni-council-waste.html`, built by `_scripts/dashboards/waste_build.py` with the same brand bar, fonts and styling as the other dashboards. Marked `noindex` and not yet on /dashboards/. Every figure is now calculated from DAERA's LAC municipal waste time series CSV (Open Government Licence), supplied by Robert on 23 November and saved in `data/dashboards/ni-council-waste/`. The 2024/25 results match DAERA's published headline figures (NI household recycling 51.0%, landfill 14.0%). 2025/26 is shown as provisional. To refresh, replace the CSV and rerun the script.

### v0.56.0 — 23 November 2026: Policy and law reform page

*Robert, 22 November 2026: "a separate policy on law reform page. I think that's worth doing, and importantly say they are not client funded. It is of interest to me as a practitioner."*

- New `policy-and-law-reform.md` at `/policy-and-law-reform/`: why the work exists, a plain statement that it is not client-funded, current strands (dormant law register, the 1997 contaminated land regime, the Public Realm Bill, climate law, consultation responses), drafting and devolution approach.
- Lists only work already published on the site. Whether to name drafts in progress (National Infrastructure Bill) is Robert's call: marked in an HTML comment.
- Linked from Services (public affairs free tools line) and the Policy series intro. Not added to the main menu.
### v0.55.2 — 23 November 2026: consultancy X account

*Robert, 22 November 2026: "update the website to include the new X account for the consultancy, because I spotted that's missing on the website and on the contacts details."*

- `_config.yml`: `x` and `x_handle` for @RJPConsultingNI. Robert's personal X account stays off the site.
- `_layouts/default.html`: footer link to X on every page; X added to the schema.org `sameAs` list beside LinkedIn.
- `contact.md`: an X line after LinkedIn.
- Supersedes the unmerged branch `v0.52.1-x-link`, which can be deleted.

### v0.55.1 — 22 November 2026: Reckoner linked from CBAM Desk

*Robert, 22 November 2026: "Link Ready Reckoner to CBAM Desk."*

- `cbam-desk.md`: after the data checklist line, a link to the Carbon Ready Reckoner, described as a whole-site first estimate and expressly not a CBAM product calculation.

### v0.55.0 — 22 November 2026: Carbon Ready Reckoner, Services rewrite, poultry and radon at 10:00 on 23 November

*Robert, 22 November 2026: "Merge the poultry branch, publish at 10am. Publish the Radon post at the same time. Create a page for the Ready Reckoner and publish it now and create a tile on the front page. Services page needs PFAS, water/waste/packaging and energy costs", and "include pollution: atmospheric, water, land and public realm, such as noise or light".*

- Merged `poultry-life-cycle-briefing` (v0.48.0). Poultry post re-dated from 25 Nov 07:30 to **23 Nov 10:00** (`_posts/2026-11-23-low-carbon-meat-high-phosphorus-problem-ni-poultry.md`).
- Radon post moved from 1 Dec 07:30 to **23 Nov 10:00** (`_posts/2026-11-23-radon-…`). Its URL stays in `/blog/2026/11/`, which is where `/go/radon/` already pointed.
- `publish-scheduled-posts.yml`: new daily run at 10:05 UTC so posts dated 10:00 go live then (10:05 GMT in winter, 11:05 BST in summer).
- New tool `tools/carbon-ready-reckoner.html`: the Carbon Ready Reckoner v2.1 (DESNZ 2026 factors, NI all-island electricity with supplier fuel mix). Ported from the 18 Nov build; Google Fonts replaced with the site's local fonts, site brand bar and provenance line added; inputs stay in the browser.
- Home page "Try it before you talk to anyone": Reckoner tile first. Tools page: Reckoner entry first.
- `services.md` rewritten around eight service headings with a delivery table: new **Water, waste and packaging** (third, with tools, dashboards and reading), **Energy costs and ESOS**, **Pollution and environmental health** (air, water, land, public realm: noise, light, litter, fly-tipping), **PFAS**; Contaminated land notes Part III never commenced. Prices unchanged; new lines quoted per job.
- `tools/future-technologies.html`: footer sentence that was repeated five times now appears once.

### v0.32.1 — 21 November 2026: Christmas decorations post updated after the UK–EU summit (PATCH)

*Scheduled run, 21 November 2026. Branch `v0.32.1-christmas-summit-update`; Robert merges.*

- `_posts/2026-11-16-deck-the-halls-check-the-rules.md`: dated "Updated 21 November 2026 after the UK–EU summit" line under the status note; tree-movement table gains a "Planned from 1 March 2028, if ratified" column (SPS explainer and horticulture guidance); "Next." paragraph rewritten (SPS concluded 20 Nov, aimed at 1 March 2028, not law; rules stand for Christmas 2026 and 2027; enforcement tightening agreed 10 Nov; earlier "tree species restrictions will disappear" line not repeated in the summit papers); CBAM paragraph adds the UK's stated intention to exempt EU-origin goods from 1 Jan 2027 (DESNZ explainer; not law) and the expected EU exemption for UK goods from 2028; Forced Labour sentence now cites Joint Committee Decision No 4/2026 of 10 Nov 2026 (applies in NI from 14 Dec 2027); rules-table rows for trees and foil; carol verses 5 and 6; new "UK–EU summit" source line.
- `_scripts/briefings/christmas-decorations/build.py`: matching matrix rows and KPIs (new 1 Mar 2028 tile); "updated 21 November 2026" on cover, footer and dashboard; PDF footer and dashboard page now print the /go/christmas short link instead of a long URL, with the dashboard as hyperlinked text; `{% post_url %}` links now resolve in the PDF. Rebuilt charts (unchanged), dashboard, rules-matrix CSV and PDF (21 pages).
- `go/christmas/index.html`: new short link to the post (`utm_source=linkedin&utm_medium=post&utm_campaign=christmas-summit-update`), same pattern as the other /go/ pages.
- Not changed: product safety, glitter/REACH, packaging and green-claims rows (the summit papers as read on this site did not touch them). S.I. 2026/816 (England fixed penalties £5,000 and £750 from 1 Sep 2026) still not confirmed on legislation.gov.uk: the page could not be opened in this run, so figures and the "in-force date to be confirmed" source note stand.
- Verification note: the GOV.UK summit pages could not be re-opened in this unattended run; the summit facts follow this site's own reading of them on 20–21 November (summit, SPS and carbon-deal posts and the SPS briefing).

### v0.45.2 — 21 November 2026: agriculture post updated after the UK–EU summit

*Scheduled run, 21 November 2026. On a branch for Robert's sign-off; not merged until he says so in chat.*

- `_posts/2026-11-02-save-local-agriculture-stop-offshoring-our-food.md`: five-point check against official sources and body corrected. (1) SPS agreement concluded 20 November, aimed at 1 March 2028, not law yet (GOV.UK key documents). (2) UK intends to exempt EU/EEA/Swiss-origin goods, including fertiliser, from the UK CBAM from 1 January 2027, regulations not yet made; carbon markets due to link from 2028 (DESNZ explainer). (3) Ammonia strategy still unpublished; DAERA business plan commits an updated Ammonia Strategy to the Executive by 31 March 2027. (4) NAP 2027–2030 consultation closed 7 September, no outcome published; Executive approval targeted by 31 March 2027. (5) EUDR applies in full in NI from 30 December 2026, DAERA page updated 12 November. Fuller update note at the top replaces the short one, `last_modified_at` set, section heading changed to "about eighteen months", hero_lead rewritten, six official sources added. Dropped the "Strategic Ammonia Reduction Programme" name, which I could not find in any DAERA document; now "updated ammonia strategy", DAERA's own wording.

### v0.54.0 — 22 November 2026: the law on every element

*Robert, 22 November 2026: "on each element provide a legal briefing for its source, how to handle it, how it forms compounds, how it affects climate, carbon and the environment". All 118 now.*

- `_data/element_law.yml`: a legal briefing for all 118 elements (source; handling; compounds; climate, carbon and environment; not yet verified; sources), written against a checked legal frame for NI, the UK and the EU under the Windsor Framework.
- `_layouts/page.html`: any page with `element:` in its front matter now shows a "Law and handling" section from the data file, so new deep dives pick it up without edits.
- New page `/learn/elements/law/` with all 118 briefings, for elements that do not yet have a deep dive. Linked from the Learn page.
- Research notes as at 22 November 2026, not legal advice. Hazard classifications for some elements come from secondary copies of CLP Annex VI and are flagged for checking.

### v0.53.0 — 22 November 2026: element deep dives, batch 2 (27 more), plus quirks, engineering, politics and commerce

*Robert, 22 November 2026: "keep writing papers and deep dive them for quirks as well as the wider application in climate, soil, engineering, politics, commerce".*

- 27 new pages: He, Be, B, Ne, Ar, Sc, Ti, V, Ga, Ge, Sr, Zr, Nb, Pd, Rh, Pt, Ir, Sn, Sb, I, Cs, Ba, Nd, Ta, W, Au, Bi. 59 of 118 now up.
- Every page, including the first 32, now has Engineering, Politics and trade, Commerce and Quirks sections (`_scripts/elements/deep_c.py`, `deep_supp.py`).
- Learn wording updated.
- The periodic table's click panel now shows each element's quirks at the end of its Briefing tab (from `data/periodic-table/deep.json`).

### v0.52.0 — 22 November 2026: the future technologies map

*Robert, 21 November 2026: publish the map and articles to the Learn section, as a pull request, when all 169 are done.*

- New tool `tools/future-technologies.html`: 169 technologies in 13 maps, network, grid, pathway and list views, hover descriptions and a sourced article on every technology, with a "How this map was made" note and author statement.
- D3 7.9.2 served from `assets/js/` rather than a third-party CDN.
- Learn page: new "Future technologies" section above the explainers. Tools page: new entry.
- Short link `/go/futuretech/`.
- Two review panels (facts and law; reader and site), 22 November 2026. Fixed before publishing: EU CBAM stated consistently as not applying in NI with customs-specialist lines; PPWR dates; food waste threshold (5 kg since 2017); planning route for cavern storage; law labels reworded as research notes; mobile article panel; keyboard access to the list view; chip contrast; og tags.

### v0.51.0 — 22 November 2026: element deep dives, batch 1 (32 elements), with readers' contributions

*Robert, 21 November 2026: "deep dive on all elements with the focus on climate, carbon, land, soil, health and everything we co-work on", one page per element, about 400 words, our work first; and "I'd like people that visit the site to add their own knowledge too".*

- New pages at `/learn/elements/<name>/` for 32 elements (H, C, N, O, F, Na, Mg, Al, Si, P, S, Cl, K, Ca, Fe, Cu, Zn, Mn, Ni, Co, Li, Pb, Hg, Cd, As, Cr, Se, Mo, Rn, U, Ag, Br): climate and carbon, land soil and water, health and safety, industry and supply, Northern Ireland where relevant, remarkable compounds, discovery. Index at `/learn/elements/` lists all 118 with the rest marked coming soon.
- Readers' contributions: every page has an "Add what you know" box that opens a pre-filled email. Approved notes go in `_data/element_notes.yml` and show under "From readers". Static site, no third-party scripts, nothing stored by the site.
- The periodic table's click panel links to each deep dive (`data/periodic-table/deep.json`). Learn links to the index.
- Text in `_scripts/elements/deep_a.py` and `deep_b.py`; rebuild with `python3 _scripts/elements/build_deep.py .`.

### v0.50.0 — 22 November 2026: Elements of the land posts released on a schedule

*Robert, 21 November 2026: "just get ready to publish them". Ready on merge; nothing goes out until merged.*

- `published: false` removed from the eight element posts. They go live one a day at the noon rebuild: phosphorus 24 Nov, nitrogen 25, sulfur 26, fluorine 27, antimony 28, magnesium 29, carbon 30 Nov, radon 1 Dec.
- All "(check)" items cleared: EH40 values re-read against HSE EH40/2005 (stibine has no WEL, corrected); SF₆ switchgear dates from Article 13 of Regulation (EU) 2024/573; China antimony announcements cited by number with status as at 21 Nov 2026; Technical Booklet C and AMD 7 (2022) for radon; EU CRCF Delegated Regulation (EU) 2026/285 for rock weathering.
- PDFs rebuilt to match.
- The periodic table now switches each series link from the PDF to the post automatically from 12:30 on the post's date (`post_live_from` in the data), so no rebuild is needed as each post goes out.
- Antimony post (28 Nov): China's US export-ban suspension ends 27 Nov; update the paragraph if MOFCOM publishes a change.

### v0.49.3 — 21 November 2026: the periodic table as a dashboard, announced on the blog

*Robert, 21 November 2026: "it should be a dashboard, announced on the blog in learn too".*

- New "Learn and reference" group on `/dashboards/` with the periodic table card (thumbnail `assets/dashboards/periodic-table.jpg`).
- Announcement post "A briefing on every element" (live on merge), linked from the tool, the dashboard card and the Learn page.
- Fix: the tool linked the eight series names to held posts, which returned 404. It now links to the PDFs until each post is published. When a post is released, rerun `python3 _scripts/elements/build_table.py .` so its `post_live` flag turns on.

### v0.49.2 — 21 November 2026: the elements on the Learn page

*Robert, 21 November 2026: "add it to learn as well".*

- New "The elements" section at the top of `/learn/`: the full periodic table graphic (linking to the tool), a short guide to the interactive table, and the eight element briefing PDFs. The existing "Go further" link stays.

### v0.49.1 — 21 November 2026: new hover lines for every element

*Robert, 21 November 2026: "Add them to the dynamic periodic table", after reviewing the doc "Elements of the land: a short description for every element".*

- Every element's hover line (and the line under its name in the click panel) now says what it means for climate, greenhouse gases, the atmosphere, land, soil, water and health. Text in `_scripts/elements/hover.py`; rebuild with `python3 _scripts/elements/build_table.py .`.
- The table graphics in the posts and PDFs are unchanged.
- Still to confirm against primary sources: the Chernobyl, Sellafield and Sperrins references; superheavy lifetimes are approximate.

### v0.49.0 — 21 November 2026: a briefing for every element

*Robert, 21 November 2026: "a briefing on every element and how it is in nature, climate, pollution, manufacturing, health etc. Even the most unstable ones."*

- `tools/periodic-table.html` now opens each element on a **Briefing** tab: discovery and stability, in nature, climate, pollution, manufacturing and uses, health, hazards and handling. The five context tabs and, for the eight featured elements, the safety and compounds tabs remain.
- All 118 elements covered, including each superheavy element (104–118) with where and when it was made, what it is named after and how long its longest-lived isotope lasts. Their hover lines are now specific to each element.
- Text in `_scripts/elements/briefings_a.py` to `briefings_d.py`; rebuild with `python3 _scripts/elements/build_table.py .`.
- Hazard lines give headline CLP classifications and UN numbers only; they were written from standard references and have not each been re-read against CLP Annex VI and ADR for this draft. Superheavy half-lives are approximate.

### v0.48.0 — 21 November 2026: Elements of the land (eight briefings and the interactive periodic table)

*Robert, 21 November 2026: learning briefings for the blog and LinkedIn on phosphorus, nitrogen, sulfur, fluorine, antimony, magnesium, carbon and radon, each with the full periodic table, its COSHH, UN numbers, risks as the element and the compounds met in nature, manufacturing and the climate; plus a periodic-table tool. All eight posts are `published: false` until Robert says go in chat.*

- New tool `tools/periodic-table.html`: all 118 elements, hover description, click panel with environmental, engineering, geological, chemical and land context; safety (CLP, EH40 WELs, UN numbers) and compounds tabs for the eight featured elements; deep links by symbol (e.g. `#rn`). Data in `data/periodic-table/elements.json`.
- Eight posts dated 24 November to 1 December 2026 (held), each with the full-table graphic (`assets/learn/periodic-table-*.svg`, PNG for sharing) and a 4-page PDF in `assets/briefings/elements/`.
- Build scripts in `_scripts/elements/` (`build_table.py`, `build_posts.py`, `build_pdfs.py`): edit `featured.py` or `contexts.py`, then rerun all three so the tool, posts and PDFs agree.
- Linked from Tools and from Learn ("Go further"). Short links for LinkedIn: `/go/phosphorus/`, `/go/nitrogen/`, `/go/sulfur/`, `/go/fluorine/`, `/go/antimony/`, `/go/magnesium/`, `/go/carbon/`, `/go/radon/` and `/go/elements/` (the tool).
- Values marked "(check)" in the safety tables, the SF₆ switchgear dates, the enhanced-weathering methodology line and the China antimony announcement links must be confirmed before any post is published.

### v0.45.2 — 21 November 2026: photo on the Larne piece

*Robert, 21 November 2026: add a photo, "do that and find one".*

- New `assets/photos/east-antrim-towards-the-coast.jpg`: a crop of Robert's own east Antrim photo (already on the site as `boundary-hedge-east-antrim.jpg`), web-sized, no location data.
- Added to the top of "Larne already has taken carbon out of the atmosphere" and as its share image; the PDF is rebuilt with the photo on page 1.

### v0.45.1 — 21 November 2026: Larne post time corrected

- The post was dated 20:15 and the merge built at 20:11, so the page was held back as a future post. Time moved to 20:00 so it publishes at once.

### v0.45.0 — 21 November 2026: Larne direct air capture piece

*Robert, 21 November 2026: "publish on the website, the blog, add into learn too".*

- New post "Larne already has taken carbon out of the atmosphere", with the three-page branded PDF in `assets/briefings/` and two diagrams (how it works; what went in and what came out).
- Learn, "Carbon capture and carbon negative": one bullet under "Why it matters in Northern Ireland" on the Larne trial, linking to the post, and its source added. The page's `checked` date is unchanged because the rest was not rechecked.
- Figures are the developer's own, from its report of 27 June 2025 on GOV.UK. Not confirmed: whether the plant has since moved to Belfast.

### v0.48.0 — 21 November 2026: the poultry life cycle briefing

*Robert, 21 November 2026: "publish it on the website with a blog". Post dated 25 November 2026 07:30, so it appears at the noon rebuild that day unless the date is changed.*

- New post "Low-carbon meat, high-phosphorus problem: the poultry life cycle in Northern Ireland" (`_posts/2026-11-25-low-carbon-meat-high-phosphorus-problem-ni-poultry.md`), the accessible version of the briefing.
- New folder `assets/poultry/2026-11/`: the 9-page branded briefing PDF, the social card and seven chart images.
- The briefing was checked by two review panels on 21 November 2026 (fact-check and practitioners); open checks are listed on page 9 of the PDF and claims not yet checked are in italics in the post.

### v0.44.2 — 21 November 2026: summit lines in the two held policy posts

*Scheduled run, 21 November 2026. Both posts stay `published: false` until Robert says go in chat.*

- "The Irish Sea carbon bill": summit lines checked against the Joint Statement of 20 November 2026 (Council ST 16174/26, paras 48–50) and the DESNZ linking explainer; facts-checked date, permanence bullet and recommendation 3 updated; Lovguiden mirror replaced with the Council and GOV.UK copies; ETS2 wording no longer implies Ireland has an exemption.
- "Carbon borders as industrial policy": linking lines updated (argument in brief, checked date, then-and-now intro and row, Government linking cell, who-decides row, EU member states row, NI bullet); "Both CBAMs apply as planned until each side legislates" added; "exempt" wording removed where no regulations are made; summit sources added. Body about 5,070 words (over 4,000, as Robert asked).

### v0.44.1 — 21 November 2026: hedge post published at once

*Robert, 21 November 2026: "merge and publish".*

- "Who cuts the hedge?" post time moved from noon to 06:30 so it publishes on merge instead of waiting for the noon rebuild.

### v0.47.0 — 21 November 2026: the 2028 ETS horizon briefing

*Robert, 21 November 2026: "do the same that we done for CBAM on the ETS agreements".*

- New post `the-2028-ets-horizon`: what the 20 November 2026 UK–EU linking agreement does, eight NI cases (power, ferries, UK ETS manufacturer, small emitters, energy-from-waste, aviation, CBAM goods, bills and ETS2), where firms may switch, a 13-question checklist and dates to watch.
- New flow chart `assets/briefings/ets-2028/flow-ni-ets.svg` in the brand palette with the logo (builder `_scripts/briefings/ets-2028/flow.py`, spec `flow.json`).
- New PDF `assets/briefings/2026-11-the-2028-ets-horizon-briefing.pdf` (6 pages; builder `build_pdf.py`).
- Home-page headline slide (newest piece, slot 4) until 5 December 2026; the CBAM horizon slide moves to slot 5.
- Reviewed by a legal and sources panel and a practitioner panel; flagged: unpublished treaty text, NI energy-from-waste contradiction in the DESNZ explainer, ETS2 date, surcharge pass-through.

### v0.46.1 — 21 November 2026: CBAM horizon on the home page

*Robert, 21 November 2026: "put it on the front page".*

- Home-page headline slide for `the-2027-cbam-horizon` (slot 4, newest piece), expiring 5 December 2026 07:30 UTC; CBAM Desk button from site settings.

### v0.46.0 — 21 November 2026: the 2027 CBAM horizon briefing

*Robert, 21 November 2026: panel-reviewed briefing on NI's two carbon borders.*

- New post `the-2027-cbam-horizon`: where UK and EU CBAM stand, eight NI cases (including electricity), switching to GB supply 2027 onwards, a flow chart and a 12-question route checklist, and a note on biomethane and digestate.
- New flow chart `assets/briefings/cbam-2027/flow-ni-import.svg` in the brand palette with the Robert J. Park logo (builder `_scripts/briefings/cbam-2027/flow.py`, spec `flow.json`).
- New PDF `assets/briefings/2026-11-the-2027-cbam-horizon-briefing.pdf` (6 pages; builder `build_pdf.py`).
- Reviewed by a legal and sources panel and a trade-routes panel; corrections applied (exemption described as intended, not agreed; electricity wording per the SoS letter of 5 March 2026; downstream extension marked as a proposal).

### v0.45.1 — 21 November 2026: provenance line

*Robert, 21 November 2026: global replacement.*

- The "drafted with AI assistance … nobody professionally qualified has reviewed it" lines now read "Created with assistive technology including AI and re-checked against the official sources listed." Changed in the SPS deal, carbon deal and UK–EU summit posts, the SPS PDF builder, and both PDFs (rebuilt). The summit post and PDF keep their note that official pages were read through a summarising tool.

### v0.45.0 — 21 November 2026: SPS dashboard and post layout fix

- New dashboard `tools/dashboards/ni-sps-food-trade.html` (built by `_scripts/dashboards/build_sps.py`; CSVs in `assets/dashboards/sps-deal/`; thumbnail `assets/dashboards/ni-sps-food-trade.jpg`), listed on /dashboards/ and linked from the SPS post.

- SPS deal post: the "Gains" and "Losses and risks" cards were not closed (indented closing tags), so the rest of the article rendered in a narrow right-hand column. Closing tags unindented, with a blank line after each list.

### v0.44.0 — 21 November 2026: who cuts the hedge?

*Requested by Robert, 21 November 2026 ("I'm happy go ahead").*

- New post: "Who cuts the hedge? Roads, verges and ditches in Northern Ireland" (`_posts/2026-11-21-who-cuts-the-hedge-northern-ireland.md`). Who is responsible for roadside hedges, verges and ditches, who pays, who regulates, and where the law is silent. General information, not legal advice.
- New briefing: `assets/briefings/2026-11-who-cuts-the-hedge-briefing.pdf` (3 pages, house briefing layout, hyperlinked sources).
- New photo: `assets/photos/boundary-hedge-east-antrim.jpg`, Robert's own, cropped, web-sized (1600 px) and saved without location data.
- Goes live when this branch is merged: the post is dated 21 November at noon and carries no `published: false`.

### v0.44.0 — 21 November 2026: SPS deal post and full briefing

- New post, *The SPS deal: what Northern Ireland gains, what it gives away* (`_posts/2026-11-21-the-sps-deal-what-it-means-for-northern-ireland.md`), dated 07:00 so it publishes on merge. Covers the 20 November UK–EU SPS agreement for NI, with DAERA and NAEI figures on farm output, food processing, emissions, carbon intensity, sales by destination and inputs by origin, and an explainer on 1990 EU intervention stores.
- Full briefing PDF (19 pages, A4): `assets/briefings/2026-11-the-sps-deal-ni-briefing.pdf`, built by `_scripts/briefings/sps-deal/build_pdf.py` from `briefing.md` (the Claude Doc export).
- Five charts in `assets/briefings/sps-deal/`, built by `_scripts/briefings/sps-deal/charts.py` from `data.json`.
- Short link `/go/sps/` (LinkedIn UTM tags).
- Corrected after two role-played review panels (21 November): NI v UK economy shares now like for like (DAERA Statistical Review 2024); 2024 farm output revised to DAERA's August 2026 figures; GB described as losing most SPS checks but still facing customs; pigmeat claim removed; carbon intensity caveats on beef/dairy split and prices; projection given as a range; intervention-stores history tightened; legal points corrected (applicability motion, not Stormont Brake; CBAM exemption as planned, not law; GB–NI pork under the UK Internal Market Scheme); the 'vassal state' wording made neutral. Acronyms spelt out at first use, with a 'Terms used' box in the post and the briefing.

### v0.43.2 — 21 November 2026: carbon deal post, price gap and party positions corrected

- Carbon deal post: the carbon price gap corrected from "£9 to £11 a tonne" to about £9 a tonne of CO2 at the 20 November exchange rate, stated as conditional on the UK price rising to the EU level. Party positions now dated and sourced (Conservatives, 1 April 2026; government ending Carbon Price Support from April 2028, HCWS1519). Correction note added.

### v0.43.1 — 21 November 2026: carbon deal post made easier to read

- Carbon deal post: new title ("who pays, who gains, and what Northern Ireland loses"), a short-version box, four tool tiles, a dated timeline, two new charts (charge per tonne; share of NI emissions the deal touches), six photos from the site library, one card per type of business each with a link to the matching tool or dashboard, For and Against cards, and buttons to the CBAM Exposure Tracker and CBAM Desk.
- The biomethane subsection now links to the full response page and is shorter. No facts or figures changed.
- Timeline styles added to the stylesheet.

### v0.43.0 — 21 November 2026: biomethane response on the public sector pages

- New consultation response page: "Will Northern Ireland's manufacturers buy biomethane? Only if it counts where they report" (response to DfE's Biomethane Business Case request for information, sent 19 November 2026), with the response as a branded PDF.
- The page carries an update dated 21 November 2026: a correction on the UK ETS Authority's consideration of grid biomethane, and the effect of the UK–EU summit.
- Consultation responses index: entries can now show "closes" for a consultation that is still open; lead sentence amended to match.

### v0.42.3 — 21 November 2026: biomethane response in the carbon deal post

- Carbon deal post: new subsection "What I have said to Stormont about it", summarising Robert's response to DfE's biomethane business case request for information (19 November 2026) and his position for the strategy consultation (closes 15 December 2026).

### v0.42.2 — 21 November 2026: what is bad for Northern Ireland

- Carbon deal post: new section "What is bad for Northern Ireland" (carbon cost without a fall in power cost, loss of the edge over GB on the EU border charge and on food, ferry costs, a year of charge and paperwork, rule-taking, the GB-only electricity relief, and what is left unsolved).
- Summit post: new paragraph "Where Northern Ireland loses", linking to it. The PDF is unchanged.

### v0.42.1 — 21 November 2026: summit sweep, second pass

- CBAM Exposure Tracker: both comparison tables now give the post-summit position (intended UK exemption for EU, EEA and Swiss-origin goods from 1 January 2027; EU exemption expected 1 January 2028; neither is law). Corrects "approved by both Houses".
- CBAM Desk: worked example notes the position for EU-origin coil in 2027.
- ESG regime tracker: ETS linking and NI electricity rows updated; the secondary source replaced with the DESNZ explainer.
- NI Regulatory Horizon: summit row closed as held; four rows added (H069 to H072) for the intended UK exemption, the link, the SPS date and the first joint surrender. Page and CSV rebuilt.
- EU law and Windsor Framework dashboard: summit tile, timeline entry and the agri-food and emissions trading rows updated in the page and in `_scripts/dashboards/eu_build.py`.
- `/go/summit/` now points to the summit post.
- The two held posts (Irish Sea carbon bill; carbon borders as industrial policy) have their summit lines updated and stay unpublished.

### v0.42.0 — 21 November 2026: UK–EU summit briefing post and site sweep

- New post `_posts/2026-11-21-the-second-uk-eu-summit-what-was-agreed-and-what-it-will-take.md` with briefing PDF `assets/briefings/2026-11-the-second-uk-eu-summit-briefing.pdf` (4 pages): the summit outcome in technical and political terms. Political statements are from press reports and labelled as such.
- Carbon deal post extended (biomethane, electricity and the EU CBAM, chemicals, glass, ceramics and pharmaceuticals) and corrected after four rounds of AI-assisted review; dated to publish on merge.
- Sweep of pre-summit wording: home-page slides, CBAM Desk, UK CBAM countdown, CBAM Exposure Tracker, ESG regime tracker, NI Regulatory Horizon (JSON, CSV and page), policy series page, and dated update notes on seven earlier posts and two Focus On pages. Earlier posts are otherwise left as published.
- Not changed: the two held posts (Irish Sea carbon bill, carbon borders as industrial policy) still carry pre-summit lines and stay unpublished.

### v0.41.1 — 21 November 2026: UK–EU summit outcome post

- New post `_posts/2026-11-21-the-carbon-deal-what-changes-for-northern-ireland-and-great-britain.md`: what the 20 November 2026 summit agreed on linking the UK and EU emissions trading schemes, the then / now / 2027 / 2028 position for NI and GB, impacts by type of business, the case for and against, and five actions. No prices or offers (launch gates unchanged).
- Key source: DESNZ linking explainer (20 November 2026): the UK "intends to exempt goods originating in the EU" from the UK CBAM from 1 January 2027; the EU exemption for UK goods is expected from 1 January 2028. Neither is law; the post says so throughout.
- New short link `/go/deal/` to the post, for LinkedIn.
- Removed the two pre-written summit drafts (`...-cbam-bill-agreed.md` and `...-cbam-bill-no-deal.md`, both `published: false`). Both are superseded, and the "agreed" draft said section 156 regulations need both Houses (the Act says the Commons only) and that EU goods stay charged in 2027.
- Not changed in this release, and now out of date until updated: the home-page hero, CBAM Desk line 114, the CBAM Exposure Tracker and UK CBAM Countdown callouts, the ESG tracker ETS rows, the Regulatory Horizon, Twelve dates, the fertiliser piece and the two held policy posts.
### v0.41.1 — 20 November 2026: Consultations Monitor weekly refresh

- `data/dashboards/ni-consultations/consultations.json`: 17 consultations added (C441–C457; 455 in all). Four are high relevance (DfI abandonment of footway at Tobar Fold, Cullybackey, and of part of Railway Road car park, Derry, both close 1 Jan; DfI loading bays in Magherafelt and Omagh, closes 14 Dec; DfI Derry parking and waiting restrictions, closes 11 Dec), seven medium (DfI Derry taxi stand; DAERA invasive species pathway action plans; DfC local government legislation call for evidence; Utility Regulator firm access, now closing 22 Jan, and Heron Storage licence; Derry & Strabane HOU 13 HMO policy, not yet open; DfT maritime fuel regulation), six low.
- Status roll-forward: 11 records closed and awaiting a response (C023–C031, C371, C440); C388 Black Paths engagement now open. Responses recorded for 3 (C158 MHCLG construction products General Safety Requirement, 18 Nov; C069 and C070 Translink EQIAs, final reports dated October 2026). 98 open, 2 announced but not yet open (C356, C454), 17 closing within 14 days.
- Notes: C413 DWP guided retirement keeps the GOV.UK closing date of 21 Dec (DfC's republished page says 22 Nov).
- `_scripts/dashboards/consultations_build.py`: AS_AT 20 November 2026 and a new CHANGES line; page and CSV rebuilt.

### v0.41.0 — 19 November 2026: New prices, launch gates, VAT wording (replaces PRs 67 and 69)

Robert's pricing decisions of 19 November 2026: one unit, X = £550; day rate 2X; two subscriptions.
- Combines PR 67 (prices exclude VAT) and PR 69 (panel fixes and launch gates), replayed onto the current site.
- `cbam-desk.md`: services rebuilt on one ladder. Answer £550 (one line), Check £1,100 (five lines or one topic), Two-Regime Readiness Review £2,200 (fifteen lines; Importer Readiness merged in), Project £5,500 (Supplier Data Pack), CBAM Desk £550 a month. The NI status letter template is free. The first UK return is priced from 2028. Scope is counted in lines, with complex lines double; a hard deadline moves a job up one level; a £550 credit applies within three months; quotes hold 90 days; one price change a year, in January. Published turnaround times are removed (the date goes in the letter of engagement). The quarterly desk and the "£495 a month, or £495 a quarter" contradiction are gone. The passed 13 November HMRC window is removed. The NI-from-EU line is now labelled as Robert's reading of the Act, unconfirmed, with HMRC asked on 16 November 2026. The booking note now says Projects also wait for PI cover.
- `services.md`: public affairs £1,100 a day (£550 a half day). Carbon inventory as a £5,500 Project, or the Carbon Journey at £1,100 a month for 12 months (shown only when `pi_cover` is true).
- Gated "open" texts (home slides, two posts, the lookup, the registry) updated to the new prices, so flipping a switch shows the right figures.

### v0.40.0 — 18 November 2026: website review panel fixes (urgent set)

From the 12-reviewer panel of 18 November 2026 (WORK doc `Website/website-panel-review-2026-11-18.md`).

- **CBAM advice products held** until HMRC anti-money-laundering supervision is in place. Three launch switches in `_config.yml` (`pi_cover`, `aml_supervised`, `vat_registered`), all false; see `LAUNCH-GATES.md`. The advice products return when both `pi_cover` and `aml_supervised` are true. While held:
  - `cbam-desk.md` shows an "Opening for booking shortly" note above the services (prices stay listed); "can rely on" changed to "written for".
  - Home slides, Services, "Is it a CBAM good?", "Twelve dates to Easter" and the Catholic Church post offer the free first call instead of the £1,685 Review.
  - Pages that cannot read the switches are flipped by `python3 _scripts/launch_gates.py` (tested both ways): `tools/dashboards/ni-regulatory-horizon.html` (and `_scripts/dashboards/horizon_build.py`), `tools/uk-cbam-countdown.html`, `tools/dashboards/cbam-exposure-tracker.html`, `blog/focus-on-metals-manufacturing-november-2026/index.html` (which now also shows email and phone).
- **"Is it a CBAM good?"**: added 7307 tube and pipe fittings, 2601 12 agglomerated iron ore, aluminium 7611 and 7614, calcined clay 2507 00 80; 7204 scrap listed as out of scope; the incorrect "UK excepts 7202 29" note replaced; six- and eight-digit codes explained. Checked against Regulation (EU) 2023/956 Annex I and GOV.UK's sector lists (16 July 2026) on 18 November 2026. CBAM Desk scope list gains 7307.
- **Home slide (UK CBAM start)**: the EU-goods-into-NI position now reads as Robert's reading of Finance Act 2026 s.144(5)(a), noting HMRC's guidance does not yet cover it.
- **Stale facts**: GB zero VAT on household electricity now ends 30 June 2027 (Budget 2026, para 6.210) on the EU law dashboard and "Which EU rules apply to me?" (rebuilt from `eu_build.py`); Green Book discount rate cut to 3% now reflected in "We don't fund the drains" (HM Treasury response, October 2026); "Stormont Brake pulled once" softened to "first pulled in December 2024" with a pointer to the dashboard; sample review plan now registers by 31 January 2028 and files by 31 May 2028.
- **Legal**: "Gold in the bin" no longer names the scrapyard or links it to the approved-exporter register, and says no wrongdoing is suggested; internal sales note removed from the Agriculture dashboard; Privacy page now says local storage falls under PECR but needs no consent here; Services adds the Register of Consultant Lobbyists line.

### v0.39.1 — 18 November 2026: Fracking page sources

- `fracking.md`:
  - England row corrected from the Energy Independence Bill as introduced (Bill 176): it does not name fracking, and works through licensing ("transitional energy certificates" in the English onshore area only where petroleum is incidental to CO₂ storage, gas storage or geothermal).
  - NI row: Bill number, no amendments at Further Consideration Stage, and the Act's future short title.
  - Sources: the Official Report of 17 November 2026, the Bill as introduced and Bill 176.

### v0.39.0 — 17 November 2026: Learn Batch D (fracking; contrails and "chemtrails")

- `fracking.md` (Energy and industry, order 18):
  - what is burned (2.74 kg CO₂ per kg CH₄) and what leaks (28–82.5 kg CO₂e per kg);
  - leak-rate evidence (Alvarez, Brandt, IEA, Howarth and its critics), well integrity, earthquakes, water;
  - England, Scotland, Wales and ROI positions;
  - NI history (Fermanagh 2014, Woodburn 2016) and the Petroleum Exploration and Licensing (Repeal) Bill (Further Consideration Stage completed 17 November 2026);
  - verdict table.
- `contrails-and-chemtrails.md` (Is it true?, order 19):
  - contrail physics and warming (Lee 2021; Teoh 2020/2024), day vs night, avoidance;
  - EU non-CO₂ reporting scope;
  - the chemtrail claim and evidence (Shearer 2016; UK Government statement, 29 September 2026), real solar geoengineering research (ARIA, SCoPEx), Lynmouth as disputed;
  - verdict table. A private EIR requester is not named or linked.
- 8 diagrams from `_scripts/learn/batch_d.py`. Medicines page now links forward.
- Independent fact-check: 3 must-fix items (EU reporting scope; UK statement qualifier "for climate modification"; Shearer respondents) and several should-fix items, all applied.

### v0.38.3 — 17 November 2026: Prices exclude VAT

At Robert's request, after his VAT registration application (17 November 2026; registration dated from 1 October 2026):

- Footer, every page using the site layout: new line "All prices exclude VAT, which is charged at the prevailing rate."
- `cbam-desk.md`, Prices and terms: "VAT is added if it applies" replaced with the same sentence.
- `services.md`, public affairs guide rate: "£1,000 a day, excluding VAT, plus disbursements".
- No VAT number shown anywhere until HMRC confirms the registration.

### v0.38.2 — 17 November 2026: Cyanobacteria, carbon, nitrogen, warmth and dogs

- `lough-neagh-and-cyanobacteria.md`, at Robert's request:
  - New section "Photosynthesis, carbon, nitrogen and warmth":
    - blooms draw CO₂ from water and air, and rising CO₂ steepens that draw (Visser 2016);
    - the carbon is only borrowed and returns partly as methane, which more nutrient-rich lakes will raise by 30–90% this century (Beaulieu 2019);
    - nitrogen fixation by Dolichospermum and Aphanizomenon, with the nitrogenase equation; Microcystis, the main 2023 species, does not fix nitrogen, so the case is for cutting both N and P;
    - warmth: optima above 25 °C, heatwaves stop the water mixing, but nutrients matter more.
  - New "Dogs" subsection: microcystins and anatoxin-a, DAERA advice and signs (21 April 2026), 2023 Lough Melvin and Lough Neagh cases.
  - Two new common mistakes.
- New diagram `bloom-carbon-nitrogen.svg` (in `_scripts/learn/batch_c.py`).

### v0.38.1 — 17 November 2026: Blood, fish and bone

- `fish-guts-and-seashells.md`: at Robert's suggestion, the analogy table is now "Think of a box of blood, fish and bone". Also new: a short section on the fertiliser (dried blood, fishmeal, bonemeal; bone mineral as calcium phosphate against shell carbonate; NPK range across brands from the labels; phosphorus caution near water); the Reg. 142/2011 Annex XI rule and its 50 kg retail exemption in the rules table; and sources.
- `fish-by-products.svg`: heads and frames now list garden fertiliser.

### v0.38.0 — 17 November 2026: Learn Batch C (materials, circular economy, fish by-products, medicines)

- Four new explainers in the house style, per-unit figures in kg CO₂e:
  - `block-lime-brick-or-prefab.md` (Materials and buildings, order 14): cement, lime and brick chemistry, the lime cycle, kg CO₂e per kg factors, whole-house comparison, hempcrete, MMC, NI rules.
  - `circular-economy-life-cycle.md` (Materials and buildings, order 15): loops, waste hierarchy in NI law, NI 2024/25 waste data, pEPR, DRS, PPWR/ESPR/repair rules and their NI status, carrier bags.
  - `fish-guts-and-seashells.md` (Land, food and water, order 16): fillet yields, by-products, shell chemistry and the "carbon store" myth, chitosan, animal by-products rules, NI fleet.
  - `medicines-and-fossil-fuels.md` (Energy and industry, order 17): petrochemical feedstocks, aspirin and paracetamol routes, process mass intensity, NHS footprint, inhalers and anaesthetic gases, EU F-gas rules in NI, NHS supplier roadmap. Clear "not medical advice" line.
- 18 diagrams from `_scripts/learn/batch_c.py` (cycles, reaction schemes, comparisons, data charts).
- GWP page now links forward to the new pages.
- Independent fact-check before merge.

### v0.37.3 — 17 November 2026: CO₂e units in kg

- One unit rule across the Learn pages, at Robert's request: every per-unit figure (per kg of product, per kg of gas, per m², per MWh) is in **kg CO₂e**, written with a subscript ₂. Totals for a site, company or country stay in tonnes (1 tonne = 1,000 kg), and the carbon-credit unit stays one tonne by definition.
- Converted: GWP page (formula, worked table, methane flaring, chiller example, answer), hydrogen gas-boiler example (180 / 300–360 / 80 kg), fertiliser (3.3 kg CO₂e per kg N), cement process CO₂ (0.52 kg per kg clinker), peat (2.9 against 1.1 kg CO₂e per m² a year), refrigerant example on the "everything is carbon" page; CO2e notation fixed on two pages.
- Diagrams regenerated: `peat-drained-vs-rewetted`, `methane-vent-flare-use`, `gwp-decay-curves`, `carbonate-cycle`, `hydrogen-indirect-warming`.
- `HOW-TO-LEARN.md`: unit rule added to the house rules.

### v0.37.2 — 17 November 2026: CO₂e and GWP in detail

- New explainer `co2e-and-global-warming-potential.md` (Carbon basics, order 13): GWP definition and calculation, strength vs lifetime, GWP-20 vs GWP-100, GWP*, AR5 vs AR6, natural vs man-made gases, Earth's carbon stores (air to mantle), methane capture and flaring, N₂O destruction, F-gas recovery. Replaces the planned Batch D page on gas lifetimes.
- Seven diagrams from `_scripts/learn/gwp.py`.

### v0.37.1 — 17 November 2026: Offsets, NI position

- `offsets.md`: replaced "not confirmed" with the reasoned position: the EU offset-claims ban applies by where the consumer is (ROI via S.I. 124/2026), not by customs lane; NI and GB consumer sales follow UK law (DMCC Act 2024 extends UK-wide). Flagged as inference.

### v0.37.0 — 17 November 2026: Learn Batch B

- Four new explainers (theme: Land, food and water): `peat-bogs.md` (order 9), `permafrost.md` (10), `lough-neagh-and-cyanobacteria.md` (11), `acid-rain-to-acid-seas.md` (12).
- Fourteen new diagrams from `_scripts/learn/batch_b.py`: peat wet vs drained, bog life cycle, drained vs rewetted fluxes, NI peat in the inventory, permafrost feedback, ice vs permafrost, permafrost carbon stock, phosphorus and blooms, cyanobacteria timeline, Lough Neagh phosphorus sources, ocean carbonate chemistry, ocean feedbacks, UK SO₂ fall, sea-ice albedo.
- Independent fact-check before merge.

### v0.36.0 — 17 November 2026: Learn Batch A

- Four new explainers in the house style: `hydrogen-by-colour.md` (order 5), `fertiliser-and-the-nitrogen-cycle.md` (6), `carbon-capture-and-carbon-negative.md` (7), `offsets.md` (8).
- Twelve new diagrams from `_scripts/learn/batch_a.py`: hydrogen routes, hydrogen intensity, hydrogen indirect warming, nitrogen cycle, fertiliser life cycle, fertiliser by region, storage durations, absorption vs adsorption, carbonate cycle, offset life cycle, offset quality ladder, woodland units.
- Learn index now grouped by theme (`theme` front matter; `.learn-theme` style). HOW-TO-LEARN updated with the house style and themes.
- Each page fact-checked by an independent agent before merge; findings in the session research notes.

### v0.35.0 — 17 November 2026: Learn, other gases and the Sun

- New explainer `_learn/why-everything-is-carbon.md` (order 3): CO₂e and GWP; the seven Kyoto gases; AR6 and AR5 GWP table (UK reports on AR5); why a molecule absorbs infrared; absorption bands and the 8–14 µm window; excitation and collisions; water vapour and microwaves (22.235 and 183.31 GHz, dielectric heating in ovens); where each gas is destroyed (OH abstraction, stratospheric photolysis and O(¹D), SF₆ electron attachment); water vapour as feedback; business links (CBAM N₂O and PFCs, SF₆, HFCs).
- New explainer `_learn/was-it-the-sun.md` (order 4): solar cycle, satellite record since 1978, AR6 solar forcing, stratosphere fingerprint (upper stratosphere; lower-stratosphere cooling mainly ozone), Ineson et al. 2011 on solar cycle and winters, verdict table, and a box on Piers Corbyn (first sabbatical ICU President, WeatherAction founder). Piers to see the box before merge.
- New script `_scripts/learn/gases.py` writing `gas-molecules.svg`, `co2-vibrations.svg`, `gas-absorption-bands.svg`, `gas-fates.svg` and `sun-fingerprint.svg` to `assets/learn/`.
- Corrections found in checking: AR6 uses an SF₆ lifetime of 1,000 years (not 3,200); the 850-year estimate is Ray et al. 2017.
- Restyled to the house format: NI section, analogy, three sector examples; new diagrams `ni-emissions-split.svg` and `solar-cycle.svg`.
- Read-time grammar: values now "10-minute", so pages read "10-minute read".
- "Next" link added to the life cycle explainer.

### v0.34.0 — 17 November 2026: Learn section

*Robert's instruction, 17 Nov 01:05 ("Do it"): an education section, starting with embodied versus embedded carbon and the carbon life cycle, with simple diagrams and examples across sectors, so he can add his own examples. Name agreed: Learn. Awaiting Robert's merge.*

- `_config.yml`: new `learn` collection (`_learn/*.md`, published at /learn/<name>/) with the `explainer` layout as default.
- `_layouts/explainer.html`: "In one sentence" answer box, content, "Keep learning" list of the other explainers, a "last checked" date from `checked:` front matter, contact prompt.
- `learn.md`: the Learn page at /learn/, listing explainers automatically (sorted by `order`), then the five puzzles under "Practise" and links to the Scopes Map, CBAM goods lookup, tools and dashboards.
- `_learn/embodied-vs-embedded-carbon.md`: four meanings side by side (embodied carbon in buildings; EU CBAM embedded emissions; UK CBAM embodied emissions, the UK law's own term; embedded emissions in trade statistics), what each CBAM counts, why it matters in NI, examples for aluminium foil (manufacturing), a steel beam (construction) and fertiliser (agriculture), common mistakes, sources.
- `_learn/carbon-life-cycle.md`: the six-stage loop, the EN 15978 / EN 15804 modules A to D, cradle to gate, upfront, cradle to grave and cradle to cradle, carbon now versus savings later, examples for the Christmas tree (retail), a timber versus block wall (construction) and a litre of milk (food and drink), common mistakes, sources.
- `assets/learn/`: three diagrams (`life-cycle-loop.svg`, `life-cycle-stages.svg`, `embodied-vs-embedded.svg`), drawn by `_scripts/learn/diagrams.py`, each with full alt text.
- `_layouts/default.html`: "Learn" added to the main menu, before Blog. `assets/style.css`: Learn styles (answer box, figures, example cards, tables, card list). `tools.md`: pointer to Learn.
- `HOW-TO-LEARN.md` (not published): how Robert adds an example or a new explainer from the GitHub app, with copy-and-paste templates.
- Finance Act 2026 Part 5 read on legislation.gov.uk (link from Robert, 17 Nov 01:28): s.148(1) defines "emissions embodied in a CBAM good" as emissions "attributable to the production of a CBAM good"; the direct-only rule is in SI 2026/995 and the System Boundaries Document; s.158(1) applies Part 5 to goods imported on or after 1 January 2027. Explainer updated to say so.
- Explainer, NI section: goods from Ireland and the EU into NI are UK CBAM imports (FA 2026 s.144(5)(a), importer under s.146(4)); goods made in NI are outside EU CBAM (Commission Q&A 7.14, as already cited on the CBAM Desk page); carbon price relief (s.150) is left to regulations and free allowances count as no price paid, so EU goods are not automatically free of UK CBAM.
- Explainer: new section "Think of VAT, then reverse it" (Robert's request, 17 Nov 01:40): NI follows EU VAT rules for goods (XI prefix, acquisitions in Boxes 2 and 9) but the UK CBAM treats the same Irish goods as UK imports; a table of five invented purchases (steel and cement from Ireland, foil from GB, bolts from a Belfast wholesaler, services from Dublin) showing the VAT treatment and whether UK CBAM applies. All VAT numbers are invented placeholders (IE 9999999ZZ, XI 999 9999 99).
- Explainer, building rules: England's Approved Document L 2026 (in force 24 March 2027) is operational only and "Part Z" is not adopted; London Plan Policy SI 2 and B&NES Policy SCR8 require embodied or whole life-cycle carbon assessments through planning; UK Net Zero Carbon Buildings Standard Version 1 (10 March 2026, voluntary). This closes the last open check.
- `assets/style.css`: on screens 64rem and wider, the header and menu gaps are slightly tighter so ten menu items stay beside the logo (from about 1,100 px wide).
- Diagrams in explainers open full size when tapped. The answer box is labelled "In short".
- Definitions checked 17 November 2026 against the Council's adopted text of Regulation (EU) 2023/956 and 2025/2083 (EUR-Lex could not be opened), HMRC's CBAM factsheet and policy summary, SI 2026/995, RICS WLCA 2nd edition, BSI (BS EN 15978:2026 replaced the 2011 edition on 31 July 2026), ISO and Defra. No open checks remain.

### v0.33.3 — 16 November 2026: short links for LinkedIn

*Robert's instruction, 16 Nov: use a URL shortener for the links back to the website in LinkedIn posts.*

- `go/<name>/`: short links on the site's own domain, so no third-party shortener sees the clicks. Each page sends the reader straight on to the full page with its LinkedIn tracking tag, carries `noindex`, a canonical link to the real page, and is left out of the sitemap.
- First six: `/go/readiness/` (CBAM Desk, Readiness Review offer), `/go/roads/` (Exposure Tracker, road costs), `/go/summit/` (Exposure Tracker, summit post), `/go/cbam38/` (CBAM Desk, countdown), `/go/importer/` (Is it a CBAM good?, importer of record), `/go/fert/` (CBAM Desk, Fertiliser and Packaging Check).
- To add one: copy a folder in `go/`, change the permalink, the title, and the address in the three places it appears.
### v0.33.2 — 16 November 2026: Unsplash photos on three policy posts

*Robert's instruction, 16 Nov: use royalty-free images suited to the posts and credit each photographer.*

- `assets/photos/`: three photos under the free Unsplash Licence, web-sized (max 1600 px), self-hosted so no page contacts a third party: `eu-flags-berlaymont.jpg` (Guillaume Périgois), `ferry-lorries-port.jpg` (Abishanth Ahilan; Folkestone, not an NI port), `steelworks-night.jpg` (Gérard Griffay).
- UK–EU ETS link post (both drafts, 21 Nov, still unpublished): new header photo of EU flags at the Berlaymont, with `image:` set for link previews.
- The Irish Sea carbon bill (21 Nov): header photo changed from `logistics-freight.jpg` to the ferry and lorries.
- Carbon borders as industrial policy (23 Nov): header photo changed from `shipping-containers.jpg` to the steelworks at night.
- Every Unsplash photo carries a credit line in its caption ("Photo: name on Unsplash", both linked, as Unsplash asks). New `.photo-credit` style in `assets/style.css`.
- The Unsplash Licence allows free commercial use; attribution is not required but is given. Adobe Stock and Robert's own photos are unchanged.
### v0.33.1 — 16 November 2026: static sausage and trade diversion dashboards

*Requested by Robert, 16 November 2026 ("yes to the static website versions. Merge and publish").*

- `tools/dashboards/uk-eu-sausage-trade.html` and `tools/dashboards/uk-trade-diversion.html`: static, public versions of the two private Claude dashboards that go with "Friends with benefits". Same HMRC data, same headline figures, same notes on method breaks; no scripts, nothing fetched. Hover over or tap a point for its value.
- `data/dashboards/uk-eu-trade/*.csv`: the HMRC series (pulled from api.uktradeinfo.com on 16 November 2026), the compiled timeline and the derived EU-share series, each downloadable from its chart.
- `_scripts/dashboards/build_trade.py`: rebuilds both pages from the CSVs (`python3 _scripts/dashboards/build_trade.py .`).
- `_posts/2026-11-16-friends-with-benefits.md`: the two "Open the dashboard" links pointed at private claude.ai artifacts that readers could not open; they now point at the new pages.
- `_data/dashboards.yml`: both added to Features, with thumbnails. The Dashboards page now lists 16.

### v0.33.0 — 16 November 2026: dashboards page as a grid

*Requested by Robert, 16 November 2026 ("reshape the dashboards page … grid style rather than a long list, with description underneath"). Merged 16 November 2026.*

- `dashboards.md`: rebuilt as a grid of cards in four groups (Rules and deadlines; Sectors; Public realm and the economy; Features). Each card has a thumbnail, the title, a short description underneath, the as-at date, an "Open the dashboard" link and the related piece. Groups of 2 or 4 use two columns on wide screens so no card sits alone; one column on phones.
- `_data/dashboards.yml`: the dashboard list now lives here. Add a dashboard by adding an entry and a 640×400 thumbnail.
- `assets/dashboards/*.jpg`: 14 thumbnails, screenshots of each dashboard taken 16 November 2026 (about 35 KB each).
- `assets/style.css`: `.dash-*` grid and card styles.
- All 14 dashboards in `tools/dashboards/` are listed; nothing was added or removed. Dashboards that exist only as Claude artifacts are private and are not linked from this page.

### v0.32.1 — 16 November 2026: policy series recheck and corrections

*Requested by Robert, 16 November 2026 (Policy Series Status pane: Yes to all 17; "Mark the post as edited today on the blog, pdf and any dashboards"; freight and CBAM "publish earlier on 21–23 November"; CBAM "happy with over 4000 words"). Merged 16 November 2026 on Robert's instruction ("Merge and publish").*

- 14 live policy series posts corrected after a recheck against official sources on 16 November 2026, each with `last_modified_at: 2026-11-16` and a dated "rechecked and updated" line. Main changes: election framing removed from the land-law and Climate Act pieces; Lough Neagh 3.4% restated as NI Water's overall price limit and the judicial review status corrected; Russian fertiliser tariff updated (€60–70/t since 1 Jul 2026); FCA ESG ratings final rules (PS26/22, 3 Nov 2026) and SFDR 2.0 status; ESOS and energy pieces name the DfE official; 0% VAT extension described as announced, not law; GB POPs date softened; PFAS chemist's note tightened; EU prior-notification rule for NI–Ireland e-waste from 1 Jan 2027; Conservative row in the digital tracking piece filled from Hansard; council-fairness edits in "Closed for booking". Brown bins unchanged.
- `_layouts/post.html`, `blog/index.html`, `policy-series.md`: show "Updated <date>" where `last_modified_at` is set (also feeds the sitemap).
- `tools/dashboards/ni-regulatory-horizon.html` and `horizon.json`: 24 rows linking to corrected pieces labelled "(updated 16 Nov 2026)"; CHANGES entry added. No dates changed. No policy series PDFs exist, so none to mark.
- `_posts/2026-11-11-twelve-dates-to-easter.md`: added `hero_eyebrow` and `hero_lead` so the home-page slide has a summary, not just a headline.
- Freight and CBAM pieces moved to 21 and 23 November 2026, still `published: false` until the 20 November summit lines are updated (reminder set for 21 Nov). Non-summit fixes: Reform point numbers dropped (no official copy), HL12132 relabelled, HL15805 added, LawPlayer link replaced with legislation.gov.uk. CBAM kept at full length.
- Not done (sources unreachable from here): several Hansard replacements for Parallel Parliament and beyondthevote links; BBC original for the DfE official's quote; ESOS SI made date (22 or 23 June 2026) left as 23 June pending a check on legislation.gov.uk.

### v0.32.0 — 16 November 2026: Christmas decorations post, briefing and dashboard

*Requested by Robert, 16 November 2026 ("Blog to go live later today"). Awaiting Robert's merge.*

- `_posts/2026-11-16-deck-the-halls-check-the-rules.md`: then-and-now of tinsel, baubles, real and artificial trees, lights, spray snow, glitter, candles and CO, wrapping paper and CBAM on foil; retail, hospitality and public realm; NI/GB/EU rules table; ESG conflicts; Twelve ways to make Christmas better; "The twelve days of regulation". `hero_title` with `hero_until: 2026-12-24`; not tagged CBAM, so no price button.
- `assets/briefings/2026-11-christmas-decorations-briefing.pdf`: branded A4 briefing with a dashboard page, bauble and garland decorations. Built by `_scripts/briefings/christmas-decorations/charts.py` then `build.py`.
- `tools/dashboards/christmas-decorations.html`: self-contained dashboard (inline SVG charts with hover values, rules matrix, CSV downloads in `data/dashboards/christmas-decorations/`). Listed on /dashboards/.
- Second pass, same day (Robert's instruction, 14:44): added Father Christmas and the banned Christmases (1647, Scotland, 1973 lighting ban), Belfast City Hall signs, an Ulster Irish glossary and sayings, HMRC import figures for 2025 (two new charts and `hmrc-imports-2025.csv`), Home Office candle fire figures, greenwashing, the tree-movement paperwork table, Belfast's £77,500 artificial tree (with the Ballyboley and Belfast Zoo questions), Mid and East Antrim's van permits and booking at Redlands and the fly-tipping evidence, and Irish VAT on candles. "Father Christmas" throughout. Corrections against the brief: Ireland's zero rate on white candles ended on 1 January 2022; Redlands has permits and booking for vans, not a height barrier (1.95 m barriers are at the smaller centres); "first ever" artificial tree not supported; the zoo uses trees for enrichment and woodchip. England's fixed penalties updated to £5,000 (fly-tipping) and £750 (litter) from 1 September 2026.
- `assets/style.css`: new `.page-photo.chart` and `.page-photo.garland` classes so charts and the garland are not cropped to the 16:7 photo frame (found in the 17:36 preview).
- Third pass (Robert, 17:16): Belfast tree section now argues the offset parallel (carbon spent up front, savings promised; forest-sink permanence, Badgley 2022), the conflict with public-estate reduction (DoF 40% by 2028), and a verdict framed as opinion; new subsection "Pay now, promise later: the offset pattern" listing nine similar cases in the piece.
- Facts checked to 16 November 2026 by six research passes and two independent fact-checks. Open items: Home Office table FIRE0602 (candle fires after 2019) and NIFRS figures; S.I. 2026/816 in-force date to confirm on legislation.gov.uk; whether Directive 2024/825 applies in NI; outcome of the 10 November Joint Committee on the Forced Labour Regulation; Irish phrases to be checked by a fluent Ulster speaker; update the tree-movement section after the 20 November summit.

### v0.31.1 — 14 November 2026: headline rules and IndexNow

*Master Tidy handover, 14 November 2026 (sections 5 and 6). Also covers the 14 November status check card "hero-price-button".*

- `index.html`: the rotating headline now follows the house rules. At most five slides: (1) the positioning line, fixed; (2) the nearest dated matter in the next 30 days, which is the UK–EU summit slide until 27 November and the "UK CBAM starts 1 January 2027" slide from 28 November to 31 December; (3) one free tool (the Consultations Monitor); (4–5) the two newest pieces with a `hero_title`.
- Every slide carries an expiry date (`data-until`). Posts expire at `hero_until`, or 14 days after the post date if none is set, so the Halloween pumpkins and Budget pieces no longer come back on 25 November. Expiry is applied at build (the site rebuilds daily) and again in the browser. Slide 1's date (31 January 2027) is a review-by date and never hides it.
- The £1,685 Readiness Review button now appears only on CBAM slides: the summit and UK CBAM slides, and posts tagged CBAM. It is gone from the positioning slide (now "What I do") and from policy pieces such as "Ireland: Europe's weak flank" and the Climate Act piece.
- UK–EU summit slide (20 November, Brussels): worded to hold whatever the outcome. It says nothing changes in law on the day, that any CBAM relief needs regulations in London and a legal act in Brussels, and that UK CBAM still applies from 1 January 2027. It never says "exempt". Update it from the joint declaration after 20 November.
- `.github/workflows/pr-check.yml`: fails if the home page has more than five slides or a slide without an expiry date.
- IndexNow: key file `67b09f8567361a39d9b94b1af110523a.txt` in the root, and `.github/workflows/indexnow.yml`, which after each push to main tells Bing and the other IndexNow engines which pages changed ("Run workflow" submits the whole sitemap). Google does not use IndexNow; it needs Search Console (DNS TXT record for Robert to add).

### v0.31.0 — 13 November 2026: rotating home-page headline

*Robert's instruction, 13 Nov 23:16: "Ensure we have a rotating headline". This reverses decision 6 of 1 November (one fixed hero).*

- `index.html`: the hero now rotates, in order, every 8 seconds through: the main line ("…across two regimes", with the £1,685 Readiness Review button); a UK CBAM slide on goods from the Republic and the EU (Readiness Review and "Is it a CBAM good?"); the NI Consultations Monitor; then up to three live posts with `hero_title` (skipping any marked `hero_notebook: true`, and dropping each at its `hero_until`). The Latest thinking strip below is unchanged.
- Accessibility: one visually hidden h1 that never changes; slides are a labelled carousel; inactive slides are hidden from screen readers and the keyboard; a Pause/Play button and one dot per headline; rotation pauses on hover or focus; with reduced motion the hero starts paused; without JavaScript only the main line shows. All slides share one grid cell, so the page doesn't jump.
- `assets/style.css`: styles for the rotator, `.sr-only` and `.hero-h`.
- `.github/workflows/pr-check.yml`: the home-page check now requires the pause button and the reduced-motion rule, and still fails on random rotation or more than one h1.
- Prices checked site-wide after v0.30.0: Readiness Review £1,685 everywhere; no £495, £620, £650 or £910 left in pages, data or PDFs (the £495 quarterly desk is correct).

### v0.30.0 — 11 November 2026: CBAM review corrections (eight-reviewer review, Opus second pass)

*Prices and terms updated again on 13 November 2026 per Robert's round-3 sign-off (20:10): Readiness Review £1,685 everywhere; credit capped at £350; one-product answer £195; bespoke status letter £250; Default or actual? £395; short answers now "within a week"; Supplier Data Pack £2,450 for a simple site, larger sites quoted after a scoping call; first UK return in two sizes (£695 / £1,050); CBAM Desk fair-use limit of four hours a month, two-working-day replies, and a quarterly desk at £495 a quarter; prices reviewed each January; urgent work may carry an additional fee of no more than 50%.*

*Prices updated on 13 November 2026 per Robert's signed-off decisions (pricing review pane, rounds 1 and 2): Two-Regime Readiness Review £650 → £1,350 everywhere it appears (home, Services, CBAM Desk, Dashboards, Regulatory Horizon and its build script, countdown, CBAM tracker, Metals briefing page and two posts); the £910 step-up from 1 March 2027 removed; Review credit capped at £650 against the next service within three months. New products uplifted ×1.4: one-product answer £135; NI CBAM status letter £135/£210; Default or actual? £275; Fertiliser and Packaging CBAM Check £415; first UK CBAM return £1,050. Live services uplifted ×1.4: UK CBAM Importer Readiness £1,750 (+£275 per supplier beyond five); Supplier Data Pack from £2,450 per site. CBAM Desk £495 a month on one month's notice. Services: policy and public affairs guide price added (per job, quoted case by case; guide £1,000 a day plus disbursements and expenses).*

*Rebased onto main on 13 November 2026 (after v0.29.1, v0.29.2 and the EU law update). The consultations data, EU law dashboard and "Which EU rules apply" tool were rebuilt from the merged data: 438 consultations; the HMRC MRV feedback request is row C440 (C423 was taken by the weekly refresh); it closes on 13 November, so the EU law dashboard no longer lists it as open. Dashboards carry an "as at" date of 13 November.*

*Requested by Robert on 11 November 2026 ("correct the website fully"). Source: the eight-reviewer sign-off pane (items A1–H4). Awaiting Robert's merge.*

**Changed**
- `cbam-desk.md`: rewritten as short headed sections. "Two ways this reaches you"; in-scope and not-in-scope lists (incl. bolts, tanks, foil, cans, nitric acid, ammonia, hydrogen; lids and crown corks out); NI position quoted from the Commission CBAM Q&A 7.12–7.14; EU/Irish goods into NI under Finance Act 2026 s.144(5)(a) and s.146(4), flagged for customs advice; Supplier Data Pack now "verification-ready" for GB and non-UK producers, with mark-ups, timing and a secondary-processor boundary; two separate verifier accreditations; carbon price relief mechanics; default-or-actual worked example; fertiliser box (CAN 3102 40 10 £3.07/t, AN 3102 30 90 £3.77/t); UK–EU link clause; first UK return split out; contact lines, reply promise and NDA line. £650/£910 Readiness Review unchanged.
- New products listed on `cbam-desk.md` (prices for Robert to confirm): NI CBAM status letter £95/£150; Fertiliser and Packaging CBAM Check £295; Default-or-actual check £195; one-product answer £95; first UK CBAM return £750; monthly desk on one month's notice.
- `tools/dashboards/cbam-exposure-tracker.html` and `tools/uk-cbam-countdown.html`: €82,320 tile restated after the free-allocation adjustment; all five UK illustrative rates; mark-ups; forward/backward £50,000 tests corrected; new rows for EU/Irish goods into NI, NI-to-GB, packaging and fertiliser buyers; downstream extension (proposed); summit holding line; refinery consultation; live UK Q1 2027 rates due by 1 January 2027 (GOV.UK).
- `tools/dashboards/eu-law-windsor-framework.html` (via `eu_build.py`), `tools/which-eu-rules-apply.html` (via `eu_rules_tool.py`), `tools/incoterms.html`: Brake wording, summit agenda, "UK–EU agreement" category, CBAM row quotes Q7.12, new CBAM path in the rules tool, DDP and CBAM card.
- `tools/dashboards/ni-consultations-monitor.html` and `tools/dashboards/ni-regulatory-horizon.html` (via their builders): HMRC MRV feedback (C440) added; C199/C154/C378 corrected; past rows closed; EU CBAM and ETS dates and the 2028 UK return dates added to the Horizon.
- Posts: 16 Oct CBAM post, Focus on Agriculture (November), fertiliser post, Twelve dates to Easter, metals static page and dashboard, food and drink dashboard (EUDR delegated act, CBAM row), farm data checker tip. Held essay (still unpublished): verdict and Recommendation 7 removed, neutral title and hero, NI parties, "excepted" for NI.
- `working-with.md`, `services.md`, `contact.md`, `index.html`, `_layouts/default.html` (optional "rules last checked" footer line via `rules_checked` front matter), `assets/style.css` (tables stack below 40rem), `tools.md`, `dashboards.md`.

**Added**
- `cbam-desk/checklist.md` (CBAM data checklist), `cbam-desk/sample-review.md` (fictional sample Readiness Review), `cbam-desk/is-it-a-cbam-good.md` (lookup).
- Two unpublished drafts for the 20 November UK–EU summit (agreed / no deal): publish one, delete the other.

**Checked**
- Front matter, Liquid tags and HTML parse on all 39 changed files; no personal number, github.io address or placeholder. Builders for EU law, rules tool, monitor and horizon ran cleanly. Jekyll itself could not be run in the build environment.

**Not done (needs Robert)**
- Contact form (needs a Formspree or Google account); professional indemnity, trading entity and liability-cap wording; any rename of "CBAM Desk" (trade-mark search first); regenerating the metals PDF and the Easter timeline image; `build.py` is behind the hand-edited food, transport and construction dashboards.
### v0.29.2 — 13 November 2026: worksheet address and Policy series counts

- `puzzles/planet-check-worksheet.pdf`: the answers-page footer now reads robertjpark.co.uk (it still carried the old github.io address; the check only scanned PDFs under `assets/`).
- `pr-check.yml`: the old-address and personal-number checks now cover every PDF in the repo, not only `assets/`.
- `policy-series.md`: lead and body now say fifteen pieces live and two to follow, matching the description line.

### v0.29.1 — 13 November 2026: Consultations Monitor weekly refresh

- `data/dashboards/ni-consultations/consultations.json`: 17 consultations added (C423–C439; 437 in all). Two are high relevance (DfI Footways and Carriageways (Prohibition of Waiting) Regulations 2027, pavement parking, closes 3 Dec; Derry & Strabane / DfI Central Riverfront Project, closes 11 Dec), five medium (DfI Coalisland waiting restrictions; DAERA Outer Belfast Lough anchoring ban; NIHE draft Irish Traveller Accommodation Strategy; Utility Regulator use-of-system tariff reform; Antrim & Newtownabbey Borough Life Survey), ten low.
- Status roll-forward: 9 records closed and awaiting a response (C032–C037, C370, C386, C415). Response found for 1 (C179 DAERA Nature Recovery Strategy: final strategy and consultation report, 27 Oct). 91 open, 2 not yet open, 15 closing within 14 days.
- Corrections: C384 Strabane Canal Basin closes 11 Dec (council release; better link); C370 closing date 6 Nov; C413 closes 21 Dec (not 22); opening dates for C038, C405, C406.
- `_scripts/dashboards/consultations_build.py`: AS_AT 13 November 2026 and a changes line; page and CSV rebuilt.

### v0.29.0 — 9 November 2026: Catholic Church briefing and dashboard; Twelve dates to Easter

*Approved by Robert in the decisions pane on 10 November 2026.*

**Added**
- `_posts/2026-11-10-catholic-church-science-business-environment.md`: "Faith, reason and the common home", the Catholic Church's record in science, business and the environment, its global footprint, the Vatican offices that do this work and Vatican City State's own carbon footprint. Scheduled 07:30 on 10 November.
- `assets/briefings/2026-11-catholic-church-science-business-environment-briefing.pdf`: 9-page briefing with 38 sources, built from `_scripts/briefings/catholic-church/briefing.html` by `python3 _scripts/briefings/catholic-church/build_pdf.py .` (house fonts, logo and colours).
- `tools/dashboards/catholic-church-science-environment.html`: The Catholic Church in numbers. Education and health counts (Agenzia Fides, 16 Oct 2026), Vatican emissions 2011–2022 with the 2030 and 2035 targets (UNFCCC BTR and NDCs), sources of 2022 emissions, a 16-date timeline and a quiz. Built by `python3 _scripts/dashboards/build_catholic.py .` with the shared `build.py` helpers. `dashboards.md` entry added at the end.
- `assets/briefings/catholic-church/`: two share images (1200×630 and 1080×1080), made by `_scripts/briefings/catholic-church/cards/make_cards.py` (needs a local server on port 8765).
- `_posts/2026-11-11-twelve-dates-to-easter.md`: the twelve dates to April 2027 that matter most to NI firms, each with what to do, taken from `data/dashboards/ni-regulatory-horizon/horizon.json` (checked 9 Nov). Ends with the £620 Readiness Review. Latest thinking headline to 25 November. Scheduled 07:30 on 11 November.
- `assets/briefings/twelve-dates/twelve-dates-to-easter.png`: timeline image, made by `_scripts/briefings/twelve-dates/make_timeline.py`.

**Changed**
- Two-Regime Readiness Review price £620 → £650 everywhere it appears (home, Services, CBAM Desk, Dashboards, Regulatory Horizon and its build script, Metals briefing page, countdown, CBAM tracker, ESG tracker and the two new posts), per Robert's decision of 10 November. CBAM Desk now says: £650 for bookings made by 28 February 2027 and £910 from 1 March 2027. No PDF carried the price.

**Checked**
- Dashboard at 390px and 1280px: no horizontal scroll, no console errors, no requests to other hosts. No personal number and no github.io address in any new file or PDF.

### v0.28.0 — 9 November 2026: NI Regulatory Horizon dashboard

*Approved by Robert on 9 November 2026.*

**Added**
- `tools/dashboards/ni-regulatory-horizon.html`: NI Regulatory Horizon. Every dated rule change, deadline and consultation close for NI businesses and councils from November 2026 to December 2028 on one page: 62 dates across carbon, energy, environment, waste and packaging, chemicals and PFAS, products, trade, customs and CBAM, the Windsor Framework and public affairs. Each row gives the date (or month, where the source gives only a month), what happens, who it affects, where it applies (NI, GB, UK, EU or UK–EU), how firm it is (in force, confirmed, expected or proposed), the action needed and the official source it was checked on. Also: the next 90 days, dates per month (inline SVG), a jump list by month, counts by topic and year and by status, how to read the page, data and sources, a change log, and a closing panel for the £620 Two-Regime Readiness Review (`/cbam-desk/`). "As at 9 November 2026" shown under the title and in the footer.
- Built in the house pattern: self-contained HTML, no outside scripts, self-hosted fonts via `/assets/fonts/fonts.css`, brand red #A61C1C and ink #1A1A1A on warm grey, light and dark. The page reads in full without JavaScript; filters (topic, who it affects, where, status, type, search) are progressive enhancement and keep their settings in the address so a filtered view can be bookmarked. Each month (`#m-2027-01`) and each row (`#H010`) has its own link. Below 820px the table becomes one card per date.
- `data/dashboards/ni-regulatory-horizon/horizon.json`: the 62 rows, and `horizon.csv` (generated) for download, following the 22 October review's data-folder pattern.
- `_scripts/dashboards/horizon_build.py`: builds the page and the CSV from the JSON, using the shared helpers and CSS in `build.py`. It stops on an empty field, an unknown topic, status or jurisdiction, a non-https source, a duplicate id, or the personal mobile or old host address in any output; it warns if a "related" link points to a page that does not exist. Rows dated before `AS_AT` move to "Passed since the last check". Refresh: update the JSON, set `AS_AT`, add a `CHANGES` line, run `python3 _scripts/dashboards/horizon_build.py .`
- `dashboards.md`: entry added (suggest first in the list, above the CBAM Exposure Tracker).

**How the dates were gathered and checked**
- Mined first from the site: the EU Law and the Windsor Framework "Coming up" list, the CBAM Exposure Tracker, the Focus on deadline tables (Agriculture, Food and Drink, Hospitality, Metals, Transport, Construction), the Policy series and the Consultations Monitor. Gaps filled from official sources. Every row was checked on 9 November 2026 against the page linked in it: GOV.UK, HMRC, HM Treasury (Budget 2026), legislation.gov.uk, DAERA and NIEA, NetRegs, DfE, the NI Assembly, the Utility Regulator, the FCA, the European Commission, EUR-Lex and the Irish EPA (EU CBAM competent authority). No energy-broker or commercial sources.
- By year: 9 in 2026, 35 in 2027, 18 in 2028. By status: 7 in force, 41 confirmed, 8 expected, 6 proposed.

**Differences from other pages on the site, found while checking (not changed in this release)**
- GB zero VAT on household electricity: Budget 2026 (para 6.210) extends it "to 1 July 2027". The EU law dashboard's "Coming up" list still says it ends on 31 March 2027, and "The price of a separate grid" says 30 June 2027.
- ESOS phase 4: GOV.UK lists annual progress updates in 2029 and 2030; "ESOS and the audit that pays only if you act" says 2029, 2030 and 2031.
- EU CBAM certificate sales: the Commission and the Irish EPA say "from February 2027"; other dashboards say 1 February 2027.

**Checked**
- Playwright at 390px and 1280px, light and dark, with and without JavaScript: no horizontal page scroll, no empty table cells, no console errors, no requests to other hosts. Filters, address-bar state, Clear and month anchors tested.
- No personal mobile number and no github.io address in any new file.

**Facts as at:** 9 November 2026, shown on the page.

### v0.27.2 — 9 November 2026: personal number out of the public repo

- `.github/workflows/pr-check.yml`: the personal mobile number was written out in full in the PR check's patterns, so it was readable in the public repository. The check now stores only a salted SHA-256 hash and compares every UK mobile-shaped number in the built site and the PDFs against it. (The number remains in older commits' history; only rewriting history would remove it.)
- `poppins-0.1.0-py3-none-any.whl`: a stray third-party Python package file at the site root, served publicly, removed.

### v0.27.1 — 9 November 2026: ESG Regime Tracker UK CBAM card corrected

- **Removed** the card "UK CBAM: NI outward-processing carve-out". It merged two separate rules into one exemption ("goods that leave NI for processing in the EU and return within three years in the same state are exempt"). It also wrongly said no equivalent applies elsewhere in the UK, and it cited a non-official source (an accountancy blog).
- **Added** three Northern Ireland cards, each dated "As at 9 November 2026" and citing official sources only:
  - **UK CBAM in NI: returned goods relief for Union goods.** Goods that leave NI for the EU as Union goods and come back unaltered within three years carry no UK CBAM (Finance Act 2026, s.147(2)(d)). These goods do not count towards the £50,000 threshold. GB gets the same result through ordinary returned goods relief (s.147(2)(b) and (c)).
  - **UK CBAM in NI: goods processed in the EU and returned.** These goods are not exempt. They are handled like outward processing. CBAM is due if the returning good is a CBAM good, but not on emissions from UK-origin inputs (s.147(3)). A UK carbon price already paid can reduce the liability. Only the value added abroad counts towards the threshold.
  - **UK CBAM in NI: scope, origin and carbon price relief.** CBAM applies across the whole UK, including NI. Goods of UK origin, including goods made in NI, are out of scope. EU goods entering NI count as imports unless Treasury regulations exclude them (s.144(5)(a)), and some goods moving from NI to GB have a separate import point (s.144(6)). Carbon price relief is available for a qualifying carbon price paid elsewhere. HMRC says no jurisdiction is currently exempt.
- The tracker now lists 33 regimes, up from 31. The filters, the count and search are unaffected because cards have no ids and the count is worked out from the data.

Sources:
- HM Treasury and HMRC, Carbon Border Adjustment Mechanism (CBAM): policy summary, GOV.UK (updated 2 November 2026): https://www.gov.uk/government/publications/carbon-border-adjustment-mechanism-cbam-policy-summary/carbon-border-adjustment-mechanism-cbam-policy-summary
- HMRC, Imported CBAM goods that may not contribute towards the registration threshold, GOV.UK (updated 25 September 2026): https://www.gov.uk/guidance/imported-carbon-border-adjustment-cbam-goods-that-may-not-contribute-towards-the-registration-threshold
- Finance Act 2026 (c. 11), Part 5, ss.144, 147 and 150: https://www.legislation.gov.uk/ukpga/2026/11/contents
- The Carbon Border Adjustment Mechanism (Calculation of CBAM Rate and Determination of Carbon Price Relief) Regulations 2026 (SI 2026/809): https://www.legislation.gov.uk/uksi/2026/809

### v0.27.1 — 9 November 2026: correction to the DfI response page

- `_posts/2026-11-06-response-planning-classes-and-thresholds.md`: ask 17 said EU Connecting Europe money funds links to France and not Great Britain. Corrected to the narrower, accurate point (the €530m works grant went to the Celtic Interconnector; links to GB can qualify as projects of mutual interest, e.g. MaresConnect, listed Dec 2025, but nothing comparable has been funded) and added a dated correction note linking the maritime piece. The submitted PDF is unchanged, as a record of what was sent.

### v0.27.0 — 9 November 2026: Robert's decisions of 9 November

*From the decisions pane signed off by Robert at 19:17 on 9 November.*

- Policy series: "Fertiliser: a small tax, a big bill and a lough" (was 2 December) and "The Act that outran its plan" (was 25 January 2027) published now, re-dated to 9 November, with notes that Fertiliser is updated in December with the agriculture dashboard and the Act piece in January 2027; the Act piece gains a short "Where I stand". `policy-series.md` counts updated. "The Irish Sea carbon bill" (25 Nov) and "Carbon borders as industrial policy" (30 Nov) stay scheduled for after the 20 November UK–EU summit.
- Offer: the £620 **Two-Regime Readiness Review** replaces the £495 UK CBAM Exposure Check as the entry product (questionnaire, 90-minute call, 6–8 page review with a 12-month plan, 30-minute follow-up, ten working days; fee credited against the next service within three months). Changed in `cbam-desk.md`, `services.md`, the home hero button, the Metals issue page, the CBAM Exposure Tracker and the UK CBAM Countdown.

### Focus on Construction & Building — 9 November 2026

*Signed off by Robert and published on 9 November, eleven days early (was due Friday 20 November); dated 9 November throughout (page, PDF file name, header and footer, post, dashboard). Built from the signed-off draft in "Focus on series: five final drafts"; wording kept except where facts had changed.*

**Added**
- `blog/focus-on-construction-building-november-2026/index.html`: the issue as a web page, with three charts, the PDF reader, the dashboard and Land Repair Helix links. Self-contained, self-hosted fonts, no outside scripts; canonical and Open Graph on robertjpark.co.uk; BlogPosting JSON-LD dated 2026-11-09.
- `assets/focus-on-construction/2026-11/`: charts (`01-output.png` change in output by type of work, Q1 2026; `02-sectors.png` sector emissions, base year and 2024; `03-deadlines.png` five dates to January 2028) and the 6-page PDF `Focus-on-Construction-and-Building-9-November-2026.pdf`.
- `_posts/2026-11-09-focus-on-construction-building-november-2026.md`: summary post (18:50, 9 November).
- `tools/dashboards/ni-construction-building.html` (from branch `focus-on-dashboards`, updated as below), and its entry in `dashboards.md`.

**Changed from the signed-off draft (checked 9 November)**
- Blocker fixed, UK CBAM: the draft said supplies from the EU were outside the levy and the deadline table said "importers from outside the UK and EU". HMRC's policy summary (updated 2 November 2026) says the charge applies to goods originating outside the UK and "there are currently no jurisdictions exempt"; relief covers only a carbon price actually paid. Text, deadline table, chart and dashboard now say any non-UK origin, EU included (Republic of Ireland cement and steel too). GB-stockholder point added (their import, not yours). Threshold worded as £50,000 "in any 12 months", matching HMRC.
- UK CBAM default values: one sentence added from Budget 2026 (HC 726, para 6.217): global defaults in 2027 and 2028, country-specific from 2029.
- EUDR: the draft said most micro and small businesses have until 30 June 2027. For timber that is wrong: the European Commission and GOV.UK say micro and small operators placing products covered by the old EU Timber Regulation must comply from 30 December 2026; 30 June 2027 is for other commodities. Paragraph corrected, 30 June 2027 row removed from the deadline table, 30 December row now says all business sizes; dashboard rules table and CSV corrected.
- "Two rules arrive within six weeks" became "within eight weeks" (publication moved from 20 November to 9 November).
- Care note: "Q3 2026 figures are due in December" corrected to 14 January 2027 (GOV.UK release calendar, confirmed).
- Care notes added: housing supply (new dwelling starts 1,502 in April to June 2026, 746 fewer than a year earlier; completions 1,571; DoF/NISRA, 19 August 2026; July to September due 18 November) and a CBAM/EUDR checked-on and not-advice line, with the Republic of Ireland movement point.
- Sources: NI Water's own 28 January 2026 release replaces the Water Magazine report; added NISRA Q2 2026 output, GOV.UK release announcement, DoF new dwelling statistics, DfI news release (19 March 2026), HMRC CBAM policy summary, Budget 2026 Red Book, European Commission EUDR page.
- Land Repair Helix link moved from the github.io address to robertjpark.co.uk (relative link on the page).
- Checked and unchanged: Q1 2026 output figures (NISRA, 25 June 2026), Q2 2026 (−1.7% on the quarter, +17.5% on pre-pandemic; NISRA, 24 September 2026), NI Water £7bn and 156 of 192 overflows, DfI voluntary developer contributions and 5,300 homes (19 March 2026), DAERA contaminated land status (Part III uncommenced; study "may be completed in 2027").

**Dashboard (`tools/dashboards/ni-construction-building.html`)**
- Rules table and CSV: UK CBAM now any non-UK origin, EU included, with the 31 January 2028 registration date; EUDR micro and small timber businesses from 30 December 2026.
- Context table: new dwelling starts and completions, April to June 2026, added.
- Sources: HMRC policy summary, European Commission EUDR page, DoF/NISRA new dwelling statistics and the Q3 release date added; NI Water primary source replaces Water Magazine. Checked-on note and footer now say updated 9 November 2026; commentary links say 9 November 2026. No github.io links.

### Focus on Transport & Fleet — 9 November 2026

*Signed off by Robert and published on Monday 9 November, four days early (was due Friday 13 November); re-dated to 9 November throughout (page, PDF file name and footer, post, dashboard).*

**Added**
- `blog/focus-on-transport-fleet-november-2026/index.html`: the issue as a web page, with three charts, the PDF reader and links to the dashboard and the Scopes Map.
- `assets/focus-on-transport/2026-11/`: charts (`01-chargers.png` public chargers per 100,000 by nation and region; `02-sectors.png` sector emissions, base year and 2024; `03-journeys.png` Translink bus and rail journeys) and the 5-page PDF `Focus-on-Transport-and-Fleet-9-November-2026.pdf`.
- `_posts/2026-11-09-focus-on-transport-fleet-november-2026.md`: summary post (18:45, 9 November).
- `tools/dashboards/ni-transport-fleet.html` (from branch `focus-on-dashboards`, updated), and its entry in `dashboards.md`.

**Changed from the signed-off draft, checked 9 November against official sources**
- Scopes Map link moved from the github.io address to robertjpark.co.uk.
- UK ETS shipping: the 50% surrender deduction for GB–NI voyages (either direction) is confirmed by the UK ETS Authority's main response on domestic maritime (GOV.UK, November 2025), which replaces the interim response as the source; port stays count in full (DNV). The same response confirms the first surrender, for 2026 and 2027 emissions, is due by 30 April 2028, so that date (left out of the draft pending this check) is now in the deadlines table.
- EV chargers: no newer DfT release. The 1 July 2026 statistics (published 27 August) remain the latest; the 1 October release is due on 25 November. NI figures unchanged (60.0 and 19.3 per 100,000).
- Public transport: DfI published 2025-26 statistics on 16 September 2026. Journeys rose to 84.0m, above 2019-20 (83.4m); rail 15.9m (4.9% above 2019-20), bus 68.1m (0.2% below). Stat tile, intro sentence, section heading ("Rail has recovered, buses nearly"), paragraph, chart and dashboard updated; the draft's "rail use has not recovered" was no longer true.
- EV attitudes: the 2024/25 survey (DfI/NISRA, 4 December 2025) replaces 2023/24: 19% would consider an EV next (25% in 2023/24, 38% in 2021/22); barriers price 75%, recharging 54%, public chargers 44%, range 43%.
- Zero emission goods vehicles: the draft said DfI was preparing changes; since 1 August 2026 category B drivers with two years' licence can drive ZEGVs up to 4,250 kg (5,000 kg with specialist equipment for disabled users) (DfI, 30 July 2026).
- Sources: RAC and Fleet News replaced by GOV.UK (DfT Electric Car Grant statements of 15 July and 3 December 2025; HMRC company car tax policy paper for 2028–30). Figures re-checked with no change: inventory (3.9 Mt, 21.3%, +9.2%), Electric Car Grant (£3,750, £37,000 cap, £1.3bn to 2030), BIK 4/5/7/9%.
- Dashboard: as-at date 9 November 2026; Translink, EV intent and barriers charts and tiles updated; shipping and ZEGV rows updated; sources moved to GOV.UK/DfI; footer and commentary links re-dated.

### v0.26.0 — 9 November 2026: thought piece on maritime and subsea-cable security

- `_posts/2026-11-09-ireland-europes-weak-flank.md`: "Ireland is Europe's weak flank, and the cables, cash and freight all land there" (agreed 5 November), signed off by Robert on 9 November and published the same evening (was due 16 November), in the Latest thinking strip until 23 November. Evidence-led; no motive claims. Corrections to the brief: the Yantar entered Ireland's zone in November 2024, not 2025; the EU-funding point is framed as the post-Brexit "project of mutual interest" mechanism, not a snub; Ireland ordered primary radar in September 2026 (full capability end of 2028).

### v0.25.2 — 9 November 2026: Policy series checks on the live pieces

The 13 Policy series pieces went live on 2 November before their pre-publication checks. The open checks were run on 9 November against official sources; these were corrected:

- ESOS: Invest NI's Energy Efficiency Capital Grant is paused and not taking applications (it was listed as able to fund follow-through); SI 2026/701 link now points to the `/made` version Parliament's record gives.
- Digital waste tracking: the Assembly's AERA Committee lists the Digital Waste Tracking Regulations (NI) 2026 (no made rule yet); the Waste Crime Action Plan statement now links to Parliament's record (HCWS1430), not a mirror.
- Closed for booking: NI legal basis for free household waste deposit added (1997 Order, Art. 25(1)(b)).
- Land law: ELD and Soil Monitoring Directive described as not on DAERA's Windsor Framework Annex 2 list (3 Apr 2026); CL:AIRE's own page replaces the LexisNexis summary.
- Lough Neagh: Utility Regulator's PC21 extension decision (21 Aug 2026) added as the source for £693m and 3.4%; Water Framework and Nitrates Directives described as not on DAERA's Annex 2 list.

Checked with no change needed: VAT zero rate still GB only; no NI BICS details yet; no DESNZ SECR/ESOS consultation; no Defra HFC next-steps report; no Year 2 PackUK fees; no final NI waste strategy; no England PFAS drinking-water consultation. Not verifiable from here (Hansard and legislation.gov.uk pages would not open): the DfE official's remark date, two Hansard link swaps, the Lough Neagh JR outcome.

### v0.25.1 — 9 November 2026: public realm post describes the revised Bill

- `_posts/2026-10-17-improving-the-public-realm.md`: "The law is part of the problem" now describes the reworked, shorter framework Bill (old amenity laws left to a Law Commission consolidation; definition, stewardship and continuous improvement, minimum and enhanced entitlements, appraisal; devolved adoption and the NI position). The live post still described the August draft (215 clauses, 26 Schedules, 37 enactments). The text was written on 17 October on branch `v0.7.0-content` but never merged; front matter kept as on main.

### v0.25.0 — 9 November 2026: put the priced offer where a buyer can see it

*From the commissioning-client review of 5 November. Approved by Robert on 9 November.*

- `_layouts/default.html`: "CBAM Desk" added to the main navigation after Services; same link in the self-contained navs of the UK CBAM Countdown and the CBAM Exposure Tracker.
- `index.html`: second hero button is now "UK CBAM Exposure Check, £495" (was "See services"); the tools band shows four tiles (Countdown, Exposure Tracker, Consultations Monitor, Carbon Jigsaw) instead of sixteen; puzzles, guides and classroom material stay on the tools page.
- Metals issue page, Countdown and Exposure Tracker: closing lines now point to the £495 check rather than "get in touch".
- `services.md`: ESOS section rewritten for the thresholds (250 staff, £44m/£38m; Phase 4 qualification 31 December 2026, notify by 5 December 2027) and says plainly that smaller firms are out of scope and get a carbon inventory and contract review instead.

### v0.24.3 — 7 November 2026: links to the Consultations Monitor

- `public-sector.md`: new "NI Consultations Monitor" section above Consultation responses, with a link to the dashboard (shown whether or not any responses are published).
- `public-sector/consultation-responses.md`: links to the monitor in the introduction and in "Help with your own response".
- `_posts/2026-11-05-when-did-your-voice-on-a-consultation-last-get-heard.md`: fix 2 ("A public consultation tracker") now points to the monitor, says what it covers and that it cannot count responses.

### v0.24.2 — 6 November 2026: Consultations Monitor weekly refresh

- `data/dashboards/ni-consultations/consultations.json`: 19 consultations added (C404–C422; 420 in all). One is high relevance (DfI Quay Street car park abandonment, Lisburn, closes 15 Dec), two medium (Belfast draft playing pitches strategy; DfT zero emission vehicle mandate review, closed), the rest low (UK Government items with NI in scope, including HMT/HMRC CBAM refinery products).
- Status roll-forward: 3 records closed and awaiting a response (C038, C372, C373). Responses found for 2 (C115 Lagan Meadows quiet area; C225 Belfast masterplan SPGs). 83 open, 2 not yet open.
- Corrections: C388 Black Paths engagement now opens 16 Nov (not yet open; no closing date given); closing dates filled for 11 records; opening dates fixed for C042, C372, C394, C402; better links for 13 records; duplicate C403 (Single Construction Regulator, already C202) removed.
- `_scripts/dashboards/consultations_build.py`: AS_AT 6 November 2026 and a changes line; page and CSV rebuilt.

### v0.24.1 — 5 November 2026: corrections from the three-reviewer hard review

- `working-with.md`: the professional indemnity line now says cover for the work Robert manages is being arranged and a certificate is supplied before any paid work starts.
- `assets/focus-on-agriculture/2026-10/Focus-on-Agriculture-October-2026.pdf`: the footer (page 1), contact line (page 6) and the farm-data-checker link now use robertjpark.co.uk; the old github.io address is gone from every public asset.
- Consultations Monitor: the DfI classes and thresholds review was listed twice (original 9 October close and the 6 November extension). Duplicate removed; 402 consultations; dashboard rebuilt; `dashboards.md` and the v0.24.0 entry corrected.
- "We don't fund the drains": the £68m road maintenance figure is the 2025–26 opening structural maintenance budget, not "this year"; relabelled in the post and the public realm dashboard tile, with the Highways Magazine source added.
- A "general information, not tax, legal or financial advice" line added to eight CBAM, ESOS and finance posts (including the three held pieces).
- `policy-series.md`: no longer says the first piece "publishes on 16 November" or "two a week". `dashboards.md`: "weekly" *Focus on* → monthly. `cbam-desk.md`: who it is for now reflects that goods dispatched from NI do not trigger EU CBAM.
- `_posts/2026-10-15-the-report-is-the-by-product.md`: date added to the front matter. Changelog filename for the Metals post corrected.
- `pr-check.yml`: now also fails if any PDF under `assets/` carries the old address or the personal mobile, or if a data file lists the same body and title twice.

### v0.24.0 — 5 November 2026: NI Consultations Monitor dashboard

- `tools/dashboards/ni-consultations-monitor.html`: new dashboard of every open, upcoming and recently closed public consultation at the 11 councils, nine departments and UK Government where NI is in scope (402 since 22 April 2025), with closing dates, response-publication rates by level and body, a council transparency score, and a filterable full list with summaries. Static, no outside scripts, self-hosted fonts.
- `data/dashboards/ni-consultations/`: the data behind it (`consultations.json`, `council_access.json`) and a full `consultations.csv` for download, following the 22 October review's data-folder pattern.
- `_scripts/dashboards/consultations_build.py`: builds the page from the data. Refresh: update the JSON, set `AS_AT`, add a `CHANGES` line, run `python3 _scripts/dashboards/consultations_build.py .`
- `dashboards.md`: entry added; lead line widened to mention consultations.

### Focus on Metals & Manufacturing — 5 November 2026 (branch `publish/metals-2026-11-06`)

*Signed off by Robert at 12:55 on 5 November and published straight away, a day early; re-dated to 5 November throughout (page, PDF file name and footer, post, dashboard).*

**Added**
- `blog/focus-on-metals-manufacturing-november-2026/index.html`: the issue as a web page, with three charts and the PDF.
- `assets/focus-on-metals/2026-11/`: charts (sales by destination, sector emissions, six deadlines) and the 6-page PDF.
- `_posts/2026-11-05-focus-on-metals-manufacturing-november-2026.md`: summary post (12:00, 5 November).
- `tools/dashboards/ni-metals-manufacturing.html`, and its entry in `dashboards.md`.

**Changed after a three-reviewer check on 5 November (scientist, engineer, Big Four consultant)**
- Blocker fixed: the draft said goods from the EU were outside UK CBAM. HMRC's policy summary (2 Nov 2026) says no jurisdiction is exempt and the levy applies to goods of any non-UK origin; carbon price relief covers only a carbon price actually paid, and free allowances do not count. Text, table, action points, stat tile, dashboard and charts all corrected.
- Industry emissions: the inventory attributes the fall to food and drink, chemicals and cement; the coal-and-oil-to-gas explanation belongs to electricity supply, so the heading and paragraph were rewritten. "1990" is now "the 1990 base year" (1995 for F-gases).
- Energy section rewritten for fabrication shops (welding and cutting plant, compressors, high-bay lighting, space heating on oil or LPG; LEDs, leak repair, VSDs, destratification).
- Product data advice: direct production emissions per tonne by product, precursors included, which is the shape of a CBAM request; corporate Scope 1 and 2 kept separate.
- Records to keep from 1 January, default values when the mill can't supply data, stockholder and freight-forwarder liability, ESOS thresholds, the Finance Act 2026 Part 5 citation, and a not-tax-advice line added.
- DDP point corrected: goods dispatched from NI do not trigger EU CBAM; exposure is shipping from GB or outside the EU direct to an EU customer.
- Rest-of-world sales are published (£5.5bn, +1.5%), not derived. Sources: Clifford Chance replaced by HMRC's own pages.

**Changed from the draft, checked 5 November (first pass)**
- ETS linking: still reported, not confirmed; the summit is on 20 November. The paragraph says so and promises an update after it.
- UK CBAM: the Emissions and Verification Regulations 2026 (SI 2026/995) are made and in force from 1 January 2027. Registration threshold is £50,000 in any 12 months (or expected within 30 days); HMRC registration opens 1 January 2028; 2027 importers have until 31 January 2028 (as reported by Clifford Chance). Budget 2026 default values (global 2027–28, country-specific from 2029) added.
- EU CBAM: "not formally extended to NI, under review" replaced with "does not apply in NI", matching the CBAM tracker and the EU law dashboard. The DDP point is softened to "check with your customs agent".
- Tool links moved from the github.io address to robertjpark.co.uk.
- `_scripts/dashboards/build.py`: metals dashboard dates and notes updated to match; new sources (HMRC, SI 2026/995, Budget 2026, Clifford Chance).

### v0.23.2 — 5 November 2026: DfI response marked as submitted

- `_posts/2026-11-06-response-planning-classes-and-thresholds.md`: Robert submitted the response to DfI on 5 November; `submitted` front matter and the page's details list now say so (closing date 6 November unchanged). Still publishes at 17:00 on Friday 6 November.

### v0.23.1 — 6 November 2026: consultation response on planning classes and thresholds

*Robert's instruction, 5 Nov 00:10: find the DfI consultation and draft a full response.*

- `_posts/2026-11-06-response-planning-classes-and-thresholds.md`: second entry on the Consultation responses page, Robert's response to DfI's Review of the Classes and Thresholds in the Schedule to the Planning (Development Management) Regulations (NI) 2015 (closed 6 November 2026, extended from 9 October). Better-regulation framing (second pass, 5 Nov 00:30): opens with the consultation response numbers (224, 100, 59, 67) and an open question on why they are tolerated; eighteen asks tagged by remit, context and five positions in Annex A; reviewed twice on 5 Nov by five agents (planning law, EU/trade law, science, business, finance) plus a US political/FDI/security reviewer in round two, with legal and factual corrections applied (nuclear is Class 2 not Class 1; reg 2(1)(b) already covers extensions; s.26(7) bars a deemed notice; NI tariffs just below the GB cap; dispatch-down 29.6%/22%; Celtic 2028), with a section on the EU and GB rules NI carries under the Windsor Framework without prior scrutiny (SMRs kept open, storage against dispatch-down, demand reduction with vouchers and training, no offshoring of production, energy equipment inside the carbon border and judged on the whole of ESG, with an embodied-carbon and supply-chain statement on major energy applications), including 20 MW for generation to match Scotland, Scotland's extensions rule, a fuel-production description, COMAH instead of GWh for chemical storage, NIFRS as consultee rather than major status for batteries, a hazardous-waste de minimis, a 28-day clock on section 26 referrals, and application numbers for the RIA. Scheduled for 17:00 on Friday 6 November, the moment the consultation closes; a 17:05 UTC Friday rebuild was added to `publish-scheduled-posts.yml`.
- `assets/consultations/2026-11-dfi-development-management-classes-thresholds-response.pdf`: the full response, 14 pages, built with the site fonts and logo (`_scripts/consultations/build_dfi_classes_thresholds_pdf.py` from `_scripts/consultations/dfi-classes-thresholds-response.md`).

### v0.23.0 — 2 November 2026: two thought pieces live with briefings and dashboards; Focus on Agriculture November

*Robert's instructions, 2 Nov 01:03–01:05.*

**Added**
- `_posts/2026-11-02-focus-on-agriculture-november-2026.md` at /blog/focus-on-agriculture-november-2026/, from the approved Claude Doc (sources opened 1 Nov 2026).
- Briefing 04 `assets/briefings/2026-11-ni-screen-how-do-we-grow-it-briefing.pdf` and Briefing 05 `assets/briefings/2026-11-who-pays-for-the-public-realm-briefing.pdf`: the full pieces with an "In numbers" panel and sources (built by `_scripts/briefings/build_thought_pdfs.py`).
- Dashboards `tools/dashboards/ni-screen-industry.html` and `tools/dashboards/ni-public-realm-water-roads.html` (built by `_scripts/dashboards/build_thought.py` from the figures cited in each piece; listed on `dashboards.md`).

**Changed**
- "Northern Ireland Screen is fantastic. So how do we grow it?" and "We don't fund the drains. Then we pay for the flood." moved from 10 and 12 Nov to publish now (files renamed to 2026-11-02-*), each with links to its briefing and dashboard.

### v0.22.0 — 2 November 2026: 13 policy pieces published now; four held

*Robert's instruction, 2 Nov 01:04, following his 1 Nov sign-off.*

**Changed**
- 13 approved Policy series pieces moved from the 16 Nov–20 Jan schedule to publish now (dated 2 Nov 2026, 00:01–00:13; files renamed to 2026-11-02-*; home-page `hero_until` 9 Nov): One data set, many requests; The price of a separate grid; ESOS and the audit that pays only if you act; Two refrigerant rulebooks; Green money, fewer rules; Northern Ireland's waste bill; Brown bins, black holes; The end of the paper trail; Gold in the bin; Closed for booking; Forever chemicals, two rulebooks; The land law Stormont never switched on; Lough Neagh and the price of clean water.
- Green money, fewer rules: grants line corrected. The Energy Efficiency Capital Grant is paused for review with no reopening date; the Resource Efficiency Capital Grant closed to new applications on 27 March 2026.
- Held with `published: false` (Robert's 1 Nov decision): The Irish Sea carbon bill (until after the 20 Nov UK–EU summit), Carbon borders as industrial policy (CBAM), Fertiliser: a small tax, a big bill and a lough, The Act that outran its plan (NICCA).

### v0.21.0 — 1 November 2026: Halloween pumpkins post and Briefing 03

**Added**
- `_posts/2026-11-01-carved-binned-and-smashed-the-full-cost-of-halloween-pumpkins.md`: *Carved, binned and smashed: the full cost of Halloween pumpkins in Northern Ireland*. Estimates for NI (about 818,000 carved, 425,000 uneaten, ~911 t of flesh, 21–41 t of seed), rats, hedgehogs and woodland, public realm harm, and a "design the after-party, not the ban" approach with seven recommendations. NI figures are pro-rata estimates from Hubbub UK data.
- `assets/briefings/2026-11-halloween-pumpkins-full-cost-briefing.pdf`: Briefing 03, four pages, in the Briefing 01 house style.

### v0.20.0 — 1 November 2026: "Which EU rules apply to me?" (decision 10)

**Added**
- `tools/which-eu-rules-apply.html`: three questions (what you make or handle, where your goods go, and whether goods from GB are "at risk") that return the matching rows from the EU law dashboard in four groups: EU rules for your goods in NI, moving goods from GB into NI, where GB and NI rules differ, and rules that reach you through EU customers. Runs in the browser; nothing is sent.
- `_scripts/dashboards/eu_rules_tool.py`: builds the tool from the data lists in `eu_build.py`, so the two never drift. Each law is mapped to the questions in two small tables; the build stops if a new law has no mapping, so the weekly update can't publish a law the tool doesn't know about. Run it after `eu_build.py`.

**Changed**
- EU law dashboard: links to the tool in the introduction and footer (no data change).
- `tools.md` and `public-sector.md`: links to the tool.
### v0.19.1 — 1 November 2026: check every push to main (decision 11, part 1)

**Changed**
- `.github/workflows/pr-check.yml`: also runs on every push to `main`, not only on pull requests, so a direct push that breaks a house rule (personal number, github.io address, Google Fonts, external script, broken front matter, rotating hero) shows a failed check and GitHub emails Robert.

**Still to do (Robert, in GitHub settings):** the branch ruleset on `main` that stops direct pushes and requires the PR check to pass. The tools Claude uses cannot change repository settings.

### v0.19.0 — 1 November 2026: one fixed home-page hero (decision 6)

**Changed**
- `index.html`: the rotating hero is gone. The home page always opens on "Carbon and environmental compliance for manufacturers working across two regimes" (Robert's decision 6, confirmed 1 Nov). The random-rotation script is removed.
- Thought pieces and Policy series posts with `hero_title` now appear in a "Latest thinking" strip under the hero instead: up to three, newest first, each shown only once published and until its `hero_until` date. Front matter is unchanged, so `hero_eyebrow`, `hero_title`, `hero_lead` and `hero_until` keep working as before; `hero_button` and `hero_button2` are no longer used.
- `assets/style.css`: `.latest-thinking` strip, three columns on wide screens.
- `.github/workflows/publish-scheduled-posts.yml`: extra daily rebuild at 07:35 UTC. Policy series posts are dated 07:30, but the site only rebuilt at 11:05 and 12:05 UTC, so they would have gone live about four and a half hours late.
- `.github/workflows/pr-check.yml`: the hero-script check is replaced by a check for exactly one h1, the fixed hero line, and no rotation script.

### v0.18.1 — 1 November 2026: build fix

**Fixed**
- `policy-series.md`: sorting ran before the empty-state check, so the live Pages build (future posts hidden) failed on a null list. Sort now happens inside the check.
- `cbam-desk.md`, `about.md`, `tools.md` and `privacy.md`: unquoted colons in `description` broke their front matter since v0.17.0 (Jekyll warned but built). Quoted.
- `.github/workflows/pr-check.yml`: the PR check now also builds with future posts hidden, as Pages does, and fails on front matter that does not parse.

### v0.18.0 — 1 November 2026: Policy series (17 scheduled pieces)

**Added**
- `policy-series.md` (/policy-series/): index page for the series, grouped by theme, listing each piece once it is live, with an empty state before 16 November.
- 17 scheduled posts in `_posts/` with `categories: [policy-series]` and `series_theme`, publishing at 07:30 on Mondays and Wednesdays from 16 November 2026 to 25 January 2027 (no posts in the Christmas fortnight): One data set, many requests (16 Nov); The price of a separate grid (18 Nov); ESOS and the audit that pays only if you act (23 Nov); The Irish Sea carbon bill (25 Nov); Carbon borders as industrial policy (30 Nov); Fertiliser: a small tax, a big bill and a lough (2 Dec); Two refrigerant rulebooks, one small market (7 Dec); Green money, fewer rules (9 Dec); Northern Ireland's waste bill (14 Dec); Brown bins, black holes (16 Dec); The end of the paper trail (4 Jan); Gold in the bin (6 Jan); Closed for booking (11 Jan); Forever chemicals, two rulebooks (13 Jan); The land law Stormont never switched on (18 Jan); Lough Neagh and the price of clean water (20 Jan); The Act that outran its plan (25 Jan). Time-sensitive pieces (consultations closing 30 Nov, ESOS 5 Dec, CBAM and F-gas 1 Jan) go first.
- `assets/policy-series/<slug>-lifecycle.png`: the lifecycle diagram from each piece (17 files, 2.8 MB in all).
- Each post carries a one-week home-page hero headline (`hero_until` = publish date + 7 days) pointing to the piece and to the series index.

**Changed**
- `public-sector.md`: "Policy series" paragraph linking the index, shown once the first piece is live.

**Source and process**
- Text taken unchanged from the 17 final drafts Robert approved on 1 November 2026 (Claude Docs, dated 30 October). Removed from each: the author chip line, the "final draft for review" line (replaced by "Facts checked to 30 October 2026") and the "Checks before publishing" list. Those checks are collected in the project doc `claude/policy-series-checks.md` for the week before each piece publishes.

### v0.17.0 — 1 November 2026: review actions, CBAM Desk and Who I work with (signed off 1 Nov)

*Merged on top of v0.16.0. On merge: the offsets post's description rewritten to match its new title; descriptions added to the two posts published since this branch was opened (Crystals in Confinement, Focus on Hospitality, Retail & Leisure), so every post has one.*

*Actions from the 22 October deep review. Not merged until Robert signs off; CBAM Desk prices are a recommendation awaiting his decision.*

**Added**
- `cbam-desk.md` (/cbam-desk/): fixed-price CBAM offer — free first call, £495 Exposure Check, £1,250 UK CBAM Importer Readiness, Supplier Data Pack from £1,750 per site, £250-a-month CBAM Desk. Prices benchmarked against published UK CBAM fees (October 2026).
- `working-with.md` (/working-with/): how each service is delivered, the registered specialists brought in (by category, no firm names yet), the Imperial associate roles, and consortium working.
- Home page: CBAM Exposure Tracker, Farm Carbon Data Checker and Dashboards tiles; structured business data (ProfessionalService, Larne, Co. Antrim; no street address).
- `assets/style.css`: `.update-box` for dated updates at the top of posts.

**Changed**
- Main menu: Dashboards added.
- Unique meta descriptions for Services, Public sector, Tools, About, Contact, Privacy, Blog and every published post.
- `_config.yml`: `locale: en_GB`.
- About: "sales management at Vodafone" corrected to "Dot Mobile, a Vodafone subsidiary".
- CBAM and CSRD post: dated update box (ETS link status and the 20 November summit, UK CBAM regulations, illustrative rate, indirect emissions deferred to 2029, NI outside the EU CBAM); "into GB" corrected to "into the UK, including Northern Ireland".
- Services and Public sector: links to CBAM Desk and Who I work with; "accredited partners" reworded to "registered and accredited specialists".
### v0.16.0 — 30 October 2026: Budget 2026 briefing and post

**Added**
- `_posts/2026-10-30-budget-2026-what-it-means-for-northern-ireland-businesses.md`: *Budget 2026: what it means for Northern Ireland businesses on energy, carbon and CBAM*, with a hero headline. Lead: the GB electricity discount, the 0% VAT on electricity and the end of Carbon Price Support all stop at the Irish Sea; NI is "funded to deliver a comparable scheme" with no design or date. Also covers UK CBAM default values (global 2027–28, country-specific from 2029), refined products proposed for CBAM scope, the energy-from-waste UK ETS delay, Landfill Tax, Plastic Packaging Tax certification, capital allowances, tariff suspensions and self-employed measures. Every claim paragraph-referenced to the Red Book (HC 726) or gov.uk guidance.
- `assets/briefings/2026-10-budget-2026-northern-ireland-business-briefing.pdf`: Briefing 02, six pages, in the Briefing 01 house style.

**Still to do** (from the Budget review of 28 October): CBAM countdown and CBAM Exposure Tracker need the global-default caveat for 2027–28; ESG regime tracker needs the Carbon Price Support, CCL, BICS, energy-from-waste and PPT entries and Red Book citations; CBAM and CSRD post needs a paragraph on default values and scope; the 2 November agriculture post should mention the fertiliser tariff suspension.

### v0.15.0 — 27 October 2026: Crystals in Confinement and the UK CBAM countdown

*Released ahead of v0.14.0 (review actions, CBAM Desk), which is still awaiting sign-off in PR 10.*

**Added**
- `_posts/2026-10-27-crystals-in-confinement.md` at /research/crystals-in-confinement/: a web article version of the Crystals in Confinement positioning paper, with facts rechecked on 27 October 2026. DAERA's cost and resource study received no tenders (DAERA says it may be completed in 2027), so the "report commissioned" line from v4 of the paper is corrected. The PFAS Plan land guidance is no longer given a date. The PDF is not linked until the updated paper is cleared.
- `tools/uk-cbam-countdown.html`: a live countdown to the UK CBAM on 1 January 2027, with the UK and EU dates that follow and a five-point checklist. Listed on `tools.md`.

**Changed**
- `about.md`: Vodafone corrected to Dot Mobile, a Vodafone subsidiary. Doctoral research described accurately (no degree awarded) and linked to the new article. Qualifications updated: CISL High Impact Leadership in Sustainability, Chartered IIA Certificate in Internal Audit modules, CIPR since 2014, FRSA, IoD.
- `_posts/2026-10-16-contaminated-land-in-northern-ireland.md`: links to the new article.

### v0.13.0 — 27 October 2026: spicy headlines and four thought pieces (for sign-off)

*Rebased on v0.12.0 (Storm Boelo). The public realm piece now builds on the Largs post rather than repeating its flood evidence: new title, banner and opening, with a link through to Largs.*

**Changed**
- `index.html`: the home-page hero rotation now reads extra headlines from post front matter (`hero_eyebrow`, `hero_title`, `hero_lead`, `hero_button`, `hero_button2`, optional `hero_until`). A post's headline joins the rotation only once the post is live, so the banner never links to an unpublished page. The three standing messages (manufacturers, suppliers, public sector) are unchanged; the manufacturers message stays the no-JavaScript default.
- `_posts/2026-10-17-improving-the-public-realm.md`: its old hard-coded hero message moved into front matter, with `hero_until` set to 12 November 2026 at 12:00, when the new public realm piece replaces it.

**Added** (scheduled posts, each with a hero headline)
- `_posts/2026-11-02-save-local-agriculture-stop-offshoring-our-food.md`: "If we want to save local agriculture, stop the regulations that offshore our food". Monday 2 November, 12:00.
- `_posts/2026-11-05-when-did-your-voice-on-a-consultation-last-get-heard.md`: "When did you last have your voice on a Stormont or EU consultation heard?" Thursday 5 November, 12:00.
- `_posts/2026-11-10-northern-ireland-screen-how-do-we-grow-it.md`: "Northern Ireland Screen is fantastic. So how do we grow it?" Tuesday 10 November, 12:00.
- `_posts/2026-11-12-we-dont-fund-the-drains-then-we-pay-for-the-flood.md`: public realm failure on investment and climate, drawing on the Public Realm Bill. Thursday 12 November, 12:00.

Each piece has three illustrative scenarios, practical fixes, the strongest counter-argument, "what would change my mind" and a source list (official sources first; no energy broker sites).
### v0.12.0 — 26 October 2026: Storm Boelo post and first briefing PDF

**Added**
- Blog post: *Largs flooded this morning. Nobody is to blame. That is the problem.* (`_posts/2026-10-26-largs-flooded-nobody-to-blame.md`), drawing on a UK/EU evidence review of public-realm under-investment and climate impacts, with a section on Kilroot and Ballylumford.
- First branded briefing PDF, *Built for Yesterday's Weather* (Briefing 01), at `assets/briefings/2026-10-built-for-yesterdays-weather-briefing.pdf`, linked from the post. New `assets/briefings/` folder for future briefings.

### v0.11.1 — 23 October 2026: response PDF rebranded

**Changed**
- `assets/consultations/2026-10-dfc-historic-environment-policy-response.pdf`: rebuilt with the official logo files (full lockup in the header, mark in the footer) and brand red #A61C1C. Text unchanged.

### v0.11.0 — 24 October 2026: Consultation responses

**Added**
- `public-sector/consultation-responses.md` (/public-sector/consultation-responses/): a section for selected consultation responses, listing every post in the `consultation-responses` category with consulting body, closing date and outcome.
- `_posts/2026-10-24-response-historic-environment-policy.md`: first entry, Robert's response to the DfC Historic Environment Policy consultation (closed 23 October 2026), with the eight asks and a link to the full response. Scheduled for 12:00 on 24 October 2026.
- `assets/consultations/2026-10-dfc-historic-environment-policy-response.pdf`: the branded 14-page response as submitted. The file is on the server from the merge but is not linked anywhere until the post publishes.
- `_posts/2026-10-24-publishing-my-consultation-responses.md`: blog post announcing the section. Scheduled for 12:01 on 24 October 2026.
- `.github/workflows/publish-scheduled-posts.yml`: asks GitHub Pages to rebuild at 11:05 and 12:05 UTC every day (falls back to an empty commit if the request is refused), so future-dated posts go live on time. Can also be run by hand from the Actions tab.

**Changed**
- `public-sector.md`: new "Consultation responses" paragraph linking the section. It only shows once at least one response has published.
- `HOW-TO-POST.md`: how to schedule a post and how to add a consultation response.

**Checked:** DfC's privacy notice for the consultation places no restriction on respondents publishing their own responses; DfC may publish responses itself, with personal data removed.

### v0.10.0 — 22 October 2026: CBAM Exposure Tracker

**Added**
- `tools/dashboards/cbam-exposure-tracker.html`: the CBAM Exposure Tracker, rebuilt from Robert's working dashboard as a fixed snapshot (figures as at 22 October 2026). One self-contained page: four data tables (EU certificate prices, NI goods trade, where an NI business stands, EU and UK rules), self-hosted fonts, no outside scripts, nothing stored. Unlike the agriculture dashboard, the tables and figures are written into the HTML, so the page reads without JavaScript; the script only adds the CSV downloads and the days-to-go count for the UK CBAM. Skip link, `:focus-visible`, scrollable labelled tables, dark mode.
- New "Where an NI business stands" table: six common situations (selling NI goods to the EU, importing CBAM goods into NI, outward processing, returned goods, an EU group company, GB goods via NI), with what applies under each regime and what to do.

**Checked against primary sources, and corrected**
- EU certificate prices (Q1 €75.36, Q2 €75.28, Q3 €82.32) and publication dates: match the Commission's price page.
- HMRC NI trade, year to June 2026 (£7.4bn exports to the EU, +6.7%, etc.): match the Q2 2026 commentary, published 17 September 2026. Now labelled as all goods, not CBAM goods.
- UK CBAM rules: match the GOV.UK policy summary updated 16 October 2026.
- **Northern Ireland row was wrong.** The working copy said EU CBAM treatment of NI goods should be checked case by case, and its intro said NI suppliers face data requests "from both sides". Corrected: goods produced in, or released for free circulation in, NI are outside the EU CBAM (UK Government written answer HL12132, 3 December 2025; Commission FAQ update, October 2026). The UK CBAM applies in NI from 1 January 2027.
- Removed the unverified "unused 2026 certificates cancelled 1 Nov 2027"; now "repurchased within limits, the rest cancelled".
- Added rows for emissions data and default values, and the UK–EU ETS link (Council mandate November 2025; no exemption in force).

**Changed**
- `dashboards.md`: CBAM Exposure Tracker entry, listed first.
- `tools.md`: Dashboards entry names both dashboards and links the tracker.
- `services.md`: link to the tracker under CBAM and CSRD. (There is no CBAM Desk offer page yet; link it from there when it exists.)

**Refresh due:** Q4 2026 EU price on 4 January 2027; first UK CBAM sector rates from 1 January 2027.

### v0.9.1 — 21 October 2026: custom domain and new email

**Changed**
- `CNAME`: the site now serves at https://robertjpark.co.uk (www redirects to it). GoDaddy DNS: four A records for @ to GitHub Pages (185.199.108.153, .109, .110, .111) and a CNAME for www to robertjparkuk.github.io. Old robertjparkuk.github.io links redirect automatically.
- `_config.yml`: `url` set to https://robertjpark.co.uk; `email` now robert@robertjpark.co.uk (Microsoft 365 Business Basic, tenant RobertJPark.onmicrosoft.com).
- `contact.md`, Planet Check, the farm checker, the agriculture briefing and dashboard: hard-coded addresses and email updated.

**Not changed:** the Focus on Agriculture PDF still prints robertjparkuk.github.io; that address redirects, so it can wait for the November issue.

### v0.9.0 — 20 October 2026: Dashboards

**Added**
- `tools/dashboards/ni-agriculture-land-carbon.html`: the NI Agriculture and Land Carbon dashboard, copied from Robert's working dashboard as a fixed snapshot (figures as at 18 October 2026). Self-contained: the ten data tables are inside the page, with no d3 or other outside script, and it uses the self-hosted fonts, so it contacts no third party and stores nothing. A Data and sources section lists every table's source and offers a CSV download for each.
- `dashboards.md` at `/dashboards/`: index of public dashboards.
- `_snippets/embed.html`: dashboard links.

**Changed**
- `tools.md`: Dashboards entry.
- `blog/focus-on-agriculture-october-2026/index.html`: a second call-out linking the briefing to its dashboard.

**How to add the next dashboard:** export its data and page from the working copy, rebuild it as a single file in `tools/dashboards/`, add it to `dashboards.md`, and keep private research (for example the NI Business Succession Screen) off the site. Refreshing figures means replacing the file; nothing updates by itself on GitHub Pages.

**Watch:** when the custom domain goes live, update the canonical and `og:` URLs in the dashboard as well as the two Focus on Agriculture pages.

### v0.8.1 — 19 October 2026: agriculture briefing review fixes

**Fixed**
- Removed `foa-website/`, a duplicate of the uploaded files that would have published a second copy of the briefing, tool and PDF under `/foa-website/`.
- Both new pages loaded Google Fonts (Poppins), breaking the privacy promise that no page contacts an outside service. They now use the self-hosted Fraunces, Source Sans 3 and Source Serif 4.
- Briefing page: main navigation (Home, Services, Tools, Blog, Contact) and a Privacy link in the footer.
- Farm Carbon Data Checker: logo links home like the other tools; Privacy link and "Facts as at" line; leftover `claude:viewport-fit-sides` meta tag removed.
- Farm Carbon Data Checker wording, to match the GHG Protocol and the Scopes Map: contractor fuel moved to Scope 3; a renewable tariff lowers only market-based Scope 2; exported power cannot be subtracted from Scope 2; land carbon is reported alongside emissions, not netted off.

**Added**
- `_posts/2026-10-18-focus-on-agriculture-october-2026.md`: a short summary post so the briefing appears in the Blog list, on the home page and in the RSS feed. Its `link:` sends listings straight to the full briefing; `blog/index.html` and `index.html` now honour `post.link`.
- `tools.md`: Farm Carbon Data Checker entry. `privacy.md`: the checker added to the local storage table.

### v0.8.0 — 18 October 2026: Focus on Agriculture and the Farm Carbon Data Checker

**Added**
- `blog/focus-on-agriculture-october-2026/index.html`: the October briefing (standalone page, embeds the PDF).
- `assets/focus-on-agriculture/2026-10/`: five infographics and the 7-page PDF.
- `tools/farm-data-checker/index.html`: checklist of 24 records for a farm Scope 1, 2 and 3 report, with NI sources, copy and CSV download; saves to local storage.
- `assets/brand/`: logo and mark as SVG and PNG, colour and reverse.

**Watch:** monthly series. When the custom domain goes live, update the hard-coded canonical and `og:` URLs in both standalone pages.

### v0.7.1 — 17 October 2026: post dates fix

**Fixed**
- The two 17 October posts were timed 09:00 and 10:00, so Jekyll treated them as future posts and left them off the site. Times moved to 00:10 and 00:20 so they publish on the next build. Note for future posts: never give a post a time later than when it's merged.

### v0.7.0 — 17 October 2026: self-hosted fonts, three puzzles, tool logos, rotating headlines, two posts

**Added**
- `assets/fonts/`: self-hosted Fraunces, Source Sans 3, Source Serif 4 and IBM Plex Mono (WOFF, Latin subset, SIL Open Font Licence files included), loaded from `assets/fonts/fonts.css`. Google Fonts links removed from the layout and every standalone page, so no page contacts a third party.
- `puzzles/scope-sort.html`: Scope Sort. 22 activities to sort into Scope 1, 2, 3 or "not counted", each with the reason.
- `puzzles/pillar-clash.html`: Pillar Clash. Ten ESG dilemmas with environmental, social and governance gauges.
- `puzzles/acronym-match.html`: Acronym Match. 33 acronyms, Core and Everything levels, six pairs per round.
- `assets/icons/`: 13 small logos, one per tool, puzzle and guide, in the same split ink-and-red style as the jigsaw mark.
- `assets/photos/`: 14 more licensed stock photos (bins collection, wind turbines, plant room, EV charging, shipping containers, net zero, forest, reuse jars, boardroom, CO2 compass, energy costs, farm panorama, packaging line, Giant's Causeway).
- `puzzles/planet-check-worksheet.pdf`: printable Planet Check worksheet, answers on separate pages; a Print button in the quiz.
- `tools/site-plans/`: six printable Land Repair Helix site plans (farm, verge, brownfield, factory, park, river); a Print site plan button in the tool.
- `_posts/2026-10-17-improving-the-public-realm.md` and `_posts/2026-10-17-offsets-are-a-scam.md`.

**Changed**
- `index.html`: four hero headlines (manufacturers; public realm guardianship; suppliers to manufacturers; public sector and trade bodies), one picked at random on each visit. Without JavaScript the manufacturers headline shows. The tools band is now a grid of logo tiles.
- `tools.md`: logo beside every entry; three new puzzles; links to the printables.
- `tools/land-repair-helix.html`: five new pairs (now 22): invasive plants, litter and fly-tipping, misconnected drains, light pollution, low soil carbon.
- Logos added to the headers of the other tools and guides.
- Photos added to `services.md`, `public-sector.md` and `about.md`.
- `tools/joined-up-wheel.html`: a "How I help" block on each issue, saying what Robert leads and where partners come in ("Led by me" means Robert is client manager and project lead; policy is delivered by Robert alone; outsourced carbon accountants, with the Qualifying Explanatory Statement (QES) verified by a UKAS-accredited verifier, for carbon; ESOS assessors and Lead Assessor sign-off for energy; multidisciplinary teams for environmental health and land; collaboration for water and waste).
- `privacy.md`: fonts are now self-hosted, so the only outside party is GitHub's hosting.

**Not used:** the school bus photo. A blurred copy is in Robert's Assets/web folder, but the image looks like a broadcast screen grab, so it stays off the site.

### v0.6.0 — 16 October 2026: privacy policy and three new tools

**Added**
- `privacy.md` at `/privacy/`, linked from every page footer. It states that the site collects no data: no analytics, no tracking, no cookies, no forms, and tool inputs stay on the visitor's device. It discloses the two third-party contacts: GitHub Pages logs IP addresses for security, and fonts load from Google. It also lists the two tools that use browser local storage (Carbon Jigsaw, Carbon Crossword) and how to clear it.
- `tools/incoterms.html`: Incoterms Chooser. Four questions lead to one of the 11 Incoterms® 2020 rules, with seller and buyer duties, warnings, copyable contract wording, a who-does-what matrix, and notes on GB–NI, NI–EU, DDP and CBAM, and Scope 3 freight.
- `puzzles/planet-check.html`: Planet Check, a 28-question GCSE quiz tagged to AQA Chemistry 4.9 and 4.10 and Biology 4.7, plus a Real world NI set. It has topic filters, explanations and a retry-missed option, and stores nothing.
- `tools/land-repair-helix.html`: The Land Repair Helix. Seventeen problem–fix base pairs across soil, water, contamination, PFAS, spills, rewilding and air, with a site-type filter, a starter plan builder and NI rules on each pair.

**Changed**
- `_layouts/default.html`: Privacy link in the footer.
- `tools.md`: added the three new tools.

**Audit (16 Oct 2026):** no analytics, tracking scripts, cookies, forms or data-sending code anywhere in the repo. External requests go only to Google Fonts. Browser storage is used only by the Carbon Jigsaw and the Carbon Crossword.

### v0.5.0 — 16 October 2026: home page tools band and photos

**Added**
- `assets/photos/`: 11 web-sized photos (max 1600 px). Five are licensed Adobe Stock images held by Robert J. Park: solar roof factory, food manufacturing, logistics and freight, warehouse, customs declaration. Six are Robert's own: LPG cylinders, NI Railways train, paint reuse container, young tree, weather station, artichoke with bee.
- Home page (`index.html`): a "Free tools and guides" band after the public sector band, linking the Carbon Jigsaw, Scopes Map, Joined-Up Wheel and both guides, illustrated with the solar roof photo.
- `assets/style.css`: styles for the tools band.
- `guides/circular-economy.html`: two photos illustrating the technical loop (paint reuse) and the biological loop (bee on artichoke).

**Changed**
- `tools/carbon-jigsaw.html`: UK CBAM flag now states the registration test correctly: £50,000 of CBAM goods over the past 12 months, or expected within the next 30 days. Iron and steel is named explicitly.

### v0.4.0 — 16 October 2026: e-waste and circular economy guides

**Added**
- `guides/e-waste.html`: E-waste Unpacked. Covers precious, critical/rare and hazardous materials; the six-stage treatment line with audit points (weighbridge, batch de-pollution tests to EN 50625, mass balance, downstream records, evidence notes); why shredders must know their input (permits, contamination, POPs plastics, evidence); the economics of reuse versus recycling and of design choices; the rules table (WEEE 2013 and 2025 amendments, POPs, RoHS, EU Battery Regulation in NI, UK Critical Minerals Strategy, EU Circular Economy Act); actions for NI businesses; and the environment-versus-social lens on exported e-waste.
- `guides/circular-economy.html`: Circular Economy Reality Check. Covers the roots of the theory (Boulding to the 9R ladder), technical and biological loops, an NI-focused scorecard by material, the barriers, a dated road ahead to 2035, the critical lens and practical steps.

**Changed**
- `tools.md`: new Guides section linking both.

**Watch:** the EU Circular Economy Act (proposed 15 December 2026; watch its passage), England's Circular Economy Growth Plan, and NI's final Circular Economy Strategy. Update both guides when these land.

### v0.3.0 — 16 October 2026: Carbon Jigsaw and Scopes Map

**Added**
- `tools/carbon-jigsaw.html`: The Carbon Jigsaw, a rough carbon checker with 12 pieces: boundary, electricity, gas, oil and LPG, vehicles, refrigerants, solar and wind, water, waste, business travel, commuting, and goods and freight (locked: needs a full inventory). It gives Scope 1, location-based Scope 2 and partial Scope 3, intensity per employee and per £1m turnover, and flags for ESOS, UK CBAM and customer requests. Everything runs in the browser and nothing is sent or stored on a server. It opens on a worked example that matches the sample bills.
- `tools/sample-bills/`: six SAMPLE bills (electricity, gas, heating oil, water and sewerage, waste, rates) from invented NI-style suppliers, with the figures the checker needs highlighted.
- `tools/scopes-map.html`: The Scopes Map. A value-chain diagram of Scope 1, Scope 2 and all 15 Scope 3 categories with GHG Protocol definitions, 15 "where the lines blur" cases (gas before and after the meter, LPG and butane, water sources, vehicles, home EV charging, refrigerants, freight, biomass, farm emissions, leased premises, welding CO₂ and SF₆, CHP exports, goods versus capital goods, flight contrails), and which gases count.
- Carbon Jigsaw water piece: asks where the water comes from (mains, borehole, rainwater, river) and where wastewater goes (sewer or on-site treatment). Only mains supply and sewer volumes take the Scope 3 water factors, and notes explain why.
- `assets/tools-mark.svg`: Tools logo, a jigsaw piece split ink/red to match the brand mark. (Redrawn as the split circle in v0.76.1.)

**Changed**
- `tools.md`: added the logo, the Carbon Jigsaw (first) and the Scopes Map.

**Factors:** UK Government GHG Conversion Factors for Company Reporting 2026 (DESNZ, published 11 June 2026). Location-based UK grid electricity 0.13096 kg CO2e/kWh and T&D 0.01299; natural gas 0.18231/kWh (gross CV); burning oil 2.54016/L. Full list in the script header. **Update every June** when DESNZ publishes the new set.

### v0.2.0 — 16 October 2026: interactive tools

**Added**
- `tools/joined-up-wheel.html`: The Joined-Up Wheel. Eight environmental issues around six business goals, showing triggers, current rules, routes in and overlaps. Deep links work, e.g. `/tools/joined-up-wheel.html#pfas` or `#tenders`.
- `tools/esg-regime-tracker.html`: ESG Regime Tracker. Shows regulation then (2023) and now (2026) by market, with filters for NI manufacturers and for councils/public bodies.
- `puzzles/carbon-crossword.html`: The Carbon Crossword. 24 terms with easy and hard clues and a UK/NI lean. The Print button prints the grid and clues, with answers on page 2.
- `tools.md`: the Tools page at `/tools/`, listing all three.
- `_snippets/embed.html`: link and iframe snippets for using the tools in blog posts.
- `WEBSITE-UPDATES.md`: this file.

**Changed**
- `_layouts/default.html`: added **Tools** to the main navigation, between Public sector and About.
- `_config.yml`: excluded `WEBSITE-UPDATES.md` from the public site.

**Facts as at:** 16 October 2026, shown in each tool's footer.

### v0.1.0 — 15–16 October 2026: launch

- Site launched on GitHub Pages with Home, Services, Public sector, About, Blog and Contact.
- First seven blog posts published.

---

## Backlog

### Waiting on Robert
- [ ] Merge pull request #5 (v0.7.0)
- [ ] Register the domain (e.g. robertjpark.co.uk), add it under Settings → Pages, set `url:` in `_config.yml`, tick Enforce HTTPS
- [x] Wheel "How I help" lines agreed and added (17 Oct 2026)
- [ ] Ask NIEA to confirm its position on POPs in WEEE plastics
- [ ] Planet Check: ask a GCSE science or geography teacher to sense-check the questions against CCEA specifications
- [ ] Read the two new posts and the NED one-pager for voice and accuracy, especially the Public Realm Bill figures
- [x] Carbon Jigsaw assumptions confirmed (17 Oct 2026)
- [x] Stock images kept downloaded and reviewed (17 Oct 2026)

### Ready to build next
- [ ] Blog posts launching the Carbon Jigsaw, Scopes Map, Incoterms Chooser, Land Repair Helix, puzzles and guides
- [ ] Printable versions of Scope Sort and Acronym Match for workshops
- [ ] Social share images (Open Graph) for posts and tools
- [ ] WOFF2 fonts (smaller files) when a converter is available

### Later
- [ ] Carbon Jigsaw phase 2: bill upload with automatic reading (needs a back end; not possible on GitHub Pages alone)
- [ ] Replace the Carbon Jigsaw's 2026 factors when DESNZ publishes the 2027 set (June 2027)

### Watch list (update pages when these land)
- [x] EU Circular Economy Act proposal (15 December 2026): e-waste and circular economy guides updated in v0.104.3
- [ ] EU Parliament plenary vote on car CO2 standards, 23 November 2026: ESG Regime Tracker
- [ ] SEAC final opinion on the EU universal PFAS restriction, expected end of 2026: Joined-Up Wheel, Land Repair Helix
- [ ] England's Circular Economy Growth Plan and NI's final Circular Economy Strategy: circular economy guide
- [ ] NI final Climate Action Plan: tracker and wheel
- [ ] GHG Protocol Scope 2 revision (consultation closed 31 January 2026): Scopes Map
- [ ] UK CBAM go-live, 1 January 2027: tracker, jigsaw, Incoterms Chooser, NI manufacturers card
- [ ] New Nutrients Action Programme rules: Land Repair Helix
- [ ] Any new edition of the Incoterms rules from the ICC: Incoterms Chooser

## Fact-check rule

Cite primary and official sources only: legislation, DAERA, NIEA, HMRC, Defra, the European Commission, ECHA and the NI Assembly. Do not cite energy broker websites.
