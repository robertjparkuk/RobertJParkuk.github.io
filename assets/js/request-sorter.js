/* Who's asking? Supplier request sorter. Rules as at 25 December 2026.
   Topic rows: [id, label, in the EU cap?, only above 10 staff?] from Annex II, Delegated Regulation (EU) 2026/1560, shortened. */
(function (root) {
  'use strict';
  var TOPICS = [
    ['energy', 'Total energy used', true, true],
    ['s12', 'Scope 1 and 2 emissions, including refrigerant leaks', true, true],
    ['water', 'Water withdrawn', true, false],
    ['waste', 'Waste by weight', true, false],
    ['staff', 'Staff numbers, pay and training', true, false],
    ['acc', 'Accidents at work', true, false],
    ['pol', 'Code of conduct or human rights policy', true, false],
    ['s3', 'Scope 3: your own suppliers’ emissions', false, false],
    ['pcf', 'Carbon footprint of a product', false, false],
    ['origin', 'Country of origin and commodity code', false, false],
    ['geo', 'Where a crop or tree was grown', false, false],
    ['labour', 'Evidence about labour further up the chain', false, false]
  ];

  // Is the EU cap in play? 'yes' | 'maybe' | 'no'
  function cap(who, why, size) {
    if (who !== 'eu' || size === 'l') return 'no';
    if (why === 'report') return 'yes';
    return why === 'none' ? 'maybe' : 'no';
  }

  function topicStatus(t, who, why, size) {
    var c = cap(who, why, size);
    if (c === 'no') return ['none', 'The EU cap does not apply'];
    var inside = t[2] && !(t[3] && size === 's');
    if (inside) return ['in', 'Inside the cap: a fair question'];
    var tail = c === 'maybe' ? ' if this is for their report' : '';
    if (t[2]) return ['out', 'Beyond the cap for a firm with 10 staff or fewer: you may be able to decline' + tail];
    return ['out', 'Beyond the cap: you may be able to decline' + tail];
  }

  function verdict(who, why, size) {
    var c = cap(who, why, size);
    if (c === 'yes') return { cls: '', h: 'The EU cap may protect you', p: ['This looks like a request for an EU sustainability report. A supplier with 1,000 employees or fewer can decline questions beyond a set list, and the customer should mark which ones those are.', 'How far a Northern Ireland supplier can enforce this is not settled. Each EU country has until 19 March 2027 to write it into national law.'] };
    if (c === 'maybe') return { cls: 'later', h: 'Ask what it is for before you answer', p: ['If it is for the customer’s own sustainability report, the EU cap may let you decline some questions. If it is for customs, deforestation rules or choosing suppliers, the cap does not help you.'] };
    if (why === 'law') return { cls: '', h: 'There may be a legal duty behind this', p: ['The EU cap does not cover customs, carbon border or deforestation rules. Ask which rule it is and whether the duty falls on them or on you. If you are the first to place timber, cattle, soya, cocoa, coffee, palm oil or rubber goods on the Northern Ireland or EU market, some of these facts are yours to provide.', 'Goods made in Northern Ireland are not subject to the EU’s carbon border charge, the European Commission says, so an EU customer has no carbon border declaration to make on them.'] };
    if (who === 'gov') return { cls: 'later', h: 'Probably a tender condition', p: ['UK central government contracts over £5 million a year, including VAT, need a Carbon Reduction Plan covering Scope 1, 2 and part of Scope 3 (PPN 006). It is the bidder who must provide it. If you want the contract, you have to answer.'] };
    if (who === 'nhs') return { cls: 'later', h: 'Probably a tender condition', p: ['For NHS England procurements starting from 1 April 2027 and worth £5 million a year or more, including VAT, bidders need a plan covering Scope 1, 2 and all relevant Scope 3. Smaller ones need a lighter version.', 'Sub-contractors are out of scope, though your customer may still ask you. A small firm without full data can send what it has, explain the gaps and say how it will improve.'] };
    if (who === 'ni') return { cls: 'later', h: 'Probably part of the tender score', p: ['Northern Ireland’s procurement policy (PPN 01/21) gives social value at least 10% of the marks in larger works contracts and in services contracts over £500,000 including VAT. That can include carbon. The minimum is not set for contracts for goods alone. Councils set their own policies, so read the tender.'] };
    if (who === 'ie') return { cls: 'later', h: 'Probably a green procurement question', p: ['Irish public bodies have to explain when they leave national green criteria out of larger contracts, so expect these questions in tenders. If you want the contract, you have to answer.'] };
    if (why === 'dd' && who === 'eu') return { cls: 'later', h: 'Outside the reporting cap, but there are other limits', p: ['Due diligence has its own EU law, which will apply from July 2029 to companies with more than 5,000 employees and over €1.5 billion turnover. They should ask smaller partners only when they cannot reasonably get the information another way.'] };
    if (who === 'bank') return { cls: 'no', h: 'Their policy, not your legal duty', p: ['We know of no general law that makes a small firm answer these. The EU encourages its banks and insurers to stay within the voluntary standard for smaller companies. A good answer may still help your terms.'] };
    if (size === 'l' && who === 'eu') return { cls: 'later', h: 'The cap covers suppliers with 1,000 employees or fewer', p: ['Yours is larger, so the right to decline does not apply. If your turnover is also above €450 million, check whether you have to report yourself.'] };
    return { cls: 'no', h: 'Mostly a commercial choice', p: ['There is no UK cap on what a customer can ask, and usually no law that makes you answer. Check your contract, then decide what the order is worth.'] };
  }

  function letter(who, why, size, picked) {
    var c = cap(who, why, size), L = ['Dear [name],', '', 'Thank you for your questionnaire.'];
    if (why === 'none') L.push('', 'So that we send the right information, please tell us which law or policy it supports and which financial year it covers.');
    if (c !== 'no') L.push('', 'We have 1,000 employees or fewer. If your request is for sustainability reporting under Directive (EU) 2026/470, please mark any question that goes beyond the EU voluntary standard. We will tell you which of those we can answer.');
    if (why === 'law') L.push('', 'Please tell us which regulation this is for, the commodity codes and quantities involved, and whether the legal duty falls on you or on us.');
    var send = TOPICS.filter(function (t) { return picked.indexOf(t[0]) > -1 && ['energy', 's12', 'water', 'waste', 'staff', 'acc', 'pol'].indexOf(t[0]) > -1; });
    if (send.length && !(size === 's' && c !== 'no')) L.push('', 'Our data sheet is attached. It covers [year] and [sites], and says how the figures were worked out and which are estimates.');
    if (picked.indexOf('pcf') > -1) L.push('', 'For product carbon figures, please send the product codes and quantities you need. We will tell you what we hold and what it covers.');
    L.push('', 'You will hear from us by [date]. Please send any questions to [name, email].', '', 'Yours sincerely,', '[name]');
    return L.join('\n');
  }

  root.RequestSorter = { TOPICS: TOPICS, cap: cap, topicStatus: topicStatus, verdict: verdict, letter: letter };
  if (typeof document === 'undefined') return;

  var f = document.getElementById('f'), res = document.getElementById('res');
  document.getElementById('topics').innerHTML = TOPICS.map(function (t) {
    return '<label><input type="checkbox" name="topic" value="' + t[0] + '"><span>' + t[1] + '</span></label>';
  }).join('');
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var who = f.who.value, why = f.why.value, size = f.size.value;
    var picked = Array.prototype.map.call(f.querySelectorAll('[name=topic]:checked'), function (x) { return x.value; });
    var v = verdict(who, why, size), rows = TOPICS.filter(function (t) { return picked.indexOf(t[0]) > -1; });
    var h = '<div class="verdict ' + v.cls + '"><h2>' + v.h + '</h2>' + v.p.map(function (p) { return '<p>' + p + '</p>'; }).join('') + '</div>';
    if (rows.length && cap(who, why, size) !== 'no') {
      h += '<h3>Question by question</h3><div class="scroll"><table class="t"><thead><tr><th>They ask for</th><th>Where you stand</th></tr></thead><tbody>' +
        rows.map(function (t) { return '<tr><td>' + t[1] + '</td><td>' + topicStatus(t, who, why, size)[1] + '</td></tr>'; }).join('') + '</tbody></table></div>';
    }
    h += '<p><b>Before you refuse:</b> you can still choose to answer. A rival who does may win the order.</p>' +
      '<h3><label for="letter">A reply you can copy</label></h3><textarea id="letter"></textarea><div class="btns"><button type="button" id="copy">Copy the reply</button></div><p class="small" id="said" role="status"></p>';
    res.innerHTML = h;
    var ta = document.getElementById('letter');
    ta.value = letter(who, why, size, picked);
    document.getElementById('copy').addEventListener('click', function () {
      var said = document.getElementById('said');
      function manual() { ta.focus(); ta.select(); said.textContent = 'Press Ctrl+C or Cmd+C to copy the selected text.'; }
      if (navigator.clipboard) navigator.clipboard.writeText(ta.value).then(function () { said.textContent = 'Copied.'; }, manual); else manual();
    });
    res.focus();
  });
  f.addEventListener('reset', function () { res.innerHTML = ''; });
})(typeof window === 'undefined' ? globalThis : window);
