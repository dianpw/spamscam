"""Provider Cairin – OTP via app sms/sendCaptcha (registry)."""
from __future__ import annotations

import requests

TIMEOUT = 20
_UA = (
    "Mozilla/5.0 (Linux; Android 9; vivo 1902 Build/PPR1.180610.011; wv) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/74.0.3729.136 Mobile Safari/537.36"
)


def send_otp(mobile: str) -> bool:
    r = requests.post(
        "https://app.cairin.id/v1/app/sms/sendCaptcha",
        headers={"User-Agent": _UA, "Content-Type": "application/x-www-form-urlencoded"},
        data={
            "haveImageCode": "0",
            "fileName": "6f8c3b90c845f09ff1bfe714a30aede8",
            "phone": "0" + mobile,
            "imageCode": "",
            "userImei": "",
            "type": "registry",
        },
        timeout=TIMEOUT,
    )
    try:
        body = r.json()
    except ValueError:
        return False
    return body.get("code") == "0"
