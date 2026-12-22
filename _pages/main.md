---
title: "Tyler Hoecker"
layout: default
permalink: /
header:
  overlay_image: /assets/images/fire_banner.jpg
excerpt: "Wildfire and climate risk to communities and ecosystems"
description: "Tyler Hoecker is a fire scientist at Pyrologix and Vibrant Planet working on wildfire and climate risk to communities and ecosystems in the western US."
featured: [W7134276471, W7163695392, W4386070357]
---
<h1><span>{{ page.excerpt | strip_html | strip }}</span></h1>

<div class="banner"><img src="/assets/images/fire_banner.jpg" alt="Wildfire and smoke over boreal forest" width="3264" height="627"></div>

<section class="split">
<h2>About</h2>
<div markdown="1">
I'm a fire scientist at [Pyrologix](https://pyrologix.com) and [Vibrant Planet](https://vibrantplanet.com) in Missoula, Montana. I build and deliver models of climate and wildfire risk. Their insights support wildfire management and resource stewardship, helping to keep communities safe and ecosystems healthy. I'm trained as a quantitative landscape ecologist, with more than a decade of research and field experience across the western US. I bring a range of data-driven tools to interdisciplinary teams seeking actionable solutions to ecosystem resilience, natural hazard, and climate challenges.
{: .intro}

[More about me](/about/)
{: .more}
</div>
</section>

<section class="split">
<h2>Research</h2>
<ul class="rows">
  <li><a href="/research/#risk">Wildfire risk assessment and fire ecology in practice</a><p>Burn probability, fire behavior, and ember transmission, tested against observed fires. The same models show when and where managers can burn.</p></li>
  <li><a href="/research/#transformation">Ecosystem transformation and future trajectories</a><p>29% of the western US has high or very high vulnerability to ecological transformation under a mid-century climate.</p></li>
  <li><a href="/research/#decisions">Management implications and decision frameworks</a><p>Exposure to fire-regime change and the fire resistance of trees show where to resist, accept, or direct change.</p></li>
  <li><a href="/research/#resilience">Mechanisms of resilience in fire-prone forests</a><p>In Yellowstone and Glacier, aspect and seed supply decide whether trees come back after a reburn.</p></li>
  <li><a href="/research/#open-science">Collaborative, open science</a><p>Shared data and code, workshops with land managers, and research briefs.</p></li>
</ul>
</section>

<section class="split">
<h2>Selected papers</h2>
<div>
<ul class="rows">
{%- for id in page.featured -%}{%- assign p = site.data.publications | where: "id", id | first %}
  <li><a href="https://doi.org/{{ p.doi }}">{{ p.title }}</a><p>{{ p.venue }}{% if p.category == "preprint" %} preprint{% endif %}, {{ p.year }}</p></li>
{%- endfor %}
</ul>
<p class="more"><a href="/publications/">All publications</a></p>
</div>
</section>
