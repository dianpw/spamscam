"""Provider UangPintar – OTP via endpoint mobile-legacy (plain form)."""
from __future__ import annotations

from random import getrandbits
from typing import Any

import requests

TIMEOUT = 20
UA = (
    "Mozilla/5.0 (Linux; Android 9; vivo 1902 Build/PPR1.180610.011; wv) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/74.0.3729.136 Mobile Safari/537.36"
)


def send_otp(mobile: str) -> bool:
    r = requests.post(
        "http://www.uangpintar.id:7092/up/sms_login/vcode",
        headers={
            "User-Agent": UA,
            "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
        },
        data={"phone": mobile, "code": "62"},
        timeout=TIMEOUT,
    )
    try:
        payload = r.json()
    except ValueError:
        return False
    return isinstance(payload, dict) and payload.get("desc") == "Success"
