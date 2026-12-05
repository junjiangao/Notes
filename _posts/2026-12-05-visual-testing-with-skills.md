---
title: "没有无障碍树，怎么验证「另存为」真的成功了"
description: "用截图识别菜单，再用文件内容验证保存；不把每一帧都塞给 Codex。"
date: 2026-12-05 00:00:00 +0800
topic: 桌面测试设计
series: practice
categories: [桌面]
tags: [自动化, Codex]
reference_repository: https://github.com/trycua/cua
permalink: /notes/visual-testing-with-skills/
---
在只能看截图的应用里，「另存为」对话框消失了，并不代表文件已经保存。这个用例应该用一个新输出路径，最后尝试打开产物并核对内容。截图负责决定下一步怎么操作，文件负责给出结果。

## 谁看图，谁点鼠标

一个可尝试的做法是把 Cua Driver 当作抓屏和输入层：主代理抓图，视觉子代理只看裁剪后的菜单或对话框，回传文字和坐标。主代理按同一驱动连接、同一张截图执行点击；截图过期就重新观察。这样不用把所有原图都塞进主会话，也不会让两个代理同时操作桌面。

## 菜单测试和保存测试要分开

要验证菜单就实际点菜单；只验证保存功能，且应用支持快捷键时，可以省掉菜单过程。如果窗口截图看不到弹出的菜单，再在隔离测试桌面上试全屏捕获与桌面坐标。这个做法仍是设计稿，窗口缩放、浮层捕获和输入坐标都还要在目标桌面实际跑通。

参考：[Cua Driver 的观察和输入约束](https://cua.ai/docs/cua-driver/guides/visual-regions#capture-parse-act-once-reobserve)
