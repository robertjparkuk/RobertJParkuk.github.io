#!/usr/bin/env python3
"""Fetch the Cost Watch figures into data/costwatch/costwatch.json.

Runs in GitHub Actions before each site build (nightly at 01:00 UTC, and on
every other build), like the Climate now figures. Nothing is committed back to
the repo. The JSON in the repo is the starting snapshot; each run starts from
the live site's own copy (https://robertjpark.co.uk/data/costwatch/costwatch.json),
adds what is new, and keeps the last good values if a source fails, marking
that source "stale".

Sources (all public, no keys, no logins):
  SEM day-ahead  SEMO/SEMOpx market results files (reports.sem-o.com), the
                 day-ahead auction (SEM-DA, NI-DA market), half-hourly EUR and GBP.
                 SEMO states no reuse licence: we publish daily averages only.
  GB gas         ONS "System Average Price (SAP) of gas" dataset (source:
                 National Gas Transmission), daily, p/kWh. Open Government Licence.
  EU carbon      EEX EU ETS primary auction results (public xlsx per year),
                 auction clearing price EUR/tCO2. Check EEX terms before
                 republishing raw rows; we publish the clearing price only.
  Currency       Bank of England database, XUDLERS (EUR per GBP) and XUDLUSS
                 (USD per GBP), daily spot at 4pm London.
  Hand-kept      _data/costwatch.yml: UK CBAM rates and UK ETS quarterly
                 average auction price (HMRC), CfD reference strike prices.

Usage:
  python3 _scripts/costwatch/fetch_costwatch.py [--out data/costwatch/costwatch.json]
        [--backfill-from 2019-01-01] [--check]
--backfill-from fetches SEM files from that date (slow; used once to seed).
--check prints what each source returned and always exits 0.

Added 15 December 2026 (WORK thread "Build an NI electricity price dashboard").
"""
import argparse, concurrent.futures as cf, datetime as dt, io, json, os, re, sys, urllib.request

UA = "Mozilla/5.0 (compatible; cost-watch-dashboard)"
LIVE_URL = "https://robertjpark.co.uk/data/costwatch/costwatch.json"
NOW = dt.datetime.now(dt.timezone.utc)
TODAY = NOW.date()


