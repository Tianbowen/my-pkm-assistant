# tracing.py 日志配置

import logging # python的标准库 有最小日志等级，filename如果为空，则写控制台
from pathlib import Path

def get_logger(log_dir="logs"):
    logger = logging.getLogger("pkm_assistant") # assistant 翻译中文 助手
    if logger.handlers: # 重复调用时避免重复添加handler
        return logger
    logger.setLevel(logging.INFO)

    Path(log_dir).mkdir(exist_ok=True) # exist_ok 如果文件夹已经存在，不要报错
    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s") # 规定日志长什么样：时间 [级别] 信息

    console = logging.StreamHandler() # 输出到屏幕, 创建一个把日志输出到屏幕的"管道"
    console.setFormatter(fmt)
    logger.addHandler(console)

    fh = logging.FileHandler(Path(log_dir) / "agent.log", encoding="utf-8") # 创建一个把日志输出到文件的"管道"
    fh.setFormatter(fmt=fmt)
    logger.addHandler(fh)

    return logger

# 英文单词
# tracing 追踪，跟踪
# logger 记录器
# handlers 处理器
# Stream 流，指数据像水流一样处理
# Formatter 格式化程序
# fmt 是 format的缩写。
# console 控制台
# exits 存在
# encoding 编码
