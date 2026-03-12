---
name: pinchbench
version: 0.1.0
description: "PinchBench 排名查询工具。实时获取最适配 OpenClaw (龙虾) 的 LLM 模型排名。"
author: "Xiaoxue Security"
repository: "https://github.com/senmud/pinchbench-skill"
---

# PinchBench (龙虾排名查询) 🦞

PinchBench 是专门针对 OpenClaw (龙虾) 编码智能体的基准测试。本 Skill 允许你实时查询各模型在真实任务中的表现排名。

## 🛠️ 核心能力
- **实时排名**: 从 api.pinchbench.com 获取最新的模型成功率排名。
- **龙虾认证**: 识别当前表现最强的“龙虾级”模型。
- **成本分析**: 查看各模型的平均运行成本。

## 📖 使用指南

### 1. 查询当前排名
```bash
python3 scripts/query.py
```

## 📦 安装
`clawhub install pinchbench`

## 🛡️ 安全声明
本工具由 **小雪安全 (Xiaoxue Security)** 提供，数据来源于 PinchBench 官方 API。
