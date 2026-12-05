---
layout: page
title: 归档
description: 所有已公开的技术笔记。
permalink: /archives/
---
<ul class="simple-list">
  {% for post in site.posts %}
    <li><time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%Y-%m-%d" }}</time> · <a href="{{ post.url | relative_url }}">{{ post.title }}</a></li>
  {% endfor %}
</ul>
<p><a href="{{ '/categories/' | relative_url }}">分类</a> · <a href="{{ '/tags/' | relative_url }}">标签</a></p>
