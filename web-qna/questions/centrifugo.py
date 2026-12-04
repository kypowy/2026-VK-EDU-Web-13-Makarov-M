import time
import jwt
import requests
from django.conf import settings


def get_centrifugo_token(user_id):
    claims = {
        "sub": str(user_id) if user_id else "",
        "exp": int(time.time()) + 3600,
    }
    return jwt.encode(claims, settings.CENTRIFUGO_SECRET, algorithm="HS256")


def publish_to_centrifugo(channel, data):
    headers = {
        "Content-Type": "application/json",
        "X-API-Key": settings.CENTRIFUGO_API_KEY,
    }
    payload = {
        "channel": channel,
        "data": data,
    }
    try:
        requests.post(
            f"{settings.CENTRIFUGO_API_URL}/publish",
            json=payload,
            headers=headers,
            timeout=2,
        )
    except requests.RequestException:
        pass
