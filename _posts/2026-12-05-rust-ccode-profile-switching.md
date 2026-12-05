---
title: "ccode：把配置档切换限制在一次命令启动里"
description: "Rust CLI 管理配置档并启动外部 CLI，不承担模型请求转发。"
date: 2026-12-05 12:00:16 +0800
topic: "Rust · ccode"
series: rust
categories: [Rust]
tags: [Rust]
repository: https://github.com/junjiangao/ccode
permalink: /notes/rust-ccode-profile-switching/
---
## 架构：配置档、凭据来源与子进程

ccode 的 Direct 模式先从 TOML 选择命名配置档，再按配置查找凭据，构造外部 CLI 的环境与参数并启动它。配置档记录环境变量名，而不是把实际凭据写进示例。这个设计不等于代理请求或替代外部 CLI；它控制的是启动配置。

## 开发笔记：凭据不进配置表，也不意味着不会扩散

同目录的环境文件仍可能包含实际密钥，要按敏感文件管理。实现还提供 tmux 环境传递，因此不能把所有模式都描述为严格的子进程隔离。验收应使用假凭据和测试启动器，分别核对参数透传、缺少配置、旧配置迁移和 tmux 环境清理。输出只检查变量是否存在与取值优先级，不打印真实值。

参考：[公开源码与 README（ca2d84b）](https://github.com/junjiangao/ccode/tree/ca2d84b3bcbe346a187fe217c41064e9a2e677f5)
