---
title: "DSH 消息通道：会话换新，待发回复继续保留"
description: "闲置会话何时换新，待发终稿为什么单独记账。"
date: 2026-12-12 10:00:00 +0800
topic: "DSH 助手"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /notes/dsh-im-session-rotation-and-delivery/
project: /projects/dsh-ai-assistant/
---

隔了一个晚上再问助手问题，通常不必带上昨天整段对话。但上一轮的终稿如果还没送达，也不能为了清出新会话就删掉。会话上下文、待发回复和长期记忆，在 DSH 里各有自己的保留规则。

## 换的是上下文，不是聊天入口

Telegram 和企业微信默认闲置 6 小时，收到下一条普通消息时才开启新会话。每个机器人账号、聊天和话题独立算时间。运行中、排队、等待确认或终稿还在处理时不会切换；旧对话仍能用 `/sessions` 查看、用 `/resume` 接回。普通消息、首次 `/task start` 和需要新建会话的 `/model` 也统一使用同一套预设和工作区规则。[闲置换会话](https://github.com/junjiangao/dsh-ai-assistant/commit/35331b4ac38e7df6b1054882f2ba4efedf67bc90) · [首次会话配置](https://github.com/junjiangao/dsh-ai-assistant/commit/2fe1d1abfd5de609002e8ce1f9a45041537b1e55)

## 终稿单独结算

投递账本只限制已结算的历史条数，持续进消息不会挤掉还没结算的终稿。平台是否收到无法确认时，助手不会直接重发，因为上一份可能已经送达。正常回答仍可流式显示；思考和工具活动由通道另行处理，不混进正文。只支持文字的入口在提示有文件时，显示文件名，不附宿主路径。[投递账本](https://github.com/junjiangao/dsh-ai-assistant/commit/e3b9f5b52e25535e7c35a5c3f20d39c4000729d1) · [正文分流](https://github.com/junjiangao/dsh-ai-assistant/commit/b256107982776714ad07793db3324d963b3af73f) · [文件提示](https://github.com/junjiangao/dsh-ai-assistant/commit/5020cd9f2c9e3030419e9f4fde35b9f38d49f2ad)

## 新入口和长期记忆都可以按需开

主线新增了可选的 Discord 文字入口。授权用户可私信机器人；服务器内还要在获准的频道或线程直接 @ 机器人。它复用会话和投递逻辑，不提供语音、附件上传、停机消息回补或平台原生斜杠菜单。[Discord 接入说明](https://github.com/junjiangao/dsh-ai-assistant/blob/d541d95c4bc67a80c2f7e3611ce22a6457d984c1/docs/notes/discord-channel.md)

换会话也不等于放弃之前确认的项目约定。本地 Markdown 记忆仍是默认方案。启用 Hindsight 后，可以在相同工作区或聊天角色范围内保存、查找单条事实，不搬运整段聊天。自动召回另有开关，打开后会把新消息里的文字片段用作查询；如果这些文字不应发给记忆服务，就保持关闭。[Hindsight 配置说明](https://github.com/junjiangao/dsh-ai-assistant/blob/d541d95c4bc67a80c2f7e3611ce22a6457d984c1/docs/notes/hindsight-memory.md)

这些改动已合入主线，Discord 与 Hindsight 的验证使用了模拟服务，未做真实服务联调。[v2026.12.07.1](https://github.com/junjiangao/dsh-ai-assistant/releases/tag/v2026.12.07.1) 不包含这批改动。
