# 代码审查 Skill：输入校验 + 输出规范 + 编排
import re
from .. import harness

MAX_DIFF_LINES = 1000

SKILL_SYSTEM_PROMPT = """你是一个严谨的代码审查助手。用户会给你一段 unified diff格式的代码变更，请找出真正的问题。
输出格式（每条意见单独一行）：
[严重程度]文件：行号 - 问题描述和修改建议
严重程度只能是 高、中、低 三者之一。

规则：
- 只报告有依据的真实问题，不要为了显得有用而硬凑
- 没有发现明显问题时，只输出：未发现明显问题
"""

def validate_input(diff):
    """输入校验：返回（ok, clean_diff, note）, note 是错误或警告信息"""
    if not diff or not diff.strip():
        return False, "", "错误：没有可审查的变更"
    lines = diff.splitlines()
    if len(lines) > MAX_DIFF_LINES:
        return True, "\n".join(lines[:MAX_DIFF_LINES]), f"警告：diff 超过 {MAX_DIFF_LINES}行，已截断"
    return True, diff, ""

def build_user_prompt(diff, context=None):
    if context:
        return f"项目上下文：\n{context}\n\n请审查以下代码变更：\n\n{diff}"
    return f"请审查以下代码变更：\n\n{diff}"

_FINDING_RE = re.compile(f"^\[(高|中|低)\]\s*(.+)$")

def parse_findings(answer):
    """把审查结果解析成[(严重程度，内容)， ...]，不符合格式的行忽略"""
    findings = []
    for line in answer.splitlines():
        m = _FINDING_RE.match(line.strip())
        if m:
            findings.append((m.group(1), m.group(2)))
    return findings

def run(config, diff, context=None):
    ok, clean_diff, note = validate_input(diff)
    if not ok:
        return note # 空 diff：直接返回错误，不调模型
    answer = harness.run(
        config,
        build_user_prompt(clean_diff, context=context),
        system_prompt=SKILL_SYSTEM_PROMPT, # 用 Skill 自己的人设
    )
    return f"{note}\n\n{answer}" if note else answer

