"""Webhook signature check for payment callbacks (added by machine 1 after PR branch point)."""
import hmac
import hashlib


def verify_webhook(secret: bytes, body: bytes, signature: str) -> bool:
    expected = hmac.new(secret, body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature or "")
