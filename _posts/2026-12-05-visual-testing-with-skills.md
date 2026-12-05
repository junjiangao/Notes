---
title: 桌面视觉验收：只把必要截图交给视觉代理
description: 一个不依赖无障碍树的测试设计，把截屏、判定、输入和最终文件验证分开。
date: 2026-12-05 00:00:00 +0800
topic: 桌面测试设计
series: practice
categories: [桌面]
tags: [自动化, Codex]
reference_repository: https://github.com/trycua/cua
permalink: /notes/visual-testing-with-skills/
---
> 这是原型设计，不代表已在目标桌面完成实机验收。

以「文件 → 另存为」为例，主代理负责定位目标窗口、通过桌面驱动截屏并发出输入；视觉子代理只对一张受限裁剪图判断菜单状态和控件位置，返回文字结论。把全分辨率截图留在测试机器，既有助于复盘，也避免图片反复挤进主会话。

定位和点击须绑定同一张截图及同一个驱动连接。在裁剪图上找到坐标后，要换算回驱动返回的原图坐标系；菜单弹层若不在窗口截图里，应在隔离测试桌面验证全屏捕获与桌面坐标路径。遇到歧义或过期截图就重新观察，不自动试点。

最后必须在唯一的输出路径验证文件存在且内容正确，而不只是确认保存对话框消失。菜单是否能点击和保存功能是否正确，适合分别作为用例。上线前还要实测驱动能否以所需方式落盘、目标合成器上的坐标是否准确，以及视觉子代理能否读到受限文件。

参考：[Cua Driver 的观察和输入约束](https://cua.ai/docs/cua-driver/guides/visual-regions#capture-parse-act-once-reobserve)
