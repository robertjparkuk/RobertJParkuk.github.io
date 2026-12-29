/* Farm Gate Checker. Everything runs in the browser; nothing is stored or sent.
   Rules carry a kind (law, policy, advice), a source and a "recheck" date after which the page says to check DAERA. */
(function () {
  'use strict';
  var CHECKED = '25 December 2026';
  var D = 'https://www.daera-ni.gov.uk/';
  var SRC = {
    val: ['DAERA, TB valuation and removal', D + 'articles/tb-valuation-and-removal'],
    ifn: ['DAERA, interferon-gamma criteria', D + 'news/minister-muir-announces-criteria-mandatory-interferon-gamma-bovine-tuberculosis-northern-ireland'],
    bd: ['DAERA, breakdown investigation and disease prevention', D + 'articles/breakdown-investigation-and-disease-prevention'],
    bvd: ['DAERA, BVD herd restrictions', D + 'publications/bovine-viral-diarrhoea-bvd-herd-restrictions'],
    bvd3: ['DAERA, BVD', D + 'articles/bovine-viral-diarrhoea-bvd'],
    joh: ['DAERA, Johne’s disease', D + 'articles/johnes-disease'],
    bt: ['DAERA, bluetongue', D + 'articles/bluetongue'],
    btv: ['DAERA, BTV-3 vaccination licence', D + 'news/daera-moves-general-licence-btv-3-vaccination'],
    bts: ['DAERA, bluetongue situation', D + 'articles/bluetongue-situation-northern-ireland'],
    ai: ['DAERA, avian influenza latest situation', D + 'articles/latest-situation'],
    aiqa: ['DAERA, prevention zone declaration and Q&A', D + 'publications/disease-control-zone-declarations'],
    reg: ['DAERA, keeping backyard flocks safe', D + 'articles/keeping-backyard-flocks-safe'],
    scab: ['DAERA, sheep scab', D + 'articles/sheep-scab'],
    mv: ['DAERA, Maedi Visna and CAE transition', D + 'news/minister-announces-transition-industry-led-accreditation-sheep-and-goat-diseases'],
    fluke: ['DAERA, liver fluke', D + 'news/liver-fluke-why-treatment-timing-matters'],
    asf: ['DAERA, African swine fever', D + 'articles/african-swine-fever'],
    eq1: ['DAERA, importing equines from Great Britain', D + 'articles/importing-equines-great-britain'],
    eq2: ['DAERA, equine movements', D + 'articles/information-equine-movements-gb-ireland-eu-member-states-and-third-countries'],
    cam: ['DAERA, camelid and deer identification', D + 'news/mandatory-identification-camelids-and-cervids-moved-5-april-2027'],
    dead: ['DAERA, fallen stock', D + 'articles/fallen-stock-guidance'],
    med: ['DAERA, veterinary medicine records', D + 'publications/veterinary-medicine-records'],
    afbi: ['AFBI, farm biosecurity guidance (undated)', 'https://www.afbini.gov.uk/article/biosecurity-code-northern-ireland-farms'],
    slurry: ['DAERA, slurry and farmyard manure', D + 'articles/reducing-risk-slurry-and-farmyard-manure'],
    hub: ['TB Hub (Great Britain), cattle manure', 'https://tbhub.co.uk/preventing-tb-breakdowns/protect-your-herd-from-bovine-tb/minimise-infection-from-cattle-manure/'],
    fmd: ['GOV.UK, foot and mouth disease', 'https://www.gov.uk/guidance/foot-and-mouth-disease'],
    aid: ['DAERA, avian influenza signs', D + 'articles/avian-influenza-ai'],
    wild: ['DAERA, wild birds and advice to the public', D + 'articles/wild-birds-and-advice-public'],
    pets: ['GOV.UK, bird flu: how to keep pets safe', 'https://www.gov.uk/guidance/bird-flu-how-to-keep-pets-safe'],
    code: ['nidirect, countryside code', 'https://www.nidirect.gov.uk/articles/countryside-code'],
    worry: ['nidirect, dogs that worry livestock', 'https://www.nidirect.gov.uk/articles/dealing-dogs-worry-livestock'],
    chip: ['nidirect, dog licensing and microchipping', 'https://www.nidirect.gov.uk/articles/dog-licensing-and-microchipping'],
    neo: ['AFBI, Neospora (2020)', 'https://www.afbini.gov.uk/node/2504']
  };
  var ANIMALS = [['dairy', 'Dairy cattle'], ['beef', 'Beef or suckler cattle'], ['sheep', 'Sheep'], ['goats', 'Goats'], ['pigs', 'Pigs, pets included'], ['birds', 'Hens or other birds, pets included'], ['horses', 'Horses, ponies or donkeys'], ['camel', 'Llamas, alpacas or deer'], ['pets', 'Dogs or cats'], ['visit', 'No animals: I walk, visit or live nearby']];
  var CATTLE = ['dairy', 'beef'], RUM = ['dairy', 'beef', 'sheep', 'goats', 'camel'];
  var ALL = ANIMALS.map(function (a) { return a[0]; });
  var FARM = ALL.filter(function (a) { return a !== 'pets' && a !== 'visit'; });
  /* one-tap examples, so that anyone can have a play */
  var EXAMPLES = [['A dog walker', ['pets', 'visit']], ['Four hens at the back door', ['birds']], ['A smallholding', ['sheep', 'pigs', 'birds', 'pets']], ['A dairy farm', ['dairy', 'pets']]];

  /* who, kind, title, text, source, recheck (optional) */
  var RULES = [
    [CATTLE, 'policy', 'TB: a pregnancy counts only with a vet’s declaration', 'From 1 January 2027, a private vet must examine the cow within the 30 days before valuation and sign a Veterinary Pregnancy Diagnosis Declaration. Without it she is valued as not pregnant. Use the date helper below.', 'val', '2027-07-01'],
    [CATTLE, 'law', 'TB: isolate reactors', 'Compensation may be withheld if a reactor is not isolated, and none is payable if she dies before DAERA removes her.', 'val', '2027-07-01'],
    [CATTLE, 'policy', 'TB: blood test in larger breakdowns', 'Compulsory with 10 or more skin reactors at the first test, or more than 40 in 12 months. Beef fattening herds are outside this. Some inconclusive animals are tested too.', 'ifn', '2027-07-01'],
    [CATTLE, 'advice', 'TB: buying in', 'Buy direct from a known source, avoid animals that have moved often, and ask your vet about a TB test on arrival. The test needs DAERA’s permission and you pay for it.', 'bd'],
    [CATTLE, 'law', 'BVD: tag and test every calf', 'Within 20 days of birth. A positive or inconclusive animal must be housed apart, and the herd is restricted at once.', 'bvd3', '2027-07-01'],
    [CATTLE, 'law', 'BVD: breeding females held back', 'After a positive, females of 12 months or more cannot move to another herd for up to 41 weeks unless released early. BVD-tested females can go to slaughter.', 'bvd', '2027-07-01'],
    [CATTLE, 'law', 'BVD: five untested animals', 'Five or more animals over 30 days old with no BVD result means a herd restriction.', 'bvd', '2027-07-01'],
    [RUM, 'law', 'Johne’s disease is notifiable here', 'Report a suspicion to DAERA. Signs are lasting scour and severe weight loss.', 'joh'],
    [RUM, 'law', 'Bluetongue: no live animals from Great Britain', 'Direct moves of live ruminants, llamas and alpacas from Great Britain to Northern Ireland are suspended.', 'bt', '2027-04-01'],
    [RUM, 'law', 'Bluetongue: moving stock within Northern Ireland', 'Allowed under a general licence.', 'bts', '2027-04-01'],
    [RUM, 'advice', 'Bluetongue: ask about vaccine before spring', 'BTV-3 vaccine can be used under a general licence, with a vet’s prescription and records.', 'btv', '2027-06-01'],
    [['sheep'], 'law', 'Sheep scab', 'Report a suspicion. The flock is restricted until your vet confirms in writing that it has been treated effectively.', 'scab'],
    [['sheep', 'goats'], 'law', 'Maedi Visna and CAE are still notifiable', 'A move to voluntary accreditation runs from 1 January to 30 November 2027. Reporting and current controls continue meanwhile.', 'mv', '2027-11-30'],
    [['dairy', 'beef', 'sheep', 'goats'], 'advice', 'Liver fluke: plan the timing', 'Some products kill only adult fluke, and a dung test finds only adults. Plan with your vet and change product.', 'fluke', '2027-06-01'],
    [['pigs'], 'law', 'Never feed kitchen scraps or meat', 'It is illegal to feed pigs food waste of animal origin, or food that has touched it. Pet pigs are included.', 'asf'],
    [['birds'], 'law', 'Birds must be housed or kept from wild birds', 'In force across Northern Ireland since 19 November 2026. Pets count. A breach can bring a fine of up to £5,000.', 'ai', '2027-01-31'],
    [['birds'], 'law', 'No poultry gatherings', 'Shows and sales of poultry, ducks, geese and game birds are banned. Pigeons and birds of prey can meet if DAERA has three working days’ notice.', 'aiqa', '2027-01-31'],
    [['birds'], 'law', 'Register your birds', 'Required for every keeper, except for pet birds kept inside the home.', 'reg'],
    [['horses'], 'law', 'From Great Britain to Northern Ireland', 'Export health certificate, microchip and identification document; one CHED-A for each horse; 24 hours’ notice; arrive at Larne or Belfast.', 'eq1', '2027-07-01'],
    [['horses'], 'law', 'From Northern Ireland to Great Britain or Ireland', 'A passport is enough, unless you travel to Great Britain through Dublin or Rosslare, or the horse is going to Ireland for slaughter. Then a health certificate is needed.', 'eq2', '2027-07-01'],
    [['camel'], 'law', 'Individual identification from 5 April 2027', 'Registering the holding and keeping records have been compulsory since 30 September 2026.', 'cam', '2027-04-05'],
    [FARM, 'law', 'Report what you suspect', 'Ring DAERA on 0300 200 7840, your local DAERA Direct office or your vet. Failing to report a notifiable disease is an offence.', 'fmd'],
    [['dairy', 'beef', 'sheep', 'goats', 'pigs', 'birds', 'camel'], 'law', 'Dead stock', 'On-farm burial is banned, with narrow exceptions. Keep carcases from animals and birds. For cattle over 48 months, contact a TSE sampling site within 24 hours.', 'dead'],
    [FARM, 'law', 'Keep medicine records for five years', 'Even if the animal has been sold, slaughtered or has died.', 'med'],
    [['pets'], 'law', 'Dogs: on a lead where there is livestock', 'On land with livestock, a dog must be on a lead held by the person in charge. If a dog worries sheep, the fine can be up to £1,000.', 'worry', '2027-12-31'],
    [['pets'], 'law', 'Dogs: licence and microchip', 'Dogs are microchipped at eight weeks and licensed every year. A licence is £12.50, with lower fees for some owners.', 'chip', '2027-04-01'],
    [['pets'], 'advice', 'Dogs: why picking up matters on farmland', 'Dog mess can carry Neospora, a parasite that can make cows lose their calves. Bagging it and taking it home helps the farmer whose field you are crossing.', 'neo'],
    [['pets'], 'advice', 'Cats and dogs: keep them away from sick or dead birds', 'Cats and dogs can catch bird flu, though the risk from wild birds is small. Raw poultry or game from outside the pet food trade is best left out of the bowl.', 'pets', '2027-06-01'],
    [['pets', 'visit'], 'advice', 'Found a dead wild bird?', 'Leave it where it is and don’t touch it. DAERA would like to hear about dead swans, geese, ducks, gulls, waders and birds of prey, through its online tool. A single garden bird does not need reporting.', 'wild', '2027-06-01'],
    [['visit'], 'advice', 'Gates, crops and fields with animals', 'Close a gate that you found closed, walk round the edge of a crop, and go another way if there are animals in the field.', 'code'],
    [['visit'], 'law', 'Your sandwich and the pig', 'Tempting, but please don’t share. Feeding pigs meat, or food that has touched it, is illegal because it can carry African swine fever.', 'asf'],
    [['visit'], 'advice', 'Going from farm to farm?', 'Mud carries disease. Clean boots, and clean wheels if you drive in, are a kindness to the next farm.', 'afbi'],
    [['visit'], 'advice', 'Seen a farm animal that looks unwell?', 'Tell the farmer if you can. If you can’t find them and you are worried, ring DAERA on 0300 200 7840.', 'fmd']
  ];

  var SIGNS = [
    [CATTLE, 'Cattle', [['Blisters on feet, mouth or tongue; drooling; sudden lameness; milk drop', 'Foot and mouth', 'fmd'], ['Swelling or ulcers in the mouth, runny nose, swollen teats', 'Bluetongue', 'bt'], ['Lasting scour and severe weight loss in an adult', 'Johne’s disease', 'joh']]],
    [['sheep', 'goats'], 'Sheep and goats', [['Sudden severe lameness through the flock; lambs dying soon after birth', 'Foot and mouth', 'fmd'], ['Swollen head and neck, fever, drooling, sore eyes and nose', 'Bluetongue', 'bt'], ['Rubbing, biting at the flanks, wool loss', 'Sheep scab', 'scab']]],
    [['pigs'], 'Pigs', [['High fever, red or dark skin on ears and snout, vomiting, bloody scour', 'African swine fever', 'asf'], ['Sudden lameness, squealing, lying down, off feed', 'Foot and mouth', 'fmd']]],
    [['birds'], 'Birds', [['Sudden deaths, swollen head, blue neck and throat, gasping, fewer eggs', 'Bird flu', 'aid']]],
    [['camel'], 'Llamas, alpacas and deer', [['Lameness, blisters on the feet or mouth, fever, drooling', 'Foot and mouth or bluetongue', 'fmd']]]
  ];

  /* point, question, who, weight (3 = legal duty or widest route), cost band, action, source */
  var WALK = [
    ['1 Gate', 'Visitors and contractors clean and disinfect boots before they go near stock', FARM, 2, '£', 'A brush, a hose and approved disinfectant at one entrance, with a friendly sign, is a simple way to start.', 'afbi'],
    ['1 Gate', 'Trailers, spreaders and crushes are cleaned before they come in', FARM, 2, '£', 'A word with contractors and hauliers before they set out saves an awkward talk at the gate.', 'bd'],
    ['2 Boundary', 'My stock cannot touch a neighbour’s: a gap of 3 metres, or fields used at different times', RUM.concat('pigs', 'horses'), 3, '£ to £££', 'Have a chat with your neighbour about not grazing the shared boundary at the same time. A double fence on the worst stretch can come later.', 'afbi'],
    ['3 Isolation', 'New or returning animals stay apart for at least 21 days', FARM, 3, '££', 'Pick a building or paddock at least 3 metres from other stock, with its own boots and bucket.', 'afbi'],
    ['3 Isolation', 'I ask my vet what to test for before I buy', FARM, 3, '£', 'Ring your vet before the sale. Ask about TB, BVD, Johne’s or whatever fits your stock, and ask the seller for health status.', 'bd'],
    ['4 Feed and water', 'Feed stores are shut to badgers, rodents, cats and birds', FARM, 2, '£ to ££', 'Close the gaps, fit doors or covers, and clear spills the same day.', 'bd'],
    ['4 Feed and water', 'Troughs and lick buckets are raised out of a badger’s reach and cleaned', CATTLE, 2, '£', 'Raise the lick buckets first. Then the troughs nearest setts and latrines.', 'bd'],
    ['4 Feed and water', 'No pig on the farm ever gets kitchen scraps or meat', ['pigs'], 4, 'Free', 'This one is the law, pet pigs included. Let the family and any visitors know.', 'asf'],
    ['5 Hen house', 'Birds are housed or netted away from wild birds', ['birds'], 4, '£ to ££', 'Housing or netting them is the law while the prevention zone lasts. A few hens count too.', 'ai'],
    ['5 Hen house', 'Bird feed, water and bedding are under cover, with separate boots for the hen house', ['birds'], 3, '£', 'Move feed and water inside and leave one pair of boots at the door.', 'aiqa'],
    ['6 Wet ground', 'Wet corners are fenced off, and fluke testing and dosing are planned with my vet', ['dairy', 'beef', 'sheep', 'goats'], 1, '£ to ££', 'Fence the wettest corner and book a fluke plan with your vet.', 'fluke'],
    ['6 Wet ground', 'I have asked my vet about bluetongue vaccine for this spring', RUM, 2, '££', 'Ask your vet about bluetongue vaccine before April, when midges become more active.', 'btv'],
    ['7 Slurry', 'I do not spread slurry or manure from other herds', CATTLE.concat('sheep'), 3, 'Free', 'Do without it if you can. If you can’t, have a word with your vet first.', 'bd'],
    ['7 Slurry', 'Slurry goes on silage or arable ground, or cattle are kept off for as long as possible', CATTLE, 2, 'Free', 'Plan spreading now for the season. Use the date helper below for the intervals.', 'slurry'],
    ['8 Records', 'Medicine, movement and carcase records are up to date', FARM, 2, 'Free', 'Set aside half an hour and a cup of tea for the gaps. Medicine records are kept for five years by law.', 'med']
  ];
  WALK.push(
    ['Out and about', 'My dog is on a lead wherever there is livestock', ['pets'], 4, 'Free', 'Clip the lead on before the gate. Near livestock it is the law, and it keeps your dog safe too.', 'worry'],
    ['Out and about', 'I bag my dog’s mess on farmland and take it home', ['pets'], 2, 'Free', 'Keep a few bags in your coat pocket. It helps to protect cows in calf.', 'neo'],
    ['Out and about', 'My pets stay clear of sick or dead birds', ['pets'], 2, 'Free', 'Keep dogs close near water and shorelines, and tell your vet if a sick pet has been near a dead bird.', 'pets'],
    ['Out and about', 'I close the gates I found closed and keep to the edge of crops', ['visit'], 2, 'Free', 'A quick look back at the gate is all it takes.', 'code'],
    ['Out and about', 'My boots are clean when I go from one farm to another', ['visit'], 2, 'Free', 'Keep an old brush and a bottle of water in the car.', 'afbi']
  );
  var ANSWERS = [['yes', 'In place'], ['part', 'Partly'], ['no', 'Not yet'], ['na', 'Does not apply']];

  var $ = function (id) { return document.getElementById(id); };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function link(k) { return '<a href="' + SRC[k][1] + '" rel="noopener">' + esc(SRC[k][0]) + '</a>'; }

  /* ---- dates: whole days, UTC, so clock changes never move a date ---- */
  var DAY = 86400000, MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  function parse(s) {
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ''); if (!m) return null;
    var t = Date.UTC(+m[1], m[2] - 1, +m[3]), d = new Date(t);
    return d.getUTCMonth() === m[2] - 1 && +m[1] > 2000 ? t : null;
  }
  function add(t, n) { return t + n * DAY; }
  function addMonths(t, n) {
    var d = new Date(t), y = d.getUTCFullYear(), m = d.getUTCMonth() + n, last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return Date.UTC(y, m, Math.min(d.getUTCDate(), last));
  }
  function diff(a, b) { return Math.round((b - a) / DAY); }
  function show(t) { var d = new Date(t); return WD[d.getUTCDay()] + ' ' + d.getUTCDate() + ' ' + MON[d.getUTCMonth()] + ' ' + d.getUTCFullYear(); }
  function today() { var n = new Date(); return Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()); }

  function tbWindow(exam, val) {
    if (exam !== null && val !== null) {
      var n = diff(exam, val);
      if (val < Date.UTC(2027, 0, 1)) return ['later', 'The rule starts with valuations on 1 January 2027', 'It does not apply to a valuation on ' + show(val) + '.'];
      if (n < 0) return ['bad', 'The examination is after the valuation', 'It must take place before the valuer values her. Check the two dates.'];
      if (n < 28) return ['ok', 'Inside the window: ' + n + (n === 1 ? ' day' : ' days') + ' before valuation', 'You also need the signed Veterinary Pregnancy Diagnosis Declaration. DAERA decides.'];
      if (n <= 30) return ['later', 'Close to the limit: ' + n + ' days before valuation', 'DAERA says “within 30 days” but not how it counts the last day. Ring DAERA, or have her examined again.'];
      return ['bad', 'Too old: ' + n + ' days before valuation', 'She would be valued as not pregnant. Ask a vet to examine her again before the valuation. It can simply confirm the earlier result.'];
    }
    if (exam !== null) return ['ok', 'This examination covers a valuation up to ' + show(add(exam, 30)), 'Leave a margin: aim for a valuation by ' + show(add(exam, 27)) + '.'];
    if (val !== null) return ['ok', 'The vet must examine her on or after ' + show(add(val, -30)), 'And before the valuation on ' + show(val) + '. Leave a margin of a few days.'];
    return null;
  }
  function travel(due, on) {
    if (due === null) return null;
    var from = add(due, -28), s = 'Working from a typical 283-day pregnancy, the last 10% begins about ' + show(from) + '. Cattle cannot be transported from then until calving.';
    return [on !== null && on >= from ? 'bad' : 'ok', on !== null && on >= from ? 'She may be too close to calving to travel' : 'Travel: the last 10% of pregnancy', s + ' Ask your vet.'];
  }
  var api = { parse: parse, add: add, addMonths: addMonths, diff: diff, show: show, tbWindow: tbWindow, travel: travel, RULES: RULES, WALK: WALK, EXAMPLES: EXAMPLES, ALL: ALL, SRC: SRC, SIGNS: SIGNS };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }

  /* ---- page ---- */
  function picked() { return ALL.filter(function (a) { return $('a-' + a).checked; }); }
  function hits(list, mine) { return list.some(function (x) { return mine.indexOf(x) > -1; }); }
  $('animals').innerHTML = ANIMALS.map(function (a) { return '<label><input type="checkbox" id="a-' + a[0] + '"><span>' + a[1] + '</span></label>'; }).join('');
  $('checked').textContent = CHECKED;
  $('examples').innerHTML = EXAMPLES.map(function (e, i) { return '<button type="button" class="alt" data-e="' + i + '">' + e[0] + '</button>'; }).join('');
  $('examples').addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    var set = EXAMPLES[+b.getAttribute('data-e')][1];
    ALL.forEach(function (a) { $('a-' + a).checked = set.indexOf(a) > -1; });
    ans = {}; $('plan').innerHTML = ''; refresh();
  });

  function drawSigns(mine) {
    var farm = mine.filter(function (a) { return FARM.indexOf(a) > -1; }), all = !farm.length && (!mine.length || mine.indexOf('visit') > -1);
    $('signs').innerHTML = SIGNS.filter(function (g) { return all || hits(g[0], farm); }).map(function (g) {
      return '<h4>' + g[1] + '</h4><ul class="todo">' + g[2].map(function (s) { return '<li>' + s[0] + '. <b>Could be: ' + s[1].toLowerCase().replace('johne', 'Johne').replace('african', 'African') + '.</b> <span class="small">' + link(s[2]) + '</span></li>'; }).join('') + '</ul>';
    }).join('') || '<p>There is no list of signs here for the animals you ticked. Your own vet is the best person to ring.</p>';
  }
  function drawRules(mine) {
    if (!mine.length) { $('rules').innerHTML = '<p class="hint">Tick anything that fits you, or tap an example, and the rules appear here.</p>'; $('rulecount').textContent = ''; return; }
    var now = today(), set = RULES.filter(function (r) { return hits(r[0], mine); });
    var html = [['law', 'The law'], ['policy', 'DAERA policy'], ['advice', 'Good advice']].map(function (k) {
      var part = set.filter(function (r) { return r[1] === k[0]; });
      return part.length ? '<h3><span class="tag ' + k[0] + '">' + k[1] + '</span></h3><div class="cards">' + part.map(function (r) {
        var old = r[5] && now > parse(r[5]);
        return '<article class="card' + (old ? ' old' : '') + '"><h4>' + r[2] + '</h4>' + (old ? '<p class="warn"><b>This may have changed.</b> It was last checked in December 2026. Look at the official page before you rely on it.</p>' : '') + '<p>' + r[3] + '</p><p class="small">' + link(r[4]) + '</p></article>';
      }).join('') + '</div>' : '';
    }).join('');
    $('rules').innerHTML = html;
    $('rulecount').textContent = set.length + ' entries for what you ticked.';
  }
  var ans = {};
  function drawWalk(mine) {
    var last = '';
    $('walk').innerHTML = !mine.length ? '<p class="hint">Tick anything that fits you, or tap an example, to start.</p>' : WALK.map(function (w, i) {
      if (!hits(w[2], mine)) return '';
      var h = w[0] !== last ? '<h3>' + w[0].replace(/^\d /, '<span class="num">$&</span>') + '</h3>' : ''; last = w[0];
      return h + '<fieldset class="q"><legend>' + w[1] + '</legend><div class="seg">' + ANSWERS.map(function (a) {
        return '<label><input type="radio" name="w' + i + '" value="' + a[0] + '"' + (ans[i] === a[0] ? ' checked' : '') + '><span>' + a[1] + '</span></label>';
      }).join('') + '</div></fieldset>';
    }).join('');
    $('walkbtns').hidden = !mine.length;
  }
  function plan() {
    var mine = picked(), qs = WALK.map(function (w, i) { return i; }).filter(function (i) { return hits(WALK[i][2], mine); });
    var left = qs.filter(function (i) { return !ans[i]; });
    if (left.length === qs.length) { $('plan').innerHTML = '<p class="err">Pick an answer to any question above and your list will appear here.</p>'; $('plan').focus(); return; }
    var gaps = qs.filter(function (i) { return ans[i] === 'no' || ans[i] === 'part'; }).sort(function (a, b) {
      return (WALK[b][3] - (ans[b] === 'part' ? .5 : 0)) - (WALK[a][3] - (ans[a] === 'part' ? .5 : 0)) || a - b;
    });
    var item = function (i) {
      var w = WALK[i];
      return '<li><b>' + w[0].replace(/^\d /, '') + '.</b> ' + w[5] + (w[3] === 4 ? ' <span class="tag law">Legal duty</span>' : '') + '<br><span class="small">Rough cost: ' + w[4] + '. ' + link(w[6]) + '</span><span class="sign">Who: ____________ By when: ____________ Done: ☐</span></li>';
    };
    $('plan').innerHTML = '<div class="verdict' + (gaps.length ? '' : ' no') + '"><h2>' + (gaps.length ? (gaps.length === 1 ? 'A good place to start' : (gaps.length === 2 ? 'Two' : 'Three') + ' good places to start') : 'Nothing to add on the points you answered') + '</h2>' +
      (gaps.length ? '<ol class="todo">' + gaps.slice(0, 3).map(item).join('') + '</ol>' : '<p>That is a good place to be. It isn’t a clean bill of health, so it may be worth another look when something changes, such as new animals arriving.</p>') +
      (gaps.length > 3 ? '<h3>When you have time</h3><ol class="todo" start="4">' + gaps.slice(3).map(item).join('') + '</ol>' : '') +
      (left.length ? '<p class="warn"><b>' + left.length + (left.length === 1 ? ' question is' : ' questions are') + ' still blank,</b> so the list may be missing something.</p>' : '') +
      '<p class="small">Legal duties come first, then the ways in that matter most by my reading of the official guidance. £ means tens of pounds, ££ hundreds, £££ thousands: rough bands, not quotes. It is a list of ideas, not a verdict on you or your farm.</p>' +
      '<p class="printonly">Place: ______________________ Vet: ______________________ Date: ______________</p>' +
      '<div class="btns noprint"><button type="button" class="alt" id="print">Print this list</button></div></div>';
    $('print').addEventListener('click', function () { window.print(); });
    $('plan').focus();
  }
  function out(id, parts) {
    $(id).innerHTML = parts.filter(Boolean).map(function (p) { return '<div class="ans ' + p[0] + '"><b>' + p[1] + '</b><p>' + p[2] + '</p></div>'; }).join('');
  }
  function dates() {
    var v = function (id) { return parse($(id).value); };
    out('o-tb', [tbWindow(v('d-exam'), v('d-val')), travel(v('d-due'), v('d-val'))]);
    var a = v('d-in'); out('o-iso', [a !== null && ['ok', 'Keep apart until at least ' + show(add(a, 21)), 'That is 21 full days after ' + show(a) + '. If another animal joins the pen, start again. This is a minimum, not an all-clear: it will not reveal TB or Johne’s. Wait for test results and your vet’s advice.']]);
    var b = v('d-bvd'); out('o-bvd', [b !== null && ['later', 'Breeding females: up to ' + show(add(b, 287)), '41 weeks from ' + show(b) + '. DAERA’s pages differ on whether the count starts then or 21 days later (' + show(add(b, 308)) + '). If another positive is found, it starts again. Some females can be released earlier. Ask DAERA for your date.'],
      b !== null && ['ok', 'Rest of the herd: not before ' + show(add(b, 21)), 'The herd restriction lifts 21 days after the last positive leaves, if every other animal over 30 days old has tested clear.']]);
    var s = v('d-sl'); out('o-sl', [s !== null && ['later', 'AFBI’s minimum: ' + show(add(s, 42)), 'Six weeks, and only where you cannot avoid spreading on grazing land.'], s !== null && ['ok', 'The safer date for TB: ' + show(addMonths(s, 2)), 'Two months, from the TB Hub in Great Britain, which also says to store slurry for at least six months first. DAERA says to wait as long as possible. No date makes it risk-free, and the closed period and spreading rules are separate.']]);
  }
  function refresh() { var m = picked(); drawSigns(m); drawRules(m); drawWalk(m); }
  $('animals').addEventListener('change', function () { refresh(); $('plan').innerHTML = ''; });
  $('walk').addEventListener('change', function (e) { if (e.target.name) ans[+e.target.name.slice(1)] = e.target.value; });
  $('go').addEventListener('click', plan);
  $('again').addEventListener('click', function () { ans = {}; ALL.forEach(function (a) { $('a-' + a).checked = false; }); $('plan').innerHTML = ''; refresh(); $('a-' + ALL[0]).focus(); });
  $('dates').addEventListener('input', dates);
  refresh();
})();
