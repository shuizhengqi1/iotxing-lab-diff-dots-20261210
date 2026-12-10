import pytest
from shop.refund import refund_order


def test_paid_order_refunds_full():
    r = refund_order({"id": 1, "status": "paid", "paid_cents": 5000})
    assert r["refund_cents"] == 5000


def test_shipped_order_rejected():
    with pytest.raises(ValueError):
        refund_order({"id": 2, "status": "shipped", "paid_cents": 5000})


def test_already_refunded_rejected():
    with pytest.raises(ValueError):
        refund_order({"id": 3, "status": "paid", "paid_cents": 5000, "refunded": True})
