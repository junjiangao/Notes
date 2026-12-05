---
title: "WIM Parser：从二进制文件头读出 Windows 镜像清单"
description: "定位 WIM 内嵌 XML，比解包整个镜像更贴合镜像识别场景。"
date: 2026-12-05 12:00:15 +0800
topic: "Rust · WIM Parser"
series: rust
categories: [Rust]
tags: [Rust]
repository: https://github.com/junjiangao/wim-parser
permalink: /notes/rust-wim-parser-metadata/
---
## 架构：文件头 → XML 资源 → 镜像条目

库先读取 WIM 文件头，从资源描述找到 XML 的偏移和长度；再读取对应区域、解码 UTF-16LE，以 XML 事件提取多镜像条目、版本、架构与统计信息。公开 API 区分整个 WIM 的汇总与每个镜像索引的数据，不应将首个镜像的字段视为整个容器的属性。

## 开发笔记：识别压缩标记不等于通用解包

源码可从标志区分 XPRESS、LZX 等类型，但这个项目介绍的是元数据解析，不把它写成可以通用解包任意压缩资源或还原系统的工具。对于外部文件，应在上层限制样本体积与资源消耗。测试时可用少量合成样本覆盖多镜像、缺字段、截断和编码错误，不需要公开真实部署介质。

参考：[公开源码与 README（6ca1c94）](https://github.com/junjiangao/wim-parser/tree/6ca1c9411459629a25f58b2793d04e5375348d7c)
