# ---------------------------------------------------------------------------
# auth_store.py — Supabase GoTrue Auth & Per-User Cloud Profile Storage
#
# Zero extra dependencies! Uses Python's standard urllib.request with the
# exact same [supabase] url & anon key from Streamlit Secrets / env vars.
# Handles Sign Up, Login, Refresh Token, Forgot Password, and per-user
# profile persistence in public.profiles (strictly isolated by auth.uid()).
# ---------------------------------------------------------------------------
import json
import urllib.error
import urllib.parse
import urllib.request

import leaderboard_store


def is_auth_enabled() -> bool:
    return leaderboard_store.is_cloud_enabled()


def _creds():
    return leaderboard_store._supabase_creds()


def _http_json(method: str, endpoint: str, headers: dict, payload=None, timeout: int = 8) -> tuple:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(endpoint, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8").strip()
            return True, (json.loads(raw) if raw else {}), resp.status
    except urllib.error.HTTPError as e:
        try:
            raw = e.read().decode("utf-8").strip()
            body = json.loads(raw) if raw else {}
        except Exception:
            body = {}
        msg = (
            body.get("msg")
            or body.get("error_description")
            or body.get("message")
            or body.get("error")
            or f"Request failed ({e.code})"
        )
        return False, {"error": str(msg), "status": e.code, "raw": body}, e.code
    except Exception as e:
        return False, {"error": f"Connection error: {e}"}, 0


def _auth_headers(key: str, access_token: str = "") -> dict:
    return {
        "apikey": key,
        "Authorization": f"Bearer {access_token or key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }


def signup(email: str, password: str, nickname: str) -> dict:
    """Register a new account via Supabase Auth."""
    url, key = _creds()
    if not url or not key:
        return {"ok": False, "error": "Cloud accounts require Supabase Secrets. Use Guest Mode for offline play."}
    email = (email or "").strip().lower()
    nickname = (nickname or "").strip()[:20]
    if not nickname:
        return {"ok": False, "error": "Please enter a nickname."}
    if "@" not in email or "." not in email.split("@")[-1]:
        return {"ok": False, "error": "Please enter a valid email address."}
    if len(password or "") < 6:
        return {"ok": False, "error": "Password must be at least 6 characters."}

    ok, data, _ = _http_json(
        "POST",
        f"{url}/auth/v1/signup",
        _auth_headers(key),
        {"email": email, "password": password, "data": {"nickname": nickname}},
    )
    if not ok:
        return {"ok": False, "error": data.get("error", "Sign up failed.")}

    user = data.get("user") or (data if data.get("id") else {})
    uid = str(user.get("id", "") or "")
    token = str(data.get("access_token", "") or "")
    refresh = str(data.get("refresh_token", "") or "")
    if not token:
        # Supabase email confirmation is enabled on this project
        return {
            "ok": True,
            "needs_confirm": True,
            "message": "Account created! Check your email to confirm your address, then log in.",
        }
    return {
        "ok": True,
        "needs_confirm": False,
        "user_id": uid,
        "email": str(user.get("email", email) or email),
        "nickname": nickname,
        "access_token": token,
        "refresh_token": refresh,
    }


def login(email: str, password: str) -> dict:
    """Authenticate an existing account with email + password."""
    url, key = _creds()
    if not url or not key:
        return {"ok": False, "error": "Cloud accounts require Supabase Secrets. Use Guest Mode for offline play."}
    email = (email or "").strip().lower()
    if not email or not password:
        return {"ok": False, "error": "Enter both email and password."}

    ok, data, _ = _http_json(
        "POST",
        f"{url}/auth/v1/token?grant_type=password",
        _auth_headers(key),
        {"email": email, "password": password},
    )
    if not ok:
        err = data.get("error", "Invalid login credentials.")
        if "invalid" in err.lower():
            err = "Incorrect email or password."
        elif "confirm" in err.lower():
            err = "Please confirm your email address first before logging in."
        return {"ok": False, "error": err}

    user = data.get("user") or {}
    meta = user.get("user_metadata") or {}
    uid = str(user.get("id", "") or "")
    token = str(data.get("access_token", "") or "")
    refresh = str(data.get("refresh_token", "") or "")
    nick = str(meta.get("nickname", "") or email.split("@")[0])[:20]
    return {
        "ok": True,
        "user_id": uid,
        "email": str(user.get("email", email) or email),
        "nickname": nick,
        "access_token": token,
        "refresh_token": refresh,
    }


def refresh_session(refresh_token: str) -> dict:
    """Refresh an expired Supabase access token cleanly."""
    url, key = _creds()
    if not url or not key or not refresh_token:
        return {"ok": False}
    ok, data, _ = _http_json(
        "POST",
        f"{url}/auth/v1/token?grant_type=refresh_token",
        _auth_headers(key),
        {"refresh_token": refresh_token},
    )
    if not ok or not data.get("access_token"):
        return {"ok": False}
    user = data.get("user") or {}
    meta = user.get("user_metadata") or {}
    email = str(user.get("email", "") or "")
    nick = str(meta.get("nickname", "") or (email.split("@")[0] if email else "SMITH"))[:20]
    return {
        "ok": True,
        "user_id": str(user.get("id", "") or ""),
        "email": email,
        "nickname": nick,
        "access_token": str(data.get("access_token", "") or ""),
        "refresh_token": str(data.get("refresh_token", refresh_token) or refresh_token),
    }


def forgot_password(email: str) -> dict:
    """Send a Supabase password-recovery email."""
    url, key = _creds()
    if not url or not key:
        return {"ok": False, "error": "Cloud accounts require Supabase Secrets."}
    email = (email or "").strip().lower()
    if "@" not in email or "." not in email.split("@")[-1]:
        return {"ok": False, "error": "Please enter a valid email address."}
    ok, data, _ = _http_json(
        "POST",
        f"{url}/auth/v1/recover",
        _auth_headers(key),
        {"email": email},
    )
    if not ok:
        return {"ok": False, "error": data.get("error", "Could not send reset email.")}
    return {
        "ok": True,
        "message": "Reset link sent! Check your inbox (and spam folder) to set a new password.",
    }


def load_cloud_profile(user_id: str, access_token: str) -> dict:
    """Fetch this authenticated user's saved profile from public.profiles."""
    url, key = _creds()
    if not url or not key or not user_id or not access_token:
        return {}
    uid_q = urllib.parse.quote(user_id, safe="")
    ok, rows, _ = _http_json(
        "GET",
        f"{url}/rest/v1/profiles?user_id=eq.{uid_q}&select=nickname,data&limit=1",
        _auth_headers(key, access_token),
    )
    if ok and isinstance(rows, list) and rows:
        row = rows[0]
        blob = row.get("data") if isinstance(row.get("data"), dict) else {}
        if row.get("nickname"):
            blob["name"] = str(row["nickname"])[:20]
        return blob
    return {}


def save_cloud_profile(user_id: str, access_token: str, nickname: str, blob: dict) -> bool:
    """Upsert this authenticated user's profile in public.profiles."""
    url, key = _creds()
    if not url or not key or not user_id or not access_token:
        return False
    headers = _auth_headers(key, access_token)
    headers["Prefer"] = "resolution=merge-duplicates,return=minimal"
    payload = {
        "user_id": user_id,
        "nickname": str(nickname or blob.get("name", "SMITH"))[:20] or "SMITH",
        "data": blob if isinstance(blob, dict) else {},
    }
    ok, _, _ = _http_json("POST", f"{url}/rest/v1/profiles", headers, payload)
    return ok
