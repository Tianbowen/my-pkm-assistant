# 多了 tools 参数
import logging
from openai import OpenAI
from .config import Config

# config 作为方法参数，但是没有代码提示，所以显性引入Config
# tools 的默认值是 None, None 是 不可变单例
# choices[0] 是因为 client.chat.completions.create()返回的 ChatCompletion对象，结构大概
# ChatCompletion(
#     id="chatcmpl-xxx",
#     model="gpt-4o",
#     choices=[
#         Choice(
#             index=0,
#             message=ChatCompletionMessage(
#                 role="assistant",
#                 content="你好！",
#                 tool_calls=None,
#             ),
#             finish_reason="stop",
#         )
#     ],
#     usage=Usage(prompt_tokens=10, completion_tokens=5, total_tokens=15),
# )

# kwargs 是 约定俗成 (keyword arguments 的缩写) 
# **kwargs 是反向用法：把 dict 解包成关键字参数
# {"a": 123, "b": "456"} => add(a="123", b="456")


def chat(config: Config, messages, tools=None):
    client = OpenAI(api_key=config.api_key, base_url=config.base_url)
    kwargs = {"model": config.model, "messages": messages}
    if tools:
        kwargs["tools"] = tools # 相比纯聊天，多了 tools 参数
    resp = client.chat.completions.create(**kwargs)
    config.total_tokens += resp.usage.total_tokens # <- 成本累计
    logging.getLogger("pkm_assistant").info("模型调用完成，本轮 %s tokens", resp.usage.total_tokens)
    return resp.choices[0].message