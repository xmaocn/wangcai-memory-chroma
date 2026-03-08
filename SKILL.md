---
name: wangcai-memory-chroma
description: 基于 Chroma 向量数据库的记忆系统，支持短期记忆和长期记忆的语义搜索
version: "1.0.0"
author: bill hu
type: skill
tags: [memory, chromadb, vector, storage, learning]
homepage: https://github.com/billhu-ai/wangcai-memory-chroma
license: MIT
---

# WangCai Memory Chroma

基于 Chroma 向量数据库的记忆系统，为 AI 助手提供语义记忆存储和检索能力。

## 功能特性

- 📚 **短期记忆** - 存储每日对话上下文
- 🧠 **长期记忆** - 存储重要信息和偏好
- 🔍 **语义搜索** - 支持自然语言查询记忆
- 💾 **持久化存储** - 数据保存在本地

## 安装

```bash
pip install chromadb
```

## 使用方法

```python
from memory_store import MemoryStore

store = MemoryStore()

# 添加短期记忆
store.add_short("今天主人问我DNS设置", {"type": "conversation"})

# 添加长期记忆
store.add_long("主人叫 Bill Hu", {"type": "identity"})

# 搜索记忆
results = store.search_long("主人是谁")
```

## 文件结构

```
wangcai-memory-chroma/
├── SKILL.md
├── skill.yaml
├── memory_store.py      # 核心记忆库
└── requirements.txt
```

## 配置

| 参数 | 默认值 | 说明 |
|------|--------|------|
| CHROMA_PATH | ./memory/chroma | Chroma 数据目录 |

## 依赖

- chromadb >= 0.4.0
- Python >= 3.8

## License

MIT License
