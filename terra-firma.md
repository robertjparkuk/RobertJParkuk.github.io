---
layout: page
title: "Terra Firma: A Briefing on Land"
permalink: /terra-firma/
lead: A briefing on land in Northern Ireland, from soil, bogs and mud to planning, fire, rocks and beaches. Every briefing comes with a free Young Explorer pack for parents, schools and community groups.
description: "Terra Firma is a series of briefings on land in Northern Ireland: peat, soil, contaminated land, rivers, woods, mud, wetlands, planning, wildfire, remote sensing, composting, geology, remediation, beaches and degradation. Each comes with a free Young Explorer pack for schools and community groups. See what is coming up and when."
---

Land touches almost everything: the water we drink, the carbon we count, what can be built, where we walk, and what our grandparents cut for fuel. Terra Firma takes one subject at a time. Each briefing sets out the science, the numbers for Northern Ireland with their sources and dates, the law in Northern Ireland, the UK and (where the Windsor Framework applies) the EU, a case study close to home, and what it means for farmers, councils, businesses and households.

**[Young Explorer]({{ '/young-explorer/' | relative_url }})** packs go with each briefing. They link it to the town, coast, hill or countryside on your doorstep, with hands-on activities for geography, biology, history, chemistry and physics. Teachers and group leaders can use them alongside their own risk assessments, and can email [hello@robertjpark.co.uk](mailto:hello@robertjpark.co.uk) for anything.

{% assign issues = site.data.terra_firma.issues | sort: 'date' %}
{%- assign now = site.time | date: '%s' | plus: 0 -%}
{% assign published = issues | where: 'status', 'published' %}
{% if published.size > 0 %}
## Published

<ul class="post-list">
{% for i in published %}{% assign d = i.date | date: '%s' | plus: 0 %}{% if d <= now %}
  <li>
    <p class="meta"><time datetime="{{ i.date | date: '%Y-%m-%d' }}">{{ i.date | date: '%-d %B %Y' }}</time>{% if i.kind %} · {{ i.kind }}{% endif %}</p>
    <h3>{% if i.url %}<a href="{{ i.url | relative_url }}">Terra Firma — {{ i.title }}</a>{% else %}Terra Firma — {{ i.title }}{% endif %}</h3>
    <p>{{ i.summary }}</p>
    <p class="actions">{% if i.url %}<a class="btn-ghost" href="{{ i.url | relative_url }}">Read online</a> {% endif %}{% if i.pdf %}<a class="btn-ghost" href="{{ i.pdf | relative_url }}">Briefing (PDF)</a> {% endif %}{% if i.young_explorer_url %}<a class="btn-ghost" href="{{ i.young_explorer_url | relative_url }}">Young Explorer pack</a>{% endif %}</p>
  </li>
{% endif %}{% endfor %}
</ul>
{% endif %}

## Coming up

<table>
  <caption>Coming up: target dates</caption>
  <thead>
    <tr><th scope="col">Date</th><th scope="col">Briefing</th><th scope="col">What it covers</th></tr>
  </thead>
  <tbody>
{% for i in issues %}{% assign d = i.date | date: '%s' | plus: 0 %}{% if i.status != 'published' or d > now %}
    <tr>
      <td><time datetime="{{ i.date | date: '%Y-%m-%d' }}">{{ i.date | date: '%a %-d %b %Y' }}</time></td>
      <td><strong>{{ i.title }}</strong>{% if i.kind %}<br><small>{{ i.kind }}</small>{% endif %}</td>
      <td>{{ i.summary }}</td>
    </tr>
{% endif %}{% endfor %}
  </tbody>
</table>

Dates are targets. A briefing may move if a consultation, a ruling or new figures change the story; this page is updated when it does. We aim to publish five briefings before Christmas, then one every other Monday until the end of June 2027, avoiding bank holidays and election week.

Want a topic covered, or have local knowledge to share? [Get in touch]({{ '/contact/' | relative_url }}).

Related: [Young Explorer]({{ '/young-explorer/' | relative_url }}) · [Peat Checker]({{ '/tools/peat-checker.html' | relative_url }}) · [Learn]({{ '/learn/' | relative_url }}) · [Peat bogs: carbon stores that leak]({{ '/learn/peat-bogs/' | relative_url }}) · [Contaminated land in Northern Ireland]({{ '/blog/2026/10/contaminated-land-in-northern-ireland/' | relative_url }})
