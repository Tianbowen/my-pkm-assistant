# Day 11 学习笔记

日期：2026-12-14（第 2 阶段 · 实现长期记忆（用户偏好））

## 今天学了什么

- 长期记忆概念：当程序退出后，下次运行依旧输出给大模型的 system prompt。解决问题：当程序退出后，下次启动程序什么都忘记了。核心概念：长期记忆 = 磁盘持久化
- 长期记忆与短期记忆的存储方式与生命周期、作用范围不同。
- 实现长期记忆功能和设置\保存个人偏好。

## 手敲了什么代码

- `memory/long_term.py`：定义个人偏好操作，读取/保存个人偏好操作。
- `config.py`：通过读取个人偏好，将个人偏好添至到system_prompt中
- `tools.py`：添加 set_preference 工具(TOOLS 加描述 + 函数 + FUNCTIONS登记)，工具参数arg1:key, arg2: value。个人偏好存储是JSON数据结构


## 遇到什么问题

- python部分语法与函数参数不熟悉

## 解决了什么问题

- ensure_ascii=False 控制非 ASCII 字符怎么输出, 当值=True时，将所有非 ASCII 字符转义成\uxxxx形式。当值=False时，则原样输出
- indent=2 控制缩进，让json好看

## 验证结果

你：记住，我喜欢的语言是 Python
2026-12-14 11:05:27,814 [INFO] 模型调用完成，本轮 727 tokens
2026-12-14 11:05:27,865 [INFO] 调用工具 set_preference, 参数 {"key": "language", "value": "Python"}
2026-12-14 11:05:27,867 [INFO] 工具 set_preference 返回: 成功：已记住偏好 language = Python
2026-12-14 11:05:28,670 [INFO] 模型调用完成，本轮 778 tokens
Agent: 已经记下了：你偏好的编程语言是 **Python**。以后写示例、审查代码或生成脚本时，我都会默认使用 Python。
累计消耗：1505 tokens
你：quit
(.venv) PS D:\Work\OldBack\Personal\Github Repository\my-pkm-assistant> python -m src.pkm_assistant.cli
输入 quit 或按 Ctrl+C 退出
你：我喜欢的语言是什么？
2026-12-14 11:06:02,090 [INFO] 模型调用完成，本轮 692 tokens
Agent: 你偏好的语言是 **Python**。
累计消耗：692 tokens

## 英文单词补充

- long 长期
- term 术语
- ensure 确保，保证，担保
- indent 缩进
- preferences 偏好,喜好，爱好
- save 保存，节省，存储，拯救

## 明天计划做什么

- Day 12：测试记忆系统