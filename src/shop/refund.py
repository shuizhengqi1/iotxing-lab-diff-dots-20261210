"""Refunds for paid orders."""

LOCKED_STATUSES = {"shipped", "delivered"}


def refund_order(order, amount_cents=None):
    if order["status"] in LOCKED_STATUSES:
        raise ValueError(f"cannot refund order in status {order['status']}")
    if order.get("refunded"):
        raise ValueError("already refunded")
    if amount_cents is None:
        amount_cents = order["paid_cents"]
    if not isinstance(amount_cents, int) or isinstance(amount_cents, bool):
        raise ValueError("amount_cents must be an integer number of cents")
    if amount_cents <= 0:
        raise ValueError("amount_cents must be positive")
    if amount_cents > order["paid_cents"]:
        raise ValueError("partial refund cannot exceed paid amount")
    return {"order_id": order["id"], "refund_cents": amount_cents}
