# ---------------------------------------------------------------------------
# trials_store.py — MoltenTrials Multiplayer Room Store & Realtime Config
#
# Zero extra dependencies! Uses Python's standard urllib.request against the
# same Supabase [supabase] url & anon key used by leaderboard_store & auth_store.
#
# Responsibilities:
#   - 4-character Room Codes (e.g., FRGE), Public/Private room creation
#   - Public room directory with live occupancy counts & stale-room pruning
#   - Unified lobby settings sanitizer + Quick Presets (Standard, Blitz, Hardcore)
#   - 8-bit Chibi Apprentice sprite catalog (6 starters + 2 profile unlocks)
#   - Seat assignment (0..7), Ready toggles, Host handoff, Optional Bot fill
#   - Realtime WebSocket config payload for forge_ui/index.html (TrialsRT)
# ---------------------------------------------------------------------------
from datetime import datetime, timezone, timedelta
from concurrent.futures import ThreadPoolExecutor
import json
import random
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

try:
    import requests as _requests
except Exception:
    _requests = None

import leaderboard_store

_HTTP_SESSION = None
_BG_POOL = ThreadPoolExecutor(max_workers=4)
_BG_SCHEDULER = None


def register_bg_scheduler(fn) -> None:
    """Optional hook (used by FastAPI on Vercel) so background Supabase writes run before container freeze."""
    global _BG_SCHEDULER
    _BG_SCHEDULER = fn


def _dispatch_bg(fn, *args, **kwargs) -> None:
    if _BG_SCHEDULER is not None:
        try:
            if _BG_SCHEDULER(fn, *args, **kwargs):
                return
        except Exception:
            pass
    try:
        _BG_POOL.submit(fn, *args, **kwargs)
    except Exception:
        threading.Thread(target=fn, args=args, kwargs=kwargs, daemon=True).start()


def _get_session():
    global _HTTP_SESSION
    if _requests is None:
        return None
    if _HTTP_SESSION is None:
        sess = _requests.Session()
        adapter = _requests.adapters.HTTPAdapter(pool_connections=8, pool_maxsize=16)
        sess.mount("https://", adapter)
        sess.mount("http://", adapter)
        _HTTP_SESSION = sess
    return _HTTP_SESSION

CODE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
STALE_ROOM_HOURS = 2
STALE_WAITING_MINUTES = 4
STALE_PLAYING_MINUTES = 20
BOT_NAMES = ["CINDER-BOT", "SLAG-BOT", "ANVIL-BOT", "SPARK-BOT", "BELLOWS-BOT", "MAGMA-BOT"]

# Detailed 8-bit Apprentice Sprite Catalog (Base Male + Base Female Starters + 14 Daily-Streak Skins!)
TRIAL_SPRITES = [
    {
        "id": "classic_brown",
        "name": "Forge Boy",
        "gender": "male",
        "color": "#8B5A2B",
        "accent": "#C68B59",
        "unlock": None,
    },
    {
        "id": "classic_girl",
        "name": "Forge Girl",
        "gender": "female",
        "color": "#A4643B",
        "accent": "#E6A972",
        "unlock": None,
    },
    {
        "id": "ember_red",
        "name": "Ember Knight",
        "gender": "male",
        "color": "#E53935",
        "accent": "#FF8A65",
        "unlock": {"label": "1-day Daily Streak", "short": "1D", "min_streak": 1},
    },
    {
        "id": "scarlet_maid",
        "name": "Ember Maiden",
        "gender": "female",
        "color": "#D81B60",
        "accent": "#FF80AB",
        "unlock": {"label": "1-day Daily Streak", "short": "1D", "min_streak": 1},
    },
    {
        "id": "cobalt_blue",
        "name": "Cobalt Smith",
        "gender": "male",
        "color": "#1E88E5",
        "accent": "#64B5F6",
        "unlock": {"label": "2-day Daily Streak", "short": "2D", "min_streak": 2},
    },
    {
        "id": "azure_spark",
        "name": "Azure Spark",
        "gender": "female",
        "color": "#00ACC1",
        "accent": "#80DEEA",
        "unlock": {"label": "2-day Daily Streak", "short": "2D", "min_streak": 2},
    },
    {
        "id": "jade_green",
        "name": "Jade Ranger",
        "gender": "male",
        "color": "#2E7D32",
        "accent": "#81C784",
        "unlock": {"label": "3-day Daily Streak", "short": "3D", "min_streak": 3},
    },
    {
        "id": "emerald_weaver",
        "name": "Jade Weaver",
        "gender": "female",
        "color": "#00897B",
        "accent": "#80CBC4",
        "unlock": {"label": "3-day Daily Streak", "short": "3D", "min_streak": 3},
    },
    {
        "id": "royal_violet",
        "name": "Violet Alchemist",
        "gender": "male",
        "color": "#8E24AA",
        "accent": "#CE93D8",
        "unlock": {"label": "5-day Daily Streak", "short": "5D", "min_streak": 5},
    },
    {
        "id": "amethyst_witch",
        "name": "Amethyst Smith",
        "gender": "female",
        "color": "#AB47BC",
        "accent": "#F3B6FF",
        "unlock": {"label": "5-day Daily Streak", "short": "5D", "min_streak": 5},
    },
    {
        "id": "sun_gold",
        "name": "Sun Paladin",
        "gender": "male",
        "color": "#F9A825",
        "accent": "#FFF176",
        "unlock": {"label": "7-day Daily Streak", "short": "7D", "min_streak": 7},
    },
    {
        "id": "aurora_valkyrie",
        "name": "Sun Valkyrie",
        "gender": "female",
        "color": "#FF9800",
        "accent": "#FFE082",
        "unlock": {"label": "7-day Daily Streak", "short": "7D", "min_streak": 7},
    },
    {
        "id": "golden_forgemaster",
        "name": "Gold Forgemaster",
        "gender": "male",
        "color": "#FFD700",
        "accent": "#FFF3B0",
        "unlock": {"label": "10-day Daily Streak", "short": "10D", "min_streak": 10},
    },
    {
        "id": "gilded_empress",
        "name": "Gilded Empress",
        "gender": "female",
        "color": "#FFC107",
        "accent": "#FFF8C4",
        "unlock": {"label": "10-day Daily Streak", "short": "10D", "min_streak": 10},
    },
    {
        "id": "obsidian_smith",
        "name": "Obsidian Lord",
        "gender": "male",
        "color": "#263238",
        "accent": "#FF5722",
        "unlock": {"label": "14-day Daily Streak", "short": "14D", "min_streak": 14},
    },
    {
        "id": "obsidian_valkyrie",
        "name": "Obsidian Queen",
        "gender": "female",
        "color": "#37474F",
        "accent": "#FF7043",
        "unlock": {"label": "14-day Daily Streak", "short": "14D", "min_streak": 14},
    },
]

