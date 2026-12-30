# 入口
# Day 8 从 一问一答 变成 连续对话循环(REPL)
import sys
from . import harness
from .config import Config
from pathlib import Path

# 此次开发

def main():
    # 第一版
    # from . import tracing # 核心特点，不在文件最开头 import, 而是 等到程序真正运行到这一行时，才去加载这个模块。 from . 其中. 代表代表当前目录(当前包)
    # tracing.get_logger()
    # request = sys.argv[1] if len(sys.argv) > 1 else "用 echo 工具回显 hello harness"
    # config = Config()
    # print("最终答案：", harness.run(config, request))
    # print(config.report())

    # 第二版
    from . import tracing
    tracing.get_logger()
    config = Config()
    messages = [] # 会话历史，跨轮保留

    print("输入 quit 或按 Ctrl+C 退出")
    while True:
        try:
            request = input("你：")
        except (EOFError, KeyboardInterrupt):
            break
        if request.strip().lower() in ("quit", "exit", "q"):
            break
        if not request.strip():
            continue
        if request.strip().lower() == "/context":
            print(f"=== Agent 当前看到 {len(messages)} 条消息 ===")            
            for i, m in enumerate(messages):
                role = m.get("role", "?")
                content = m.get("content")
                if content is None:
                    content = m.get("tool_calls")
                print(f"{i}. [{role}] {str(content)[:100]}")
            continue
        if request.strip().startswith("/review"):
            parts = request.strip().split(maxsplit=1)
            if len(parts) < 2:
                print("用法：/review <diff 文件路径>")
                continue
            from .skills import code_review
            try:
                diff_text = Path(parts[1].strip()).read_text(encoding="utf-8")
            except Exception as e:
                print(f"错误：读取 diff 失败：{e}")
                continue
            print(code_review.run(config, diff_text))
            continue
        answer = harness.run(config, request, messages=messages)
        print("Agent:", answer)
        print(config.report())


if __name__ == "__main__":
    main()