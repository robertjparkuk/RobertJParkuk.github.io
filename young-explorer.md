---
layout: page
title: "Young Explorer"
permalink: /young-explorer/
lead: Free packs for parents, schools and community groups that take each Terra Firma briefing on land out to the town, coast, hill and countryside on your doorstep.
description: "Young Explorer: free activity packs for Northern Ireland schools, parents and community groups, linking land, bogs, soil, rivers and rocks to geography, biology, history, chemistry, physics and maths. Download the PDFs."
---

Every [Terra Firma]({{ '/terra-firma/' | relative_url }}) briefing comes with a Young Explorer pack. Each one has:

- **the big idea** in a sentence or two;
- **what to look for** in a town, on the coast, on a hill and in the countryside;
- **curriculum links** to The World Around Us at primary, and to geography, science, history and maths at Key Stage 3, with GCSE stretch;
- **ten hands-on activities**, most with kitchen-table kit;
- **safety notes** for any visit, and **words to know**;
- **questions to talk about** at home or in class.

<div class="answer-box" markdown="1">
<p class="answer-label">Teachers, schools and group leaders</p>

Email [hello@robertjpark.co.uk](mailto:hello@robertjpark.co.uk) for anything: questions, ideas, a version for your own place, or to tell us what did and did not work in class. The packs are free to print and share. Use them alongside your own school's or group's risk assessment.
</div>

{% assign issues = site.data.terra_firma.issues | sort: 'date' %}
{%- assign now = site.time | date: '%s' | plus: 0 -%}
## Packs

<ul class="post-list">
{% for i in issues %}{% assign d = i.date | date: '%s' | plus: 0 %}{% if i.young_explorer_url and d <= now %}
  <li>
    <p class="meta"><time datetime="{{ i.date | date: '%Y-%m-%d' }}">{{ i.date | date: '%-d %B %Y' }}</time> · Issue {{ i.no }}</p>
    <h3><a href="{{ i.young_explorer_url | relative_url }}">Young Explorer — {{ i.title }}</a></h3>
    <p>{{ i.summary }}</p>
    <p class="actions"><a class="btn-ghost" href="{{ i.young_explorer_url | relative_url }}">Read online</a> {% if i.young_explorer_pdf %}<a class="btn-ghost" href="{{ i.young_explorer_pdf | relative_url }}">Pack (PDF)</a> {% endif %}<a class="btn-ghost" href="{{ i.url | relative_url }}">The full briefing</a></p>
  </li>
{% endif %}{% endfor %}
</ul>

## Coming next

{% assign shown = 0 %}{% for i in issues %}{% assign d = i.date | date: '%s' | plus: 0 %}{% if i.status != 'published' or d > now %}{% if shown < 6 %}{% assign shown = shown | plus: 1 %}- **{{ i.date | date: '%-d %B' }}:** Young Explorer — {{ i.title }}
{% endif %}{% endif %}{% endfor %}

[The full schedule]({{ '/terra-firma/' | relative_url }}) · [Learn]({{ '/learn/' | relative_url }})

*AI was used as an assistive tool to help research, draft and lay out this document from the consultant's research, knowledge and questioning; figures were checked against the official sources listed.*
