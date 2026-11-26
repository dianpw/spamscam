"""Provider Maucash – OTP via welab-user send-sms-code (GET)."""
from __future__ import annotations

import requests

TIMEOUT = 20
_HEADERS = {
    "Host": "japi.maucash.id",
    "Accept": "application/json, text/plain, */*",
    "X-Origin": "google play",
    "X-Org-Id": "1",
    "X-Product-Code": "YN-MAUCASH",
    "X-App-Version": "2.4.23",
    "X-Source-Id": "android",
    "User-Agent": "okhttp/3.12.1",
}


def send_otp(mobile: str) -> bool:
    r = requests.get(
        "https://japi.maucash.id/welab-user/api/v1/send-sms-code",
        params={"mobile": mobile, "channelType": "0"},
        headers=_HEADERS,
        timeout=TIMEOUT,
    )
    try:
        body = r.json()
    except ValueError:
        return False
    return body.get("message") == "Permintaan berhasil"
