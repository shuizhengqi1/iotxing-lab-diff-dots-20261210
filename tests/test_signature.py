import hmac, hashlib
from shop.signature import verify_webhook


def test_valid_signature_passes():
    body = b'{"id":1}'
    sig = hmac.new(b"k", body, hashlib.sha256).hexdigest()
    assert verify_webhook(b"k", body, sig)


def test_missing_signature_rejected():
    assert not verify_webhook(b"k", b'{"id":1}', "")
