"""Provider Pinhome – OTP via odyssey pinaccount request-otp."""
from __future__ import annotations

from random import getrandbits

import requests

TIMEOUT = 20


def send_otp(mobile: str) -> bool:
    r = requests.post(
        "https://www.pinhome.id/api/odyssey/proxy/pinaccount/auth/verification/request-otp",
        headers={
            "User-Agent": "Mozilla/5.0 (Linux; Android 9) Mobile Safari/537.36",
            "Content-Type": "text/plain;charset=UTF-8",
            "Origin": "https://www.pinhome.id",
            "Referer": "https://www.pinhome.id/daftar",
        },
        json={
            "cancelledRequestId": str(getrandbits(60)),
            "ipAddress": "192.168.1.1",
            "phoneNumber": mobile,
            "portalId": 1,
            "type": "WHATSAPP",
            "url": "https://www.pinhome.id/user/login",
        },
        timeout=TIMEOUT,
    )
    return r.ok
