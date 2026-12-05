---
title: "在 Linux 上挂载一个 ISO，Rust 工具做了哪几步"
description: "通过 UDisks2 建立循环设备、挂载文件系统并核对挂载点。"
date: 2026-12-05 12:00:14 +0800
topic: "Rust 系统工具"
series: rust
categories: [Rust]
tags: [Rust]
repository: https://github.com/junjiangao/rust-system-tools
permalink: /notes/rust-iso-udisks2/
---
命令行和 GUI 看起来完全不同，但它们不需要各写一套 ISO 挂载。两边都交给同一个 Rust 模块，真正修改系统状态的是 UDisks2。

## 挂载分成两个系统动作

Rust 打开镜像文件，把文件描述符通过 D-Bus 交给 UDisks2 创建循环设备，再挂载这个设备的文件系统。挂载之后，工具读取挂载点属性做核对。正常卸载按相反顺序走：先卸载文件系统，再删除循环设备。

## 为什么「挂载失败」还得确认设备状态

如果前一步已经创建了循环设备，后一步被权限拒绝，失败不代表什么都没发生。排查时要分清是打不开 ISO、无法建立设备、挂载失败，还是挂载点检查没通过。尤其不能因为命令报错，就假定设备一定已清理；完整的失败回收，是与正常卸载不同的测试。

参考：[公开源码与 README（e4640fe）](https://github.com/junjiangao/rust-system-tools/tree/e4640fe85f5207059dbeb7fabb79d49fda2654cf)
