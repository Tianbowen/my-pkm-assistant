# 今天的新东西：工具的JSON描述 + 实现
import json
# Day 6 备份回滚能力
import shutil # shutil 是 Python 标准库，全称是 shell utilities(shell 工具), 提供文件和目录的高级操作，无需额外安装
from pathlib import Path
# Day 11 长期记忆
from .memory import long_term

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
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "读取指定路径的文件内容并返回。文件不存在或不可读时返回错误信息。",
            "parameters": {
                "type": "object",
                "properties": {"path": {"type": "string", "description": "要读取的文件路径"}},
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "把 content 写入指定路径的文件（会覆盖原内容）。",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "要写入的文件路径"},
                    "content": {"type": "string", "description": "要写入文件的完整内容"},
                },
                "required": ["path", "content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "rollback",
            "description": "把指定文件回滚到最近一次写入前的备份状态（若存在.bak备份）。",
            "parameters": {
                "type": "object",
                "properties": {"path": {"type": "string", "description": "要回滚的文件路径"}},
                "required": ["path"],
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "set_preference",
            # "description": "保存一条用户偏好到长期记忆，跨会话保留。",
            "description": "保存用户明确表达的长期偏好（如常用编程语言）。不要保存临时的一次性说法。",
            "parameters": {
                "type": "object",
                "properties": {
                    "key": {"type": "string", "description": "偏好名称，如 language"},
                    "value": {"type": "string", "description": "偏好值，如 Python"},
                },
                "required": ["key", "value"],
            },
        },
    },
]

def echo(arguments_json):
    return json.loads(arguments_json)["text"]

# 实现 read_file函数，不能因为tool的调用报错导致整个程序崩溃，所以必须进行捕获异常处理，同时 要返回错误信息提供给大模型进行参考是否返回答案或者继续调用工具。
def read_file(arguments_json):
    args = json.loads(arguments_json)
    path = args["path"]
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"错误：文件不存在：{path}"
    except IsADirectoryError:
        return f"错误：{path}是目录，不是文件"
    except PermissionError:
        return f"错误：没有权限读取:{path}"
    except Exception as e:
        return f"错误：读取失败：{e}"

# 实现 write_file函数，不能因为tool的调用报错导致整个程序崩溃，所以必须进行捕获异常处理，同时 要返回错误信息提供给大模型进行参考下一步是返回答案还是继续调用工具。
# 回滚备份能力
def write_file(arguments_json):
    args = json.loads(arguments_json)
    path = args["path"]
    content = args["content"]
    try:
        if Path(path).exists():
            shutil.copy(path, path + ".bak") # 将文件从源路径复制到目标路径
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"成功：已写入 {path}"
    except Exception as e:
        return f"错误：写入失败: {e}"

# rollback函数 回滚备份
def rollback(arguments_json):
    args = json.loads(arguments_json)
    path = args["path"]
    bak = path + ".bak"
    try:
        if not Path(bak).exists():
            return f"错误：没有找到备份 {bak}，无法回滚"
        shutil.copy(bak, path)  # 用备份覆盖回源文件
        return f"成功：已从备份回滚恢复 {path}"
    except Exception as e:
        return f"错误：回滚失败： {e}"

# 设置个人偏好
def set_preference(arguments_json):
    args = json.loads(arguments_json)
    prefs = long_term.load_preferences() # 读全量
    prefs[args["key"]] = args["value"] # 更新一句
    long_term.save_preferences(prefs) # 写回全量
    return f"成功：已记住偏好 {args['key']} = {args['value']}"

FUNCTIONS = {"echo": echo, "read_file": read_file, "write_file": write_file, "rollback": rollback, "set_preference": set_preference}