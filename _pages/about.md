---
layout: page
title: 关于
description: 工程手记作者的个人简介、公开项目和联系入口。
permalink: /about/
kicker: "ABOUT / 作者简介"
---
<div class="profile-intro" markdown="1">
  {% include author-avatar.html size=108 variant="about" %}
  <div markdown="1">
## 你好，我是 {{ site.data.profile.handle }}

{{ site.data.profile.bio }}
  </div>
</div>

<h2 id="site">从哪里开始</h2>

想了解项目或找源码，去[项目页]({{ '/projects/' | relative_url }})。想看某个功能是怎么做出来的，就读[开发笔记]({{ '/notes/' | relative_url }})，例如[怎样用一个 RDP 会话打开多个窗口]({{ '/notes/remoteapp-shared-session/' | relative_url }})，或[怎么确认助手真的升级了]({{ '/notes/dsh-upgrade-verification/' | relative_url }})。

<h2 id="contact">联系</h2>

- **GitHub 个人主页**：[{{ site.data.profile.handle }}]({{ site.data.profile.github }})
- **Email**：[junjiangao@gmail.com](mailto:junjiangao@gmail.com)
