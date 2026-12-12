# ---------------------------------------------------------------------------
# leaderboard_store.py — Shared Global Leaderboard (Supabase) + Local Fallback
#
# Vercel FastAPI + Local + Optional Streamlit compatible.
# Reads SUPABASE_URL and SUPABASE_KEY (or SUPABASE_ANON_KEY) from environment
# variables first, with optional fallback to st.secrets if Streamlit is present.
# ---------------------------------------------------------------------------
import json
import os
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

try:
    import streamlit as st
except Exception:
    st = None

HERE = os.path.dirname(os.path.abspath(__file__))
if os.environ.get("VERCEL"):
    HIGHSCORE_FILE = "/tmp/forguess_highscores.json"
else:
    HIGHSCORE_FILE = os.path.join(HERE, "highscores.json")

_CACHE_LOCK = threading.Lock()
_REMOTE_CACHE = {"ts": 0.0, "data": None}
_REMOTE_CACHE_TTL = 8.0


def _supabase_creds():
    """Return (url, anon_key) from env vars or st.secrets, or (None, None) if local-only."""
    url = (os.environ.get("SUPABASE_URL") or "").strip().rstrip("/")
    key = (os.environ.get("SUPABASE_KEY") or os.environ.get("SUPABASE_ANON_KEY") or "").strip()
    if (not url or not key) and st is not None:
        try:
            if "supabase" in st.secrets:
                url = str(st.secrets["supabase"].get("url", "")).strip().rstrip("/")
                key = str(st.secrets["supabase"].get("key", "")).strip()
        except Exception:
            pass
    if url and key and url.startswith("http"):
        return url, key
    return None, None


def is_cloud_enabled() -> bool:
    url, key = _supabase_creds()
    return bool(url and key)


def backend_mode() -> str:
    return "global" if is_cloud_enabled() else "local"


def _local_load() -> list:
    try:
        with open(HIGHSCORE_FILE, encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            return [d for d in data if isinstance(d, dict) and {"name", "score", "time"} <= d.keys()]
    except (OSError, ValueError, TypeError):
        pass
    return []


def _local_save(entry: dict) -> None:
    existing = _local_load()
    keep = sorted(existing + [entry], key=lambda d: (-float(d["score"]), float(d["time"])))
    seen, out = {}, []
    for d in keep:
        k = (d.get("mode", "free"), d.get("day", "") if d.get("mode") == "daily" else "")
        seen[k] = seen.get(k, 0) + 1
        if seen[k] <= 25:
            out.append(d)
    try:
        with open(HIGHSCORE_FILE, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2)
    except OSError:
        pass


def _remote_fetch(url: str, key: str) -> list:
    now = time.time()
    with _CACHE_LOCK:
        cached = _REMOTE_CACHE.get("data")
        if isinstance(cached, list) and (now - float(_REMOTE_CACHE.get("ts", 0.0)) < _REMOTE_CACHE_TTL):
            return list(cached)

    endpoint = (
        f"{url}/rest/v1/scores"
        "?select=id,name,score,time,rounds,solved,best_streak,best_streak_tier,date,day,mode,difficulty,settings"
        "&order=score.desc,time.asc&limit=300"
    )
    req = urllib.request.Request(
        endpoint,
        headers={
            "apikey": key,
            "Authorization": f"Bearer {key}",
            "Accept": "application/json",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            raw = resp.read().decode("utf-8")
            rows = json.loads(raw)
            if isinstance(rows, list):
                clean = [d for d in rows if isinstance(d, dict) and {"name", "score", "time"} <= d.keys()]
                with _CACHE_LOCK:
                    _REMOTE_CACHE["data"] = list(clean)
                    _REMOTE_CACHE["ts"] = time.time()
                return clean
    except Exception:
        return []
    return []


def load_scores() -> list:
    url, key = _supabase_creds()
    if url and key:
        return _remote_fetch(url, key)
    return _local_load()


def refresh_cache() -> None:
    with _CACHE_LOCK:
        _REMOTE_CACHE["ts"] = 0.0
        _REMOTE_CACHE["data"] = None


def save_score(entry: dict) -> bool:
    """Persist a score to Supabase (if configured) or local highscores.json."""
    url, key = _supabase_creds()
    if url and key:
        payload = {
            "id": str(entry.get("id", ""))[:64],
            "name": str(entry.get("name", "PLAYER"))[:20],
            "score": round(float(entry.get("score", 0.0)), 1),
            "time": round(float(entry.get("time", 0.0)), 1),
            "rounds": int(entry.get("rounds", 0)),
            "solved": int(entry.get("solved", 0)),
            "best_streak": int(entry.get("best_streak", 0)),
            "best_streak_tier": str(entry.get("best_streak_tier", "COLD IRON"))[:24],
            "date": str(entry.get("date", ""))[:16],
            "day": str(entry.get("day", ""))[:16],
            "mode": str(entry.get("mode", "free"))[:16],
            "difficulty": str(entry.get("difficulty", "normal"))[:16],
            "settings": str(entry.get("settings", ""))[:64],
        }
        req = urllib.request.Request(
            f"{url}/rest/v1/scores",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "apikey": key,
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
                "Prefer": "return=minimal",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=6):
                refresh_cache()
                return True
        except Exception:
            return False
    _local_save(entry)
    return True
