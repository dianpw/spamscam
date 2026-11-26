"""Provider Kredito – OTP via verify-code/send + header LPR. Token LPR-*
statis bawaan aplikasi; kedaluwarsa akan tampak sebagai Gagal."""
from __future__ import annotations

from time import time_ns
from typing import Any

import requests

TIMEOUT = 20
_TOKEN_TIMESTAMP: str = str(1603281035821)
_TOKEN_SIGNATURE: str = "e15dbea8602409df32a2ed5a123dc244"
_TOKEN_AUTHORIZATION: str = (
    "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9."
    "eyJ1aWQiOi0xNjAzMjgxMDE3MjAzLCJ1dHlwZSI6ImFub24iLCJleHAiOjE2MDMyODQ2MTd9."
    "_HUnW7FQmMiDWvSejS0MBqMq95l2rk_6PuxDeXY5Oks"
)


def _lpr_headers(mobile: str) -> dict[str, str]:
    return {
        "LPR-TIMESTAMP": _TOKEN_TIMESTAMP,
        "Accept-Language": "id-ID",
        "LPR-BRAND": "Kredito",
        "LPR-PLATFORM": "android",
        "User-Agent": (
            "okhttp/3.11.0 Dalvik/2.1.0 (Linux; U; Android 9; vivo 1902 "
            "Build/PPR1.180610.011) AppName/Kredito/v2.6.3 AppChannel/googleplay PlatformType/android"
        ),
        "Authorization": _TOKEN_AUTHORIZATION,
        "LPR-SIGNATURE": _TOKEN_SIGNATURE,
        "Content-Type": "application/json; charset=UTF-8",
    }


def send_otp(mobile: str) -> bool:
    r = requests.post(
        "https://app-api.kredito.id/client/v1/common/verify-code/send",
        headers=_lpr_headers(mobile),
        json={"event": "default_verification", "mobilePhone": mobile, "sender": "jatissms"},
        timeout=TIMEOUT,
    )
    try:
        body: Any = r.json()
    except ValueError:
        return False
    return body.get("msg") == "sukses"
