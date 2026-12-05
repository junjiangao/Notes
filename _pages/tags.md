---
layout: page
title: 标签
permalink: /tags/
---
<ul class="simple-list">
{% assign entries = site.tags | sort %}
{% for item in entries %}
{% assign slug = item[0] | slugify %}
<li><a href="{{ '/tags/' | append: slug | append: '/' | relative_url }}">{{ item[0] }}</a> <small>({{ item[1].size }})</small></li>
{% endfor %}
</ul>
