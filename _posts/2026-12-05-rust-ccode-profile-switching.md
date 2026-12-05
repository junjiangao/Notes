---
title: "ccode 切换配置时，改变的是哪一层"
description: "用命名配置档启动 Claude CLI，不另起一个模型代理。"
date: 2026-12-05 12:00:16 +0800
topic: "Rust · ccode"
series: rust
categories: [Rust]
tags: [Rust]
repository: https://github.com/junjiangao/ccode
permalink: /notes/rust-ccode-profile-switching/
---
同一台电脑常放着几套 CLI 配置。手动换模型、地址和环境变量，最容易留下上一套的残余。ccode 用一个命名配置档把这些设置放在一起，再用它启动 Claude CLI。

## 配置档描述启动方式，不替 CLI 发请求

Direct 模式从 TOML 选择配置，按配置指定的变量名查找凭据，然后把参数和环境交给外部 CLI。可以保留 CLI 自带的功能，不另加一层请求转发。TOML 里写的是变量名；同目录的环境文件若保存了实际值，仍应当按凭据文件处理。

## 什么时候要多看一眼 tmux

新开的 tmux 窗格不一定和直接启动的子进程共享同一套环境。项目有专门的 tmux 环境传递和清理逻辑，因此不能把所有运行方式都当成严格的子进程隔离。排查错用配置时，可以用假凭据和一个替身程序检查选中的配置、透传参数和创建新窗格后的环境，不必把真实密钥打印出来。

参考：[公开源码与 README（ca2d84b）](https://github.com/junjiangao/ccode/tree/ca2d84b3bcbe346a187fe217c41064e9a2e677f5)
