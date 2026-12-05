---
title: "不解包 Windows 安装镜像，怎么知道里面有哪些版本"
description: "从 WIM 文件头定位 XML，按镜像索引读取版本、架构和统计信息。"
date: 2026-12-05 12:00:15 +0800
topic: "Rust · WIM Parser"
series: rust
categories: [Rust]
tags: [Rust]
repository: https://github.com/junjiangao/wim-parser
permalink: /notes/rust-wim-parser-metadata/
---
一个 Windows 安装介质可以在同一个 WIM 里放多个镜像。想知道它包含哪些版本，没必要先把所有文件提取出来：WIM 内嵌的 XML 已经有一份镜像清单。

## 先定位 XML，再按索引读镜像

解析器先读文件头，从资源描述拿到 XML 的偏移和长度，然后读取该段、解码 UTF-16LE，并按 XML 事件提取每个镜像的名称、架构、版本与统计。看一个介质支持什么时，应该枚举索引；第一个镜像的属性不能代表整份 WIM。

## 能读压缩标记，不等于能够解包

库能识别 XPRESS、LZX 等标记，这不意味着它会解压任意资源，更不意味着能够还原整套系统。若要接收外部介质，调用侧应限制文件和读取预算。测试这条元数据路径时，小样本就足以覆盖多镜像、字段缺失、截断和错误编码。

参考：[公开源码与 README（6ca1c94）](https://github.com/junjiangao/wim-parser/tree/6ca1c9411459629a25f58b2793d04e5375348d7c)
