/* Home page: headlines with paired photographs, the rules picker, the services photograph and the electricity slider.
   Everything on the page can be read without this file. No storage, no requests beyond this site's own pictures. */
(function () {
  var doc = document, root = doc.documentElement;
  root.classList.add('js');
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (id) { return doc.getElementById(id); };
  var all = function (sel, el) { return [].slice.call((el || doc).querySelectorAll(sel)); };

  /* Headlines. An expired slide goes at its time, even between site builds. */
  (function () {
    var box = $('hero-slides'); if (!box) return;
    var now = Date.now();
    all('.hero-slide', box).forEach(function (s) {
      if (s.hasAttribute('data-fixed')) return;
      var f = Date.parse(s.dataset.from || ''), u = Date.parse(s.dataset.until || '');
      if ((!isNaN(f) && now < f) || (!isNaN(u) && now >= u)) s.remove();
    });
    var slides = all('.hero-slide', box), hero = box.closest('.home-hero'), art = hero.querySelector('.hero-art');
    if (slides.length < 2) return;
    var dots = $('hero-dots'), pause = $('hero-pause'), credit = $('hero-credit'), DELAY = 8000;
    var i = 0, timer = null, paused = still, focus = false, pairs = [art.querySelector('.art-pair')];
    box.classList.add('is-rotating');

    function pair(n) {
      if (pairs[n]) return pairs[n];
      var d = doc.createElement('div'); d.className = 'art-pair';
      [['art-l', slides[n].dataset.left], ['art-r', slides[n].dataset.right]].forEach(function (x) {
        var sp = doc.createElement('span'), im = new Image(); sp.className = x[0]; im.alt = ''; im.src = x[1]; sp.appendChild(im); d.appendChild(sp);
      });
      art.insertBefore(d, art.querySelector('.art-rule'));
      return (pairs[n] = d);
    }
    function show(n) {
      i = (n + slides.length) % slides.length;
      var p = pair(i);
      void p.offsetWidth;
      slides.forEach(function (s, k) {
        var on = k === i; s.classList.toggle('is-active', on); s.setAttribute('aria-hidden', on ? 'false' : 'true');
        dots.children[k].setAttribute('aria-current', on ? 'true' : 'false');
        if (pairs[k]) pairs[k].classList.toggle('is-on', on);
      });
      credit.textContent = slides[i].dataset.credit ? 'Photo: ' + slides[i].dataset.credit : '';
      if (!paused) pair((i + 1) % slides.length); /* have the next pictures ready */
      run();
    }
    function run() {
      clearTimeout(timer);
      var go = !paused && !focus;
      hero.classList.toggle('is-playing', go);
      if (go) timer = setTimeout(function () { box.setAttribute('aria-live', 'off'); show(i + 1); }, DELAY);
    }
    function setPaused(v) { paused = v; pause.setAttribute('aria-pressed', v ? 'true' : 'false'); pause.textContent = v ? 'Play' : 'Pause'; run(); }
    function pick(n) { box.setAttribute('aria-live', 'polite'); show(n); }

    slides.forEach(function (s, n) {
      s.hidden = false; s.setAttribute('aria-label', (n + 1) + ' of ' + slides.length);
      var b = doc.createElement('button'), t = doc.createElement('span');
      b.type = 'button'; b.className = 'hero-dot'; t.textContent = s.dataset.label || 'Headline ' + (n + 1); b.appendChild(t);
      b.addEventListener('click', function () { pick(n); });
      dots.appendChild(b);
    });
    pause.addEventListener('click', function () { setPaused(!paused); });
    /* Keyboard focus inside a headline holds it still; a resting mouse does not, because that made it look stuck. */
    box.addEventListener('focusin', function () { focus = true; run(); });
    box.addEventListener('focusout', function () { focus = false; run(); });
    var x0 = null, y0 = 0;
    hero.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    hero.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
      if (Math.abs(dx) > 50 && Math.abs(dx) > 2 * Math.abs(dy)) pick(i + (dx < 0 ? 1 : -1));
    }, { passive: true });
    if (!still && window.matchMedia && matchMedia('(hover: hover) and (pointer: fine)').matches) {
      hero.addEventListener('pointermove', function (e) {
        art.style.setProperty('--mx', (e.clientX / innerWidth * 2 - 1).toFixed(2));
        art.style.setProperty('--my', (e.clientY / innerHeight * 2 - 1).toFixed(2));
      });
    }
    $('hero-controls').hidden = false;
    setPaused(paused); show(0);
  })();

  /* Which rules reach you? */
  (function () {
    var pick = $('rules-pick'), box = $('rules-panels'); if (!pick || !box) return;
    var panels = all('.rules-panel', box);
    function set() {
      var v = pick.querySelector('input:checked').value;
      panels.forEach(function (p) { p.hidden = p.dataset.p !== v; });
    }
    box.classList.add('is-picking'); pick.hidden = false;
    pick.addEventListener('change', set); set();
  })();

  /* Services: the photograph follows the open line. */
  (function () {
    var list = $('svc-list'), img = $('svc-img'), cap = $('svc-credit'); if (!list || !img) return;
    all('details', list).forEach(function (d) {
      d.addEventListener('toggle', function () {
        if (!d.open) return;
        all('details[open]', list).forEach(function (o) { if (o !== d) o.open = false; });
        img.src = d.dataset.img; cap.textContent = d.dataset.credit || '';
      });
    });
  })();

  /* One meter, three carbon figures: grams per kWh are in data-f on each row. */
  (function () {
    var r = $('kwh'), out = $('kwh-out'); if (!r) return;
    var rows = all('.meter-row b'), top = r.max * Math.max.apply(null, rows.map(function (b) { return +b.dataset.f; }));
    function draw() {
      var k = +r.value, n = k.toLocaleString('en-GB');
      out.textContent = n + ' kWh'; r.setAttribute('aria-valuetext', n + ' kilowatt hours');
      rows.forEach(function (b) {
        var g = k * b.dataset.f, t = g / 1e6;
        b.textContent = (t ? t.toFixed(1) : '0') + ' t';
        b.parentNode.querySelector('i > i').style.width = (100 * g / top) + '%';
      });
    }
    r.addEventListener('input', draw); draw();
  })();
})();
