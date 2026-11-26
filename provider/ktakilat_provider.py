"""Provider KtaKilat (DanaCepat) – OTP via battlefront send-code."""
from __future__ import annotations

import requests

TIMEOUT = 20
_DEVICE_ID = "590bc36d99d6dddb"


def send_otp(mobile: str) -> bool:
    r = requests.post(
        "https://battlefront.danacepat.com/v1/auth/common/phone/send-code",
        headers={
            "User-Agent": (
                "Android/9;vivo/vivo 1902;KtaKilat/3.7.5;Device/;"
                f"Android_ID/{_DEVICE_ID};Channel/google_play;"
                "Ga_ID/bce68810-4f8a-4675-9452-e0d8565c9a50"
            ),
            "Content-Type": "application/x-www-form-urlencoded",
        },
        data={"mobile_no": mobile},
        timeout=TIMEOUT,
    )
    try:
        body = r.json()
    except ValueError:
        return False
    return body.get("message") == "success"
