#!/usr/bin/env python3
"""Brand chart images for the electricity-prices dashboard: a 640x400 dashboard
thumbnail and images for the postcard. Reads the dashboard's series.json.

  python3 _scripts/creatives/electricity_chart_image.py            # thumbnail only
  draw(path, w, h, short=True) for a narrow (landscape-postcard) panel
"""
import json, glob
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
# Static Source Sans 3 instances (the system copy is a variable font, which matplotlib
# reads only at its lightest weight). Make them with fontTools' instancer if missing.
for f in glob.glob("/tmp/SourceSans3Static-*.ttf"): fm.fontManager.addfont(f)
plt.rcParams["font.family"] = "Source Sans 3 Static" if glob.glob("/tmp/SourceSans3Static-*.ttf") else "DejaVu Sans"
RED, INK, GREY, GRID, BG, MUTED = "#a61c1c", "#1a1a1a", "#5E6E80", "#E6E0DC", "#F6F4F2", "#5F5856"
S = json.load(open("data/dashboards/electricity-prices/series.json"))["series"]

def draw(path, w, h, short=False, source=False, scale=None):
    u = scale or min(w, h * 1.4) / 640   # scale unit
    fig = plt.figure(figsize=(w/100, h/100), dpi=100, facecolor=BG)
    top = 0.80 if short else 0.86
    ax = fig.add_axes([0.10 if short else 0.08, 0.13 if source else 0.09, 0.62 if short else 0.70, top - (0.13 if source else 0.09)], facecolor=BG)
    names = {"ni": "NI" if short else "Northern Ireland", "ew": "E&W" if short else "England & Wales", "sc": "Scotland"}
    ends = {}
    for key, col, lw in (("sc", GREY, 2.2), ("ew", INK, 2.2), ("ni", RED, 3.6)):
        pts = [(r["year"], r[key+"_real"], r["estimate"]) for r in S if r[key+"_real"] is not None]
        est = [p for p in pts if p[2]] + [p for p in pts if p[0] == 1990]
        act = [p for p in pts if not p[2]]
        if len(est) > 1: ax.plot([p[0] for p in est], [p[1] for p in est], color=col, lw=lw*u, ls=(0, (2.2, 1.6)))
        ax.plot([p[0] for p in act], [p[1] for p in act], color=col, lw=lw*u)
        ends[key] = (act[-1][1], col)
    # end labels, spaced so they never overlap
    order = sorted(ends.items(), key=lambda kv: -kv[1][0]); gap = 3.2; last = None
    for key, (y, col) in order:
        yl = y if last is None else min(y, last - gap); last = yl
        ax.annotate(names[key], (2025, y), xytext=(2026.2, yl), textcoords="data", color=col,
                    fontsize=15*u, fontweight=600, va="center", annotation_clip=False)
    ax.set_xlim(1986, 2025.5); ax.set_ylim(8, 47)
    ax.set_yticks([10, 20, 30, 40]); ax.set_yticklabels(["10p", "20p", "30p", "40p"])
    ax.set_xticks([1986, 2005, 2025] if short else [1986, 1995, 2005, 2015, 2025])
    ax.tick_params(colors=MUTED, labelsize=13*u, length=0, pad=6*u)
    ax.grid(axis="y", color=GRID, lw=1*u)
    for s in ax.spines.values(): s.set_visible(False)
    title = ("Pence per kWh, typical household,\nin today's money (2026 prices)" if short
             else "Pence per kWh, typical household, in today's money (2026 prices)")
    fig.text(ax.get_position().x0, 0.965, title, color=INK, fontsize=16*u, fontweight=600, va="top", linespacing=1.15)
    if source:
        fig.text(ax.get_position().x0, 0.025, "Sources: DESNZ, HM Treasury, Hansard. 1986–89 estimated (dashed).",
                 color=MUTED, fontsize=11*u, va="bottom")
    fig.savefig(path, facecolor=BG); plt.close(fig)

if __name__ == "__main__":
    draw("assets/dashboards/electricity-prices.jpg", 640, 400)
