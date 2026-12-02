"""Draws the four COP31 in plain English infographics (SVG) into assets/briefings/cop31/.
Run from the repo root:  python3 _scripts/briefings/cop31/graphics.py
Rebuilt 29 November 2026 with COP31 panels 1-16 applied. Plain Python, no dependencies."""
import os, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.join(ROOT, 'assets', 'briefings', 'cop31')
RED, INK, MUTED, RULE, BG, PALE = '#A61C1C', '#1A1A1A', '#5A5A5A', '#E6E2E0', '#F7F4F2', '#FBEBEB'
FONT = "'Source Sans 3','Source Sans Pro',Arial,sans-serif"
e = html.escape

def wrap(s, n):
    out, line = [], ''
    for w in s.split():
        if len(line) + len(w) + 1 > n and line: out.append(line); line = w
        else: line = (line + ' ' + w).strip()
    if line: out.append(line)
    return out

def text(x, y, s, size=14, fill=INK, weight=None, anchor=None, lh=None, width=None, italic=False):
    lines = wrap(s, width) if width else [s]
    lh = lh or round(size * 1.3)
    a = f' text-anchor="{anchor}"' if anchor else ''
    w = f' font-weight="{weight}"' if weight else ''
    it = ' font-style="italic"' if italic else ''
    return ''.join(f'<text x="{x}" y="{y + i*lh}" font-size="{size}" fill="{fill}"{w}{a}{it}>{e(l)}</text>' for i, l in enumerate(lines)), len(lines) * lh

def svg(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d" font-family="{FONT}">'
            f'<title id="t">{e(title)}</title><desc id="d">{e(desc)}</desc><rect width="{w}" height="{h}" fill="#fff"/>{body}</svg>')

def foot(y, s, w=900):
    t, _ = text(0, y, s, 11.5, MUTED, width=int(w / 6.2))
    return t

# 1. Then and now
def then_and_now():
    rows = [('Result', 'Paris Agreement adopted by every country', 'No overall decision; technical decisions only'),
            ('Warming', 'About 1°C above pre-industrial (WMO estimate at the time)', '1.44°C in 2025; 1.48°C averaged over 2023–2025'),
            ('United States', 'Joined the Agreement', 'Left Paris 27 Jan 2026; leaves the UN treaty 27 Feb 2027; no delegation'),
            ('Fossil fuels', 'Not named', 'Named in 2023 (Dubai); not repeated in 2025 or 2026'),
            ('Finance goal', 'US$100bn a year by 2020 (first met in 2022)', 'At least US$300bn a year by 2035, within a US$1.3tn call'),
            ('Presidency', 'One presidency (France)', 'Shared: Türkiye held the presidency; Australia chaired the negotiations'),
            ('Carbon border charges', 'None', 'EU charge since Jan 2026; UK charge from 1 Jan 2027'),
            ('UK and EU carbon markets', 'One market (UK inside the EU)', 'Separate since Brexit; agreed to link, target 1 Jan 2028')]
    W, x1, x2, cw = 900, 200, 535, 345
    b = text(0, 24, 'Then and now: Paris 2015 and Antalya 2026', 20, INK, 700)[0]
    b += text(0, 46, 'In 2015 the problem was getting everyone to sign up. In 2026 it is getting them to deliver.', 14, MUTED)[0]
    y = 70
    b += f'<rect x="{x1-10}" y="{y}" width="{cw-10}" height="30" fill="{INK}"/><rect x="{x2-10}" y="{y}" width="{cw+20}" height="30" fill="{RED}"/>'
    b += text(x1, y + 20, 'Paris, COP21 (2015)', 14, '#fff', 700)[0] + text(x2, y + 20, 'Antalya, COP31 (2026)', 14, '#fff', 700)[0]
    y += 30
    for i, (k, a, c) in enumerate(rows):
        ta, ha = text(x1, y + 22, a, 13.5, INK, width=46)
        tc, hc = text(x2, y + 22, c, 13.5, INK, width=54)
        tk, hk = text(0, y + 22, k, 13.5, INK, 700, width=26)
        h = max(ha, hc, hk) + 16
        if i % 2 == 0: b += f'<rect x="0" y="{y}" width="{W}" height="{h}" fill="{BG}"/>'
        b += tk + ta + tc
        y += h
    b += f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{RULE}"/>'
    y += 22
    b += foot(y, '1.44°C in 2025 (WMO, ±0.13°C). Three-year average 2023–25: 1.48°C. The Paris goal is 1.5°C over the long term, not in a single year; WMO puts long-term warming at 1.34–1.41°C. Overshoot means going above 1.5°C for a time before being brought back down. Sources: WMO (14 Jan 2026); UNFCCC; OECD; UN depositary notification C.N.102.2026; GOV.UK. Robert J. Park · robertjpark.co.uk', W)
    return svg(W, y + 52, 'Then and now: Paris 2015 and Antalya 2026',
               'Comparison table. ' + ' '.join(f'{k}: Paris 2015, {a}; Antalya 2026, {c}.' for k, a, c in rows), b)

