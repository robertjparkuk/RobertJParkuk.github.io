---
layout: default
title: "Focus on: what's coming"
permalink: /focus-on/
description: "The Focus on briefing series for Northern Ireland businesses: every issue so far and the schedule to June 2027, by sector and theme."
lead: "Free briefings for Northern Ireland businesses, one sector or theme at a time: the numbers, the rules in both the UK and EU regimes, what customers ask for and what to do next. Here is every issue so far and what is coming up to June 2027."
---
{%- assign now = site.time | date: '%s' | plus: 0 -%}
<style>
.fo-month{margin:2rem 0 .5rem;font-family:var(--serif,'Fraunces',Georgia,serif)}
.fo-list{list-style:none;padding:0;margin:0;border-top:1px solid #e3e0dc}
.fo-list li{display:grid;grid-template-columns:7.5rem 1fr 6.5rem;gap:.25rem 1rem;padding:.7rem 0;border-bottom:1px solid #e3e0dc;align-items:baseline}
.fo-date{font-variant-numeric:tabular-nums;color:#5e5a57;font-size:.95rem}
.fo-title{font-weight:600}.fo-blurb{display:block;font-weight:400;color:#5e5a57;font-size:.95rem}
.fo-tag{font-size:.75rem;letter-spacing:.06em;text-transform:uppercase;justify-self:end;padding:.1rem .5rem;border-radius:99px;background:#f6f5f3;color:#5e5a57}
.fo-tag.out{background:#a61c1c;color:#fff}
.fo-key{font-size:.9rem;color:#5e5a57}
@media (max-width:640px){.fo-list li{grid-template-columns:1fr auto}.fo-date{grid-column:1/-1}}
</style>
<div class="wrap page">
  <h1 class="page-title">{{ page.title }}</h1>
  <p class="lead">{{ page.lead }}</p>
  <p class="fo-key">Sector issues cover one part of the economy; cross-cutting issues cover a theme every firm meets; <em>Agriculture</em> appears at the start of each month; short notes are a single page. Dates may move, and each issue is checked against official sources before it goes out. Follow along by <a href="{{ '/feed.xml' | relative_url }}">RSS</a>, on <a href="https://uk.linkedin.com/in/robertparkuk">LinkedIn</a> or on <a href="https://x.com/RJPConsultingNI">X @RJPConsultingNI</a>.</p>
  {%- assign cur = "" %}
  {%- for i in site.data.focus_on %}
  {%- assign ym = i.date | date: '%Y-%m' %}
  {%- if ym != cur %}
  {%- unless forloop.first %}</ul>{% endunless %}
  <h2 class="fo-month">{{ i.date | date: "%B %Y" }}</h2>
  <ul class="fo-list">
  {%- assign cur = ym %}
  {%- endif %}
    {%- assign d = i.date | date: '%s' | plus: 0 %}
    {%- assign out = false %}{% if i.link and d <= now %}{% assign out = true %}{% endif %}
    <li>
      <span class="fo-date">{{ i.date | date: "%a %-d %b" }}</span>
      <span class="fo-title">{% if out %}<a href="{{ i.link | relative_url }}">{{ i.title }}</a>{% else %}{{ i.title }}{% endif %}{% if i.kind == 'short' %} <small>(short note)</small>{% endif %}<span class="fo-blurb">{{ i.blurb }}</span></span>
      <span class="fo-tag{% if out %} out{% endif %}">{% if out %}Out now{% else %}Coming{% endif %}</span>
    </li>
  {%- if forloop.last %}</ul>{% endif %}
  {%- endfor %}
  <p class="fo-key" style="margin-top:2rem">Want a sector covered that isn't here, or a question answered in an issue? <a href="{{ '/contact/' | relative_url }}">Get in touch</a>. A free 30-minute first call is available.</p>
</div>
