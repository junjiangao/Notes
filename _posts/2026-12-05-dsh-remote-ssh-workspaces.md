---
title: "同一个 DSH 窗口里，命令到底跑在哪台机器上"
description: "独立远程窗口和混合工作区的差别，以及怎样确认文件没有写错地方。"
date: 2026-12-05 12:00:13 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-plugin-remote-ssh
permalink: /notes/dsh-remote-ssh-workspaces/
project: /projects/dsh-ai-assistant/
---
只看到远程终端不够。一个工作区真正在远端，终端、文件读写和沙箱也应当指向同一个地方。否则命令在远程跑，编辑器却可能改到本机同名文件。

## 两种打开方式

独立远程窗口使用单独的 Profile 和数据目录，适合明确分开本地与远端工作。混合模式则在同一窗口登记远程工作区：进入它时，文件、命令和沙箱通过官方 SSH provider 处理；切回本地工作区就继续走本地后端。插件负责主机配置与窗口编排，不需要再向模型注册一套重复的 SSH 工具。

导入的 SSH 配置只读；由插件托管的条目可编辑。如果远端缺少匹配的 helper，打开工作区前会先检查，安装仍需确认。

## 一个能查出路由错误的小测试

在两边各放一个同名文件，内容分别写成 `local` 和 `remote`。切换工作区后，分别用目录浏览和终端读取它。只有两条路径读到同一份内容，才能说当前工作区的路由一致。

参考：[公开源码与 README（d46d47c）](https://github.com/junjiangao/dsh-plugin-remote-ssh/tree/d46d47cd4b995442120b1a2820856cd0a4f7b4a2)
