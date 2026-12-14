# 长期记忆
import json
from pathlib import Path

PREF_FILE = Path("data") / "preferences.json"

def load_preferences():
    if not PREF_FILE.exists():
        return {}
    return json.loads(PREF_FILE.read_text(encoding="utf-8"))

def save_preferences(prefs):
    PREF_FILE.parent.mkdir(parents=True, exist_ok=True)
    PREF_FILE.write_text(json.dumps(prefs, ensure_ascii=False, indent=2), encoding="utf-8")