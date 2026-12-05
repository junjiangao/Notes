---
title: "RDP 突然断开，Windows 服务端能告诉你什么"
description: "把主机能确认的事件、可能相关的线索和仍未知的原因分开。"
date: 2026-12-05 00:00:00 +0800
topic: RDP Monitor
series: rust
categories: [运维]
tags: [RDP, Windows]
repository: https://github.com/junjiangao/rdp_monitor
permalink: /notes/rdp-disconnect-evidence/
project: /projects/rdp-monitor/
---
客户端弹出「连接已断开」时，我会先查服务端时间线：什么时候观察到断开，有没有 Windows 原因码，同一会话是否随后注销。这几条往往比客户端上的统一报错更有用。

## 过滤事件可以解释拦截，未必能解释这次断开

Windows 过滤平台的记录可以证明某次连接或报文在本机被拦，但不一定与正在调查的 RDP 会话对应。尤其是多个客户端共用网关时，时间接近、地址相同仍不够。能找到同一会话的原因码就引用它；只能找到邻近过滤事件就列为线索。找不到证据时，原因应该留空，而不是猜防火墙或客户端。

## 何时该去查另一边

如果服务端只看到断开，没有注销、相关原因码或足够的本机网络证据，就改查客户端、网关或网络设备。RDP Monitor 写的是会话事件，不是会话里的画面；它能缩小排查范围，不能看到网络每一跳发生了什么。

参考：[公开项目的日志字段与限制](https://github.com/junjiangao/rdp_monitor/blob/0396f548c23601049c9c365b732f1c3e1a077218/README.md#断连排查)
