# Day 13 学习笔记

日期：2026-12-15（第 2 阶段 · 优化记忆系统，处理边界情况）

## 今天学了什么

- 在编写智能体程序时重要规则：旁路功能不能拖垮主流程。常用方法：包一层try/except，坏了当空值处理。读取个人偏好操作时也是如此。
- 提示词之间的冲突优先级，提示词分为系统提示词，用户提示词。两者之间如果没有优先级，模型则会随机选择。如该示例程序中system prompt里应该明说："历史偏好仅供参考，对话里最新说的优先" 来明确优先级。
- 提示词中模糊情况：临时vs永久，比如模型分不清楚"我现在喜欢"和"今日临时用"，因此在工具定义描述时需要特别声明来约束。
- 
## 手敲了什么代码

- `memory/long_term.py`：对load_preferences函数坚持原则"旁路功能异常不能拖垮主流程"，将功能实现包一层try/except，对异常进行空值处理
- `config.py`：增加 system prompt与 user prompt的优先级 明确说明："历史记录，仅供参考；用户对话中的最新说法优先"
- `tools.py`：对工具定义时提示词 set_preference的 description 明确分清 临时vs 永久，让工具别乱存数据到个人偏好。提示词明确：“保存用户明确表达的长期偏好。不要保存临时的一次性说法”

## 遇到什么问题

- 对测试语法不了解：python -m pytest tests/ -v
- 

## 解决了什么问题

- 其中 -m 是 python的参数，不是 pytest 的。-m = --module 是 python 解释器参数，意思是把后面那个东西当作一个模块来运行，而不是当成一个脚本文件。python -m pytest = 运行 pytest这个模块。
- 命令中 -m 和 -v 属于两个不同的程序
- pytest 自己也有 -m 按标记筛选用例 ，pytest -m "slow" 等于 只跑被 @pytest.mark.slow 标记的用例. 

## 验证结果

你：我喜欢的语言是Java
2026-12-15 11:21:58,928 [INFO] 模型调用完成，本轮 838 tokens
2026-12-15 11:21:58,944 [INFO] 调用工具 set_preference, 参数 {"key": "language", "value": "Java"}
2026-12-15 11:21:58,946 [INFO] 工具 set_preference 返回: 成功：已记住偏好 language = Java
2026-12-15 11:21:59,894 [INFO] 模型调用完成，本轮 910 tokens
Agent: 已更新：偏好 language 从 TypeScript 改为 **Java**，以后默认用 Java 回答和写代码。

如果你想保留多种语言偏好（比如写脚本用 Python、写后端用 Java），告诉我，我可以再加一条更具体的记录。
累计消耗：1748 tokens
你：我喜欢的语言是什么
2026-12-15 11:22:06,640 [INFO] 上下文超限，截断 1 条最旧消息
2026-12-15 11:22:07,885 [INFO] 模型调用完成，本轮 1002 tokens
Agent: 你喜欢的语言是 **Java**（刚在上一轮更新过，之前的记录是 TypeScript，以你最新说的为准）。
累计消耗：2750 tokens
你：今天这个文件临时用Go写  
2026-12-15 11:22:38,181 [INFO] 上下文超限，截断 2 条最旧消息
2026-12-15 11:22:39,892 [INFO] 模型调用完成，本轮 1004 tokens
Agent: 明白，这是**临时一次性**的，我不会把它写进长期偏好——`language` 仍保留 **Java**。

关于「这个文件」：
- 你没指明具体路径，方便的话把文件路径发我，我按 Go 风格写。
- 如果是覆盖已有文件，我会先读一遍再改，改坏了可以用备份回滚。

需要我动手时，给我文件路径和要实现的功能就行。
累计消耗：3754 tokens

tests/test_memory.py::test_trim_keeps_system PASSED                                        [ 20%]
tests/test_memory.py::test_trim_truncates_to_window PASSED                                 [ 40%]
tests/test_memory.py::test_trim_noop_when_under_limit PASSED                               [ 60%]
tests/test_memory.py::test_long_term_roundtrip PASSED                                      [ 80%]
tests/test_memory.py::test_long_term_load_corrupted PASSED                                 [100%]

## 英文单词补充

- load 加载
- preferences 偏好
- exists 存在
- encoding 编码
- decode 解码
- system 系统
- prompt 提示
- description 描述
- monkey 猴子
- patch 补丁
- assert 断言

## 明天计划做什么

- Day 14：写第 2 周报告，准备验收