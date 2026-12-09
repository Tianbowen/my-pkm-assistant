# Day 8 学习笔记

## 今天学了什么

- 短期记忆也就是对话历史，要Agent在一次会话里，多轮说的内容，下一轮还记得。核心表现是通过列表把每次对话新造变成跨轮保留
- python基本编程知识 messages是列表，Python传的是引用。
- 最终答案被harness调用工具的assistant消息塞回messages，最终答案直接return就丢了，下一轮模型根本不知道它上轮回答过什么，所以要改成每一轮assistant的话都塞回
- 如果要实现一问一答，需要程序长时间运行，使用while True即可，通过input函数用来接收用户输入，对用户输入内容进行空格和特殊命令判定。

## 手敲了什么代码

- `harness.py`：将messages每次新建改为messages每次追加。
- `cli.py`：实现一问一答机制，添加退出命令操作

## 遇到什么问题

- 第一次编写运行没有记住 "我最喜欢的水果是苹果" "我最喜欢的水果是什么" 

## 解决了什么问题

- messages: None 应该改为 messages=None, 前者是告知变量类型。后者是将messages赋默认值 None
- harness.run函数内messages没有使用append而是使用=重新赋值

## 明天计划做什么

- Day 9：实现上下文管理（系统提示词）

## 英文单词

- None 无
- append 追加
- quit 退出
- input 输入
- EOFError EOF错误
- Keyboard Interrupt 键盘中断
- exit 出口，退出
- break 打断
- continue 继续
- answer 回答