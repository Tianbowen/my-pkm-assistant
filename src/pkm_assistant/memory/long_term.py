# 长期记忆
import json
from pathlib import Path

PREF_FILE = Path("data") / "preferences.json"

# 代码，边界情况：load_preferences要容错
def load_preferences():
    if not PREF_FILE.exists():
        return {}
    try:
        return json.loads(PREF_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {} # 文件损坏或读不了：当空偏好，不让程序崩 坚持的原则：旁路功能不能拖垮主流程

def save_preferences(prefs):
    PREF_FILE.parent.mkdir(parents=True, exist_ok=True)
    PREF_FILE.write_text(json.dumps(prefs, ensure_ascii=False, indent=2), encoding="utf-8")