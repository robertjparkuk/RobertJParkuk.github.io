#!/usr/bin/env python3
"""Build data/dashboards/electricity-prices/series.json.

Typical household electricity price, pence per kWh including standing charge,
Northern Ireland, England and Wales, and Scotland, 1986 to 2025, in cash and in
today's money (2026 prices).

Every input below is copied from a primary source and named. Rerun with:
    python3 _scripts/dashboards/electricity_prices_build.py .
"""
import json, sys, pathlib

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
CHECKED = "29 November 2026"

# --- GDP deflator at market prices, calendar years, 2025 = 100.
# HM Treasury, "GDP deflators at market prices, and money GDP October 2026 (Budget)",
# published 29 Oct 2026 (ONS outturn to 2025; OBR forecast for 2026).
DEFL = {1986:31.6266,1987:33.3682,1988:35.4227,1989:38.2755,1990:41.5478,1991:44.3319,
1992:45.7775,1993:47.1483,1994:48.0194,1995:49.2748,1996:51.317,1997:51.3092,1998:52.0042,
1999:52.7384,2000:53.2608,2001:54.1657,2002:55.2887,2003:56.6242,2004:58.1642,2005:59.8523,
2006:61.6871,2007:62.9085,2008:65.005,2009:66.3178,2010:67.1637,2011:68.7396,2012:69.7531,
2013:71.1961,2014:72.2397,2015:72.6589,2016:73.9044,2017:74.99,2018:76.4375,2019:78.3418,
2020:82.2004,2021:82.7095,2022:87.4661,2023:92.9927,2024:96.5672,2025:100.0}
GROWTH_2026 = 2.9607   # per cent, OBR forecast in the same table
BASE = 100.0 * (1 + GROWTH_2026 / 100)   # "today's money" = 2026 prices

# --- DESNZ Quarterly Energy Prices table 2.2.2, average annual domestic standard
# electricity bills, standard credit, £ cash, incl. VAT, [E&W, Scotland, NI].
# Sheet "2.2.2 3,800 kWh" (1990-2019), "2.2.2 (3600kWh Historic)" (2020-2021),
# "2.2.2" at 3,400 kWh (2022-2025). Downloaded 29 Nov 2026.
B3800 = {1990:(278,260,295),1991:(307,283,320),1992:(328,301,342),1993:(326,303,353),
1994:(326,319,368),1995:(338,331,391),1996:(334,336,410),1997:(320,320,398),1998:(301,311,369),
1999:(294,309,369),2000:(286,304,348),2001:(278,302,359),2002:(276,302,368),2003:(277,303,368),
2004:(284,324,372),2005:(318,354,383),2006:(379,409,407),2007:(426,448,426),2008:(490,506,516),
2009:(502,530,592),2010:(488,516,571),2011:(529,551,603),2012:(561,580,648),2013:(599,616,634),
2014:(616,623,685),2015:(614,619,641),2016:(625,631,577),2017:(672.94,674.29,558.33),
2018:(731.26,732.13,614.37),2019:(779.34,792.84,651.22)}
B3600 = {2020:(758.04,758.05,659.79),2021:(824.87,818.70,707.00)}
B3400 = {2022:(1177.15,1174.13,845.71),2023:(1258.67,1371.65,969.62),
2024:(1124.22,1133.55,1070.95),2025:(1126.06,1131.95,1065.30)}

# --- 1986-1989, before the DESNZ series starts (estimates, shown dashed).
# England and Wales: average household bill at 3,300 kWh, £ cash, simple average of
# the 12 area boards. HC Deb 3 November 1994 (Mr Wardle). 1990 is used only to link.
EW_HANSARD = {1986:212,1987:207,1988:221,1989:236,1990:257}
# Northern Ireland: NIE standard domestic unit rate October 1986, 5.68p excl. standing
# charge (HC Deb 27 Feb 1987 vol 111 cc423-4W); NIE standard tariff from 1 April 1990,
# 6.84p (HC Deb 15 Dec 1994 vol 251 c737W); average overall NIE tariff rises from 1 April
# 1988 +9% and 1989 +6.1% (HC Deb 17 Oct 1989 vol 158 cc66-7W); around 8% planned for
# April 1990 (HC Deb 13 Mar 1990 vol 169 cc139-40W).
NI_UNIT_1986, NI_UNIT_1990 = 5.68, 6.84
NI_RISE = {1988:0.09, 1989:0.061, 1990:0.08}