def get(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def num(s):
    return float(s.replace(",", "."))


# ------------------------------------------------------------ SEM day-ahead
SEMO_API = "https://reports.sem-o.com/api/v1/documents/static-reports"


def sem_file_list(since):
    """Names of SEM-DA market result files published since `since` (date)."""
    names, page = {}, 1
    while True:
        url = (f"{SEMO_API}?DPuG_ID=EA-001&page_size=500&page={page}"
               f"&sort_by=PublishTime&order_by=DESC")
        d = json.loads(get(url))
        stop = False
        for it in d["items"]:
            day = it["Date"][:10]
            if day < since.isoformat():
                stop = True
                continue
            rn = it["ResourceName"]
            if rn.startswith("MarketResult_SEM-DA_"):
                # keep the latest file for each delivery day
                names[day] = max(names.get(day, rn), rn)
        if stop or page >= d["pagination"]["totalPages"]:
            return names
        page += 1


def sem_day(name):
    """Daily average (baseload) and peak (16:00-19:00 local) prices from one file."""
    txt = get(f"https://reports.sem-o.com/documents/{name}").decode("utf-8", "replace")
    lines = [l.strip() for l in txt.splitlines()]
    out, i, market = {}, 0, None
    while i < len(lines):
        l = lines[i]
        if l.startswith("Market;"):
            market = l.split(";")[1]
        m = re.match(r"Index prices;30;(EUR|GBP)", l)
        if m and market == "NI-DA":
            times = lines[i + 1].split(";")
            vals = [num(v) for v in lines[i + 2].split(";") if v]
            out[m.group(1)] = (times, vals)
            i += 3
            continue
        i += 1
    if "EUR" not in out:
        return None
    times, eur = out["EUR"]
    gbp = out.get("GBP", (None, []))[1]
    # delivery day in Irish/UK local time: the first period starts 23:00Z (winter) or 22:00Z (summer)
    t0 = dt.datetime.fromisoformat(times[0].replace("Z", "+00:00"))
    day = (t0 + dt.timedelta(hours=2)).date().isoformat()
    # peak = periods whose UTC start falls 16:00-18:59 local; approximate local by +1h in summer
    summer = t0.hour == 22
    pk = [j for j, t in enumerate(times) if 16 <= (dt.datetime.fromisoformat(t.replace("Z", "+00:00")).hour + (1 if summer else 0)) % 24 < 19]
    avg = lambda a: round(sum(a) / len(a), 2) if a else None
    return {"date": day, "eur": avg(eur), "gbp": avg(gbp),
            "eur_peak": avg([eur[j] for j in pk if j < len(eur)]),
            "eur_min": round(min(eur), 2), "eur_max": round(max(eur), 2), "n": len(eur)}


def sem_dayahead(prev, backfill_from=None):
    rows = {r["date"]: r for r in (prev or {}).get("daily", [])}
    since = dt.date.fromisoformat(backfill_from) if backfill_from else TODAY - dt.timedelta(days=21)
    names = sem_file_list(since)
    with cf.ThreadPoolExecutor(8) as ex:
        for r in ex.map(lambda n: _safe(sem_day, n), sorted(names.values())):
            if r:
                rows[r["date"]] = r
    daily = [rows[k] for k in sorted(rows)]
    return {
        "daily": daily,
        "unit": "EUR/MWh and GBP/MWh, simple average of 48 half-hours",
        "source": "SEMO / SEMOpx day-ahead market results (SEM-DA, NI-DA)",
        "source_url": "https://www.semopx.com/market-data/",
        "licence": "No reuse licence stated by SEMO; daily averages only are published here",
    }


def _safe(f, *a):
    try:
        return f(*a)
    except Exception as e:  # one bad file must not sink the run
        print(f"  skip {a}: {e}", file=sys.stderr)
        return None


# ------------------------------------------------------------ SEM history (Ember)
EMBER_DAILY = "https://files.ember-energy.org/public-downloads/price/outputs/european_wholesale_electricity_price_data_daily.csv"


def sem_history(prev=None):
    """SEM day-ahead daily averages since October 2018, from Ember (labelled Ireland).

    SEMO keeps only about a year of files, so the page uses this for the long view
    and SEMO's own files for the latest year.
    """
    daily = []
    for l in get(EMBER_DAILY, timeout=120).decode("utf-8", "replace").splitlines():
        p = l.split(",")
        if len(p) >= 4 and p[1] == "IRL" and p[3]:
            # Ember's Ireland dates run one day after SEMO's delivery day (checked
            # 15 Dec 2026 over the 363 days both cover: median gap 0.7% once
            # shifted, 13% unshifted), so move them back one day to match SEMO.
            d = (dt.date.fromisoformat(p[2]) - dt.timedelta(days=1)).isoformat()
            daily.append({"date": d, "eur": round(float(p[3]), 2)})
    return {
        "daily": daily,
        "unit": "EUR/MWh, daily average",
        "source": "Ember, European wholesale electricity price data (Ireland = the all-island SEM); primary sources SEMOpx and ENTSO-E",
        "source_url": "https://ember-energy.org/data/european-wholesale-electricity-price-data/",
        "licence": "CC BY 4.0 (secondary source)",
    }


# ------------------------------------------------------------ GB gas (ONS SAP)
ONS_SAP_PAGE = "https://www.ons.gov.uk/economy/economicoutputandproductivity/output/datasets/systemaveragepricesapofgas"


def gas_sap(prev=None):
    import openpyxl
    html = get(ONS_SAP_PAGE).decode("utf-8", "replace")
    link = re.search(r'href="(/file\?uri=[^"]+\.xlsx)"', html).group(1)
    wb = openpyxl.load_workbook(io.BytesIO(get("https://www.ons.gov.uk" + link)), read_only=True, data_only=True)
    ws = next(w for w in wb.worksheets if w.title.startswith("1."))
    daily = []
    for r in ws.iter_rows(values_only=True):
        if isinstance(r[0], dt.datetime) and isinstance(r[1], (int, float)):
            daily.append({"date": r[0].date().isoformat(), "p_kwh": round(r[1], 4)})
    pub = re.search(r"dataset(\d{6})\.xlsx", link)
    return {
        "daily": daily,
        "unit": "pence per kWh",
        "published": pub.group(1) if pub else None,
        "source": "ONS, System Average Price (SAP) of gas; data from National Gas Transmission",
        "source_url": ONS_SAP_PAGE,
        "licence": "Open Government Licence v3.0",
    }


# ------------------------------------------------------------ EU ETS auctions (EEX)
def eua_auctions(prev=None):
    import openpyxl
    rows = {(r["date"], r["name"]): r for r in (prev or {}).get("auctions", [])}
    years = range(2021, TODAY.year + 1) if not rows else [TODAY.year - 1, TODAY.year]
    for y in years:
        url = f"https://public.eex-group.com/eex/eua-auction-report/emission-spot-primary-market-auction-report-{y}-data.xlsx"
        try:
            wb = openpyxl.load_workbook(io.BytesIO(get(url)), read_only=True, data_only=True)
        except Exception as e:
            print(f"  EEX {y}: {e}", file=sys.stderr)
            continue
        ws = wb.worksheets[0]
        hdr = None
        for r in ws.iter_rows(values_only=True):
            if hdr is None:
                if r and "Date" in r and any(isinstance(c, str) and c.startswith("Auction Price") for c in r):
                    hdr = {c: i for i, c in enumerate(r) if c}
                continue
            d, name = r[hdr["Date"]], r[hdr["Auction Name"]]
            p = r[hdr[[k for k in hdr if k.startswith("Auction Price")][0]]]
            status = r[hdr["Status"]] if "Status" in hdr else "successful"
            if isinstance(d, dt.datetime) and isinstance(p, (int, float)) and str(status).lower().startswith("success"):
                rows[(d.date().isoformat(), name)] = {"date": d.date().isoformat(), "name": name, "eur": round(p, 2)}
    auctions = sorted(rows.values(), key=lambda r: r["date"])
    return {
        "auctions": auctions,
        "unit": "EUR per tonne CO2 (auction clearing price)",
        "source": "EEX, EU ETS primary auction results",
        "source_url": "https://www.eex.com/en/market-data/environmentals/eu-ets-auctions",
        "licence": "Public download; clearing prices only are republished here",
    }


# ------------------------------------------------------------ Currency (Bank of England)
def fx(prev=None):
    start = "01/Jan/2019"
    url = ("https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?csv.x=yes"
           f"&Datefrom={start}&Dateto=now&SeriesCodes=XUDLERS,XUDLUSS&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N")
    txt = get(url).decode("utf-8", "replace").splitlines()
    daily = []
    for l in txt[1:]:
        p = l.split(",")
        if len(p) >= 3 and p[1] and p[2]:
            d = dt.datetime.strptime(p[0], "%d %b %Y").date().isoformat()
            daily.append({"date": d, "eur": float(p[1]), "usd": float(p[2])})
    return {
        "daily": daily,
        "unit": "euros and US dollars per pound, spot, 4pm London",
        "source": "Bank of England database, series XUDLERS and XUDLUSS",
        "source_url": "https://www.bankofengland.co.uk/boeapps/database/",
        "licence": "Bank of England; free reuse with attribution",
    }


# ------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/costwatch/costwatch.json")
    ap.add_argument("--backfill-from")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--no-live", action="store_true", help="start from --out, not the live site copy")
    a = ap.parse_args()

    prev = {}
    if not a.no_live:
        try:
            prev = json.loads(get(LIVE_URL))
        except Exception as e:
            print(f"live copy unavailable ({e}); starting from the repo copy", file=sys.stderr)
    if not prev and os.path.exists(a.out):
        prev = json.load(open(a.out))

    out = {"generated": NOW.strftime("%Y-%m-%dT%H:%MZ"), "sources": {}}
    jobs = {
        "sem_dayahead": lambda p: sem_dayahead(p, a.backfill_from),
        "sem_history": sem_history,
        "gas_sap": gas_sap,
        "eua": eua_auctions,
        "fx": fx,
    }
    for key, fn in jobs.items():
        old = (prev.get("sources") or {}).get(key)
        try:
            val = fn(old)
            val["status"], val["fetched"] = "ok", out["generated"]
        except Exception as e:
            print(f"{key}: FAILED {e}", file=sys.stderr)
            val = old or {"status": "missing"}
            if old:
                val["status"] = "stale"
        out["sources"][key] = val
        if a.check:
            n = len(val.get("daily") or val.get("auctions") or [])
            print(f"{key}: {val.get('status')} rows={n}")

    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w") as f:
        json.dump(out, f, separators=(",", ":"))
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
