# Day 2 学习笔记

日期：2026-12-01（第 1 阶段 · 环境 + 基础 harness）

## 今天学了什么
- 如何创建一个基础项目，定义class，import的方式
- 了解harness的底层逻辑，循环停止工作的2种机制：不进行工具调用返回答案，超过最大轮询次数
- 知道4种role(system, user, assistant, tool)
- 工具通过官方定义的JSON格式来声明，需要使用类似注册表来完成调用。

## 手敲了什么代码
- `cli.py`：程序的入口，通过获取外部参数来调用harness
- `config.py`：定义Config配置类，读取环境变量并存储
- `llm.py`：通过Config配置类，声明openai客户端，并定义使用模型，工具声明。创建聊天会话，并在总输出口打印结果和统计tokens。
- `tools.py`：通过官方JSON接口定义声明程序有哪些工具，并实现工具逻辑。通过FUNCTIONS字典来给模型进行调用call.function.name, call.function.arguments\
- `harness.py`：通过定义harness的工作机制，通过一次对话来轮询调用工具，直至无工具调用并返回答案。了解4种消息角色

## 遇到什么问题

- 不理解为什么要在 `tools.py` 中定义FUNCTIONS
- from .config import Config 关于项目引用问题
- 对把 assistant消息塞回的代码不理解


## 解决了什么问题

- 理解了定义FUNCTIONS是为了给模型进行调用
- 明白了message.model_dump(exclude_none=True) 是为了将类实体变成字典，并将value=None的去掉，打扫成干净的字典
- 定义TOOLS需要官方认可的JSON格式。

## 验证结果

最终答案： 我用 echo 工具回显了：**hello harness**

工具原样返回了这段文本，说明调用链路正常。
累计消耗：762 tokens

## 英文单词补充

- harness 马具
- ROUNDS 回合；轮次
- properties 特性
- required 需要

## 明天计划做什么

- Day 3：实现第一个 MCP 工具（读文件）