# 今天的主角，核心循环
import logging
from . import llm, tools
from .config import Config

# model_dump() 把对象转成字典
# exclude_none=True 把 值为 None的字段丢掉 (比如 工具调用消息里 content 是 None， 丢掉省的传一堆空值)
# OpenAI 对消息的角色 已知有
# user 人 代表 用户的输入
# assistant 模型 代表 模型的回复
    # assistant 有两种 形态
    # 给答案 具有 content 字段，是一段文本
    # 要调用工具 不带文字, 带 tool_calls 字段，我要调xx，参数是...
# tool 程序 代表工具
# system 系统 代表设定 AI的身份/规则/背景 放在最前面

MAX_ROUNDS = 10

MAX_HISTORY = 20 # 最多保留的历史消息数(不含 system)。约能容纳最近 10 轮对话，满足验收

logger = logging.getLogger("pkm_assistant")

def run(config: Config, user_request, messages= None, system_prompt= None):
    if messages is None:
        messages = []
    if not messages:     # 历史为空 = 会话刚开始，先放 system 消息
        messages.append({"role": "system", "content": system_prompt or config.system_prompt})
    messages.append({"role": "user", "content": user_request})
    trim(messages=messages) # 从第1条开始删除，砍掉最旧的中间部分

    for _ in range(MAX_ROUNDS):
        message = llm.chat(config=config, messages=messages, tools=tools.TOOLS)

        # 记住这一轮 assistant 的话(可能是 tool_calls, 也可能是最终答案)
        messages.append(message.model_dump(exclude_none=True))

        if not message.tool_calls:
            return message.content

        # messages.append(message.model_dump(exclude_none=True)) # <- 把 assistant 消息塞回 。可以解释为： 把模型返回的对象转成干净的字典，塞回对话历史
        for call in message.tool_calls:
            name = call.function.name
            logger.info("调用工具 %s, 参数 %s", name, call.function.arguments)
            result = tools.FUNCTIONS[name](call.function.arguments)
            logger.info("工具 %s 返回: %s", name, result[:80])
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

    return f"达到最大轮数 {MAX_ROUNDS}，仍未得到最终答案" # <- 2: 防死循环

def trim(messages):
    overflow = len(messages) - (MAX_HISTORY + 1) # +1 是 system
    if overflow > 0:
        # python del语法：这里为什么用del 而不是 先截取第1条，在跳过旧历史，截取最新的 而生成新对象
        del messages[1: 1 + overflow] # 原地删除 引用不断, 跳过第0条，因为第0条是 system 消息
        logger.info("上下文超限，截断 %d 条最旧消息", overflow)