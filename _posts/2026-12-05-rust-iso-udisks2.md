---
title: "Rust 系统工具：一次 ISO 挂载涉及哪些系统状态"
description: "用 UDisks2 管理循环设备，区分挂载成功、挂载点核对与卸载清理。"
date: 2026-12-05 12:00:14 +0800
topic: "Rust 系统工具"
series: rust
categories: [Rust]
tags: [Rust]
repository: https://github.com/junjiangao/rust-system-tools
permalink: /notes/rust-iso-udisks2/
---
## 架构：Rust 负责协调，UDisks2 负责系统动作

命令行和图形界面共用挂载模块。程序打开镜像，交给 UDisks2 的 D-Bus 接口建立循环设备，然后挂载文件系统，并读取挂载点属性作二次检查。正常卸载路径先卸载文件系统，再删除循环设备。工具面向 Linux，能否执行取决于本机服务和权限。

## 开发笔记：失败不是单一状态

镜像打不开、循环设备建立失败、系统拒绝挂载，以及挂载后属性检查失败，应分别诊断。尤其要注意：创建循环设备和挂载是两步，后一步失败时不能推断前一步没有发生。当前正常路径具备清理步骤；失败路径的完整回收仍值得单独验收。

建议用合成 ISO 依次验证挂载点可读、重复操作、权限拒绝和卸载后的设备状态，不把命令退出或 GUI 提示当成唯一证据。

参考：[公开源码与 README（e4640fe）](https://github.com/junjiangao/rust-system-tools/tree/e4640fe85f5207059dbeb7fabb79d49fda2654cf)
