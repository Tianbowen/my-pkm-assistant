# 今天的新东西：工具的JSON描述 + 实现
import json

# 根据整个代码判断，声明一个工具 echo 是一个 方法，参数是text，然后返回text， 用全局变量 FUNCTIONS 来声明 工具列表

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "echo",
            "description": "把传入的 text 原样返回，用来验证工具调用链路",
            "parameters": {
                "type": "object",
                "properties": {"text": {"type": "string", "description": "要回显的文字"}},
                "required": ["text"],
            },
        },
    }
]

def echo(arguments_json):
    return json.loads(arguments_json)["text"]

FUNCTIONS = {"echo": echo}