# Day 1 学习笔记

日期：2026-11-30（第 1 阶段 · 环境 + 基础 harness）

## 今天学了什么
- 技术栈选型：Python 3.14 + OpenAI-compatible API + 千问 Token Plan
- 定义api_key和base_url来创建client实例，它用来调用哪个模型，发什么消息。
- OpenAI SDK 的最小调用：`client.chat.completions.create(model, messages)` → 返回 `content` 和 `usage`
- 用环境变量配 `LLM_API_KEY` / `LLM_BASE_URL` / `LLM_MODEL`，key 不写进代码，在终端中设置环境变量只在当前窗口有效，cmd和powershell设置环境变量方式不一样

## 手敲了什么代码
- `hello.py`：获取环境变量，声明客户端实例，通过客户端请求到大模型供应商，发送信息并接收返回消息

## 遇到什么问题
- 千问 Token Plan 的兼容接口地址和普通 DashScope 不同，最初 base_url 填错
- 使用官方地址 `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1`，但我本机无法访问

## 解决了什么问题
- 换成 `https://token-plan.cn-beijing.maas.aliyuncs.com/compatible-mode/v1`，跑通

## 验证结果
- 输出：`我是由深度求索开发的AI助手…`，本次消耗 tokens: 132

## 英文单词补充

- activate 激活
- echo 回显/打印
- environ 环境 environment 的缩写
- chat 聊天
- completions 生成
- choices 选项/候选 模型返回的候选结果列表
- content 内容
- usage 用量
- total_tokens 总token数


## 明天计划做什么
- Day 2：搭 `src/pkm_assistant/` 包结构，手敲 harness 核心循环（模型 ↔ 工具往返）