# 2. Timeline 1992-2028
def timeline():
    ev = [('1992', 'Rio', 'UN climate treaty agreed', 'yes'), ('1995', 'Berlin, COP1', 'First COP', 'yes'),
          ('1997', 'Kyoto, COP3', 'Binding cuts for rich countries only', 'yes'),
          ('2009', 'Copenhagen, COP15', 'Talks collapse; US$100bn a year pledged by 2020', 'no'),
          ('2015', 'Paris, COP21', 'Every country sets its own target', 'yes'),
          ('2021', 'Glasgow, COP26', 'First COP text to mention coal ("phase down")', 'yes'),
          ('2022', 'Sharm el-Sheikh, COP27', 'Loss and damage fund agreed', 'yes'),
          ('2023', 'Dubai, COP28', 'Call to "transition away from fossil fuels"', 'yes'),
          ('2024', 'Baku, COP29', 'New finance goal: US$300bn a year by 2035', 'yes'),
          ('2025', 'Belém, COP30', 'Global Mutirão decision adopted; fossil fuels left out', 'yes'),
          ('2026', 'Antalya, COP31', 'No headline decision; technical decisions only', 'no'),
          ('2027', 'Addis Ababa, COP32', 'First COP in Ethiopia; first in Africa since 2022', 'future'),
          ('2028', 'COP33, Asia-Pacific', 'Host still to be chosen; second global stocktake ends', 'future')]
    W, lx, step = 900, 92, 40
    b = text(0, 24, 'Thirty-six years of climate COPs, 1992 to 2028', 20, INK, 700)[0]
    b += text(0, 46, 'Selected moments, not to scale. Filled: agreement reached. Open: failure or no headline deal. Dashed: still to come.', 13.5, MUTED)[0]
    y0 = 82
    b += f'<line x1="{lx}" y1="{y0-10}" x2="{lx}" y2="{y0 + step*(len(ev)-3)}" stroke="{INK}" stroke-width="2"/>'
    b += f'<line x1="{lx}" y1="{y0 + step*(len(ev)-3)}" x2="{lx}" y2="{y0 + step*(len(ev)-1)+8}" stroke="{MUTED}" stroke-width="2" stroke-dasharray="4 4"/>'
    for i, (yr, place, what, kind) in enumerate(ev):
        y = y0 + i * step
        b += text(lx - 22, y + 5, yr, 15, INK, 700, 'end')[0]
        if kind == 'yes': b += f'<circle cx="{lx}" cy="{y}" r="8" fill="{RED}"/>'
        elif kind == 'no': b += f'<circle cx="{lx}" cy="{y}" r="8" fill="#fff" stroke="{RED}" stroke-width="3"/>'
        else: b += f'<circle cx="{lx}" cy="{y}" r="8" fill="#fff" stroke="{MUTED}" stroke-width="2" stroke-dasharray="3 3"/>'
        b += text(lx + 22, y + 5, place, 15, RED if kind == 'no' else INK, 700)[0]
        b += text(lx + 230, y + 5, what, 14.5, INK if kind != 'future' else MUTED)[0]
        if kind == 'no': b += text(W, y + 5, 'No deal', 12.5, RED, 700, 'end')[0]
    y = y0 + step * len(ev)
    b += foot(y, 'Failures or no headline deal on this timeline: Copenhagen 2009 and Antalya 2026. Belém 2025 adopted its main decision, without naming fossil fuels. Sources: UNFCCC; UN News; Earth Negotiations Bulletin. Robert J. Park · robertjpark.co.uk', W)
    return svg(W, y + 34, 'Thirty-six years of climate COPs, 1992 to 2028',
               'Vertical timeline. ' + ' '.join(f'{yr}, {p}: {w}' + ('. No deal.' if k == 'no' else ' (to come).' if k == 'future' else '.') for yr, p, w, k in ev), b)

