/* Cold chain carbon calculator. Factors: UK Government GHG conversion factors 2026 (June 2026), kg CO2e. */
(function (root) {
  'use strict';
  var GAS = [['R404A', 3943], ['R507A', 3985], ['R422D', 2473], ['R410A', 1924], ['R407A', 1923], ['R407F', 1674], ['R407C', 1624], ['R134a', 1300], ['R32', 677], ['R600a (isobutane)', 3], ['R744 (carbon dioxide)', 1], ['R290 (propane)', 0.06], ['R717 (ammonia)', 0]];
  var KWH = 0.13096, TKM = 0.12122;
  function calc(gwp, kg, kwh, t, km) {
    return { leak: gwp * kg / 1000, power: kwh * KWH / 1000, lorry: t * km * TKM / 1000 };
  }
  root.ColdChain = { GAS: GAS, calc: calc };
  if (typeof document === 'undefined') return;

  var f = document.getElementById('f'), res = document.getElementById('res'), err = document.getElementById('err'), gas = document.getElementById('gas');
  gas.innerHTML = GAS.map(function (g) { return '<option value="' + g[1] + '">' + g[0] + '</option>'; }).join('');
  function n(id) { return Number(document.getElementById(id).value || 0); }
  function fmt(v) { return v.toLocaleString('en-GB', { maximumFractionDigits: v < 10 ? 2 : 1 }); }
  function ratio(v) { return v.toLocaleString('en-GB', { maximumFractionDigits: v < 10 ? 1 : 0 }); }
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    err.textContent = ''; res.innerHTML = '';
    var bad = Array.prototype.filter.call(f.querySelectorAll('input[type=number]'), function (x) { return !x.checkValidity(); })[0];
    if (bad) { err.textContent = 'Please use numbers of zero or more.'; bad.focus(); return; }
    var r = calc(Number(gas.value), n('kg'), n('kwh'), n('t'), n('km')), mine = f.own.value === 'me', ours = f.lorry.value === 'me';
    var total = r.leak + r.power + r.lorry;
    if (!(total > 0)) { err.textContent = 'Fill in at least one part: the top-up, the electricity, or both lorry boxes.'; return; }
    var rows = [['Refrigerant leaked', r.leak, mine ? 'Your Scope 1' : 'Your Scope 3; Scope 1 for whoever runs it'],
                ['Electricity for cooling', r.power, mine ? 'Your Scope 2' : 'Your Scope 3; Scope 2 for whoever runs it'],
                ['Refrigerated lorries', r.lorry, ours ? 'Your Scope 1' : 'Your Scope 3']];
    var mx = Math.max(r.leak, r.power, r.lorry), head = 'About ' + fmt(total) + ' tonnes of CO2e in all';
    var say = '';
    if (r.leak > 0 && r.power > 0) say = r.leak >= r.power ? 'The leak outweighs the electricity about ' + ratio(r.leak / r.power) + ' to 1.' : 'The electricity outweighs the leak about ' + ratio(r.power / r.leak) + ' to 1.';
    res.innerHTML = '<div class="verdict"><h2>' + head + '</h2><p>' + say + '</p><div class="scroll"><table class="t"><thead><tr><th>Source</th><th class="n">Tonnes CO2e</th><th class="cmpb">Compared</th><th>Whose carbon</th></tr></thead><tbody>' +
      rows.map(function (x, i) { return '<tr><td>' + x[0] + '</td><td class="n">' + fmt(x[1]) + '</td><td class="cmpb" style="min-width:7rem">' + (x[1] > 0 ? '<div class="bar' + (i ? ' s' : '') + '" style="width:' + (100 * x[1] / mx).toFixed(1) + '%"></div>' : '') + '</td><td>' + x[2] + '</td></tr>'; }).join('') +
      '</tbody></table></div><p class="small">Leases and contracts can change whose carbon it is, so check who controls the equipment. A top-up replaces what has leaked since the last one, which may be more than a year ago.</p></div>' +
      (r.leak > 0 && Number(gas.value) >= 2500 ? '<p><b>Check before the next top-up.</b> In Northern Ireland, new gas this strong is generally banned for servicing refrigeration equipment. Reclaimed or recycled gas can be used until 1 January 2030. See the <a href="/tools/fgas-checker.html">F-gas checker</a>.</p>' : '');
    res.focus();
  });
  f.addEventListener('reset', function () { res.innerHTML = ''; err.textContent = ''; });
})(typeof window === 'undefined' ? globalThis : window);
