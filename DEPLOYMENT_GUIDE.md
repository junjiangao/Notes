# Notes 部署与验收

本站沿用 `.github/workflows/pages-deploy.yml` 的 Jekyll 构建与 GitHub Pages 发布流程。Pages 部署来源保持为 GitHub Actions。

## 本地预览

使用 `.ruby-version` 指定的 Ruby。依赖版本由 `Gemfile.lock` 固定；不要用未提交的锁文件发布。

```sh
bundle install
JEKYLL_ENV=production bundle exec jekyll build
bundle exec jekyll serve
```

站点路径使用 `/Notes`，内部链接与资源通过 `relative_url` 计算。文章发布后尽量不改 `permalink`；如必须迁移，加上对应的旧链接重定向。

## 发布验收

推送到 `ci/` 分支或向 `main` 发起 PR 只构建和验证站点。只有推送到 `main` 才更新 GitHub Pages。

1. 检查首页、项目页、开发笔记、旧文章地址、RSS、sitemap 和 404。
2. 检查手机窄屏和桌面宽屏布局，以及键盘导航。
3. 在生成目录中搜索人名、邮箱、真实主机标识、私钥和其他敏感内容；同时扫正文、HTML 元数据、RSS 和附件。
4. 确认 Pages 工作流成功，在线上重新验收，不把本地构建等同于部署完成。