# 3. Scenarios
def scenarios():
    sc = [('1', 'Muddle through', 'Most likely', 4, 'COPs keep agreeing technical decisions while headline texts stay thin. Real movement happens in smaller groups: carbon-market links, border charges, national fossil-fuel exit plans.', 'A COP32 text that again avoids fossil fuels; more national exit roadmaps.'),
          ('2', 'An African reset', 'Possible', 3, 'COP32 lands a figure for adaptation finance and a working just-transition mechanism. Fossil fuels are handled through Brazil\'s roadmap outside the formal talks.', 'A number for adaptation finance in the June 2027 Bonn texts; new donor pledges.'),
          ('3', 'Rules change', 'Less likely, high impact', 2, 'Frustration with one-country vetoes leads to reform of how decisions are taken, such as a fallback vote. A long shot: the voting rule (rule 42) has never been adopted.', 'The outside advice on reform the UN climate chief has asked for; the rules-of-procedure debate.'),
          ('4', 'Fragmentation', 'Less likely, rising', 2, 'More countries step back after the US, COPs become forums for trade rows over carbon border charges, and serious climate policy moves to trading blocs.', 'Further withdrawals; delay in naming a COP33 host; agenda fights over trade.')]
    W, cw, gap = 900, 440, 20
    b = text(0, 24, 'Four ways the next COPs could go', 20, INK, 700)[0]
    b += text(0, 46, 'Scenarios, not forecasts. The likelihoods are my judgement.', 14, MUTED)[0]
    ch = 205
    for i, (n, name, lik, dots, body, watch) in enumerate(sc):
        x, y = (i % 2) * (cw + gap), 66 + (i // 2) * (ch + gap)
        b += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{BG}"/><rect x="{x}" y="{y}" width="{cw}" height="4" fill="{RED}"/>'
        b += text(x + 18, y + 38, f'{n}. {name}', 19, INK, 700)[0]
        for d in range(5):
            b += f'<circle cx="{x + 24 + d*16}" cy="{y + 60}" r="5.5" fill="{RED if d < dots else "#fff"}" stroke="{RED}" stroke-width="1.5"/>'
        b += text(x + 112, y + 65, lik, 13.5, RED, 700)[0]
        t, h = text(x + 18, y + 94, body, 14, INK, width=58)
        b += t
        b += text(x + 18, y + 106 + h, 'Watch for:', 13, MUTED, 700)[0]
        b += text(x + 92, y + 106 + h, watch, 13, MUTED, width=46)[0]
    y = 66 + 2 * (ch + gap) + 4
    b += foot(y, 'Dots show relative likelihood on my judgement, not a probability. Robert J. Park · Environment · Carbon · Public Affairs · robertjpark.co.uk', W)
    return svg(W, y + 22, 'Four ways the next COPs could go',
               ' '.join(f'Scenario {n}, {name} ({lik}): {body} Watch for: {w}' for n, name, lik, _, body, w in sc), b)

# 4. Road to COP33
def road():
    W = 900; x0, x1 = 40, 860
    def X(y, m): return x0 + ((y - 2027) * 12 + (m - 1)) / 23 * (x1 - x0)
    axis = 250
    top = [(2027, 1.0, '1 Jan 2027', 'UK CBAM starts', 'UK intends to exempt EU, EEA and Swiss-origin goods (not yet law)'),
           (2027, 2.0, '1 Feb 2027', 'EU CBAM certificates on sale', ''),
           (2027, 9.97, '30 Sep 2027', 'First EU CBAM declaration', 'For 2026 imports; 50-tonne annual threshold'),
           (2028, 1.0, '1 Jan 2028', 'UK–EU carbon markets link (target)', 'EU exemption for UK goods expected')]
    bot = [(2027, 1.9, '27 Feb 2027', 'US leaves the UN climate treaty', ''),
           (2027, 3.5, '15 Mar 2027', 'Views due on the just-transition mechanism', ''),
           (2027, 6.0, 'June 2027', 'Bonn talks', 'Carbon-market funding; trade dialogue'),
           (2027, 11.25, '8–19 Nov 2027', 'COP32, Addis Ababa', 'First COP in Ethiopia'),
           (2028, 11.0, 'Nov 2028', 'COP33, Asia-Pacific', 'Host to be chosen; second global stocktake ends')]
    b = text(0, 24, 'The road to COP33: dates that matter, 2027 to 2028', 20, INK, 700)[0]
    b += text(0, 46, 'Above the line: carbon border charges and markets. Below: the UN talks.', 14, MUTED)[0]
    b += f'<line x1="{x0}" y1="{axis}" x2="{x1}" y2="{axis}" stroke="{INK}" stroke-width="2"/>'
    for (yy, mm, lab) in [(2027, 7, 'Jul 2027'), (2028, 1, 'Jan 2028'), (2028, 7, 'Jul 2028')]:
        x = X(yy, mm)
        b += f'<line x1="{x}" y1="{axis-6}" x2="{x}" y2="{axis+6}" stroke="{INK}"/>' + text(x, axis + 20, lab, 11.5, MUTED, None, 'middle')[0]
    lanes_top = [70, 190, 70, 150]; lanes_bot = [300, 360, 420, 300, 360]
    def item(x, ly, date, head, sub, up, col):
        s = f'<line x1="{x}" y1="{axis}" x2="{x}" y2="{ly + (34 if up else -16)}" stroke="{col}" stroke-width="1.5"/>'
        s += f'<circle cx="{x}" cy="{axis}" r="6" fill="{col}"/>'
        anchor = 'end' if x > 700 else None
        tx = x - 6 if anchor else x + 6
        s += text(tx, ly, date, 13, col, 700, anchor)[0]
        s += text(tx, ly + 17, head, 14, INK, 700, anchor)[0]
        if sub: s += text(tx, ly + 33, sub, 12.5, MUTED, anchor=anchor, width=34)[0]
        return s
    for (yy, mm, d, h, s), ly in zip(top, lanes_top): b += item(X(yy, mm), ly, d, h, s, True, RED)
    for (yy, mm, d, h, s), ly in zip(bot, lanes_bot): b += item(X(yy, mm), ly, d, h, s, False, INK)
    y = 500
    b += foot(y, 'Neither carbon border exemption is law until regulations are made. EU dates: Regulation (EU) 2023/956 as amended by Regulation (EU) 2025/2083. Sources: GOV.UK (DESNZ, 20 Nov 2026; HMRC); UNFCCC; UN depositary notification C.N.102.2026. Status 29 November 2026. Robert J. Park · robertjpark.co.uk', W)
    return svg(W, y + 36, 'The road to COP33: dates that matter, 2027 to 2028',
               'Timeline from January 2027 to November 2028. Carbon border and markets: ' + '; '.join(f'{d}, {h}' + (f' ({s})' if s else '') for _, _, d, h, s in top) +
               '. UN talks: ' + '; '.join(f'{d}, {h}' + (f' ({s})' if s else '') for _, _, d, h, s in bot) + '.', b)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, f in [('then-and-now', then_and_now), ('timeline-1992-2028', timeline), ('scenarios', scenarios), ('road-to-cop33', road)]:
        open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8').write(f()); print('wrote', name)
