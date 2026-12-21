# 配置 抽成类
import os
from .memory import long_term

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
        prefs = long_term.load_preferences()
        self.system_prompt = (
            # "你是一个「个人知识工作助手」。规则：用中文回答，回答必须是一个不超过15个字的短句。" # 用不超过15个字 这条规则，是为了让效果肉眼可见--方便验证
            "你是一个「个人知识工作助手」，能读写文件，审查代码，记住用户偏好。回答用中文，简洁清楚。"
            # + (f"已记住的用户偏好：{prefs}" if prefs else "")
            + (f"已记住的用户偏好:{prefs}(历史记录，仅供参考；用户对话中的最新说话优先)" if prefs else "") # Day 13 优化2 （提示词，冲突优先级）:让优先级显式化。问题根源是：system prompt与 用户对话 冲突没优先级，模型会瞎猜。现在在system prompt里明说：历史偏好仅供参考，对话里最新说的优先
        )

    def report(self):
        return f"累计消耗：{self.total_tokens} tokens"