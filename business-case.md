---
layout: page
title: "The business case for…"
permalink: /business-case/
description: "A fortnightly series of op-eds for entrepreneurs, academics, journalists and investors. Each takes an idea usually argued on morals or dismissed on cost, and asks whether it pays. Fridays at 8am, December 2026 to June 2027."
lead: "Ideas usually argued on morals or dismissed on cost, tested on whether they pay. One every other Friday at 8am, to the end of June 2027."
---

Each piece opens with a claim some readers will disagree with, gives the numbers from official sources with dates, names who pays and who gains, and sets out the case against in full. Each ends with one question to a named audience. Northern Ireland is the starting point, because it sits inside both the UK and EU rulebooks; the questions travel.

{% assign live = site.categories['business-case'] | default: empty %}
<ul class="post-list">
{% for item in site.data.business_case %}
  {% assign found = nil %}
  {% for p in live %}{% if p.series_no == item.num %}{% assign found = p %}{% endif %}{% endfor %}
  <li>
    <p class="meta">{{ item.num }} · <time datetime="{{ item.date | date: '%Y-%m-%d' }}">Friday {{ item.date | date: '%-d %B %Y' }}</time>{% unless found %} · coming{% endunless %}</p>
    {% if found %}<h3><a href="{{ found.url | relative_url }}">The business case for… {{ item.topic }}</a></h3>
    <p>{{ found.description }}</p>
    {% else %}<h3>The business case for… {{ item.topic }}</h3>
    <p>{{ item.numte }}</p>{% endif %}
  </li>
{% endfor %}
</ul>

The order may change if events overtake it. If it does, this page says so.

*This series is discussion, not investment, legal or tax advice.*
