---
permalink: /publications/
title: "Publications"
description: "Peer-reviewed articles, preprints, datasets, and reports by Tyler Hoecker on wildfire risk, fire ecology, and forest change."
toc: true
toc_label: "Sections"
---

Also on [Google Scholar](https://scholar.google.com/citations?user=wblFkoYAAAAJ) and [ORCID](https://orcid.org/0000-0001-8680-8809).

{% assign pubs = site.data.publications %}

## Peer-reviewed articles

{% assign articles = pubs | where: "category", "article" | group_by: "year" %}
{% for g in articles %}
### {{ g.name }}
{% for p in g.items %}{% include pub.html pub=p %}{% endfor %}
{% endfor %}

## Preprints

{% for p in pubs %}{% if p.category == "preprint" %}{% include pub.html pub=p %}{% endif %}{% endfor %}

## Datasets

{% for p in pubs %}{% if p.category == "dataset" %}{% include pub.html pub=p %}{% endif %}{% endfor %}

## Reports and briefs

{% for p in pubs %}{% if p.category == "report" %}{% include pub.html pub=p %}{% endif %}{% endfor %}

## Theses

{% for p in pubs %}{% if p.category == "thesis" %}{% include pub.html pub=p %}{% endif %}{% endfor %}

## Code

My code is on [GitHub](https://github.com/tylerhoecker).
