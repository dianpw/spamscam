"""Provider DuitQu – OTP via appapi send_verify_code (GET + sign statis)."""
from __future__ import annotations

import requests

TIMEOUT = 20
_GAID = "bce68810-4f8a-4675-9452-e0d8565c9a50"


def send_otp(mobile: str) -> bool:
    r = requests.get(
        "https://appapi.duitqu.id/api/v1/custom/send_verify_code",
        params={
            "mobile": mobile,
            "af_id": "1603327368446-6560442845592783226",
            "app": "duitqu",
            "b": "vivo",
            "c": "GooglePlay",
            "gaid": _GAID,
            "instance_id": "ccvIIClr0Sw",
            "is_root": "0",
            "l": "in",
            "m": "vivo 1902",
            "os": "android",
            "r": "9",
            "sdk": "28",
            "simulator": "0",
            "t": "1432349188",
            "v": "10102",
            "sign": "1B8BE88D093027E0CD9970C48DCA3F86EDE31C08",
        },
        headers={"User-Agent": "okhttp/3.11.0"},
        timeout=TIMEOUT,
    )
    return r.ok
