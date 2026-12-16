---
layout: page
title: Consultation responses
permalink: /public-sector/consultation-responses/
lead: A selection of my responses to public consultations by Stormont departments, councils and the UK Government, published once each consultation has closed, or sooner where I have already sent my response.
---

Responding to consultations is a large part of public affairs work. I publish a selection of my own responses here so that clients, officials and elected representatives can see the arguments I make and the evidence behind them. Each entry gives the consulting body, the closing date, a short summary and the full response as a PDF. I add the consulting body's outcome when it is published.

To see what is open now and when it closes, use my [NI Consultations Monitor]({{ '/tools/dashboards/ni-consultations-monitor.html' | relative_url }}), updated every Friday.

These are my personal responses, made as an individual. They are not written for or endorsed by the consulting body, and they do not represent any client.

{% assign responses = site.categories['consultation-responses'] %}
{% if responses and responses.size > 0 %}
<ul class="post-list">
  {% for r in responses %}
  <li>
    <p class="meta">{{ r.consulting_body }} · {% if r.still_open %}closes{% else %}closed{% endif %} {{ r.closed | date: '%-d %B %Y' }} · outcome: {{ r.outcome | default: 'awaited' }}</p>
    <h2><a href="{{ r.url | relative_url }}">{{ r.title }}</a></h2>
    <p>{{ r.excerpt | strip_html | truncatewords: 40 }}</p>
  </li>
  {% endfor %}
</ul>
{% else %}
<p>The first responses will appear here shortly.</p>
{% endif %}

## Help with your own response

If your business, council or trade body wants to respond to a consultation, {% if site.pi_cover and site.aml_supervised %}I can help gather the evidence, draft the response and follow it up with officials.{% else %}I can help gather the evidence, draft the response and follow it up with officials once {% if site.pi_cover %}my anti-money-laundering supervision is in place{% else %}my professional indemnity cover and anti-money-laundering supervision are in place{% endif %}. Until then, I'm glad to talk it through on a free first call.{% endif %} The [NI Consultations Monitor]({{ '/tools/dashboards/ni-consultations-monitor.html' | relative_url }}) shows what is open and closing soon. [Get in touch]({{ '/contact/' | relative_url }}).
