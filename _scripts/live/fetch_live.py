#!/usr/bin/env python3
"""Fetch the "live" figures for the Climate now dashboard into data/live/latest.json.

Runs in GitHub Actions before each site build (daily at 01:00 UTC, and on every
other build). Nothing is committed: the JSON goes into the built site only.

If a source fails, the last good value is carried over from the live site's own
copy (https://robertjpark.co.uk/data/live/latest.json) and marked "stale", so a
broken feed never blanks the page.

Sources (all public, no keys):
  GB grid    NESO Carbon Intensity API (api.carbonintensity.org.uk), CC BY 4.0
  NI grid    SONI/EirGrid Smart Grid Dashboard (smartgriddashboard.com/api/chart/),
             the JSON behind SONI's public dashboard; not a documented API
  CO2        NOAA GML Mauna Loa daily and monthly means (public domain)
  Temperature Copernicus C3S Climate Pulse, ERA5 daily global air temperature
  Tax        HMRC tax receipts and NICs for the UK, statistics table (ODS, monthly)

Usage:  python3 _scripts/live/fetch_live.py [--out data/live/latest.json] [--check]
--check prints what each source returned and always exits 0 (used in PR checks).

Added 29 November 2026 (Marketing, Branding and Creatives chat).
"""
import argparse, csv, datetime as dt, io, json, os, re, sys, urllib.request

UA = "robertjpark.co.uk climate-now (+https://robertjpark.co.uk/contact/)"
LIVE_URL = "https://robertjpark.co.uk/data/live/latest.json"
NOW = dt.datetime.now(dt.timezone.utc)


