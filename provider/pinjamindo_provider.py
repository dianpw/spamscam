"""Provider Pinjamindo – OTP via appapi send_verify_code (GET + sign statis)."""
from __future__ import annotations

import requests

TIMEOUT = 20
_GAID = "bce68810-4f8a-4675-9452-e0d8565c9a50"


def send_otp(mobile: str) -> bool:
    r = requests.get(
        "https://appapi.pinjamindo.co.id/api/v1/custom/send_verify_code",
        params={
            "mobile": "62" + mobile,
            "af_id": "1603255661130-6766273395770306663",
            "app": "pinjamindo",
            "b": "vivo",
            "c": "GooglePlay",
            "gaid": _GAID,
            "instance_id": "eEARw8yXQImtIANt3oU0zh",
            "is_root": "0",
            "l": "in",
            "m": "vivo 1902",
            "os": "android",
            "r": "9",
            "sdk": "28",
            "simulator": "0",
            "t": "1432349188",
            "v": "10011",
            "sign": "46565D573B5BB08099A60A3414F265550092E215",
        },
        headers={"User-Agent": "okhttp/3.11.0"},
        timeout=TIMEOUT,
    )
    try:
        body = r.json()
    except ValueError:
        return False
    return body.get("msg") == "success"
