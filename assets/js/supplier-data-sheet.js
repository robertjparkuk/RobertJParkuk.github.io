/* Supplier data sheet and customer share calculator. Everything stays in the browser. */
(function (root) {
  'use strict';
  function share(cust, all) {
    if (cust === null || all === null || !(all > 0) || cust < 0 || cust > all) return null;
    return cust / all;
  }
  function fmt(v) {
    return v.toLocaleString('en-GB', { maximumFractionDigits: v !== 0 && Math.abs(v) < 10 ? 2 : v < 100 ? 1 : 0 });
  }
  root.DataSheet = { share: share, fmt: fmt };
  if (typeof document === 'undefined') return;

  var f = document.getElementById('f'), res = document.getElementById('res'), err = document.getElementById('err');
  function n(id) { var v = document.getElementById(id).value.trim(); return v === '' ? null : Number(v); }
  function s(id) { return document.getElementById(id).value.trim(); }
  function row(tb, label, value) {
    var tr = document.createElement('tr'), a = document.createElement('td'), b = document.createElement('td');
    a.textContent = label; b.textContent = value; b.className = 'n'; tr.append(a, b); tb.append(tr);
  }
  function add(parent, tag, text, cls) { var e = document.createElement(tag); e.textContent = text; if (cls) e.className = cls; parent.append(e); return e; }
  function stop(msg) { err.textContent = msg; res.textContent = ''; }

  f.addEventListener('submit', function (e) {
    e.preventDefault();
    err.textContent = '';
    var bad = Array.prototype.filter.call(f.querySelectorAll('input[type=number]'), function (x) { return !x.checkValidity(); })[0];
    if (bad) { stop('Please use numbers of zero or more.'); bad.focus(); return; }
    var rec = n('rec'), haz = n('haz'), waste = n('waste'), cust = n('cust'), all = n('all');
    if (rec !== null && rec > 100) return stop('The share reused or recycled cannot be more than 100%.');
    if (haz !== null && waste !== null && haz > waste) return stop('Hazardous waste cannot be more than total waste.');
    var part = share(cust, all);
    if ((cust !== null || all !== null) && part === null) return stop('To work out a share, give both sales figures. The customer’s cannot be more than your total.');
    var s1 = n('s1'), s2 = n('s2'), mat = n('mat'), none = 'Not held';
    var show = function (v, u) { return v === null ? none : fmt(v) + (u || ''); };

    res.textContent = '';
    var box = add(res, 'div', '', 'verdict');
    add(box, 'h2', (s('firm') || 'Our business') + ': supplier data sheet');
    add(box, 'p', 'Year: ' + (s('year') || 'not stated') + '. Sites: ' + (s('sites') || 'not stated') + '.');
    var wrap = add(box, 'div', '', 'scroll'), t = add(wrap, 'table', '', 't'), tb = add(t, 'tbody', '');
    row(tb, 'Total energy', show(n('energy'), ' MWh'));
    row(tb, 'Scope 1 emissions', show(s1, ' tonnes CO2e'));
    row(tb, 'Scope 2 emissions, location-based', show(s2, ' tonnes CO2e'));
    if (mat !== null) row(tb, 'Bought-in materials (part of Scope 3)', fmt(mat) + ' tonnes CO2e');
    row(tb, 'Waste', show(waste, ' tonnes'));
    row(tb, 'Of which hazardous', show(haz, ' tonnes'));
    row(tb, 'Reused or recycled', show(rec, '%'));
    row(tb, 'Employees, average', show(n('staff')));
    row(tb, 'Staff turnover', show(n('turn'), '%'));
    row(tb, 'Recordable accidents', show(n('acc')));
    add(box, 'p', 'Method: ' + (s('method') || 'not stated') + '. ' + (document.getElementById('est').checked ? 'Some figures are estimates.' : 'No figures are marked as estimates.') + ' These are our own figures and have not been independently verified.');
    if (part !== null) {
      add(box, 'h3', 'Your share');
      var pc = fmt(part * 100) + '%', unit = document.getElementById('unit').value;
      add(box, 'p', 'You took ' + pc + ' of our sales, measured by ' + unit + '.');
      if (s1 !== null && s2 !== null) {
        var line = 'That is about ' + fmt((s1 + s2) * part) + ' tonnes CO2e of our Scope 1 and 2 emissions';
        line += mat !== null ? ', or about ' + fmt((s1 + s2 + mat) * part) + ' tonnes with our bought-in materials added.' : '. Our bought-in materials are not included.';
        add(box, 'p', line);
      } else add(box, 'p', 'We need both Scope 1 and Scope 2 figures to work out your share of emissions.');
    }
    if (s('contact')) add(box, 'p', 'Questions: ' + s('contact'));
    var b = add(add(res, 'div', '', 'btns'), 'button', 'Print or save as PDF');
    b.type = 'button';
    b.addEventListener('click', function () { window.print(); });
    res.focus();
  });
  f.addEventListener('reset', function () { res.textContent = ''; err.textContent = ''; });
})(typeof window === 'undefined' ? globalThis : window);
