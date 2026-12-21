from src.pkm_assistant.harness import trim, MAX_HISTORY
from src.pkm_assistant.memory import long_term

def test_trim_keeps_system():
    messages = [{"role": "system"}] + [{"role": "user"}] * (MAX_HISTORY + 5)
    trim(messages=messages)
    assert messages[0] == {"role": "system"} # system 还在最前面

def test_trim_truncates_to_window():
    messages = [{"role": "system"}] + [{"role": "user"}] * (MAX_HISTORY + 5)
    trim(messages=messages)
    assert len(messages) == MAX_HISTORY + 1 # system + 最近 MAX_HISTORY 条

def test_trim_noop_when_under_limit():
    messages = [{"role": "system"}, {"role": "user"}]
    trim(messages=messages)
    assert len(messages) == 2 # 没超限，不动

def test_long_term_roundtrip(tmp_path, monkeypatch):
    monkeypatch.setattr(long_term, "PREF_FILE", tmp_path / "prefs.json")
    long_term.save_preferences({"language": "Python"})
    assert long_term.load_preferences() == {"language": "Python"}

def test_long_term_load_corrupted(tmp_path, monkeypatch):
    monkeypatch.setattr(long_term, "PREF_FILE", tmp_path / "bad.json")
    (tmp_path / "bad.json").write_text("这不是合法 JSON{", encoding="utf-8")
    assert long_term.load_preferences() == {} # 损坏文件返回空，不崩