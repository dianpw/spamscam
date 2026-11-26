"""Provider Bocil – OTP via misscall request (balas 'ok')."""
from __future__ import annotations

from random import getrandbits

import requests

TIMEOUT = 20
_DEVICE_ID = "590bc36d99d6dddb"


def send_otp(mobile: str) -> bool:
    r = requests.post(
        "https://bocil.id/mobile/v1/miscallotp_request.php",
        headers={"User-Agent": "okhttp/3.10.0"},
        data={
            "user_id": "",
            "language": "in",
            "phone": "62" + mobile,
            "device_id": _DEVICE_ID,
            "retry": "0",
        },
        timeout=TIMEOUT,
    )
    try:
        body = r.json()
    except ValueError:
        return False
    return body.get("message") == "ok"
