"""Build & Win football auction application.

The browser game is intentionally client-side for the current prototype. This
Flask entry point serves the structured frontend and provides a health route so
the app can be run consistently in development or deployment.
"""

from __future__ import annotations

import os
import time
import hmac
import secrets
import json
import urllib.request
import urllib.error
from urllib.parse import parse_qs
from threading import Lock
from functools import wraps
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request, redirect, url_for, session, abort
import redis
from werkzeug.security import check_password_hash


BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

SECRET_KEY = os.environ.get("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is required. Copy .env.example to .env and configure it.")

ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD_HASH = os.environ.get("ADMIN_PASSWORD_HASH", "")
COOKIE_SECURE = os.environ.get("COOKIE_SECURE", "0") == "1"

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)


class VercelRewritePath:
    """Restore the public path after Vercel rewrites it to this function."""

    def __init__(self, wrapped_app):
        self.wrapped_app = wrapped_app

    def __call__(self, environ, start_response):
        if environ.get("PATH_INFO") == "/api/index.py":
            original = parse_qs(environ.get("QUERY_STRING", ""), keep_blank_values=True).get("_vercel_path")
            if original:
                environ["PATH_INFO"] = "/" + original[0].lstrip("/")
        return self.wrapped_app(environ, start_response)


app.wsgi_app = VercelRewritePath(app.wsgi_app)
app.config.update(
    SECRET_KEY=SECRET_KEY,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=COOKIE_SECURE,
    SESSION_COOKIE_SAMESITE="Lax",
    # A room snapshot includes the full 99-player pool (about 30 KB initially).
    MAX_CONTENT_LENGTH=1024 * 1024,
)

# This is intentionally small and process-local. It protects the prototype
# login from repeated guesses; production deployments should use a shared
# rate limiter at the reverse proxy or platform edge.
LOGIN_WINDOW_SECONDS = 15 * 60
LOGIN_MAX_ATTEMPTS = 5
login_attempts: dict[str, list[float]] = {}

# Shared room state for the running Flask instance. This lets separate phones
# use the same room instead of relying on browser-local storage. A production
# deployment with multiple workers should move this store to Redis or a DB.
ROOM_TTL_SECONDS = 24 * 60 * 60
room_store: dict[str, dict] = {}
room_store_lock = Lock()
ROOM_REDIS_URL = os.environ.get("UPSTASH_REDIS_REST_URL") or os.environ.get("KV_REST_API_URL")
ROOM_REDIS_TOKEN = os.environ.get("UPSTASH_REDIS_REST_TOKEN") or os.environ.get("KV_REST_API_TOKEN")
ROOM_REDIS_TCP_URL = os.environ.get("REDIS_URL")
USE_REDIS_ROOMS = bool(os.environ.get("VERCEL")) or os.environ.get("ROOM_STORAGE") == "redis"
redis_client = redis.Redis.from_url(
    ROOM_REDIS_TCP_URL, decode_responses=True, socket_connect_timeout=3, socket_timeout=3
) if ROOM_REDIS_TCP_URL else None


def admin_required(view):
    """Require a server-side authenticated admin session."""

    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("admin_authenticated"):
            return redirect(url_for("admin_login", next=request.path))
        return view(*args, **kwargs)

    return wrapped


def is_login_rate_limited(ip_address: str) -> bool:
    now = time.time()
    recent = [stamp for stamp in login_attempts.get(ip_address, []) if now - stamp < LOGIN_WINDOW_SECONDS]
    login_attempts[ip_address] = recent
    return len(recent) >= LOGIN_MAX_ATTEMPTS


def record_login_attempt(ip_address: str) -> None:
    login_attempts.setdefault(ip_address, []).append(time.time())


@app.after_request
def add_security_headers(response):
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    response.headers.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
    return response

@app.route("/")
@app.route("/api/index")
@app.route("/api/index.py")
def home():
    """Render the football auction application."""
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "build-and-win"})


def normalize_room_code(value: str) -> str:
    return str(value or "").strip().upper()


def prune_rooms() -> None:
    cutoff = time.time() - ROOM_TTL_SECONDS
    stale = [code for code, room in room_store.items() if room.get("updated_at", 0) < cutoff]
    for code in stale:
        room_store.pop(code, None)


def redis_room_key(code: str) -> str:
    return "build-win:room:" + code


def restore_snapshot_arrays(snapshot: dict) -> dict:
    """Redis Lua's cjson turns empty arrays into objects when it rewrites a room."""
    for owner in snapshot.get("owners", {}).values():
        if owner.get("roster") == {}:
            owner["roster"] = []
    bracket = snapshot.get("bracket") or {}
    for round_name in ("qf", "sf"):
        if bracket.get(round_name) == {}:
            bracket[round_name] = []
    return snapshot


