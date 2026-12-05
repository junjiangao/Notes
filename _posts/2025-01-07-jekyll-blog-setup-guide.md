---
title: Jekyll 博客搭建指南
date: 2025-01-07 16:00:00 +0800
categories: [技术, 教程]
tags: [jekyll, github-pages, 博客搭建]
archive_only: true
description: Notes 的站点构建说明，沿用原文章地址。
---
## 本地预览

从仓库根目录安装 Ruby 依赖并启动 Jekyll：

```sh
bundle install
bundle exec jekyll serve
```

项目站点使用 `baseurl` 子路径。给页面和资源写内部链接时，通过 `relative_url` 处理路径，避免部署到 GitHub Pages 后丢掉仓库名。

## 发布与检查

站点从 GitHub Actions 构建并部署。构建后除了首页，还要检查文章原链接、导航、404、RSS、sitemap 和移动端阅读。公开站点不应带有测试日志、真实账号、外部跟踪资源或私人联系资料。
