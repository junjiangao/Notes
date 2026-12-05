---
layout: page
title: 分类
permalink: /categories/
---
<ul class="simple-list">
{% assign entries = site.categories | sort %}
{% for item in entries %}
{% assign slug = item[0] | slugify %}
<li><a href="{{ '/categories/' | append: slug | append: '/' | relative_url }}">{{ item[0] }}</a> <small>({{ item[1].size }})</small></li>
{% endfor %}
</ul>
