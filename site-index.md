---
layout: page
title: Site index
permalink: /site-index/
lead: Everything on this site in one place, from the main pages to every briefing, tool, dashboard, explainer and post. Looking for something specific? Use the search.
description: "Site index for robertjpark.co.uk: every page, tool, dashboard, briefing, Learn explainer and blog post on carbon, CBAM, environment and public affairs in Northern Ireland."
---
{% assign sp = site.data.static_pages %}
<form class="search-inline" role="search" action="{{ '/search/' | relative_url }}" method="get">
  <label for="si-q">Search the site</label>
  <input id="si-q" type="search" name="q" placeholder="e.g. CBAM, slurry, radon">
  <button type="submit">Search</button>
</form>

<nav class="si-jump" aria-label="Sections of this index">
<a href="#si-main">Main pages</a> · <a href="#si-papers">Briefings and papers</a> · <a href="#si-focus">Focus On</a> · <a href="#si-dash">Dashboards</a> · <a href="#si-tools">Tools</a> · <a href="#si-puzzles">Puzzles and guides</a> · <a href="#si-learn">Learn</a> · <a href="#si-elements">Elements</a> · <a href="#si-blog">Blog</a>
</nav>

<h2 id="si-main">Main pages</h2>
<ul class="si-list">
  <li><a href="{{ '/' | relative_url }}">Home</a></li>
  <li><a href="{{ '/services/' | relative_url }}">Services</a> · <a href="{{ '/cbam-desk/' | relative_url }}">CBAM Desk</a> · <a href="{{ '/working-with/' | relative_url }}">Who I work with</a></li>
  <li><a href="{{ '/public-sector/' | relative_url }}">Councils, public bodies and trade bodies</a> · <a href="{{ '/public-sector/consultation-responses/' | relative_url }}">Consultation responses</a></li>
  <li><a href="{{ '/policy-series/' | relative_url }}">Policy series</a> · <a href="{{ '/policy-and-law-reform/' | relative_url }}">Policy and law reform</a></li>
  <li><a href="{{ '/business-case/' | relative_url }}">The business case for…</a> (fortnightly op-eds, Fridays 8am) · <a href="{{ '/twelve-predictions/' | relative_url }}">Twelve Predictions</a> (daily, 25 December to 5 January)</li>
  <li><a href="{{ '/tools/' | relative_url }}">Tools</a> · <a href="{{ '/dashboards/' | relative_url }}">Dashboards</a> · <a href="{{ '/learn/' | relative_url }}">Learn</a> · <a href="{{ '/blog/' | relative_url }}">Blog</a> · <a href="{{ '/app/' | relative_url }}">Carbon Ready app</a></li>
  <li><a href="{{ '/about/' | relative_url }}">About</a> · <a href="{{ '/contact/' | relative_url }}">Contact</a> · <a href="{{ '/book/' | relative_url }}">Book a free call</a> · <a href="{{ '/privacy/' | relative_url }}">Privacy</a> · <a href="{{ '/terms/' | relative_url }}">Terms and complaints</a> · <a href="{{ '/feed.xml' | relative_url }}">RSS feed</a></li>
</ul>

<h2 id="si-papers">Briefings and papers (PDF)</h2>
{% assign kinds = site.data.creatives | group_by: "kicker" %}
{% for k in kinds %}
<h3>{{ k.name }}{% if k.items.size > 1 and k.name != "Focus On" %}s{% endif %}</h3>
<ul class="si-list">
{% for r in k.items %}{% assign post = site.posts | where: "path", r.post | first %}
  <li>{% if post %}<a href="{{ post.url | relative_url }}">{{ r.title }}</a> · <a href="{{ r.pdf | relative_url }}">PDF</a>{% else %}<a href="{{ r.pdf | relative_url }}">{{ r.title }}</a> (PDF){% endif %}</li>
{% endfor %}
</ul>
{% endfor %}

<h2 id="si-focus">Focus On issues</h2>
<ul class="si-list">
{% for p in sp %}{% if p.section == "Focus On issues" %}  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
{% endif %}{% endfor %}</ul>

<h2 id="si-dash">Dashboards</h2>
<ul class="si-list">
{% for g in site.data.dashboards %}{% for d in g.items %}  <li><a href="{{ d.page | relative_url }}">{{ d.title }}</a>{% if d.as_at %} <span class="si-note">{{ d.as_at }}</span>{% endif %}</li>
{% endfor %}{% endfor %}</ul>

<h2 id="si-tools">Tools</h2>
<ul class="si-list">
{% for p in sp %}{% if p.section == "Tools" %}  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a>{% if p.description != "" %} <span class="si-note">{{ p.description | truncatewords: 20 }}</span>{% endif %}</li>
{% endif %}{% endfor %}</ul>

<h2 id="si-puzzles">Puzzles and guides</h2>
<ul class="si-list">
{% for p in sp %}{% if p.section == "Puzzles" or p.section == "Guides" %}  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a>{% if p.description != "" %} <span class="si-note">{{ p.description | truncatewords: 20 }}</span>{% endif %}</li>
{% endif %}{% endfor %}</ul>

<h2 id="si-learn">Learn: explainers</h2>
{% assign themes = site.learn | sort: "order" | group_by: "theme" %}
{% for t in themes %}
<h3>{{ t.name | default: "More explainers" }}</h3>
<ul class="si-list">
{% for d in t.items %}  <li><a href="{{ d.url | relative_url }}">{{ d.title }}</a></li>
{% endfor %}</ul>
{% endfor %}

<h2 id="si-elements">Learn: the elements</h2>
<p class="si-inline">{% assign els = site.pages | where_exp: "p", "p.url contains '/learn/elements/'" | sort: "title" %}{% for e in els %}{% unless e.url == '/learn/elements/' %}<a href="{{ e.url | relative_url }}">{{ e.title | split: ':' | first }}</a>{% unless forloop.last %} · {% endunless %}{% endunless %}{% endfor %}</p>

<h2 id="si-blog">Blog, newest first</h2>
{% assign months = site.posts | group_by_exp: "p", "p.date | date: '%B %Y'" %}
{% for m in months %}
<h3>{{ m.name }}</h3>
<ul class="si-list">
{% for p in m.items %}  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a> <span class="si-note">{{ p.date | date: "%-d %b" }}{% if p.categories contains "policy-series" %} · Policy series{% elsif p.categories contains "business-case" %} · The business case for…{% elsif p.categories contains "twelve-predictions" %} · Twelve Predictions{% elsif p.categories contains "consultation-responses" %} · Consultation response{% endif %}</span></li>
{% endfor %}</ul>
{% endfor %}