# 8 Gacha-Exclusive Mythic Skins (ONLY unlockable via Forge Vault Slots Gacha!)
GACHA_SPRITES = [
    {
        "id": "forge_princess",
        "name": "Forge Princess",
        "gender": "female",
        "gacha": True,
        "tier": "S",
        "effect": "Royal Sparkles",
        "color": "#C2185B",
        "accent": "#FFD166",
        "unlock": {"label": "Forge Vault Gacha", "short": "GACHA", "gacha": True},
    },
    {
        "id": "crown_smith",
        "name": "Crown Smith",
        "gender": "male",
        "gacha": True,
        "tier": "S",
        "effect": "Regal Shimmer",
        "color": "#1D4ED8",
        "accent": "#FDE047",
        "unlock": {"label": "Forge Vault Gacha", "short": "GACHA", "gacha": True},
    },
    {
        "id": "iron_warrior",
        "name": "Iron Warrior",
        "gender": "male",
        "gacha": True,
        "tier": "S",
        "effect": "Steel Sparks",
        "color": "#64748B",
        "accent": "#EF4444",
        "unlock": {"label": "Forge Vault Gacha", "short": "GACHA", "gacha": True},
    },
    {
        "id": "paladin_smith",
        "name": "Paladin Smith",
        "gender": "male",
        "gacha": True,
        "tier": "SS",
        "effect": "Holy Sunbeams",
        "color": "#F8FAFC",
        "accent": "#FFD700",
        "unlock": {"label": "Forge Vault Gacha", "short": "GACHA", "gacha": True},
    },
    {
        "id": "astral_smith",
        "name": "Astral Smith",
        "gender": "female",
        "gacha": True,
        "tier": "SS",
        "effect": "Cosmic Stars",
        "color": "#6D28D9",
        "accent": "#E879F9",
        "unlock": {"label": "Forge Vault Gacha", "short": "GACHA", "gacha": True},
    },
    {
        "id": "frost_smith",
        "name": "Frost Smith",
        "gender": "male",
        "gacha": True,
        "tier": "SS",
        "effect": "Frost Shards",
        "color": "#0284C7",
        "accent": "#67E8F9",
        "unlock": {"label": "Forge Vault Gacha", "short": "GACHA", "gacha": True},
    },
    {
        "id": "dragon_smith",
        "name": "Dragon Smith",
        "gender": "male",
        "gacha": True,
        "tier": "SSS",
        "effect": "Dragon Flames",
        "color": "#1E222A",
        "accent": "#FF5A1F",
        "unlock": {"label": "Forge Vault Gacha", "short": "GACHA", "gacha": True},
    },
    {
        "id": "forge_emperor",
        "name": "Forge Emperor",
        "gender": "male",
        "gacha": True,
        "tier": "SSS",
        "effect": "Emperor Inferno",
        "color": "#B91C1C",
        "accent": "#FFB733",
        "unlock": {"label": "Forge Vault Gacha", "short": "GACHA", "gacha": True},
    },
]

TRIAL_SPRITES = TRIAL_SPRITES + GACHA_SPRITES
GACHA_SPRITE_IDS = {s["id"] for s in GACHA_SPRITES}
SPRITE_BY_ID = {s["id"]: s for s in TRIAL_SPRITES}

# Quick Presets for the Unified Private Lobby Settings Panel
TRIAL_PRESETS = {
    "standard": {
        "preset": "standard",
        "max_seats": 6,
        "start_hearts": 3,
        "max_extra_hearts": 3,
        "extra_heart_win": True,
        "extra_heart_win_target": 3,
        "fuse_sec": 16,
        "temper_threshold": 150,
        "hints_mode": "bellows",
        "category_pack": "all",
        "category_packs": ["all"],
        "difficulty": "easy",
        "word_difficulty": "normal",
        "auto_start": False,
    },
    "blitz": {
        "preset": "blitz",
        "max_seats": 6,
        "start_hearts": 2,
        "max_extra_hearts": 2,
        "extra_heart_win": False,
        "extra_heart_win_target": 2,
        "fuse_sec": 10,
        "temper_threshold": 120,
        "hints_mode": "bellows",
        "category_pack": "all",
        "category_packs": ["all"],
        "difficulty": "easy",
        "word_difficulty": "normal",
        "auto_start": False,
    },
    "hardcore": {
        "preset": "hardcore",
        "max_seats": 6,
        "start_hearts": 2,
        "max_extra_hearts": 0,
        "extra_heart_win": False,
        "extra_heart_win_target": 3,
        "fuse_sec": 11,
        "temper_threshold": 180,
        "hints_mode": "off",
        "category_pack": "all",
        "category_packs": ["all"],
        "difficulty": "easy",
        "word_difficulty": "hard",
        "auto_start": False,
    },
}

DEFAULT_SETTINGS = dict(TRIAL_PRESETS["standard"])
VALID_HINTS_MODES = {"bellows", "free", "off"}
VALID_DIFFICULTIES = {"easy", "normal", "hard"}
VALID_WORD_DIFFICULTIES = {"normal", "hard"}


def is_cloud_ready() -> bool:
    return leaderboard_store.is_cloud_enabled()


def _creds() -> tuple:
    try:
        url, key = leaderboard_store._supabase_creds()
    except Exception:
        return "", ""
    url = (url or "").strip().rstrip("/")
    if url.endswith("/rest/v1"):
        url = url[:-8].rstrip("/")
    return url, (key or "").strip()


def get_realtime_config() -> dict:
    """Return public Supabase URL + anon key for direct browser WebSocket Realtime channels."""
    url, key = _creds()
    if not url or not key:
        return {"enabled": False, "ws_url": "", "rest_url": "", "anon_key": ""}
    ws_base = re.sub(r"^https://", "wss://", url)
    ws_base = re.sub(r"^http://", "ws://", ws_base)
    return {
        "enabled": True,
        "ws_url": f"{ws_base}/realtime/v1/websocket",
        "rest_url": f"{url}/rest/v1",
        "anon_key": key,
    }


