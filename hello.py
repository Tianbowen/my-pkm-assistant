# hello.py -- 临时脚本，验证[能调一次模型]
import os
from openai import OpenAI

print(os.environ["LLM_API_KEY"])
print(os.environ["LLM_BASE_URL"])
print(os.environ["LLM_MODEL"])

# 知识点 引入 os库，os.environ["环境变量名"] 获取环境变量数值
# os.environ.get("环境变量名"， 如果为空是默认数值)

# 在 cmd 和 powershell 设置 环境变量是不同方式

# cmd 中
# 环境变量名=环境变量值

# powershell
# 设置环境变量
# $env:环境变量名="环境变量值"
# 查看环境变量值
# echo $env:环境变量名

# python 运行命令：python py文件名

# 创建虚拟环境
# python -m venv .vent
# 激活虚拟环境 在powershell中
# .venv\Scripts\activate

client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ["LLM_BASE_URL"],
)
resp = client.chat.completions.create(
    model=os.environ["LLM_MODEL"],
    messages=[{"role": "user", "content":"用一句话介绍自己"}],
)
print(resp.choices[0].message.content)
print("本次消耗 tokens:", resp.usage.total_tokens)
