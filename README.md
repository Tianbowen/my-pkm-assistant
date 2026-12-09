# my-pkm-assistant（个人知识工作助手）

> 一个边学边做的 AI Agent 学习项目：用 31 天手搓一个能「读代码库 → 审查 PR → 给出审查意见」的 Agent。
>
> 学习大纲：[AI编程导师指南补充-31天加速版.md](./AI编程导师指南补充-31天加速版.md) · 技术方案：[docs/技术方案.md](./docs/技术方案.md) · 进度：[TODO.md](./TODO.md)

当前版本：**1.0.1**

## 项目是什么

这不是一个「用现成框架拼出来的 demo」，而是一个从零手写核心循环（harness）、MCP 工具、记忆系统、Skill 和评测系统的学习项目。最终产出一个可复用的、能审查 PR 的命令行 Agent。

## 要掌握的核心知识点

| 模块 | 知识点 | 对应阶段 |
|---|---|---|
| harness | Agent 核心循环、工具调用 | 第 1 阶段（Day 1-7） |
| MCP 工具 | 工具注册、调用、读写文件 | 第 1 阶段 |
| 记忆 | 短期记忆、长期记忆、上下文窗口 | 第 2 阶段（Day 8-14） |
| Skill | 输入/输出规范、工具编排 | 第 3 阶段（Day 15-21） |
| 评测 | 评测集、通过率、失败分析 | 第 3 阶段 |
| 整合 | 权限、日志、演示 | 第 4 阶段（Day 22-31） |

## 技术栈

- **语言**：Python 3.11+
- **模型访问**：OpenAI-compatible API（`openai` SDK，`base_url` 可配），千问 Token Plan（实测可跑 DeepSeek）
- **MCP**：手写工具（name/description/inputSchema）+ 函数调用；后续用官方 `mcp` SDK 暴露
- **存储**：JSON 文件（`data/`）
- **测试/评测**：`pytest` + 手写评测 runner
- **CLI**：标准库 `argparse`

详见 [docs/技术方案.md](./docs/技术方案.md)。

## 目录结构

```
my-pkm-assistant/
├── README.md               # 本文件
├── TODO.md                 # 31 天待办 + 进度追踪
├── AI编程导师指南补充-31天加速版.md   # 学习大纲
├── docs/
│   └── 技术方案.md          # 架构与选型
├── src/pkm_assistant/      # 源码（按天逐步实现）
│   ├── cli.py              # 入口
│   ├── config.py           # 配置（模型、API key、成本）
│   ├── llm.py              # LLM 调用封装
│   ├── harness.py          # Agent 核心循环
│   ├── tools/              # MCP 工具
│   ├── memory/             # 记忆系统
│   ├── context.py          # 上下文管理
│   ├── skills/             # Skill
│   ├── eval/               # 评测
│   ├── tracing.py          # 日志/追踪
│   └── permissions.py      # 权限控制
├── tests/
├── notes/                  # 每日学习笔记（day01.md …）
├── data/                   # 记忆/偏好持久化
└── logs/                   # 执行日志
```

## 快速开始（Day 1）

```bash
# 1. 创建虚拟环境
python -m venv .venv
.venv\Scripts\activate        # Windows（Linux/macOS: source .venv/bin/activate）

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置 API key（环境变量，千问 Token Plan）
set LLM_API_KEY=你的TokenPlan-key   # PowerShell: $env:LLM_API_KEY="你的key"
set LLM_BASE_URL=https://token-plan.cn-beijing.maas.aliyuncs.com/compatible-mode/v1
set LLM_MODEL=deepseek-chat        # 已验证：Token Plan 端点可跑 DeepSeek
```

跑通第一个示例（调用一次模型）后，即完成 Day 1 的验收。

## 进度一览

- **第 1 阶段**（Day 1-7）环境 + 基础 harness —— 🟨 进行中（今天 Day 1）
- 第 2 阶段（Day 8-14）记忆 + 上下文 —— ⬜
- 第 3 阶段（Day 15-21）1 个 Skill + 评测 —— ⬜
- 第 4 阶段（Day 22-31）整合 + 演示 —— ⬜

完整逐日清单见 [TODO.md](./TODO.md)。

## 最终验收（Day 31）

- [ ] 能完成一个完整任务：「读代码库，审查一个 PR，给出审查意见」
- [ ] 能回答 3 个问题：做了什么、花了多少钱、在哪失败
- [ ] 有一个可演示的视频或文档