def redis_command(command: list) -> object | None:
    if redis_client is not None:
        try:
            result = redis_client.execute_command(*command)
            return "OK" if result is True else result
        except (redis.exceptions.RedisError, OSError, ValueError) as exc:
            raise RuntimeError("Room storage is unavailable") from exc
    try:
        req = urllib.request.Request(
            ROOM_REDIS_URL,
            data=json.dumps(command).encode("utf-8"),
            headers={"Authorization": "Bearer " + ROOM_REDIS_TOKEN, "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=3) as response:
            body = json.loads(response.read().decode("utf-8"))
            if body.get("error"):
                raise RuntimeError("Room storage rejected the request")
            return body.get("result")
    except (OSError, ValueError, urllib.error.URLError) as exc:
        raise RuntimeError("Room storage is unavailable") from exc


@app.errorhandler(RuntimeError)
def room_storage_error(error):
    return jsonify({"error": str(error)}), 503


def check_room_storage() -> None:
    if USE_REDIS_ROOMS and not redis_client and (not ROOM_REDIS_URL or not ROOM_REDIS_TOKEN):
        raise RuntimeError("Shared room storage is not configured")


def get_room_record(code: str) -> dict | None:
    check_room_storage()
    if USE_REDIS_ROOMS:
        result = redis_command(["GET", redis_room_key(code)])
        if not result:
            return None
        try:
            room = json.loads(result)
            room["snapshot"] = restore_snapshot_arrays(room["snapshot"])
            return room
        except (TypeError, ValueError):
            return None
    with room_store_lock:
        prune_rooms()
        return room_store.get(code)


def create_room_record(code: str, record: dict) -> bool:
    check_room_storage()
    record["updated_at"] = time.time()
    if USE_REDIS_ROOMS:
        result = redis_command(["SET", redis_room_key(code), json.dumps(record),
                                "EX", ROOM_TTL_SECONDS, "NX"])
        return result == "OK"
    with room_store_lock:
        prune_rooms()
        if code in room_store:
            return False
        room_store[code] = record
        return True


def update_room_snapshot(code: str, payload: dict, expected_revision: int) -> tuple[int, dict | None]:
    """Replace a snapshot only if it is based on the latest room revision."""
    check_room_storage()
    if USE_REDIS_ROOMS:
        script = """
        local raw = redis.call('GET', KEYS[1])
        if not raw then return -1 end
        local room = cjson.decode(raw)
        if tonumber(room.revision or 0) ~= tonumber(ARGV[1]) then return 0 end
        room.snapshot = cjson.decode(ARGV[2])
        room.revision = tonumber(ARGV[1]) + 1
        room.updated_at = tonumber(ARGV[3])
        redis.call('SET', KEYS[1], cjson.encode(room), 'EX', tonumber(ARGV[4]))
        return 1
        """
        result = redis_command(["EVAL", script, 1, redis_room_key(code), expected_revision,
                                json.dumps(payload), time.time(), ROOM_TTL_SECONDS])
        if result == -1:
            return 404, None
        if result != 1:
            return 409, None
        return 200, {"revision": expected_revision + 1}
    with room_store_lock:
        prune_rooms()
        room = room_store.get(code)
        if room is None:
            return 404, None
        if room.get("revision", 0) != expected_revision:
            return 409, None
        room["snapshot"] = payload
        room["revision"] = expected_revision + 1
        room["updated_at"] = time.time()
        return 200, {"revision": room["revision"], "memberCount": len(room.get("members", []))}


def claim_room_member(code: str) -> tuple[int, dict | None]:
    """Claim one open owner slot without replacing a concurrent game update."""
    check_room_storage()
    if USE_REDIS_ROOMS:
        script = """
        local raw = redis.call('GET', KEYS[1])
        if not raw then return 'MISSING' end
        local room = cjson.decode(raw)
        local members = room.members or {}
        local claimed = {}
        for _, member in ipairs(members) do claimed[tonumber(member)] = true end
        local slot = nil
        for i = 1, tonumber(room.snapshot.roomSize or 2) do
            if not claimed[i] then slot = i; break end
        end
        if not slot then return 'FULL' end
        table.insert(members, slot)
        table.sort(members)
        room.members = members
        room.updated_at = tonumber(ARGV[1])
        redis.call('SET', KEYS[1], cjson.encode(room), 'EX', tonumber(ARGV[2]))
        return cjson.encode({snapshot=room.snapshot, ownerId=slot,
                             memberCount=#members, revision=room.revision or 0})
        """
        result = redis_command(["EVAL", script, 1, redis_room_key(code), time.time(), ROOM_TTL_SECONDS])
        if result == "MISSING":
            return 404, None
        if result == "FULL":
            return 409, None
        try:
            claimed = json.loads(result)
            claimed["snapshot"] = restore_snapshot_arrays(claimed["snapshot"])
            return 200, claimed
        except (TypeError, ValueError) as exc:
            raise RuntimeError("Room storage returned an invalid response") from exc
    with room_store_lock:
        prune_rooms()
        room = room_store.get(code)
        if not room:
            return 404, None
        members = set(room.get("members", []))
        available = [slot for slot in range(1, int(room["snapshot"].get("roomSize", 2)) + 1)
                     if slot not in members]
        if not available:
            return 409, None
        owner_id = available[0]
        members.add(owner_id)
        room["members"] = sorted(members)
        room["updated_at"] = time.time()
        return 200, {"snapshot": room["snapshot"], "ownerId": owner_id,
                     "memberCount": len(members), "revision": room.get("revision", 0)}


@app.post("/api/rooms")
def create_room_api():
    payload = request.get_json(silent=True) or {}
    code = normalize_room_code(payload.get("roomCode"))
    if not code or len(code) > 32:
        return jsonify({"error": "Invalid room code"}), 400
    if not create_room_record(code, {"snapshot": payload, "members": [1], "revision": 0}):
        return jsonify({"error": "Room code already exists. Create another room."}), 409
    return jsonify({"snapshot": payload, "ownerId": 1, "memberCount": 1, "revision": 0,
                    "serverTimeMs": int(time.time() * 1000)})


@app.post("/api/rooms/<code>/join")
def join_room_api(code: str):
    code = normalize_room_code(code)
    status, result = claim_room_member(code)
    if status == 404:
        return jsonify({"error": "Room not found"}), 404
    if status == 409:
        return jsonify({"error": "Room is full"}), 409
    result["serverTimeMs"] = int(time.time() * 1000)
    return jsonify(result)


@app.get("/api/rooms/<code>")
def get_room_api(code: str):
    code = normalize_room_code(code)
    room = get_room_record(code)
    if not room:
        return jsonify({"error": "Room not found"}), 404
    return jsonify({"snapshot": room["snapshot"], "memberCount": len(room.get("members", [])),
                    "revision": room.get("revision", 0), "serverTimeMs": int(time.time() * 1000)})


@app.put("/api/rooms/<code>")
def update_room_api(code: str):
    code = normalize_room_code(code)
    payload = request.get_json(silent=True) or {}
    if normalize_room_code(payload.get("roomCode")) != code:
        return jsonify({"error": "Room code mismatch"}), 400
    try:
        expected_revision = int(request.headers.get("X-Room-Revision", ""))
    except ValueError:
        return jsonify({"error": "Room revision required"}), 400
    status, result = update_room_snapshot(code, payload, expected_revision)
    if status == 404:
        return jsonify({"error": "Room not found"}), 404
    if status == 409:
        return jsonify({"error": "Room changed on another device. Try again."}), 409
    result["serverTimeMs"] = int(time.time() * 1000)
    return jsonify(result)


@app.route("/admin", methods=["GET", "POST"])
def admin_login():
    """Display the admin login and authenticate without exposing credentials."""

    if session.get("admin_authenticated"):
        return redirect(url_for("admin_dashboard"))

    error = None
    ip_address = request.remote_addr or "unknown"
    if request.method == "POST":
        if is_login_rate_limited(ip_address):
            error = "Too many attempts. Please wait 15 minutes and try again."
        else:
            record_login_attempt(ip_address)
            csrf_token = session.get("admin_csrf_token", "")
            supplied_csrf = request.form.get("csrf_token", "")
            username = request.form.get("username", "")
            password = request.form.get("password", "")
            valid = (
                bool(ADMIN_PASSWORD_HASH)
                and hmac.compare_digest(supplied_csrf, csrf_token)
                and hmac.compare_digest(username, ADMIN_USERNAME)
                and check_password_hash(ADMIN_PASSWORD_HASH, password)
            )
            if valid:
                session.clear()
                session["admin_authenticated"] = True
                session["admin_username"] = ADMIN_USERNAME
                session["admin_csrf_token"] = secrets.token_urlsafe(32)
                login_attempts.pop(ip_address, None)
                next_url = request.args.get("next", "")
                return redirect(next_url if next_url.startswith("/") and not next_url.startswith("//") else url_for("admin_dashboard"))
            error = "Invalid admin credentials."

    session.setdefault("admin_csrf_token", secrets.token_urlsafe(32))
    return render_template("admin_login.html", error=error, csrf_token=session["admin_csrf_token"])


@app.get("/admin/dashboard")
@admin_required
def admin_dashboard():
    return render_template("admin.html", username=session.get("admin_username", ADMIN_USERNAME))


@app.post("/admin/logout")
@admin_required
def admin_logout():
    session.clear()
    return redirect(url_for("admin_login"))

if __name__ == "__main__":
    app.run(
        host=os.environ.get("FLASK_HOST", "127.0.0.1"),
        port=int(os.environ.get("FLASK_PORT", "5000")),
        debug=os.environ.get("FLASK_DEBUG", "0") == "1",
    )