# --- UK electricity use, TWh: DESNZ DUKES 2026 table 5.1.2 (published 30 Jul 2026),
# [total consumption by final users, domestic consumption]. 1986 on the all-generators
# basis (note 6). No consistent NI series back to 1986 has been found yet.
UK_TWH = {1986:(250.3,91.8),1987:(258.9,93.3),1988:(265.3,92.4),1989:(270.4,92.3),1990:(274.4,93.8),
1991:(281.1,98.1),1992:(281.5,99.5),1993:(286.1,100.5),1994:(285.3,101.4),1995:(295.9,102.2),
1996:(310.6,107.5),1997:(312.4,104.5),1998:(316.9,109.4),1999:(324.0,110.3),2000:(330.6,111.8),
2001:(333.9,115.3),2002:(334.0,120.0),2003:(336.9,123.0),2004:(339.6,124.2),2005:(349.3,125.7),
2006:(345.9,124.7),2007:(342.3,123.1),2008:(342.4,119.8),2009:(322.4,118.5),2010:(329.3,118.8),
2011:(318.3,111.6),2012:(318.8,114.7),2013:(316.8,113.4),2014:(303.3,108.1),2015:(303.9,107.8),
2016:(304.3,108.0),2017:(299.6,105.3),2018:(300.6,106.0),2019:(297.4,104.0),2020:(279.8,107.6),
2021:(285.4,106.6),2022:(271.0,95.8),2023:(270.3,92.7),2024:(271.1,93.7),2025:(275.6,96.2)}

def ppk(bill, kwh): return bill * 100.0 / kwh

def main():
    years = list(range(1986, 2026))
    rows = {}
    for y in years:
        if y in B3800: v, kwh, src = B3800[y], 3800, "DESNZ QEP 2.2.2 (3,800 kWh)"
        elif y in B3600: v, kwh, src = B3600[y], 3600, "DESNZ QEP 2.2.2 (3,600 kWh)"
        elif y in B3400: v, kwh, src = B3400[y], 3400, "DESNZ QEP 2.2.2 (3,400 kWh)"
        else: continue
        rows[y] = {"ew": ppk(v[0], kwh), "sc": ppk(v[1], kwh), "ni": ppk(v[2], kwh),
                   "est": False, "source": src}
    # England and Wales 1986-89: Hansard bills linked to DESNZ at 1990.
    link_ew = rows[1990]["ew"] / ppk(EW_HANSARD[1990], 3300)
    # NI 1986-89: the 1986 unit rate grossed up for standing charge by the 1990 ratio,
    # then walked forward with the published tariff rises; 1987 is the residual.
    gross = rows[1990]["ni"] / NI_UNIT_1990
    ni86 = NI_UNIT_1986 * gross
    f87 = (rows[1990]["ni"] / ni86) / ((1+NI_RISE[1988])*(1+NI_RISE[1989])*(1+NI_RISE[1990]))
    ni = {1986: ni86}
    ni[1987] = ni86 * f87
    ni[1988] = ni[1987] * (1+NI_RISE[1988])
    ni[1989] = ni[1988] * (1+NI_RISE[1989])
    for y in range(1986, 1990):
        rows[y] = {"ew": ppk(EW_HANSARD[y], 3300) * link_ew, "sc": None, "ni": ni[y],
                   "est": True, "source": "Estimate from Hansard (see method)"}
    out = []
    for y in years:
        r = rows[y]; k = BASE / DEFL[y]
        rec = {"year": y, "estimate": r["est"], "source": r["source"], "deflator_2025_100": DEFL[y]}
        for key in ("ni", "ew", "sc"):
            c = r[key]
            rec[key + "_cash"] = None if c is None else round(c, 2)
            rec[key + "_real"] = None if c is None else round(c * k, 2)
        rec["uk_final_twh"], rec["uk_domestic_twh"] = UK_TWH[y]
        out.append(rec)
    meta = {
      "title": "Household electricity prices since 1986, Northern Ireland and Great Britain",
      "unit": "pence per kWh, typical household on a standard credit tariff, standing charge and (from April 1994) VAT included",
      "real_basis": f"Today's money: 2026 prices. Cash figures multiplied by the GDP deflator for 2026 (2025 outturn x OBR forecast growth of {GROWTH_2026}% for 2026) divided by the deflator for each year.",
      "checked": CHECKED,
      "link_factor_ew_1990": round(link_ew, 4),
      "ni_standing_charge_grossup": round(gross, 4),
      "ni_1987_change_residual_pct": round((f87-1)*100, 1),
    }
    p = ROOT / "data/dashboards/electricity-prices"; p.mkdir(parents=True, exist_ok=True)
    (p / "series.json").write_text(json.dumps({"meta": meta, "series": out}, indent=1))
    print(json.dumps(meta, indent=1))
    for r in out:
        print(r["year"], r["ni_real"], r["ew_real"], r["sc_real"], "est" if r["estimate"] else "")

if __name__ == "__main__":
    main()
