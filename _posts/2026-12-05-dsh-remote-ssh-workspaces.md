---
title: "DSH Remote SSH：远程窗口与混合工作区的执行边界"
description: "远程入口的关键不是再添加一个 SSH 工具，而是正确路由文件和进程。"
date: 2026-12-05 12:00:13 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-plugin-remote-ssh
permalink: /notes/dsh-remote-ssh-workspaces/
project: /projects/dsh-ai-assistant/
---
## 两种入口，两种隔离方式

独立远程窗口使用专用 Profile 和隔离的数据目录，远程工作区默认由官方 SSH provider 提供文件、进程和沙箱能力。同窗口混合模式则把远程目录登记为工作区：路由器按工作区选择执行后端，本地项目继续走本地。插件负责主机管理与窗口编排，不注册另一个重复的模型工具去执行 SSH。

## 开发笔记：不能只验证终端是远端的

如果终端、目录读取和沙箱按不同规则判断位置，用户就可能看到远端输出却编辑本机文件。比较两种模式时，应在测试主机和本地创建名字相同、内容不同的样例，在每个工作区分别核对列目录、读取和执行的位置，并确认停止远程窗口不影响本地窗口。

主机来源也要区分：导入的 SSH 配置只读，托管条目可编辑。远端 helper 缺失或版本不符时先检查并请求确认，不把安装副作用藏在「打开窗口」动作里。这里不记录任何实际主机、账号或连接日志。

参考：[公开源码与 README（d46d47c）](https://github.com/junjiangao/dsh-plugin-remote-ssh/tree/d46d47cd4b995442120b1a2820856cd0a4f7b4a2)
