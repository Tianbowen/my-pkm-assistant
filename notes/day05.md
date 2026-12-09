# Day 5 学习笔记

日期：2026-12-07（实现基础日志和追踪）

## 今天学了什么

- 如何创建一个日志记录器，logging是python标准库，自带写入控制台和文件。其中核心点有：防止重复添加记录器
- 学习到Path库来自 pathlib，并且Path自带创建文件夹函数mkdir, mkdir方法参数(exist_ok=True) 如果文件夹已经存在，不报错，属于旁路功能，不可以影响主程序。StreamHandler是控制台输出，FileHandler是文本文件输出。
- 学习到 如果仅在运行代码时如何导入包, import并非仅在文件头部添加。from . 代表从当前包（相对导入）

## 手敲了什么代码

- `tracing.py`：日志追踪配置类，防止重复添加记录器，需做校验判断，StreamHandler代表输出控制台，FileHandler代表输出文件，支持不同日志等级。
- `harness.py` `llm.py`：新增Logger记录使用方法先定义变量，在调用其方法debug,info等。
- `cli.py`：新增harness的日志追踪，在main函数中引用模块，告诉我导入可以在任意地方，而非一定是文件顶部。

## 遇到什么问题

- 对于日志记录的format的格式占位符不清楚明白什么作用，常用重要的有哪些。

## 解决了什么问题

- 理解了格式占位符,%s字符串(最通用), %d十进制整数，%f浮点数,%%百分号

## 验证结果

- 输出日志文件logs\agent.log

2026-12-07 15:56:22,426 [INFO] 模型调用完成，本轮 547 tokens
2026-12-07 15:56:22,430 [INFO] 调用工具 read_file, 参数 {"path": "README.md"}
2026-12-07 15:56:22,430 [INFO] 工具 read_file 返回: # my-pkm-assistant（个人知识工作助手）

> 一个边学边做的 AI Agent 学习项目：用 31 天手搓一个能「读代码库 → 审查 PR →
2026-12-07 15:56:23,860 [INFO] 模型调用完成，本轮 1758 tokens

## 英文单词补充

- tracing 追踪，跟踪
- logger 记录器
- handlers 处理器
- Stream 流
- Formatter 格式化程序
- fmt 是 format的缩写
- console 控制台
- exist 存在
- encoding 编码

## 明天计划做什么

- Day 6：实现回滚能力，测试完整流程