---
layout: page
title: Search
permalink: /search/
lead: Search every briefing, post, tool, dashboard and explainer on the site.
description: "Search robertjpark.co.uk: carbon, CBAM, environment and public affairs briefings, tools and explainers for Northern Ireland."
---
<form class="search-inline" role="search" id="search-form" action="{{ '/search/' | relative_url }}" method="get">
  <label for="search-q">Search the site</label>
  <input id="search-q" type="search" name="q" autocomplete="off" placeholder="e.g. CBAM, slurry, radon, heat pumps">
  <button type="submit">Search</button>
</form>
<p id="search-status" class="si-note" aria-live="polite"></p>
<ol id="search-results" class="search-results"></ol>
<p class="si-note">Not finding it? Browse the <a href="{{ '/site-index/' | relative_url }}">site index</a> or <a href="{{ '/contact/' | relative_url }}">ask me</a>.</p>

<script>
(function () {
  var form = document.getElementById('search-form'), q = document.getElementById('search-q'),
      list = document.getElementById('search-results'), status = document.getElementById('search-status'), docs = null, timer;
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[’']/g, "'"); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function snippet(text, terms) {
    var t = norm(text), i = -1;
    for (var k = 0; k < terms.length && i < 0; k++) i = t.indexOf(terms[k]);
    var start = Math.max(0, i - 80), s = text.slice(start, start + 220);
    s = esc((start > 0 ? '…' : '') + s + (start + 220 < text.length ? '…' : ''));
    terms.forEach(function (w) { if (w.length > 2) s = s.replace(new RegExp('(' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<mark>$1</mark>'); });
    return s;
  }
  function run() {
    var raw = q.value.trim(), terms = norm(raw).split(/\s+/).filter(Boolean);
    list.innerHTML = '';
    if (!terms.length) { status.textContent = ''; return; }
    if (!docs) { status.textContent = 'Loading…'; return; }
    var phrase = norm(raw), hits = [];
    docs.forEach(function (d) {
      var ti = norm(d.title), de = norm(d.desc), tx = norm(d.text), score = 0;
      for (var k = 0; k < terms.length; k++) {
        var w = terms[k], s = 0;
        if (ti.indexOf(w) > -1) s += 6;
        if (de.indexOf(w) > -1) s += 3;
        if (tx.indexOf(w) > -1) s += 1;
        if (!s) return;
        score += s;
      }
      if (terms.length > 1 && (ti + ' ' + de + ' ' + tx).indexOf(phrase) > -1) score += 5;
      hits.push([score, d]);
    });
    hits.sort(function (a, b) { return b[0] - a[0] || String(b[1].date || '').localeCompare(String(a[1].date || '')); });
    status.textContent = hits.length ? hits.length + (hits.length === 1 ? ' result' : ' results') + ' for “' + raw + '”' : 'No results for “' + raw + '”. Try a shorter or different word.';
    list.innerHTML = hits.slice(0, 60).map(function (h) {
      var d = h[1];
      return '<li><a href="' + esc(d.url) + '">' + esc(d.title) + '</a> <span class="search-type">' + esc(d.type) + (d.date ? ' · ' + esc(d.date) : '') + '</span>' +
             '<p>' + snippet(d.desc + ' ' + d.text, terms) + '</p></li>';
    }).join('');
  }
  form.addEventListener('submit', function (e) { e.preventDefault(); history.replaceState(null, '', '?q=' + encodeURIComponent(q.value.trim())); run(); });
  q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(run, 180); });
  q.value = new URLSearchParams(location.search).get('q') || '';
  fetch('{{ "/search.json" | relative_url }}').then(function (r) { return r.json(); })
    .then(function (j) { docs = j; run(); })
    .catch(function () { status.textContent = 'Search could not load. Please use the site index.'; });
  if (!q.value) q.focus();
})();
</script>
