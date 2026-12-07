# 配置 抽成类
import os

# 定义class 语法 class 类名:

# __init__ 是魔术方法 创建对象时自动调用，(self) 标识 绑定新创建的实例
# config = Config() //此时 __init__(self) 被调用 ，class 实例化 不需要 new 

## report(self) 其中 self 标识绑定 新创建的实例 也就是 对象方法
## config.report() // 调用

class Config:
    def __init__(self):
        self.api_key = os.environ["LLM_API_KEY"]
        self.base_url = os.getenv("LLM_BASE_URL","https://token-plan.cn-beijing.maas.aliyuncs.com/compatible-mode/v1")
        self.model = os.getenv("LLM_MODEL", "deepseek-v4.1-flash")
        self.total_tokens = 0

    def report(self):
        return f"累计消耗：{self.total_tokens} tokens"