def get(url, headers=None, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def get_json(url, headers=None):
    return json.loads(get(url, headers).decode("utf-8"))


def iso(t):
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


# ---------------------------------------------------------------- GB grid
def gb_grid():
    cur = get_json("https://api.carbonintensity.org.uk/intensity")["data"][0]
    gen = get_json("https://api.carbonintensity.org.uk/generation")["data"]
    mix = {m["fuel"]: m["perc"] for m in gen["generationmix"]}
    y = (NOW - dt.timedelta(days=1)).strftime("%Y-%m-%d")
    day = get_json(f"https://api.carbonintensity.org.uk/intensity/date/{y}")["data"]
    vals = [d["intensity"]["actual"] for d in day if d["intensity"].get("actual") is not None]
    renew = sum(mix.get(k, 0) for k in ("wind", "solar", "hydro"))
    return {
        "intensity_g_per_kwh": cur["intensity"].get("actual") or cur["intensity"]["forecast"],
        "intensity_index": cur["intensity"].get("index"),
        "as_at": cur["from"],
        "yesterday_avg_g_per_kwh": round(sum(vals) / len(vals)) if vals else None,
        "yesterday": y,
        "mix_pct": mix,
        "wind_solar_hydro_pct": round(renew, 1),
        "source": "NESO Carbon Intensity API (CC BY 4.0)",
        "source_url": "https://carbonintensity.org.uk/",
    }


# ---------------------------------------------------------------- NI grid
def _rows(obj):
    """Find the list of {EffectiveTime, Value, FieldName} rows in the dashboard JSON."""
    if isinstance(obj, list):
        if obj and isinstance(obj[0], dict) and any(k.lower() == "value" for k in obj[0]):
            return obj
        for x in obj:
            r = _rows(x)
            if r:
                return r
    elif isinstance(obj, dict):
        for v in obj.values():
            r = _rows(v)
            if r:
                return r
    return []


def _soni(area, d_from, d_to):
    """Rows for one area between two dates, as (UTC datetime, value). Retries once:
    the dashboard sometimes returns no rows and then a full set a minute later."""
    from zoneinfo import ZoneInfo
    url = ("https://www.smartgriddashboard.com/api/chart/?region=NI&chartType=default&dateRange=week"
           f"&dateFrom={d_from:%d-%b-%Y}&dateTo={d_to:%d-%b-%Y}&areas={area}")
    hdr = {"Eirgrid-Content-Request": "Nextjs", "Accept": "application/json"}
    for attempt in range(2):
        rows = _rows(get_json(url, hdr))
        out = []
        for r in rows:
            k = {kk.lower(): vv for kk, vv in r.items()}
            if k.get("value") is None or not k.get("effectivetime"):
                continue
            t = dt.datetime.strptime(k["effectivetime"], "%d-%b-%Y %H:%M:%S").replace(tzinfo=ZoneInfo("Europe/London"))
            out.append((t.astimezone(dt.timezone.utc), float(k["value"])))
        if out:
            return sorted(out)
        import time; time.sleep(20)
    return []


def ni_grid():
    from zoneinfo import ZoneInfo
    local = NOW.astimezone(ZoneInfo("Europe/London")).date()
    yest = local - dt.timedelta(days=1)
    on = lambda rows, day: [v for t, v in rows if t.astimezone(ZoneInfo("Europe/London")).date() == day]
    co2 = _soni("co2intensity", yest, local)
    if not co2:
        raise RuntimeError("no NI rows returned")
    wind, dem = _soni("windactual", yest, local), _soni("demandactual", yest, local)
    co2_y, wind_y, dem_y = on(co2, yest), on(wind, yest), on(dem, yest)
    share = round(100 * sum(wind_y) / sum(dem_y), 1) if wind_y and dem_y and len(wind_y) == len(dem_y) and sum(dem_y) else None
    latest = co2[-1]
    return {
        "intensity_g_per_kwh": round(latest[1]),
        "as_at": iso(latest[0]),
        "yesterday_avg_g_per_kwh": round(sum(co2_y) / len(co2_y)) if len(co2_y) >= 90 else None,
        "yesterday": yest.isoformat(),
        "wind_share_of_demand_yesterday_pct": share,
        "source": "SONI/EirGrid Smart Grid Dashboard (dashboard data, not a documented API)",
        "source_url": "https://www.smartgriddashboard.com/ni/co2/",
    }


# ---------------------------------------------------------------- CO2
def co2():
    txt = get("https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_daily_mlo.csv").decode()
    daily = [l.split(",") for l in txt.splitlines() if l and not l.startswith("#")]
    daily = [r for r in daily if len(r) >= 5 and r[4].strip() not in ("", "-999.99")]
    y, m, d, _, v = daily[-1][:5]
    mtxt = get("https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv").decode()
    mm = [l.split(",") for l in mtxt.splitlines() if l and not l.startswith("#") and l[0].isdigit()]
    last = mm[-1]
    year_ago = next((r for r in mm if r[0] == str(int(last[0]) - 1) and r[1] == last[1]), None)
    return {
        "daily_ppm": round(float(v), 2), "daily_date": f"{int(y):04d}-{int(m):02d}-{int(d):02d}",
        "monthly_ppm": round(float(last[3]), 2), "month": f"{last[0]}-{int(last[1]):02d}",
        "monthly_ppm_year_before": round(float(year_ago[3]), 2) if year_ago else None,
        "source": "NOAA Global Monitoring Laboratory, Mauna Loa (Lan and Keeling)",
        "source_url": "https://gml.noaa.gov/ccgg/trends/",
    }


# ---------------------------------------------------------------- Temperature
def temperature():
    txt = get("https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv").decode()
    lines = [l for l in txt.splitlines() if l and not l.startswith("#")]
    rows = list(csv.DictReader(lines))
    last = rows[-1]
    cols = list(last.keys())
    t = next(c for c in cols if c.strip() == "2t")
    pi = next((c for c in cols if "pi" in c.lower() or "1850" in c), None)
    a91 = next((c for c in cols if c.lower().startswith("ano") and "91" in c), None)
    return {
        "date": last[cols[0]],
        "global_air_temp_c": round(float(last[t]), 2),
        "anomaly_vs_preindustrial_c": round(float(last[pi]), 2) if pi and last[pi] else None,
        "anomaly_vs_1991_2020_c": round(float(last[a91]), 2) if a91 and last[a91] else None,
        "era5_status": next((last[c] for c in cols if c.lower() == "status"), None),
        "source": "Copernicus Climate Change Service (C3S/ECMWF), ERA5 via Climate Pulse",
        "source_url": "https://pulse.climate.copernicus.eu/",
    }


# ---------------------------------------------------------------- HMRC receipts
TAXES = {
    "climate_change_levy": r"climate change levy",
    "landfill_tax": r"landfill",
    "aggregates_levy": r"aggregates",
    "plastic_packaging_tax": r"plastic packaging",
    "fuel_duties": r"fuel dut|hydrocarbon",
    "cbam": r"carbon border",
}


def hmrc_receipts():
    import pandas as pd  # installed in the workflow
    page = get_json("https://www.gov.uk/api/content/government/statistics/hmrc-tax-and-nics-receipts-for-the-uk")
    blob = json.dumps(page)
    ods = re.search(r"https://assets\.publishing\.service\.gov\.uk/[^\"\\]+?\.ods", blob).group(0)
    book = pd.read_excel(io.BytesIO(get(ods)), sheet_name=None, header=None, engine="odf")
    best = None
    for name, df in book.items():
        # header row = the row naming most of our taxes
        for i in range(min(len(df), 15)):
            row = [str(x).strip().lower() for x in df.iloc[i].tolist()]
            hits = {k: j for k, pat in TAXES.items() for j, cell in enumerate(row) if re.search(pat, cell)}
            if len(hits) >= 3 and (best is None or len(hits) > len(best[2])):
                best = (name, i, hits)
    if not best:
        raise RuntimeError("tax columns not found in " + ods)
    name, hrow, hits = best
    df = book[name].iloc[hrow + 1:]
    months = []
    for _, r in df.iterrows():
        d = pd.to_datetime(r.iloc[0], errors="coerce")
        if pd.isna(d):
            continue
        months.append((d, r))
    months = months[-12:]
    series = {k: [{"month": d.strftime("%Y-%m"), "gbp_m": (None if pd.isna(r.iloc[j]) else round(float(r.iloc[j]), 1))}
                  for d, r in months] for k, j in hits.items()}
    return {"sheet": name, "table_url": ods, "unit": "£ million, cash receipts", "last_12_months": series,
            "source": "HMRC tax receipts and National Insurance contributions for the UK (accredited official statistics)",
            "source_url": "https://www.gov.uk/government/statistics/hmrc-tax-and-nics-receipts-for-the-uk"}


SOURCES = {"gb_grid": gb_grid, "ni_grid": ni_grid, "co2": co2, "temperature": temperature, "tax": hmrc_receipts}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/live/latest.json")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    try:
        prev = get_json(LIVE_URL)
    except Exception:
        prev = {}
    out = {"generated": iso(NOW), "blocks": {}}
    for key, fn in SOURCES.items():
        try:
            out["blocks"][key] = {"status": "ok", "fetched": iso(NOW), **fn()}
            print(f"OK    {key}")
        except Exception as e:  # keep the last good value
            old = prev.get("blocks", {}).get(key)
            if old and old.get("status") in ("ok", "stale"):
                old["status"] = "stale"
                out["blocks"][key] = old
            else:
                out["blocks"][key] = {"status": "unavailable"}
            print(f"FAIL  {key}: {type(e).__name__}: {e}")
    if a.check:
        print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "last_12_months"} for k, v in out["blocks"].items()}, indent=1))
        return 0
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
