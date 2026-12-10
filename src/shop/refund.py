"""Refunds for paid orders."""

LOCKED_STATUSES = {"shipped", "delivered"}


def refund_order(order, amount_cents=None):
    if order["status"] in LOCKED_STATUSES:
        raise ValueError(f"cannot refund order in status {order['status']}")
    if order.get("refunded"):
        raise ValueError("already refunded")
    return {"order_id": order["id"], "refund_cents": order["paid_cents"]}
