"""API web untuk SpamScam.

Dijalankan di belakang nginx (127.0.0.1:8090) dan hanya bicara JSON.
Satu job global; siklus/provider memakai fungsi yang sama dengan CLI.
"""

from __future__ import annotations

import json
import re
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from main import COOLDOWN_SECONDS, PROVIDERS, normalize_phone

HOST = "127.0.0.1"
PORT = 8090
MAX_COUNT = 100
_PHONE_RE = re.compile(r"08\d{8,14}")
_MAX_BODY = 4096


class Job:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.stop_event = threading.Event()
        self.running = False
        self.phone = ""
        self.total = 0
        self.cycle = 0
        self.current = ""
        self.phase = "idle"  # idle|running|cooldown|stopping|done|stopped|error
        self.cooldown_left = 0
        self.entries: list[dict[str, Any]] = []

    def log(self, kind: str, text: str, ok: bool | None = None) -> None:
        with self.lock:
            self.entries.append(
                {"i": len(self.entries), "t": time.time(), "kind": kind, "text": text, "ok": ok}
            )

    def snapshot(self, since: int) -> dict[str, Any]:
        with self.lock:
            return {
                "running": self.running,
                "phase": self.phase,
                "phone": self.phone,
                "cycle": self.cycle,
                "total": self.total,
                "current": self.current,
                "cooldown_left": self.cooldown_left,
                "entries": self.entries[since:],
                "cursor": len(self.entries),
            }


JOB = Job()


def start_job(phone: str, count: int) -> tuple[bool, str]:
    with JOB.lock:
        if JOB.running:
            return False, "Job masih berjalan. Tunggu atau hentikan dulu."
        JOB.running = True
        JOB.stop_event.clear()
        JOB.phone = phone
        JOB.total = count
        JOB.cycle = 0
        JOB.current = ""
        JOB.phase = "running"
        JOB.cooldown_left = 0
        JOB.entries = []

    threading.Thread(target=_run_job, args=(phone, count), daemon=True).start()
    return True, ""


def _run_job(phone: str, count: int) -> None:
    JOB.log("start", f"Target {phone} · {count} siklus")
    try:
        for cycle in range(1, count + 1):
            if JOB.stop_event.is_set():
                break

            JOB.cycle = cycle
            JOB.phase = "running"
            JOB.log("cycle", f"Siklus {cycle}/{count}")

            for name, send_fn in PROVIDERS:
                if JOB.stop_event.is_set():
                    break

                JOB.current = name
                ok = False
                try:
                    ok = bool(send_fn(phone))  # type: ignore[operator]
                except Exception:  # pylint: disable=broad-except
                    ok = False
                JOB.current = ""
                JOB.log("result", name, ok)

            if JOB.stop_event.is_set() or cycle == count:
                continue

            JOB.phase = "cooldown"
            JOB.log("cooldown", f"Cooldown {COOLDOWN_SECONDS} detik")
            end = time.monotonic() + COOLDOWN_SECONDS
            while True:
                left = end - time.monotonic()
                JOB.cooldown_left = max(0, int(left + 0.999))
                if left <= 0 or JOB.stop_event.is_set():
                    break
                JOB.stop_event.wait(min(0.5, left))
            JOB.cooldown_left = 0

        JOB.phase = "stopped" if JOB.stop_event.is_set() else "done"
        JOB.log("done", "Dihentikan pengguna." if JOB.stop_event.is_set() else "Semua siklus selesai.")
    except Exception as exc:  # pylint: disable=broad-except
        JOB.phase = "error"
        JOB.log("error", f"Kesalahan internal: {exc}")
    finally:
        JOB.current = ""
        JOB.cooldown_left = 0
        with JOB.lock:
            JOB.running = False


class Handler(BaseHTTPRequestHandler):
    server_version = "spamscam"
    sys_version = ""

    def _send(self, code: int, payload: dict[str, Any]) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self) -> dict[str, Any]:
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            return {}
        if length <= 0 or length > _MAX_BODY:
            return {}
        try:
            data = json.loads(self.rfile.read(length))
        except (json.JSONDecodeError, UnicodeDecodeError):
            return {}
        return data if isinstance(data, dict) else {}

    def do_GET(self) -> None:  # noqa: N802
        path, _, query = self.path.partition("?")
        if path != "/api/status":
            self._send(404, {"error": "not found"})
            return

        since = 0
        for part in query.split("&"):
            key, _, value = part.partition("=")
            if key == "since" and value.isdigit():
                since = int(value)
        self._send(200, JOB.snapshot(since))

    def do_POST(self) -> None:  # noqa: N802
        path = self.path.partition("?")[0]

        if path == "/api/stop":
            if not JOB.running:
                self._send(409, {"error": "Tidak ada job yang berjalan."})
                return
            JOB.phase = "stopping"
            JOB.stop_event.set()
            self._send(200, {"ok": True})
            return

        if path != "/api/run":
            self._send(404, {"error": "not found"})
            return

        data = self._read_json()
        phone = normalize_phone(str(data.get("phone", "")))
        try:
            count = int(data.get("count", 0))
        except (TypeError, ValueError):
            count = 0

        if not _PHONE_RE.fullmatch(phone):
            self._send(400, {"error": "Nomor HP tidak valid. Contoh: 08978397772"})
            return
        if not 1 <= count <= MAX_COUNT:
            self._send(400, {"error": f"Jumlah siklus harus 1–{MAX_COUNT}."})
            return

        started, message = start_job(phone, count)
        self._send(200 if started else 409, {"ok": started, "error": message, "phone": phone})

    def log_message(self, fmt: str, *args: Any) -> None:
        print(f"{self.address_string()} {fmt % args}", flush=True)


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    server.daemon_threads = True
    print(f"spamscam web api di http://{HOST}:{PORT}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
