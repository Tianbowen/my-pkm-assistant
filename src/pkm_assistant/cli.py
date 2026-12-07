# 入口

import sys
from . import harness
from .config import Config

# 此次开发

def main():
    from . import tracing # 核心特点，不在文件最开头 import, 而是 等到程序真正运行到这一行时，才去加载这个模块。 from . 其中. 代表代表当前目录(当前包)
    tracing.get_logger()
    request = sys.argv[1] if len(sys.argv) > 1 else "用 echo 工具回显 hello harness"
    config = Config()
    print("最终答案：", harness.run(config, request))
    print(config.report())

if __name__ == "__main__":
    main()