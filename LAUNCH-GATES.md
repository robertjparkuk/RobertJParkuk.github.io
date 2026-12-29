# Launch gates

Every change made because something is not yet in place is listed here, with the switch that undoes it. Kept off the public site by `_config.yml`.

## The switches (in `_config.yml`)

| Switch | Turn to `true` when | What it turns back on |
|---|---|---|
| `pi_cover` | Professional indemnity cover is bound and the certificate is in hand (**cleared 15 Dec 2026**: Hiscox policy PL-PSC10004119495/00, professional indemnity £2m aggregate, public liability £10m, cover from 16 Dec 2026, continuing cover; switched on in v0.93.4) | Insurance-in-place wording (v0.93.4): Services and Public sector banners, CBAM Desk note, sample review, Policy and law reform, Consultation responses, Terms (new Insurance section), the site footer and Working with me; the Site report reader's held wording in the registry also says cover is in place, so if `pi_cover` were ever switched off that registry text must be edited by hand. Together with `aml_supervised` (both needed since v0.88.0): the quotation, tender, framework and consortium wording on the home page, Contact, Public sector, Services and Working with me (held since v0.84.0); the "priced per job" lines on Services; the paid public affairs line on Policy and law reform; the response-drafting offer on Consultation responses; the "paid work starts only once…" line on Terms; and the CBAM advice products |
| `aml_supervised` | HMRC anti-money-laundering supervision is in place, or a professional adviser confirms in writing that it is not needed | Together with `pi_cover`, the CBAM advice products: the Readiness Review, short written answers, Importer Readiness, first return and the CBAM Desk subscription, with their buttons and prices across the site |
| `vat_registered` | HMRC confirms VAT registration (**cleared 30 Nov 2026**: HMRC letter of 21 Nov, VAT registration 533 9743 66, effective 1 Oct 2026; switched on in v0.80.0) | Footer, Terms and CBAM Desk terms show the VAT number and read "All prices exclude VAT, which is charged at the prevailing rate"; schema carries vatID |

## How to flip one

1. Change the switch in `_config.yml` from `false` to `true`.
2. Run `python3 _scripts/launch_gates.py` from the repo root. It updates the pages that cannot read the switches (listed below) and warns if any price on them no longer matches `cbam-desk.md`.
3. Add a line to `WEBSITE-UPDATES.md`, open a pull request, merge.

To reverse, set the switch back to `false` and run the script again.

## What each switch controls

**Pages that read the switches directly (Liquid):** `index.html` (home slides, the "Paid work starts once" line and CBAM link under "What I can help with", and the public-sector band), `contact.md`, `public-sector.md`, `services.md`, `cbam-desk.md` (booking note, VAT line), `cbam-desk/is-it-a-cbam-good.md`, `working-with.md` (PI line), `_posts/2026-11-11-twelve-dates-to-easter.md`, `_posts/2026-11-10-catholic-church-science-business-environment.md`, `cbam-desk/sample-review.md` and `_layouts/default.html` (since v0.93.2: the footer shows "All prices exclude VAT" only when both `pi_cover` and `aml_supervised` are true; the "Opening shortly" notes at the top of Services and Public sector; the CBAM Desk "quoted in writing, holds 90 days" line). Also `terms.md` (since v0.112.2: the "written quotation, holds for 90 days" line shows only when both `pi_cover` and `aml_supervised` are true).

**Pages flipped by the script** (registry: `_scripts/launch_gates_registry.json`, gate "advice"): `tools/uk-cbam-countdown.html`, `tools/dashboards/cbam-exposure-tracker.html`, `tools/dashboards/ni-regulatory-horizon.html` and its build script `_scripts/dashboards/horizon_build.py`, `blog/focus-on-metals-manufacturing-november-2026/index.html`, `tools/site-report-reader.html` (land-work call to action, since v0.93.2).

**If prices change:** update the "open" text for each registry entry to the new price before flipping, or the script will warn.

## Not on the website (tracked on the master list)

- Public-sector tendering registrations (eTendersNI and Ireland's eTenders) waited for `pi_cover`, which cleared on 15 Dec 2026. Quotation and tender wording on the site still waits for `aml_supervised` as well.
- Paid ministerial contact for clients waits for the lobbying register once `vat_registered` is true.
