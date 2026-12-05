# Notes · 工程手记

Jekyll 技术博客，通过现有 GitHub Actions 部署到 [GitHub Pages](https://junjiangao.github.io/Notes/)。

- `projects/`：公开项目介绍、架构和功能边界。
- `_posts/`：开发笔记。旧模板文章不再刊出，原地址保留跳转。
- `_data/projects.yml`：首页和项目索引共用的项目卡片数据。
- `assets/css/notes.css`：本地响应式样式，不加载外部字体、脚本或统计。

本地运行：`bundle install` 后执行 `bundle exec jekyll serve`。发布前检查站点元数据、RSS、正文与附件，勿提交个人信息和运行日志。
