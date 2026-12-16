/* Booking form for /book/.
   With no form endpoint set (booking_form_action in _config.yml), the form sends nothing itself:
   it writes the request into an email in the visitor's own email app, and shows the same text to copy. */
(function () {
  var form = document.getElementById('book-form');
  if (!form) return;
  var topic = document.getElementById('bk-topic');
  var err = document.getElementById('bk-error');

  // Preselect the topic from ?topic=cbam etc.
  var q = new URLSearchParams(location.search).get('topic');
  if (q && topic.querySelector('option[value="' + q.replace(/[^a-z]/g, '') + '"]')) topic.value = q;

  function val(id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; }
  function checked(name) {
    return Array.prototype.slice.call(form.querySelectorAll('input[name="' + name + '"]:checked'))
      .map(function (i) { return i.value; }).join(', ');
  }

  form.addEventListener('submit', function (e) {
    var missing = [];
    [['bk-name', 'your name'], ['bk-org', 'your business or organisation'], ['bk-email', 'your email'], ['bk-topic', 'what it is about']]
      .forEach(function (f) { if (!val(f[0])) missing.push(f[1]); });
    var email = val('bk-email');
    if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) missing.push('a valid email address');
    if (missing.length) {
      e.preventDefault();
      err.textContent = 'Please add ' + missing.join(', ') + '.';
      err.hidden = false;
      err.focus && err.setAttribute('tabindex', '-1');
      err.focus();
      return;
    }
    err.hidden = true;
    if (form.getAttribute('action')) return; // a form endpoint is set: let the browser post it

    e.preventDefault();
    var topicText = topic.options[topic.selectedIndex].text;
    var lines = [
      'Free first call request',
      '',
      'Name: ' + val('bk-name'),
      'Organisation: ' + val('bk-org'),
      'Email: ' + email,
      'Phone: ' + (val('bk-phone') || '-'),
      'About: ' + topicText,
      'When suits: ' + (checked('when') || 'any time'),
      'How: ' + (checked('how') || 'Teams'),
      '',
      val('bk-msg') || ''
    ];
    var body = lines.join('\n');
    var subject = 'First call request: ' + topicText + ' (' + val('bk-org') + ')';
    var to = form.getAttribute('data-to');

    var copy = document.getElementById('bk-copy');
    copy.value = 'To: ' + to + '\nSubject: ' + subject + '\n\n' + body;
    document.getElementById('bk-fallback').hidden = false;

    window.location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  });

  var copyBtn = document.getElementById('bk-copy-btn');
  if (copyBtn) copyBtn.addEventListener('click', function () {
    var t = document.getElementById('bk-copy');
    t.select();
    var done = function () { copyBtn.textContent = 'Copied'; };
    if (navigator.clipboard) navigator.clipboard.writeText(t.value).then(done, function () { document.execCommand('copy'); done(); });
    else { document.execCommand('copy'); done(); }
  });
})();
