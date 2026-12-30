from src.pkm_assistant.skills import code_review

def test_validate_empty():
    ok, clean, note = code_review.validate_input("   \n   ")
    assert ok is False
    assert "错误" in note

def test_validate_passthrough():
    ok, clean, note = code_review.validate_input("+print(1)")
    assert ok is True
    assert clean == "+print(1)"
    assert note == ""

def test_validate_truncates():
    diff = "\n".join(["x"] * (code_review.MAX_DIFF_LINES + 1))
    ok, clean, note = code_review.validate_input(diff=diff)
    assert ok is True
    assert len(clean.splitlines()) == code_review.MAX_DIFF_LINES
    assert "警告" in note

def test_parse_findings():
    text = "[高] app.py:2 - 除零风险\n[中] app.py:5 - 空列表下标\n未发现明显问题"
    assert code_review.parse_findings(text) == [
        ("高", "app.py:2 - 除零风险"),
        ("中", "app.py:5 - 空列表下标"),
    ]