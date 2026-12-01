# 入口

import sys
from . import harness
from .config import Config

# 此次开发

def main():
    request = sys.argv[1] if len(sys.argv) > 1 else "用 echo 工具回显 hello harness"
    config = Config()
    print("最终答案：", harness.run(config, request))
    print(config.report())

if __name__ == "__main__":
    main()