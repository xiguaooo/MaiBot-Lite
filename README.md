# MaiBot-Lite
MaiBot Lite is a lightweight, community-maintained fork of the original MaiBot, released under GNU General Public License v3.0. It retains all core messaging functionality while removing non-essential modules for better performance and cleaner code.
# MaiBot Lite — 三版精简合集

基于 [MaiBot (麦麦)](https://github.com/Mai-with-u/MaiBot) 的三个精简版本，在保留核心功能的前提下大幅缩减体积。

## 📦 版本一览

| 版本 | 原始体积 | 精简后 | 精简率 | 定位 |
|---|---|---|---|---|
| **0.7.0-alpha** | 3.3 MB | 1.8 MB | **-45%** | 最小可用，适合快速原型 |
| **0.11.3-beta** | 5.3 MB | 2.3 MB | **-57%** | 功能均衡，表达学习 + 插件系统 |
| **0.12.2** | 12 MB | 3.6 MB | **-70%** | 最全稳定版，记忆 + MCP + WebUI API |

> 体积为源码体积，不含 `.git`。依赖另需安装（见下方说明）。

---

## 0.7.0-alpha — 最小可用版

**日期：** 2025-06-01

### 保留模块

| 模块 | 说明 |
|---|---|
| `src/chat` | 聊天核心（记忆、表情、知识库、消息接收） |
| `src/common` | 公共模块（数据库、消息、日志） |
| `src/config` | 配置系统 |
| `src/individuality` | 个性系统（人格、身份） |
| `src/llm_models` | LLM 模型调用层 |
| `src/manager` | 管理器 |
| `src/person_info` | 人物信息管理 |
| `src/plugins` | 插件系统 |
| `src/tools` | 工具系统 |
| `template` | 配置模板 |

### 保留依赖

```
openai, aiohttp, numpy, pydantic, fastapi, uvicorn,
jieba, pillow, pypinyin, colorama, peewee, tqdm,
requests, rich, json-repair, python-dotenv, tomlkit
```

### 移除内容

- `depends-data/` — 角色图片、字频表、视频截图
- `src/experimental/` — PFC 对话实验模块
- `src/api/` — GraphQL API 层
- `scripts/` — 辅助脚本
- `docs/`, `tests/`, `changelogs/`, `.github/`
- 17 个依赖：playwright, faiss-cpu, pandas, scipy, matplotlib, pyarrow, Babel, python-igraph, networkx, customtkinter, pymongo, strawberry-graphql, quick-algo, psutil, cryptography, APScheduler, loguru

### 特点

- 使用 **peewee** ORM
- 旧版 `Hippocampus` 记忆系统
- 无 WebUI，纯 API 模式
- 结构最简单，9 个 src 子目录

---

## 0.11.3-beta — 功能均衡版

**日期：** 2025-11-19

### 保留模块

| 模块 | 说明 |
|---|---|
| `src/chat` | 聊天核心（回复器、表情、知识库、消息） |
| `src/common` | 公共模块（数据库、数据模型、消息） |
| `src/config` | 配置系统 |
| `src/express` | 表达方式系统（学习、选择、工具） |
| `src/llm_models` | LLM 模型层（多 provider） |
| `src/manager` | 管理器 |
| `src/memory_system` | 记忆系统（检索、工具、存储） |
| `src/person_info` | 人物信息管理 |
| `src/plugins` | 内置插件 |
| `src/plugin_system` | 插件框架（API、基类、核心、工具） |
| `plugins` | 外部插件目录 |
| `template` | 配置模板 |

### 保留依赖

```
openai, google-genai, aiohttp, numpy, pydantic, fastapi, uvicorn,
jieba, pillow, pypinyin, colorama, structlog, msgpack, json-repair,
peewee, rich, maim-message
```

### 移除内容

- `webui/` — WebUI 前端构建产物（1.3 MB）
- `src/webui/` — WebUI 后端路由
- `depends-data/` — 资源文件
- `src/jargon/` — 黑话挖掘系统
- `src/mood/` — 情绪系统
- `scripts/`, `docs/`, `log_viewer/`, `changelogs/`, `.github/`
- 10 个依赖：playwright, faiss-cpu, pandas, scipy, matplotlib, pyarrow, Babel, quick-algo, zstandard, aiohttp-cors

### 特点

- 使用 **peewee** ORM
- 旧版 `memory_system` 记忆系统
- 保留 `express/` 表达方式学习
- 保留 `plugin_system` 完整插件框架
- 比 0.7.0 多了表达方式、插件框架、更好的 LLM 支持

---

## 0.12.2 — 最全稳定版

**日期：** 2026-01-11

### 保留模块

| 模块 | 说明 |
|---|---|
| `src/chat` | 聊天核心（回复器、表情、知识库、消息、统计） |
| `src/common` | 公共模块 |
| `src/config` | 配置系统 |
| `src/llm_models` | LLM 模型层 |
| `src/manager` | 管理器 |
| `src/memory_system` | 记忆系统（含检索工具） |
| `src/person_info` | 人物信息 |
| `src/plugins` | 内置插件 |
| `src/plugin_system` | 插件框架 |
| `src/webui` | WebUI 后端 API（精简版） |
| `plugins` | 外部插件（含 MCP 桥接插件） |
| `template` | 配置模板 |

### 保留依赖

```
openai, google-genai, aiohttp, numpy, pydantic, fastapi, uvicorn,
jieba, pillow, pypinyin, colorama, structlog, msgpack, json-repair,
peewee, python-multipart, maim-message
```

### 移除内容

- `webui/` — WebUI 前端（4 MB，含 codemirror/markdown/charts/reactflow）
- `depends-data/` — 资源文件（2 MB）
- `src/bw_learner/` — 表达方式自动学习/反思系统
- `src/dream/` — 做梦功能
- `scripts/`, `log_viewer/`, `changelogs/`, `.github/`, `uv.lock`
- 11 个依赖：playwright, faiss-cpu, pandas, scipy, matplotlib, pyarrow, Babel, quick-algo, zstandard, aiohttp-cors, ruff

### 特点

- 使用 **peewee** ORM（兼容 SQLAlchemy 迁移）
- 保留 `memory_system` + 检索工具
- 保留 `src/webui` 后端 API（无前端 dist）
- 保留 MCP 桥接插件
- 功能最完整的稳定版

---

## 🔧 适配说明

每个版本已做以下适配，确保精简后可正常运行：

1. **移除断裂 import** — 删除模块的引用已注释或移除
2. **清理依赖文件** — `requirements.txt` 和 `pyproject.toml` 已同步精简
3. **保留核心入口** — `bot.py`、配置系统、核心服务链路完整

### 后续可能需要的适配

- 被移除模块中**被调用的功能**（如 mood_manager 的调用点）已注释，运行时会跳过
- 如果需要恢复某个被删功能，从原版 MaiBot 对应版本 copy 回来即可
- `pandas`/`faiss` 被移除后，`knowledge` 模块中的相关逻辑需要用纯 Python/numpy 重写

---

## 📐 体积对比

```
原始 MaiBot 各版本：
  0.7.0-alpha   3.3 MB  ████████████████
  0.11.3-beta   5.3 MB  ██████████████████████████
  0.12.2       12.0 MB  ████████████████████████████████████████████████████████████
  1.0.0-pre.17 17.0 MB  ██████████████████████████████████████████████████████████████████████████████

精简后：
  0.7.0-alpha   1.8 MB  █████████
  0.11.3-beta   2.3 MB  ███████████
  0.12.2         3.6 MB  ██████████████████
```

---

## 📁 文件列表

```
MaiBot-lite-all.zip          (1.7 MB)  ← 三合一压缩包
├── MaiBot-lite-0.7.0-alpha.tar.gz   (320 KB)
├── MaiBot-lite-0.11.3-beta.tar.gz   (398 KB)
└── MaiBot-lite-0.12.2.tar.gz        (673 KB)
```

---

## 🚀 使用方式

```bash
# 解压全部
unzip MaiBot-lite-all.zip

# 选择一个版本
cd MaiBot-versions/0.12.2

# 安装依赖
pip install -r requirements.txt

# 配置
cp template/.env.template .env
# 编辑 .env 填入 API Key 等配置

# 启动
python bot.py
```

---

## 📝 许可证

遵循原版 [MaiBot 许可证](https://github.com/Mai-with-u/MaiBot/blob/main/LICENSE)。
