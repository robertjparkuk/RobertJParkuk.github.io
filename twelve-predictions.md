---
layout: page
title: "Twelve Predictions: 12 months to 12 years"
permalink: /twelve-predictions/
description: "One prediction a day from Christmas Day 2026 to 5 January 2027, on space, travel, AI, banking, food, work, nature, net zero, electricity and the European Partnership Bill. Each carries a percentage, each is seen from Northern Ireland, and each will be marked at Christmas 2027."
lead: "One a day, from Christmas Day to 5 January. Each carries a percentage. Next Christmas I mark them."
---

Most predictions are written so that they cannot be wrong. These can be. Each piece says what I expect in 12 months, by 2030 and in 12 years, how sure I am, and what would change my mind. Northern Ireland is the starting point.

None of the twelve stands alone. The European Partnership Bill links two carbon markets. Carbon prices feed electricity prices. Electricity decides where data centres can go. Data centres run the artificial intelligence that is changing jobs, medicine and security.

{% assign live = site.categories['twelve-predictions'] | default: empty %}
<ul class="post-list">
{% for item in site.data.twelve_predictions %}
  {% assign found = nil %}
  {% for p in live %}{% if p.series_no == item.num %}{% assign found = p %}{% endif %}{% endfor %}
  <li>
    <p class="meta">{{ item.num }}{% if found %} · {{ item.topic }}{% endif %} · <time datetime="{{ item.date | date: '%Y-%m-%d' }}">{{ item.date | date: '%-d %B %Y' }}</time>{% unless found %} · coming{% endunless %}</p>
    {% if found %}<h3><a href="{{ found.url | relative_url }}">{{ found.title }}</a></h3>
    <p><strong>By Christmas Day 2027:</strong> {{ found.lead_prediction }} <strong>{{ found.lead_odds }}%.</strong></p>
    <p><a href="{{ found.pdf | relative_url }}">PDF</a> · <a href="{{ found.pdf_print | relative_url }}">Print version</a></p>
    {% else %}<h3>{{ item.topic }}</h3>{% endif %}
  </li>
{% endfor %}
</ul>

## How I will mark them

- Each prediction is worded so that it either happened or it did not, by a named date.
- At Christmas 2027 I will list every 12-month prediction with its odds and its result, the wrong ones first.
- If I say 70% ten times, about seven should come true. Ten out of ten would mean I was not being bold enough.
- The odds are judgements, not measurements. I will not change them after a piece is published. If the facts move, I will add a dated note underneath.

*This series is discussion, not investment, legal or tax advice.*

*AI was used as an assistive tool to help research, draft and lay out this document from the consultant's research, knowledge and questioning; figures were checked against the official sources listed.*
