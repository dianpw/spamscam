"""Provider JTCL (GAN) – OTP ala GAN loop pakai api.guntur.top."""
from __future__ import annotations

import requests

TIMEOUT = 20
_HEADERS = {
    "Host": "api.guntur.top",
    "User-Agent": "okhttp/3.8.0",
    "pm-osType": "3",
    "pm-osversion": "28",
    "pm-osdevice": "bce68810-4f8a-4675-9452-e0d8565c9a50",
    "pm-clientId": "-1",
    "Accept-Language": "in-ID",
    "pm-appversion": "V1.2.4",
    "vest": "521",
    "packageName": "com.inacashkangaroo.app",
    "phoneModel": "vivo 1902",
}


def send_otp(mobile: str) -> bool:
    r = requests.get(
        "https://api.guntur.top/a0jm6akw/hvfgpv71/wzq12mqh/" + mobile + "/2",
        headers=_HEADERS,
        timeout=TIMEOUT,
    )
    return r.ok
