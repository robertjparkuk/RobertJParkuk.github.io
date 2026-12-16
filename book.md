---
layout: page
title: Book a free first call
permalink: /book/
lead: A free 30-minute call, by Teams or phone, to work out where you stand and what to do next. No charge and no obligation.
description: "Book a free 30-minute first call with Robert J. Park, Larne, Northern Ireland, about CBAM, carbon inventories, ESOS and energy costs, contaminated land, PFAS or public affairs."
---
<div class="book-grid">
<section class="book-covers" aria-labelledby="covers-h">
  <h2 id="covers-h">What the call covers</h2>
  <ul>
    <li><strong>Where you stand.</strong> Which rules reach you, from which date, and whether the UK rule, the EU rule or both apply to your goods.</li>
    <li><strong>For CBAM:</strong> whether your goods are in scope, whether you are the importer, and whether you are near the £50,000 threshold.</li>
    <li><strong>What to do next,</strong> in order, and what you can do yourself.</li>
    <li><strong>Who else you need,</strong> if a customs, legal or tax specialist should look at part of it.</li>
  </ul>
  <p class="small">The call is general information, not legal, tax or customs advice. {% unless site.pi_cover and site.aml_supervised %}Fixed-price written work opens shortly; I'll tell you the day it does.{% endunless %} A mutual non-disclosure agreement is available before you share product, customer or supplier data.</p>
</section>

<form class="book-form" id="book-form" novalidate data-to="{{ site.booking_email | default: site.email }}"{% if site.booking_form_action and site.booking_form_action != "" %} action="{{ site.booking_form_action }}" method="post"{% endif %}>
  <h2>Your details</h2>
  <p class="small">Fields marked * are needed. {% if site.booking_form_action and site.booking_form_action != "" %}{% else %}Pressing the button opens an email to me in your own email app, already written. Nothing is sent until you press Send there.{% endif %}</p>

  <label for="bk-name">Your name *</label>
  <input id="bk-name" name="name" type="text" autocomplete="name" required>

  <label for="bk-org">Business or organisation *</label>
  <input id="bk-org" name="organisation" type="text" autocomplete="organization" required>

  <label for="bk-email">Email *</label>
  <input id="bk-email" name="email" type="email" autocomplete="email" required>

  <label for="bk-phone">Phone <span class="small">(optional)</span></label>
  <input id="bk-phone" name="phone" type="tel" autocomplete="tel">

  <label for="bk-topic">What is it about? *</label>
  <select id="bk-topic" name="topic" required>
    <option value="">Choose one</option>
    <option value="cbam">CBAM (UK or EU carbon border)</option>
    <option value="carbon">Carbon inventory or customer carbon data request</option>
    <option value="crp">Carbon Reduction Plan for a tender</option>
    <option value="energy">Energy costs or ESOS</option>
    <option value="land">Contaminated land or environmental health</option>
    <option value="pfas">PFAS</option>
    <option value="wwp">Water, waste or packaging</option>
    <option value="public">Council, public body or trade body work</option>
    <option value="policy">Policy, public affairs or a consultation response</option>
    <option value="other">Something else</option>
  </select>

  <fieldset>
    <legend>When suits you?</legend>
    <label class="check"><input type="checkbox" name="when" value="Weekday mornings"> Weekday mornings</label>
    <label class="check"><input type="checkbox" name="when" value="Weekday afternoons"> Weekday afternoons</label>
    <label class="check"><input type="checkbox" name="when" value="Early evening"> Early evening</label>
  </fieldset>

  <fieldset>
    <legend>How would you like to talk?</legend>
    <label class="check"><input type="radio" name="how" value="Teams" checked> Teams</label>
    <label class="check"><input type="radio" name="how" value="Phone"> Phone</label>
    <label class="check"><input type="radio" name="how" value="In person (Larne or Belfast)"> In person (Larne or Belfast)</label>
  </fieldset>

  <label for="bk-msg">What's prompted this? <span class="small">(optional: what you make or do, whether you sell into the EU, a customer request, a tender or a deadline)</span></label>
  <textarea id="bk-msg" name="message" rows="5"></textarea>

  <div class="book-error" id="bk-error" role="alert" hidden></div>
  <button type="submit" class="btn">Request my free call</button>

  <div class="book-fallback" id="bk-fallback" hidden>
    <p><strong>No email app opened?</strong> Copy this and send it to <a href="mailto:{{ site.booking_email | default: site.email }}">{{ site.booking_email | default: site.email }}</a>, or message {{ site.whatsapp }} on WhatsApp.</p>
    <textarea id="bk-copy" rows="9" readonly aria-label="Your request, ready to copy"></textarea>
    <button type="button" class="btn btn-ghost" id="bk-copy-btn">Copy the text</button>
  </div>
</form>
</div>

I reply within one working day with two or three times. Prefer to call? [{{ site.phone }}](tel:{{ site.phone_intl }}). How I handle what you send: [privacy]({{ '/privacy/' | relative_url }}).

<script src="{{ '/assets/js/book.js' | relative_url }}" defer></script>
