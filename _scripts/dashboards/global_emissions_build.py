#!/usr/bin/env python3
"""Build data/dashboards/global-emissions/series.json for the Climate now
"Who emitted the world's CO2" chart.

Input: Our World in Data's co2-data CSV (owid-co2-data.csv, GitHub
owid/co2-data, Global Carbon Budget 2026 release), passed as the first
argument. Column used: `co2` (million tonnes CO2, fossil fuels, cement and
flaring, territorial, today's borders).

Checked 29 Nov 2026 against the Global Carbon Project's own file "National
fossil carbon emissions v2026" (Territorial Emissions sheet, MtC x 3.664):
UK, US, Germany, Russia, Japan, China, India and World match for 1850, 1888,
1900, 1950, 1990, 2006, 2020 and 2025. The GCP national sheet starts in 1850;
1750-1849 come from OWID's extension of the same series and are labelled so.

Usage: python3 _scripts/dashboards/global_emissions_build.py owid-co2-data.csv .
"""
import csv, json, sys, os

src, root = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else '.')
v = {}
for r in csv.DictReader(open(src, encoding='utf-8')):
    if r['co2']:
        v[(r['country'], int(r['year']))] = float(r['co2'])
f = lambda c, y: v.get((c, y), 0.0)

GROUPS = [('United Kingdom', 'UK'), ('United States', 'United States'), ('Germany', 'Germany'),
          ('France', 'France'), ('EUREST', 'Rest of EU'), ('Russia', 'Russia'), ('Japan', 'Japan'),
          ('China', 'China'), ('India', 'India')]
years = list(range(1750, 2026))
series = {k: [] for _, k in GROUPS}
series['Rest of world'] = []
for y in years:
    named = 0.0
    for c, k in GROUPS:
        x = f('European Union (27)', y) - f('Germany', y) - f('France', y) if c == 'EUREST' else f(c, y)
        x = max(x, 0.0)
        series[k].append(round(x, 3))
        named += x
    series['Rest of world'].append(round(max(f('World', y) - named, 0.0), 3))

out = {
    'meta': {
        'title': "Who emitted the world's CO2, 1750-2025",
        'unit': 'million tonnes CO2 a year',
        'scope': 'Fossil fuels, cement and flaring; territorial; today\'s borders; land-use change excluded',
        'primary': 'Global Carbon Project, Global Carbon Budget 2026 (Friedlingstein et al. 2026)',
        'via': 'Our World in Data co2-data (GitHub), secondary',
        'checked': '2026-11-29',
        'gcp_national_from': 1850,
    },
    'years': years,
    'order': [k for _, k in GROUPS] + ['Rest of world'],
    'series': series,
    'world': [round(f('World', y), 3) for y in years],
}
p = os.path.join(root, 'data/dashboards/global-emissions/series.json')
json.dump(out, open(p, 'w'), separators=(',', ':'))
print('wrote', p, len(years), 'years')