def _headers(key: str, prefer: str = "") -> dict:
    h = {
        "apikey": key,
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    if prefer:
        h["Prefer"] = prefer
    return h


def _http(method: str, endpoint: str, key: str, payload=None, prefer: str = "", timeout: float = 6.5) -> tuple:
    hdrs = _headers(key, prefer=prefer)
    sess = _get_session()
    if sess is not None:
        try:
            resp = sess.request(
                method=method,
                url=endpoint,
                headers=hdrs,
                data=(json.dumps(payload).encode("utf-8") if payload is not None else None),
                timeout=timeout,
            )
            raw = (resp.text or "").strip()
            if 200 <= resp.status_code < 300:
                return True, (json.loads(raw) if raw else []), resp.status_code
            try:
                body = json.loads(raw) if raw else {}
            except Exception:
                body = {}
            msg = (
                (body.get("message") if isinstance(body, dict) else None)
                or (body.get("hint") if isinstance(body, dict) else None)
                or (body.get("details") if isinstance(body, dict) else None)
                or (body.get("error") if isinstance(body, dict) else None)
                or f"HTTP {resp.status_code}"
            )
            return False, {"error": str(msg), "status": resp.status_code}, resp.status_code
        except Exception as e:
            return False, {"error": str(e), "status": 0}, 0

    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(endpoint, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8").strip()
            return True, (json.loads(raw) if raw else []), resp.status
    except urllib.error.HTTPError as e:
        try:
            raw = e.read().decode("utf-8").strip()
            body = json.loads(raw) if raw else {}
        except Exception:
            body = {}
        msg = (
            (body.get("message") if isinstance(body, dict) else None)
            or (body.get("hint") if isinstance(body, dict) else None)
            or (body.get("details") if isinstance(body, dict) else None)
            or (body.get("error") if isinstance(body, dict) else None)
            or f"HTTP {e.code}"
        )
        return False, {"error": str(msg), "status": e.code}, e.code
    except Exception as e:
        return False, {"error": str(e), "status": 0}, 0


def _iso_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def normalize_code(code: str) -> str:
    clean = re.sub(r"[^A-Z0-9]", "", str(code or "").strip().upper())
    return clean[:4]


def generate_room_code() -> str:
    return "".join(random.choice(CODE_ALPHABET) for _ in range(4))


def sanitize_name(name: str, fallback: str = "SMITH") -> str:
    clean = " ".join(str(name or "").strip().split())[:20]
    return clean or fallback


def unlocked_sprites_for_player(player_blob: dict | None = None, is_admin: bool = False) -> list:
    """Return full Apprentice sprite catalog (Daily-Streak skins + Gacha-exclusive Mythic skins)."""
    pb = player_blob if isinstance(player_blob, dict) else {}
    cur_st = int(pb.get("daily_streak", 0) or 0)
    best_st = int(pb.get("best_daily_streak", 0) or 0)
    eff_streak = max(cur_st, best_st)
    raw_gacha = pb.get("gacha_skins")
    gacha_owned = {str(x).strip().lower() for x in raw_gacha if isinstance(x, str)} if isinstance(raw_gacha, list) else set()
    out = []
    for sp in TRIAL_SPRITES:
        req = sp.get("unlock")
        if is_admin:
            is_open = True
        elif sp.get("gacha"):
            is_open = sp["id"] in gacha_owned
        elif not req:
            is_open = True
        else:
            is_open = eff_streak >= int(req.get("min_streak", 999))
        out.append({**sp, "unlocked": is_open})
    return out


def sanitize_sprite(sprite_id: str, player_blob: dict | None = None, is_admin: bool = False) -> str:
    sid = str(sprite_id or "classic_brown").strip().lower()
    catalog = {s["id"]: s for s in unlocked_sprites_for_player(player_blob, is_admin=is_admin)}
    if sid in catalog and catalog[sid]["unlocked"]:
        return sid
    return "classic_brown"


def sanitize_settings(raw: dict | None = None, is_public: bool = True) -> dict:
    """Clamp all unified lobby settings into valid ranges cleanly."""
    src = raw if isinstance(raw, dict) else {}
    preset_key = str(src.get("preset", "standard") or "standard").strip().lower()
    base = dict(TRIAL_PRESETS.get(preset_key, DEFAULT_SETTINGS))
    merged = {**base, **src}

    def _clamp_int(val, lo, hi, default):
        try:
            return max(lo, min(hi, int(round(float(val)))))
        except Exception:
            return default

    hints_mode = str(merged.get("hints_mode", "bellows") or "bellows").strip().lower()
    if hints_mode not in VALID_HINTS_MODES:
        hints_mode = "bellows"
    diff = "easy"
    word_diff = str(merged.get("word_difficulty", "normal") or "normal").strip().lower()
    if word_diff not in VALID_WORD_DIFFICULTIES:
        word_diff = "normal"

    raw_packs = merged.get("category_packs")
    if isinstance(raw_packs, list) and raw_packs:
        clean_packs = []
        for x in raw_packs:
            sx = str(x or "").strip().lower()[:32]
            if sx and sx not in clean_packs:
                clean_packs.append(sx)
        if not clean_packs or "all" in clean_packs:
            clean_packs = ["all"]
    else:
        cp_legacy = str(merged.get("category_pack", "all") or "all").strip().lower()[:32] or "all"
        clean_packs = ["all"] if cp_legacy == "all" else [cp_legacy]
    cat_pack = "all" if ("all" in clean_packs or len(clean_packs) != 1) else clean_packs[0]

    max_extra = _clamp_int(merged.get("max_extra_hearts"), 0, 5, 3)
    extra_heart_win = bool(merged.get("extra_heart_win", False))
    win_target = _clamp_int(merged.get("extra_heart_win_target"), 1, 5, 3)

    # Keep max_extra_hearts and extra_heart_win_target harmoniously synced
    if extra_heart_win:
        if "max_extra_hearts" in src and "extra_heart_win_target" not in src and "extra_heart_win" not in src:
            if max_extra <= 0:
                extra_heart_win = False
            elif win_target > max_extra:
                win_target = max_extra
        elif max_extra < win_target:
            max_extra = win_target

    out = {
        "preset": preset_key if preset_key in TRIAL_PRESETS else "custom",
        "max_seats": _clamp_int(merged.get("max_seats"), 2, 8, 6),
        "start_hearts": _clamp_int(merged.get("start_hearts"), 1, 5, 3),
        "max_extra_hearts": max_extra,
        "extra_heart_win": extra_heart_win,
        "extra_heart_win_target": win_target,
        "fuse_sec": _clamp_int(merged.get("fuse_sec"), 8, 25, 16),
        "temper_threshold": _clamp_int(merged.get("temper_threshold"), 100, 200, 150),
        "hints_mode": hints_mode,
        "category_pack": cat_pack,
        "category_packs": clean_packs,
        "difficulty": diff,
        "word_difficulty": word_diff,
        "auto_start": bool(True if is_public else merged.get("auto_start", False)),
    }
    return out


# ===========================================================================
# CORE SUPABASE CRUD FOR trial_rooms & trial_players
# ===========================================================================
def cleanup_stale_rooms() -> None:
    """Opportunistically prune abandoned waiting rooms (>5m idle) and dead rooms (>STALE_ROOM_HOURS)."""
    url, key = _creds()
    if not url or not key:
        return
    cut_wait = (datetime.now(timezone.utc) - timedelta(minutes=STALE_WAITING_MINUTES + 1)).isoformat()
    q_w = urllib.parse.quote(cut_wait, safe="")
    _http("DELETE", f"{url}/rest/v1/trial_rooms?status=in.(waiting,starting)&updated_at=lt.{q_w}", key, timeout=3.5)
    cutoff = (datetime.now(timezone.utc) - timedelta(hours=STALE_ROOM_HOURS)).isoformat()
    q = urllib.parse.quote(cutoff, safe="")
    _http("DELETE", f"{url}/rest/v1/trial_rooms?updated_at=lt.{q}", key, timeout=3.5)


def touch_room(code: str, player_id: str) -> bool:
    """Lightweight keepalive heartbeat so active lobbies stay fresh in the Public directory."""
    url, key = _creds()
    if not url or not key:
        return False
    c = normalize_code(code)
    pid = str(player_id or "").strip()[:48]
    if len(c) != 4:
        return False
    now_iso = _iso_now()
    q_c = urllib.parse.quote(c, safe="")
    ok, _, _ = _http("PATCH", f"{url}/rest/v1/trial_rooms?code=eq.{q_c}", key, payload={"updated_at": now_iso}, timeout=4.0)
    if pid:
        q_id = urllib.parse.quote(f"{c}:{pid}", safe="")
        _http("PATCH", f"{url}/rest/v1/trial_players?id=eq.{q_id}", key, payload={"last_seen": now_iso}, timeout=3.5)
    return bool(ok)



COMBAT_PLAYER_FIELDS = (
    "alive",
    "lives_left",
    "lives_max",
    "golden_lives",
    "temper",
    "passes",
    "exacts",
    "explosions",
    "last_guess",
)


def build_player_combat_state(players: list) -> dict:
    """Serialize authoritative per-player combat stats into trial_rooms.game_state['p_state']."""
    out = {}
    for pl in (players or []):
        if not isinstance(pl, dict):
            continue
        pid = str(pl.get("player_id", "") or "").strip()
        if not pid:
            continue
        out[pid] = {
            "alive": bool(pl.get("alive", True)),
            "lives_left": int(pl.get("lives_left", 0) or 0),
            "lives_max": int(pl.get("lives_max", 3) or 3),
            "golden_lives": int(pl.get("golden_lives", 0) or 0),
            "temper": round(float(pl.get("temper", 0.0) or 0.0), 1),
            "passes": int(pl.get("passes", 0) or 0),
            "exacts": int(pl.get("exacts", 0) or 0),
            "explosions": int(pl.get("explosions", 0) or 0),
            "last_guess": dict(pl.get("last_guess") or {}) if isinstance(pl.get("last_guess"), dict) else {},
        }
    return out


def overlay_player_combat_state(room: dict | None, players: list | None) -> list:
    """
    Overlay authoritative trial_rooms.game_state['p_state'] onto trial_players rows
    during active/finished matches so hearts, eliminations, and temper can NEVER
    revert from async or stale trial_players reads.
    """
    plist = [dict(p) for p in (players or []) if isinstance(p, dict)]
    if not isinstance(room, dict):
        return plist
    if room.get("status") not in ("playing", "finished"):
        return plist
    gs = room.get("game_state")
    if not isinstance(gs, dict):
        return plist
    p_state = gs.get("p_state")
    if not isinstance(p_state, dict) or not p_state:
        return plist
    for pl in plist:
        pid = str(pl.get("player_id", "") or "").strip()
        st_row = p_state.get(pid)
        if not isinstance(st_row, dict):
            continue
        for k in COMBAT_PLAYER_FIELDS:
            if k in st_row:
                pl[k] = dict(st_row[k]) if isinstance(st_row[k], dict) else st_row[k]
    return plist


def get_room_state(code: str) -> tuple:
    """Fetch authoritative {room, players} snapshot for a 4-char room code."""
    url, key = _creds()
    if not url or not key:
        return None, "Supabase cloud is not configured."
    c = normalize_code(code)
    if len(c) != 4:
        return None, "Room code must be 4 characters."

    q = urllib.parse.quote(c, safe="")
    # Fetch room & players in parallel to halve Supabase round-trip latency!
    with ThreadPoolExecutor(max_workers=2) as pool:
        f_room = pool.submit(_http, "GET", f"{url}/rest/v1/trial_rooms?code=eq.{q}&select=*", key)
        f_players = pool.submit(
            _http,
            "GET",
            f"{url}/rest/v1/trial_players?room_code=eq.{q}&order=seat_idx.asc&select=*",
            key,
        )
        ok_r, rooms, _ = f_room.result()
        ok_p, players, _ = f_players.result()

    if not ok_r:
        return None, f"Failed to load room: {rooms.get('error', 'error')}"
    if not isinstance(rooms, list) or not rooms:
        return None, f"Room “{c}” not found."
    if not ok_p:
        return None, f"Failed to load players: {players.get('error', 'error')}"

    room_row = rooms[0]
    plist = overlay_player_combat_state(room_row, players if isinstance(players, list) else [])
    return {"room": room_row, "players": plist}, ""


def _parse_iso_ts(val: str) -> float:
    try:
        s = str(val or "").strip()
        if not s:
            return 0.0
        if s.endswith("Z"):
            s = s[:-1] + "+00:00"
        return datetime.fromisoformat(s).timestamp()
    except Exception:
        return 0.0


def list_public_rooms(limit: int = 24) -> tuple:
    """Return active Public MoltenTrials rooms (filters out idle/ghost/bot-only/duplicate lobbies)."""
    url, key = _creds()
    if not url or not key:
        return [], "Supabase cloud is not configured."

    now_utc = datetime.now(timezone.utc)
    play_cut = (now_utc - timedelta(minutes=STALE_PLAYING_MINUTES)).isoformat()
    wait_cut_ts = (now_utc - timedelta(minutes=STALE_WAITING_MINUTES)).timestamp()
    q_cut = urllib.parse.quote(play_cut, safe="")
    ok_r, rooms, _ = _http(
        "GET",
        f"{url}/rest/v1/trial_rooms?is_public=eq.true&status=in.(waiting,starting,playing)&updated_at=gte.{q_cut}&order=updated_at.desc&limit={int(limit)}&select=code,host_id,host_name,status,max_seats,settings,updated_at",
        key,
    )
    if not ok_r:
        return [], f"Could not load public rooms: {rooms.get('error', 'error')}"
    if not isinstance(rooms, list) or not rooms:
        return [], ""

    live_rooms = []
    for r in rooms:
        st_val = str(r.get("status", "waiting"))
        upd_ts = _parse_iso_ts(r.get("updated_at", ""))
        if st_val in ("waiting", "starting") and upd_ts > 0 and upd_ts < wait_cut_ts:
            continue
        live_rooms.append(r)

    if not live_rooms:
        return [], ""

    codes = [str(r.get("code", "")) for r in live_rooms if r.get("code")]
    counts = {c: 0 for c in codes}
    human_counts = {c: 0 for c in codes}
    if codes:
        in_list = ",".join(codes)
        q_in = urllib.parse.quote(f"in.({in_list})", safe="(),")
        ok_p, p_rows, _ = _http(
            "GET",
            f"{url}/rest/v1/trial_players?room_code={q_in}&select=room_code,is_bot",
            key,
        )
        if ok_p and isinstance(p_rows, list):
            for pr in p_rows:
                rc = str(pr.get("room_code", ""))
                if rc in counts:
                    counts[rc] += 1
                    if not pr.get("is_bot"):
                        human_counts[rc] += 1

    out = []
    seen_waiting_hosts = set()
    for r in live_rooms:
        c = str(r.get("code", ""))
        occ = counts.get(c, 0)
        h_occ = human_counts.get(c, 0)
        if occ <= 0 or h_occ <= 0:
            continue
        st_val = str(r.get("status", "waiting"))
        h_key = str(r.get("host_id") or r.get("host_name") or "").strip().lower()
        if st_val in ("waiting", "starting") and h_key:
            if h_key in seen_waiting_hosts:
                continue
            seen_waiting_hosts.add(h_key)
        st_cfg = r.get("settings") if isinstance(r.get("settings"), dict) else {}
        out.append({
            "code": c,
            "host_name": str(r.get("host_name", "SMITH")),
            "status": st_val,
            "players_count": occ,
            "max_seats": int(r.get("max_seats", 6)),
            "full": occ >= int(r.get("max_seats", 6)),
            "category_pack": str(st_cfg.get("category_pack", "all")),
            "difficulty": str(st_cfg.get("difficulty", "normal")),
            "start_hearts": int(st_cfg.get("start_hearts", 3)),
            "fuse_sec": int(st_cfg.get("fuse_sec", 16)),
        })
    return out, ""


def create_room(
    host_id: str,
    host_name: str,
    sprite: str = "classic_brown",
    is_public: bool = True,
    settings: dict | None = None,
    preferred_code: str = "",
) -> tuple:
    """Create a brand-new 4-character MoltenTrials room and seat the Host at seat 0."""
    url, key = _creds()
    if not url or not key:
        return None, "Supabase cloud is not configured."

    hid = str(host_id or "").strip()[:48]
    if not hid:
        return None, "Missing player session ID."
    hname = sanitize_name(host_name, "SMITH")
    clean_cfg = sanitize_settings(settings, is_public=bool(is_public))
    sp = sprite if sprite in SPRITE_BY_ID else "classic_brown"

    # Prior-lobby & stale-room cleanup runs asynchronously after creation so Create Lobby has zero pre-delay!

    # Try client-generated preferred_code first (for 0ms seamless lobby entry!), then random fallback codes
    pref = normalize_code(preferred_code)
    cand_codes = ([pref] if len(pref) == 4 else []) + [generate_room_code() for _ in range(6)]
    room_row = None
    last_err = "Failed to allocate room code."
    for code in cand_codes:
        now_iso = _iso_now()
        payload = {
            "code": code,
            "host_id": hid,
            "host_name": hname,
            "is_public": bool(is_public),
            "status": "waiting",
            "max_seats": int(clean_cfg["max_seats"]),
            "settings": clean_cfg,
            "game_state": {"round_idx": 0, "feed": [{"text": f"{hname} opened the Forge Hall.", "ts": int(time.time() * 1000)}]},
            "version": 1,
            "updated_at": now_iso,
        }
        ok, data, status = _http("POST", f"{url}/rest/v1/trial_rooms", key, payload=payload, prefer="return=representation")
        if ok and isinstance(data, list) and data:
            room_row = data[0]
            break
        if status == 409:
            continue
        last_err = data.get("error", f"HTTP {status}") if isinstance(data, dict) else "Create failed"
        break

    if not room_row:
        return None, f"Could not create room: {last_err}"

    code = room_row["code"]
    p_payload = {
        "id": f"{code}:{hid}",
        "room_code": code,
        "player_id": hid,
        "name": hname,
        "sprite": sp,
        "seat_idx": 0,
        "is_host": True,
        "is_bot": False,
        "is_ready": True,
        "alive": True,
        "lives_left": int(clean_cfg["start_hearts"]),
        "lives_max": int(clean_cfg["start_hearts"]),
        "golden_lives": 0,
        "temper": 0.0,
        "last_seen": _iso_now(),
    }
    ok_p, p_data, _ = _http("POST", f"{url}/rest/v1/trial_players", key, payload=p_payload, prefer="return=representation")
    if not ok_p:
        _http("DELETE", f"{url}/rest/v1/trial_rooms?code=eq.{code}", key)
        return None, f"Could not seat host: {p_data.get('error', 'error')}"

    # Prune old waiting lobbies hosted by this player & stale rooms in background (excluding the newly created room!)
    def _bg_create_cleanup(_url=url, _key=key, _hid=hid, _keep_code=code):
        try:
            q_hid = urllib.parse.quote(_hid, safe="")
            q_keep = urllib.parse.quote(_keep_code, safe="")
            _http("DELETE", f"{_url}/rest/v1/trial_rooms?host_id=eq.{q_hid}&status=in.(waiting,starting)&code=neq.{q_keep}", _key, timeout=3.5)
            cut_wait = (datetime.now(timezone.utc) - timedelta(minutes=STALE_WAITING_MINUTES + 1)).isoformat()
            q_w = urllib.parse.quote(cut_wait, safe="")
            _http("DELETE", f"{_url}/rest/v1/trial_rooms?status=in.(waiting,starting)&updated_at=lt.{q_w}&code=neq.{q_keep}", _key, timeout=3.5)
            cutoff = (datetime.now(timezone.utc) - timedelta(hours=STALE_ROOM_HOURS)).isoformat()
            q_cut = urllib.parse.quote(cutoff, safe="")
            _http("DELETE", f"{_url}/rest/v1/trial_rooms?updated_at=lt.{q_cut}&code=neq.{q_keep}", _key, timeout=3.5)
        except Exception:
            pass
    _dispatch_bg(_bg_create_cleanup)

    return {"room": room_row, "players": p_data if isinstance(p_data, list) else []}, ""


def _bump_room(code: str, patch: dict | None = None, cur_version: int | None = None) -> tuple:
    """Fast single-PATCH room version bump when cur_version is already known."""
    url, key = _creds()
    if not url or not key:
        return None, "Supabase cloud is not configured."
    c = normalize_code(code)
    if cur_version is None:
        snap, err = get_room_state(c)
        if err or not snap:
            return None, err or "Room not found."
        cur_version = int(snap["room"].get("version", 1))
    body = dict(patch or {})
    body["version"] = int(cur_version) + 1
    body["updated_at"] = _iso_now()
    q = urllib.parse.quote(c, safe="")
    ok, data, _ = _http("PATCH", f"{url}/rest/v1/trial_rooms?code=eq.{q}", key, payload=body, prefer="return=representation")
    if not ok:
        return None, data.get("error", "Update failed") if isinstance(data, dict) else "Update failed"
    return (data[0] if isinstance(data, list) and data else None), ""


def _bump_room_async(code: str, cur_version: int, patch: dict | None = None) -> dict:
    """Fire-and-forget room version bump in background thread using main-thread credentials."""
    url, key = _creds()
    c = normalize_code(code)
    next_v = int(cur_version or 1) + 1
    now_iso = _iso_now()
    body = dict(patch or {})
    body["version"] = next_v
    body["updated_at"] = now_iso
    if url and key and len(c) == 4:
        def _run(_u=url, _k=key, _c=c, _b=body):
            try:
                q = urllib.parse.quote(_c, safe="")
                _http("PATCH", f"{_u}/rest/v1/trial_rooms?code=eq.{q}", _k, payload=_b, timeout=4.0)
            except Exception:
                pass
        _dispatch_bg(_run)
    return body


def join_room(
    code: str,
    player_id: str,
    name: str,
    sprite: str = "classic_brown",
    is_bot: bool = False,
    prefetched_snap: dict | None = None,
) -> tuple:
    """Seat a player (or bot) into the lowest available seat_idx in 2-3 HTTP calls."""
    url, key = _creds()
    if not url or not key:
        return None, "Supabase cloud is not configured."
    c = normalize_code(code)
    pid = str(player_id or "").strip()[:48]
    if len(c) != 4 or not pid:
        return None, "Enter a valid party code."

    if prefetched_snap and isinstance(prefetched_snap, dict) and prefetched_snap.get("room"):
        snap, err = prefetched_snap, ""
    else:
        snap, err = get_room_state(c)
    if err or not snap:
        return None, err or "Room not found."

    room = snap["room"]
    players = list(snap.get("players") or [])
    pname = sanitize_name(name, "SMITH")
    sp = sprite if sprite in SPRITE_BY_ID else "classic_brown"

    # Re-join if already seated
    existing = next((p for p in players if p.get("player_id") == pid), None)
    if existing:
        q_id = urllib.parse.quote(existing["id"], safe="")
        _http(
            "PATCH",
            f"{url}/rest/v1/trial_players?id=eq.{q_id}",
            key,
            payload={"name": pname, "sprite": sp, "last_seen": _iso_now()},
        )
        existing["name"] = pname
        existing["sprite"] = sp
        return {"room": room, "players": players}, ""

    if room.get("status") not in ("waiting", "starting"):
        return None, f"Room “{c}” is already in a trial."

    max_seats = int(room.get("max_seats", 6))
    used_seats = {int(p.get("seat_idx", -1)) for p in players}
    open_seat = next((s for s in range(max_seats) if s not in used_seats), None)
    if open_seat is None:
        return None, f"Room “{c}” is full ({len(players)}/{max_seats})."

    st_cfg = room.get("settings") if isinstance(room.get("settings"), dict) else DEFAULT_SETTINGS
    hearts = int(st_cfg.get("start_hearts", 3))
    p_payload = {
        "id": f"{c}:{pid}",
        "room_code": c,
        "player_id": pid,
        "name": pname,
        "sprite": sp,
        "seat_idx": open_seat,
        "is_host": False,
        "is_bot": bool(is_bot),
        "is_ready": True,
        "alive": True,
        "lives_left": hearts,
        "lives_max": hearts,
        "golden_lives": 0,
        "temper": 0.0,
        "last_seen": _iso_now(),
    }
    ok_ins, res_ins, st_ins = _http("POST", f"{url}/rest/v1/trial_players", key, payload=p_payload, prefer="return=representation")
    if not ok_ins:
        if st_ins == 409 and prefetched_snap is not None:
            return join_room(c, pid, pname, sprite=sp, is_bot=is_bot, prefetched_snap=None)
        return None, f"Could not join room: {res_ins.get('error', 'seat conflict')}"

    new_row = res_ins[0] if isinstance(res_ins, list) and res_ins else p_payload
    players.append(new_row)
    players.sort(key=lambda p: int(p.get("seat_idx", 0)))
    bump_patch = _bump_room_async(c, int(room.get("version", 1)))
    room_out = dict(room)
    room_out.update(bump_patch)
    return {"room": room_out, "players": players}, ""


def leave_room(code: str, player_id: str, creds: tuple | None = None) -> tuple:
    """Remove player from room; promote next human host or delete empty room."""
    url, key = creds if (creds and creds[0] and creds[1]) else _creds()
    if not url or not key:
        return False, "Supabase cloud is not configured."
    c = normalize_code(code)
    pid = str(player_id or "").strip()[:48]
    if len(c) != 4 or not pid:
        return True, ""

    if creds and creds[0] and creds[1]:
        q_c0 = urllib.parse.quote(c, safe="")
        ok_r0, rooms0, _ = _http("GET", f"{url}/rest/v1/trial_rooms?code=eq.{q_c0}&select=*", key)
        ok_p0, players0, _ = _http("GET", f"{url}/rest/v1/trial_players?room_code=eq.{q_c0}&order=seat_idx.asc&select=*", key)
        if not ok_r0 or not isinstance(rooms0, list) or not rooms0 or not ok_p0:
            return True, ""
        snap, err = {"room": rooms0[0], "players": players0 if isinstance(players0, list) else []}, ""
    else:
        snap, err = get_room_state(c)
    if err or not snap:
        return True, ""

    room = snap["room"]
    players = snap["players"]
    target_row = next((p for p in players if p.get("player_id") == pid), None)
    if target_row:
        q_id = urllib.parse.quote(target_row["id"], safe="")
        _http("DELETE", f"{url}/rest/v1/trial_players?id=eq.{q_id}", key)

    remaining = [p for p in players if p.get("player_id") != pid]
    humans = [p for p in remaining if not p.get("is_bot")]
    if not humans:
        q_c = urllib.parse.quote(c, safe="")
        _http("DELETE", f"{url}/rest/v1/trial_rooms?code=eq.{q_c}", key)
        return True, ""

    # Keep exited players visible as floating Forge Spirits during an active match!
    patch = {}
    if target_row and room.get("status") == "playing":
        gs = dict(room.get("game_state") or {})
        spirits = [s for s in (gs.get("exited_spirits") or []) if isinstance(s, dict) and s.get("player_id") != pid]
        spirits.append({
            "player_id": pid,
            "name": str(target_row.get("name", "SMITH") or "SMITH"),
            "sprite": str(target_row.get("sprite", "classic_brown") or "classic_brown"),
            "seat_idx": int(target_row.get("seat_idx", 0) or 0),
            "exited": True,
            "ts": int(time.time() * 1000),
        })
        gs["exited_spirits"] = spirits
        if isinstance(gs.get("p_state"), dict) and pid in gs["p_state"]:
            ps_copy = dict(gs["p_state"])
            ps_copy.pop(pid, None)
            gs["p_state"] = ps_copy
        patch["game_state"] = gs

    cur_v = int(room.get("version", 1))
    if room.get("host_id") == pid:
        new_host = humans[0]
        q_nh = urllib.parse.quote(new_host["id"], safe="")
        _http("PATCH", f"{url}/rest/v1/trial_players?id=eq.{q_nh}", key, payload={"is_host": True, "is_ready": True})
        patch["host_id"] = new_host["player_id"]
        patch["host_name"] = new_host["name"]
    body_b = dict(patch)
    body_b["version"] = cur_v + 1
    body_b["updated_at"] = _iso_now()
    q_cb = urllib.parse.quote(c, safe="")
    _http("PATCH", f"{url}/rest/v1/trial_rooms?code=eq.{q_cb}", key, payload=body_b, timeout=4.0)
    return True, ""


def leave_room_async(code: str, player_id: str) -> None:
    """Fire-and-forget room departure using main-thread credentials so leaving NEVER blocks the next Create/Join!"""
    c = normalize_code(code)
    pid = str(player_id or "").strip()[:48]
    if len(c) != 4 or not pid:
        return
    creds = _creds()
    if not creds[0] or not creds[1]:
        return
    def _run(_c=c, _pid=pid, _creds=creds):
        try:
            leave_room(_c, _pid, creds=_creds)
        except Exception:
            pass
    _dispatch_bg(_run)


def update_room_settings(
    code: str,
    host_id: str,
    is_public=None,
    settings: dict | None = None,
    cached_snap: dict | None = None,
) -> tuple:
    """Fast Host-only settings update (1 HTTP PATCH when hearts unchanged, 2 when hearts change)."""
    url, key = _creds()
    if not url or not key:
        return None, "Supabase cloud is not configured."
    c = normalize_code(code)
    if cached_snap and isinstance(cached_snap, dict) and cached_snap.get("room") and cached_snap["room"].get("code") == c:
        snap, err = cached_snap, ""
    else:
        snap, err = get_room_state(c)
    if err or not snap:
        return None, err or "Room not found."

    room = snap["room"]
    players = list(snap.get("players") or [])
    if room.get("host_id") != str(host_id or ""):
        return None, "Only the room Host can modify settings."
    if room.get("status") not in ("waiting", "starting"):
        return None, "Cannot change settings while a trial is active."

    old_cfg = room.get("settings") if isinstance(room.get("settings"), dict) else {}
    old_hearts = int(old_cfg.get("start_hearts", 3))
    next_public = bool(room.get("is_public", True)) if is_public is None else bool(is_public)
    merged_raw = dict(old_cfg)
    if isinstance(settings, dict):
        merged_raw.update(settings)
    clean_cfg = sanitize_settings(merged_raw, is_public=next_public)

    min_seats_needed = max([2] + [int(p.get("seat_idx", 0)) + 1 for p in players])
    clean_cfg["max_seats"] = max(clean_cfg["max_seats"], min_seats_needed)

    bumped, b_err = _bump_room(
        c,
        {
            "is_public": next_public,
            "max_seats": int(clean_cfg["max_seats"]),
            "settings": clean_cfg,
        },
        cur_version=int(room.get("version", 1)),
    )
    if b_err:
        return None, b_err

    new_hearts = int(clean_cfg["start_hearts"])
    if new_hearts != old_hearts:
        q_c = urllib.parse.quote(c, safe="")
        _http(
            "PATCH",
            f"{url}/rest/v1/trial_players?room_code=eq.{q_c}",
            key,
            payload={"lives_left": new_hearts, "lives_max": new_hearts, "golden_lives": 0, "temper": 0.0},
        )
        for pl in players:
            pl["lives_left"] = new_hearts
            pl["lives_max"] = new_hearts
            pl["golden_lives"] = 0
            pl["temper"] = 0.0

    return {"room": bumped or {**room, "is_public": next_public, "max_seats": int(clean_cfg["max_seats"]), "settings": clean_cfg}, "players": players}, ""


def set_player_ready(code: str, player_id: str, ready: bool) -> tuple:
    url, key = _creds()
    if not url or not key:
        return None, "Supabase cloud is not configured."
    c = normalize_code(code)
    q_id = urllib.parse.quote(f"{c}:{player_id}", safe="")
    ok, res, _ = _http(
        "PATCH",
        f"{url}/rest/v1/trial_players?id=eq.{q_id}",
        key,
        payload={"is_ready": bool(ready), "last_seen": _iso_now()},
    )
    if not ok:
        return None, res.get("error", "Ready update failed") if isinstance(res, dict) else "Ready update failed"
    _bump_room(c)
    return get_room_state(c)


def set_player_sprite(code: str, player_id: str, sprite: str, cached_snap: dict | None = None) -> tuple:
    """Fast 2-HTTP-call sprite update (no redundant room re-fetch!)."""
    url, key = _creds()
    if not url or not key:
        return None, "Supabase cloud is not configured."
    c = normalize_code(code)
    sp = sprite if sprite in SPRITE_BY_ID else "classic_brown"
    q_id = urllib.parse.quote(f"{c}:{player_id}", safe="")
    ok, res, _ = _http(
        "PATCH",
        f"{url}/rest/v1/trial_players?id=eq.{q_id}",
        key,
        payload={"sprite": sp, "last_seen": _iso_now()},
    )
    if not ok:
        return None, res.get("error", "Sprite update failed") if isinstance(res, dict) else "Sprite update failed"
    if cached_snap and isinstance(cached_snap, dict) and cached_snap.get("room") and cached_snap["room"].get("code") == c:
        room = cached_snap["room"]
        players = list(cached_snap.get("players") or [])
        for pl in players:
            if pl.get("player_id") == player_id:
                pl["sprite"] = sp
        bump_patch = _bump_room_async(c, int(room.get("version", 1)))
        room_out = dict(room)
        room_out.update(bump_patch)
        return {"room": room_out, "players": players}, ""
    _bump_room(c)
    return get_room_state(c)


def add_bot(code: str, host_id: str, cached_snap: dict | None = None) -> tuple:
    """Fast Host-only bot seating (2-3 HTTP calls instead of 10!)."""
    c = normalize_code(code)
    if cached_snap and isinstance(cached_snap, dict) and cached_snap.get("room") and cached_snap["room"].get("code") == c:
        snap, err = cached_snap, ""
    else:
        snap, err = get_room_state(c)
    if err or not snap:
        return None, err or "Room not found."
    room = snap["room"]
    if room.get("host_id") != str(host_id or ""):
        return None, "Only the Host can add bots."
    if room.get("is_public"):
        return None, "Bots are only available in Private lobbies."

    existing_names = {str(p.get("name", "")) for p in (snap.get("players") or [])}
    bot_name = next((bn for bn in BOT_NAMES if bn not in existing_names), f"BOT-{random.randint(10, 99)}")
    bot_id = f"bot_{int(time.time() * 1000) % 100000}_{random.randint(10, 99)}"
    starter_sprites = [s["id"] for s in TRIAL_SPRITES if not s.get("gacha")]
    return join_room(c, bot_id, bot_name, sprite=random.choice(starter_sprites), is_bot=True, prefetched_snap=snap)


def remove_bot(
    code: str,
    host_id: str,
    bot_player_id: str,
    cached_snap: dict | None = None,
    extra_bot_ids: list | None = None,
) -> tuple:
    """Instant (<1ms) Host-only bot removal: commits DELETE + version bump sequentially in background."""
    url, key = _creds()
    if not url or not key:
        return None, "Supabase cloud is not configured."
    c = normalize_code(code)
    if cached_snap and isinstance(cached_snap, dict) and cached_snap.get("room") and cached_snap["room"].get("code") == c:
        snap, err = cached_snap, ""
    else:
        snap, err = get_room_state(c)
    if err or not snap:
        return None, err or "Room not found."
    room = snap["room"]
    players = list(snap.get("players") or [])
    if room.get("host_id") != str(host_id or ""):
        return None, "Only the Host can remove bots."

    target_ids = set()
    if bot_player_id:
        target_ids.add(str(bot_player_id).strip())
    if isinstance(extra_bot_ids, list):
        for bid in extra_bot_ids:
            s = str(bid or "").strip()
            if s:
                target_ids.add(s)

    bot_rows = [p for p in players if p.get("is_bot") and str(p.get("player_id", "")) in target_ids]
    if not bot_rows:
        return {"room": room, "players": players}, ""

    del_row_ids = [str(b["id"]) for b in bot_rows if b.get("id")]
    del_pids = {str(b.get("player_id", "")) for b in bot_rows}
    players = [p for p in players if str(p.get("player_id", "")) not in del_pids]

    next_v = int(room.get("version", 1)) + 1
    now_iso = _iso_now()
    room_out = dict(room)
    room_out["version"] = next_v
    room_out["updated_at"] = now_iso

    def _bg_del(_u=url, _k=key, _c=c, _rids=del_row_ids, _nv=next_v, _ts=now_iso):
        try:
            for rid in _rids:
                q_id = urllib.parse.quote(rid, safe="")
                _http("DELETE", f"{_u}/rest/v1/trial_players?id=eq.{q_id}", _k, timeout=4.5)
            q_c = urllib.parse.quote(_c, safe="")
            _http(
                "PATCH",
                f"{_u}/rest/v1/trial_rooms?code=eq.{q_c}",
                _k,
                payload={"version": _nv, "updated_at": _ts},
                timeout=4.0,
            )
        except Exception:
            pass

    _dispatch_bg(_bg_del)

    return {"room": room_out, "players": players}, ""


def update_room_game_state(code: str, status: str | None = None, game_state: dict | None = None) -> tuple:
    """Authoritative turn/game-state patch helper."""
    patch = {}
    if status is not None:
        patch["status"] = str(status)
    if game_state is not None:
        patch["game_state"] = game_state
    return _bump_room(code, patch)


def update_player_game_state(code: str, player_id: str, patch: dict, creds: tuple | None = None) -> tuple:
    """Authoritative per-player state update (hearts, temper, passes, last_guess)."""
    url, key = creds if (creds and creds[0] and creds[1]) else _creds()
    if not url or not key:
        return False, "Supabase cloud is not configured."
    c = normalize_code(code)
    q_id = urllib.parse.quote(f"{c}:{player_id}", safe="")
    body = dict(patch or {})
    body["last_seen"] = _iso_now()
    ok, res, _ = _http("PATCH", f"{url}/rest/v1/trial_players?id=eq.{q_id}", key, payload=body)
    if not ok:
        return False, res.get("error", "Player patch failed") if isinstance(res, dict) else "Player patch failed"
    return True, ""


def update_player_game_state_async(code: str, player_id: str, patch: dict) -> None:
    """
    Background player row PATCH after atomic trial_rooms commit.
    CRITICAL: Captures Supabase (url, key) on the calling main Streamlit thread BEFORE
    handing off to _BG_POOL, because worker threads have no Streamlit ScriptRunContext!
    """
    c = normalize_code(code)
    pid = str(player_id or "").strip()
    body_copy = dict(patch or {})
    if not c or not pid:
        return
    creds = _creds()
    if not creds[0] or not creds[1]:
        return
    _dispatch_bg(update_player_game_state, c, pid, body_copy, creds)


def reset_room_players_for_match(code: str, start_hearts: int, mark_ready: bool = False) -> tuple:
    """Reset all seated players' match counters in 1 PATCH and return fresh rows."""
    url, key = _creds()
    if not url or not key:
        return False, "Supabase cloud is not configured.", []
    c = normalize_code(code)
    q_c = urllib.parse.quote(c, safe="")
    hearts = max(1, min(5, int(start_hearts or 3)))
    payload = {
        "alive": True,
        "lives_left": hearts,
        "lives_max": hearts,
        "golden_lives": 0,
        "temper": 0.0,
        "passes": 0,
        "exacts": 0,
        "explosions": 0,
        "last_guess": {},
        "last_seen": _iso_now(),
    }
    if mark_ready:
        payload["is_ready"] = True
    ok, res, _ = _http(
        "PATCH",
        f"{url}/rest/v1/trial_players?room_code=eq.{q_c}",
        key,
        payload=payload,
        prefer="return=representation",
    )
    if not ok:
        return False, (res.get("error", "Player reset failed") if isinstance(res, dict) else "Player reset failed"), []
    rows = sorted(res, key=lambda p: int(p.get("seat_idx", 0))) if isinstance(res, list) else []
    return True, "", rows


def compact_seats_for_match(code: str, players: list) -> list:
    """Auto-adjust unfilled seats 0..N-1 cleanly (skips HTTP calls if already contiguous)."""
    url, key = _creds()
    ordered = sorted(list(players or []), key=lambda p: int(p.get("seat_idx", 0)))
    for new_idx, pl in enumerate(ordered):
        old_idx = int(pl.get("seat_idx", new_idx))
        if old_idx != new_idx:
            if url and key and pl.get("id"):
                q_id = urllib.parse.quote(str(pl["id"]), safe="")
                _http("PATCH", f"{url}/rest/v1/trial_players?id=eq.{q_id}", key, payload={"seat_idx": new_idx})
            pl["seat_idx"] = new_idx
    return ordered


def update_room_game_state_atomic(
    code: str,
    expected_version: int,
    status: str | None = None,
    game_state: dict | None = None,
    max_seats: int | None = None,
) -> tuple:
    """Optimistic-concurrency update on trial_rooms using version=eq.{expected_version}."""
    url, key = _creds()
    if not url or not key:
        return None, "Supabase cloud is not configured.", False
    c = normalize_code(code)
    q_c = urllib.parse.quote(c, safe="")
    body = {
        "version": int(expected_version) + 1,
        "updated_at": _iso_now(),
    }
    if status is not None:
        body["status"] = str(status)
    if game_state is not None:
        body["game_state"] = game_state
    if max_seats is not None:
        body["max_seats"] = max(2, min(8, int(max_seats)))

    ok, data, _ = _http(
        "PATCH",
        f"{url}/rest/v1/trial_rooms?code=eq.{q_c}&version=eq.{int(expected_version)}",
        key,
        payload=body,
        prefer="return=representation",
    )
    if not ok:
        return None, (data.get("error", "Update failed") if isinstance(data, dict) else "Update failed"), False
    if not isinstance(data, list) or not data:
        return None, "State already updated by another player.", True
    return data[0], "", False


def run_diagnostics() -> dict:
    """
    End-to-end health check for Chunk 2:
    Creates a temporary Private room, reads it back, joins a test bot, updates settings,
    and deletes it cleanly so zero junk rows remain in Supabase.
    """
    if not is_cloud_ready():
        return {"ok": False, "msg": "Supabase [supabase] url/key not configured in Streamlit Secrets."}

    test_host = f"diag_{int(time.time())}"
    snap, err = create_room(test_host, "DIAG-SMITH", sprite="ember_red", is_public=False)
    if err or not snap:
        return {"ok": False, "msg": f"DB schema check failed: {err}"}

    code = snap["room"]["code"]
    try:
        snap2, err2 = add_bot(code, test_host)
        if err2 or not snap2 or len(snap2["players"]) != 2:
            return {"ok": False, "msg": f"Bot join check failed on {code}: {err2}"}

        snap3, err3 = update_room_settings(code, test_host, is_public=False, settings={"fuse_sec": 12, "start_hearts": 4})
        if err3 or not snap3 or snap3["room"]["settings"].get("fuse_sec") != 12:
            return {"ok": False, "msg": f"Settings update check failed: {err3}"}
    finally:
        leave_room(code, test_host)

    return {
        "ok": True,
        "code": code,
        "msg": f"MoltenTrials DB OK! (trial_rooms + trial_players CRUD verified via room {code})",
    }
