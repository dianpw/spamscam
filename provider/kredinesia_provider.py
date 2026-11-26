"""Provider Kredinesia (KartuSerba) – OTP via kartuserba verificationCode."""
from __future__ import annotations

from random import getrandbits
from typing import Any

import requests

TIMEOUT = 20


def send_otp(mobile: str) -> bool:
    distinct_id = str(getrandbits(60))
    r = requests.post(
        "https://api.kartuserba.com/appserver/v1/login/verificationCode",
        headers={
            "User-Agent": "okhttp/3.11.0",
            "Content-Type": "application/json; charset=UTF-8",
            "channel-key": "GOOGLEPLAY",
        },
        json={"code": 0, "distinctId": distinct_id, "frequency": 0, "phone": mobile},
        timeout=TIMEOUT,
    )
    try:
        body: Any = r.json()
    except ValueError:
        return False
    return body.get("errorCode") is None
