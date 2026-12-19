---
title: "DSH 助手怎样把运行时纳入升级事务"
description: "把助手、DSH 运行时和 Profile 一起准备，在维护窗口切换。"
date: 2026-12-19 10:00:00 +0800
topic: "Rust 工程"
series: rust
categories: [Rust 工程]
tags: [Rust 工程]
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /notes/dsh-private-runtime-generations/
project: /projects/dsh-ai-assistant/
---

终端能运行 `dsh`，不代表后台服务用的是同一套安装。桌面发行包、全局命令和 systemd 用户服务可以各走各的入口。只对照版本字符串，也看不出某个 Profile 实际装了哪些插件。

## 按组合部署，不覆盖全局安装

助手现在可以用受管的私有 DSH 安装树。一次部署绑定三样东西：固定的助手制品、精确版本的官方 DSH、验证过的 Profile。启动和诊断读同一份活动代记录；如果选中的运行时缺失或不匹配，就报错，不从 PATH 换一个。桌面版或全局 DSH 因此可以独立维护。

## 在线准备，离线切换

服务运行时先下载、装配并预检候选；正式切换才停旧服务、替换 Profile、检查新进程。活动指针 `active.json` 的原子替换是提交点，不意味着整个目录切换都具有原子性。切换被打断时，恢复流程按事务阶段继续，避免把已经完成的步骤重做一遍。能启动旧二进制也不等于能安全降版：还要确认新版写入的数据能被旧版读取，不能为了回滚覆盖新产生的会话或重发状态不明的消息。

[实现提交](https://github.com/junjiangao/dsh-ai-assistant/commit/59454937f4cb331905e3e5bf9415d112bd0c4c19)已在主线。项目的[设计和验收记录](https://github.com/junjiangao/dsh-ai-assistant/blob/59454937f4cb331905e3e5bf9415d112bd0c4c19/docs/design/private-dsh-runtime.md)记载了离线回归以及一次本机 RC2 → 私有 RC4 切换：运行心跳匹配、两个已启用的通道在线；真实收发和模型请求未作为这次验收的一部分。这个路径是短暂停机维护，不是跨版本无损交接，也不在 12 月 14 日的公开发行包里。
