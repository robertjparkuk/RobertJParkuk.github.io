/* Cost Watch dashboard (tools/dashboards/cost-watch.html).
   Reads /data/costwatch/costwatch.json (refreshed nightly at build time by
   _scripts/costwatch/fetch_costwatch.py) and /data/costwatch/reference.json
   (hand-kept). Draws plain SVG line charts; no libraries. Added 15 Dec 2026. */
(async function () {
  const NS = "http://www.w3.org/2000/svg";
  const $ = id => document.getElementById(id);
  const el = (n, a, p) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
  const css = v => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const dLong = s => { const [y, m, d] = s.split("-").map(Number); return `${d} ${MON[m - 1]} ${y}`; };
  const mLong = s => { const [y, m] = s.split("-").map(Number); return `${MON[m - 1]} ${y}`; };
  const f = (v, n = 1) => v == null ? "–" : v.toLocaleString("en-GB", { minimumFractionDigits: n, maximumFractionDigits: n });

  let D, R;
  try {
    [D, R] = await Promise.all(["/data/costwatch/costwatch.json", "/data/costwatch/reference.json"].map(u => fetch(u).then(r => r.json())));
  } catch (e) { $("cw-tiles").textContent = "The data file could not be loaded."; return; }
  const S = D.sources;

  // ---------- helpers
  const avg = a => a.length ? a.reduce((s, v) => s + v, 0) / a.length : null;
  function monthly(rows, key) {
    const m = new Map();
    for (const r of rows) { const k = r.date.slice(0, 7); if (r[key] == null) continue; (m.get(k) || m.set(k, []).get(k)).push(r[key]); }
    return [...m].map(([k, v]) => ({ date: k + "-15", label: mLong(k), v: avg(v), n: v.length }));
  }
  const fxByDate = new Map((S.fx?.daily || []).map(r => [r.date, r.eur]));
  const fxSorted = (S.fx?.daily || []).map(r => r.date);
  function eurPerGbp(date) { // nearest earlier BoE rate
    if (fxByDate.has(date)) return fxByDate.get(date);
    let lo = 0, hi = fxSorted.length - 1, best = null;
    while (lo <= hi) { const mid = (lo + hi) >> 1; if (fxSorted[mid] <= date) { best = fxSorted[mid]; lo = mid + 1; } else hi = mid - 1; }
    return best ? fxByDate.get(best) : null;
  }

  // ---------- combined SEM daily series in GBP: Ember (converted) then SEMO
  const semo = (S.sem_dayahead?.daily || []).filter(r => r.gbp != null);
  const firstSemo = semo.length ? semo[0].date : "9999";
  const hist = (S.sem_history?.daily || []).filter(r => r.date < firstSemo).map(r => { const fx = eurPerGbp(r.date); return fx ? { date: r.date, gbp: r.eur / fx, eur: r.eur, src: "Ember" } : null; }).filter(Boolean);
  const sem = hist.concat(semo.map(r => ({ ...r, src: "SEMO" })));

  // ---------- generic line chart
  function chart(id, series, opt = {}) {
    const svg = $(id); if (!svg || !series[0].pts.length) return;
    const vb = svg.viewBox.baseVal, W = vb.width, H = vb.height, m = { l: 52, r: 14, t: 12, b: 28 };
    const all = series.flatMap(s => s.pts);
    const t = p => Date.parse(p.date);
    const x0 = Math.min(...all.map(t)), x1 = Math.max(...all.map(t));
    let ymin = opt.ymin ?? 0, ymax = Math.max(...all.map(p => p.v));
    if (opt.ymin === "auto") ymin = Math.min(...all.map(p => p.v));
    const span = ymax - ymin, step = niceStep(span / 5);
    ymin = Math.floor(ymin / step) * step; ymax = Math.ceil(ymax / step) * step;
    const X = v => m.l + (v - x0) / (x1 - x0 || 1) * (W - m.l - m.r), Y = v => H - m.b - (v - ymin) / (ymax - ymin) * (H - m.t - m.b);
    const g = el("g", { class: "ep-grid" }, svg);
    for (let v = ymin; v <= ymax + 1e-9; v += step) { el("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v) }, g); el("text", { x: m.l - 6, y: Y(v) + 4, "text-anchor": "end" }, g).textContent = (opt.pre || "") + f(v, step < 1 ? 2 : 0); }
    const y0 = new Date(x0).getFullYear(), y1 = new Date(x1).getFullYear();
    if (opt.days) { // tick every ~2 weeks
      for (let tt = x0; tt <= x1; tt += 14 * 864e5) { const d = new Date(tt); el("text", { x: X(tt), y: H - m.b + 18, "text-anchor": "middle" }, g).textContent = `${d.getDate()} ${MON[d.getMonth()]}`; }
    } else {
      const every = (y1 - y0) > 5 ? 2 : 1;
      for (let y = y0 + 1; y <= y1; y += every) { const tt = Date.UTC(y, 0, 1); el("text", { x: X(tt), y: H - m.b + 18, "text-anchor": "middle" }, g).textContent = y; }
    }
    for (const s of series) {
      const d = s.pts.map((p, i) => (i ? "L" : "M") + X(t(p)).toFixed(1) + " " + Y(p.v).toFixed(1)).join("");
      el("path", { d, fill: "none", stroke: css(s.color) || s.color, "stroke-width": s.width || 2.5, "stroke-linejoin": "round" }, svg);
    }
    // hover
    const tip = svg.parentNode.querySelector(".ep-tip"), base = series[0].pts;
    const hit = el("rect", { x: m.l, y: m.t, width: W - m.l - m.r, height: H - m.t - m.b, fill: "transparent" }, svg);
    const guide = el("path", { d: "", stroke: css("--color-fg-muted"), "stroke-dasharray": "2 3" }, svg);
    hit.addEventListener("pointermove", ev => {
      const b = svg.getBoundingClientRect(), px = (ev.clientX - b.left) * W / b.width, tt = x0 + (px - m.l) / (W - m.l - m.r) * (x1 - x0);
      let best = base[0]; for (const p of base) if (Math.abs(t(p) - tt) < Math.abs(t(best) - tt)) best = p;
      guide.setAttribute("d", `M${X(t(best))} ${m.t}V${H - m.b}`);
      tip.innerHTML = opt.tip(best, series.map(s => s.pts.find(p => p.date === best.date)));
      tip.style.display = "block"; const L = X(t(best)) / W * b.width; tip.style.left = Math.max(0, Math.min(L + 12, b.width - 200)) + "px"; tip.style.top = "36px";
    });
    hit.addEventListener("pointerleave", () => { tip.style.display = "none"; guide.setAttribute("d", ""); });
  }
  function niceStep(r) { const p = Math.pow(10, Math.floor(Math.log10(r))), n = r / p; return (n < 1.5 ? 1 : n < 3 ? 2 : n < 7 ? 5 : 10) * p; }
  const srcLine = (id, s, extra = "") => { if ($(id) && s) $(id).innerHTML = `Source: <a href="${s.source_url}">${s.source}</a>. ${extra}${s.status === "stale" ? ` <span class="cw-status">Not updated since ${s.fetched?.slice(0, 10)}: the source did not respond.</span>` : ""}`; };

  // ---------- tiles
  const lastSem = sem[sem.length - 1];
  const last30 = sem.slice(-30).map(r => r.gbp), prev30 = sem.filter(r => r.date >= shiftYear(sem[sem.length - 30]?.date) && r.date <= shiftYear(lastSem.date)).map(r => r.gbp);
  function shiftYear(d) { return d ? (Number(d.slice(0, 4)) - 1) + d.slice(4) : ""; }
  const gas = S.gas_sap?.daily || [], lastGas = gas[gas.length - 1];
  const eua = S.eua?.auctions || [], lastEua = eua[eua.length - 1];
  const fx = S.fx?.daily || [], lastFx = fx[fx.length - 1];
  const gas30 = avg(gas.slice(-30).map(r => r.p_kwh));
  const pct = (a, b) => (a >= b ? "+" : "") + Math.round((a / b - 1) * 100) + "%";
  $("cw-tiles").innerHTML =
    `<div class="k-tile"><div class="k-lab">SEM day-ahead, ${dLong(lastSem.date)}</div><div class="k-big">£${f(lastSem.gbp, 0)}</div><div class="k-sub">per MWh (${f(lastSem.gbp / 10, 1)}p/kWh). 30-day average £${f(avg(last30), 0)}${prev30.length ? `, ${pct(avg(last30), avg(prev30))} on a year ago` : ""}</div></div>` +
    (lastGas ? `<div class="k-tile"><div class="k-lab">GB gas, ${dLong(lastGas.date)}</div><div class="k-big">${f(lastGas.p_kwh, 2)}p</div><div class="k-sub">per kWh, System Average Price. 30-day average ${f(gas30, 2)}p</div></div>` : "") +
    (lastEua ? `<div class="k-tile"><div class="k-lab">EU carbon auction, ${dLong(lastEua.date)}</div><div class="k-big">€${f(lastEua.eur, 2)}</div><div class="k-sub">per tonne CO2, clearing price</div></div>` : "") +
    (lastFx ? `<div class="k-tile"><div class="k-lab">Pound, ${dLong(lastFx.date)}</div><div class="k-big">€${f(lastFx.eur, 4)}</div><div class="k-sub">and $${f(lastFx.usd, 4)}, Bank of England spot</div></div>` : "");

  // ---------- electricity charts
  const semM = monthly(sem, "gbp");
  chart("c-sem-month", [{ pts: semM, color: "--red", width: 3 }], { pre: "£", tip: p => `<b>${p.label}</b><br>£${f(p.v, 1)}/MWh (${f(p.v / 10, 1)}p/kWh)` });
  srcLine("s-sem-month", S.sem_dayahead, `Before ${dLong(firstSemo)}: <a href="${S.sem_history?.source_url}">Ember</a> (CC BY 4.0), converted at Bank of England daily rates.`);
  const sem90 = sem.slice(-90).map(r => ({ date: r.date, v: r.gbp }));
  chart("c-sem-day", [{ pts: sem90, color: "--red" }], { pre: "£", days: true, tip: p => `<b>${dLong(p.date)}</b><br>£${f(p.v, 1)}/MWh` });
  srcLine("s-sem-day", S.sem_dayahead, "Daily average of the 48 half-hourly prices.");

  // renewal check: last-30 average vs rolling 30-day windows over 3 years
  const cut = shiftYear(shiftYear(shiftYear(lastSem.date)));
  const win = sem.filter(r => r.date >= cut).map(r => r.gbp), rolls = [];
  for (let i = 29; i < win.length; i++) rolls.push(avg(win.slice(i - 29, i + 1)));
  if (rolls.length) {
    const now = rolls[rolls.length - 1], lo = Math.min(...rolls), hi = Math.max(...rolls);
    const rank = Math.round(rolls.filter(v => v < now).length / rolls.length * 100);
    const word = rank < 25 ? "low" : rank < 50 ? "below the middle" : rank < 75 ? "above the middle" : "high";
    $("cw-check").innerHTML = `<p style="font-size:var(--cds-font-size-body);margin:6px 0">The last 30 days averaged <b>£${f(now, 0)}/MWh</b>. That is <b>${word}</b> in the three-year range: higher than ${rank}% of 30-day periods.</p>
      <div class="cw-range" role="img" aria-label="Current 30-day average within the three-year range"><i style="left:calc(${((now - lo) / (hi - lo) * 100).toFixed(1)}% - 2px)"></i></div>
      <div class="cw-range-lab"><span>Lowest £${f(lo, 0)}</span><span>Highest £${f(hi, 0)}</span></div>`;
  }
  // why: last 30 days vs the same window a year ago
  (function why() {
    const end = lastSem.date, start = sem[sem.length - 30]?.date; if (!start) return;
    const inWin = (rows, a, b) => rows.filter(r => r.date >= a && r.date <= b);
    const aY = shiftYear(start), bY = shiftYear(end);
    const m = (rows, key, a, b) => avg(inWin(rows, a, b).map(r => r[key]).filter(v => v != null));
    const rowsDef = [
      ["SEM day-ahead price", sem, "gbp", v => "£" + f(v, 0) + "/MWh", null],
      ["GB gas (SAP)", gas, "p_kwh", v => f(v, 2) + "p/kWh", up => up ? "Pushes it up" : "Pulls it down"],
      ["EU carbon (auctions)", eua, "eur", v => "€" + f(v, 2) + "/t", up => up ? "Pushes it up" : "Pulls it down"],
      ["Euros per pound", fx, "eur", v => "€" + f(v, 4), up => up ? "Stronger pound pulls the £ price down" : "Weaker pound pushes the £ price up"],
    ];
    const vals = {};
    $("cw-why").querySelector("tbody").innerHTML = rowsDef.map(([lab, rows, key, fmt, eff]) => {
      const now = m(rows, key, start, end), then = m(rows, key, aY, bY); vals[lab] = [now, then];
      if (now == null || then == null) return "";
      const ch = (now / then - 1) * 100;
      return `<tr><th scope="row">${lab}</th><td class="k-num">${fmt(now)}</td><td class="k-num">${fmt(then)}</td><td class="k-num">${ch >= 0 ? "+" : ""}${f(ch, 0)}%</td><td>${eff ? eff(ch >= 0) : "The result"}</td></tr>`;
    }).join("");
    // rough running cost of a gas plant: 50% efficient, 0.37 tCO2 per MWh of electricity
    const est = ([g, c, x]) => g * 10 / 0.5 + 0.37 * c / x;
    const nowE = est([vals["GB gas (SAP)"][0], vals["EU carbon (auctions)"][0], vals["Euros per pound"][0]]);
    const thenE = est([vals["GB gas (SAP)"][1], vals["EU carbon (auctions)"][1], vals["Euros per pound"][1]]);
    if (isFinite(nowE) && isFinite(thenE)) {
      const carbonNow = 0.37 * vals["EU carbon (auctions)"][0] / vals["Euros per pound"][0];
      $("cw-why-est").innerHTML = `A rough guide: a typical gas power station (about 50% efficient, 0.37 tonnes CO2 per MWh) costs about <b>£${f(nowE, 0)}/MWh</b> to run at the last 30 days' gas and carbon prices, of which about £${f(carbonNow, 0)} is EU carbon. A year ago the same sum gave £${f(thenE, 0)}. The SEM price is usually above this because the dearest stations set it at peak times and on still days. These are assumptions for illustration, not a model of the market.`;
    }
  })();
  if (R.ni_cfd) $("cw-cfd").innerHTML = `${R.ni_cfd.status.replace("Northern Ireland has no Contracts for Difference scheme yet. ", "")} <a href="${R.ni_cfd.source_url}">DfE</a>.`;

  // ---------- gas
  chart("c-gas", [{ pts: monthly(gas, "p_kwh"), color: "--cds-chart-muted", width: 3 }], { tip: p => `<b>${p.label}</b><br>${f(p.v, 2)}p/kWh` });
  srcLine("s-gas", S.gas_sap, "Open Government Licence.");

  // ---------- carbon
  chart("c-eua", [{ pts: monthly(eua, "eur"), color: "--color-fg", width: 3 }], { pre: "€", tip: p => `<b>${p.label}</b><br>€${f(p.v, 2)}/t, ${p.n} auctions` });
  srcLine("s-eua", S.eua, "Auction clearing prices only.");
  const cb = R.uk_cbam_illustrative;
  if (cb) {
    $("cbam-status").textContent = `${cb.status} Published ${dLong(cb.published)}.`;
    document.querySelector("#cbam-table tbody").innerHTML = cb.rates.map(r => `<tr><th scope="row">${r.sector}</th><td class="k-num">£${f(r.gbp_per_t, 2)}</td></tr>`).join("");
    $("s-cbam").innerHTML = `Source: <a href="${cb.source_url}">${cb.source}</a>. Checked ${dLong(R.checked)}.`;
    $("uka-price").textContent = "£" + f(cb.uk_ets_price_gbp, 2);
  }

  // ---------- currency
  const fxPts = k => fx.filter((r, i) => i % 3 === 0 || i === fx.length - 1).map(r => ({ date: r.date, v: r[k] }));
  chart("c-eur", [{ pts: fxPts("eur"), color: "--red" }], { ymin: "auto", pre: "€", tip: p => `<b>${dLong(p.date)}</b><br>€${f(p.v, 4)}` });
  chart("c-usd", [{ pts: fxPts("usd"), color: "--cds-chart-muted" }], { ymin: "auto", pre: "$", tip: p => `<b>${dLong(p.date)}</b><br>$${f(p.v, 4)}` });
  srcLine("s-fx", S.fx);

  // ---------- sources list
  $("cw-sources").innerHTML = ["sem_dayahead", "sem_history", "gas_sap", "eua", "fx"].filter(k => S[k]?.source).map(k => {
    const s = S[k]; return `<li><a href="${s.source_url}">${s.source}</a>. ${s.unit}. ${s.licence}.${s.fetched ? ` Fetched ${s.fetched.slice(0, 10)}.` : ""}${s.status === "stale" ? " <span class=\"cw-status\">Stale.</span>" : ""}</li>`;
  }).join("") + `<li><a href="${R.uk_cbam_illustrative.source_url}">${R.uk_cbam_illustrative.source}</a> (hand-kept, checked ${dLong(R.checked)}).</li>`;
})();
