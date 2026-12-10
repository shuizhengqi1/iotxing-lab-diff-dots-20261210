"""Refunds for paid orders."""
import logging

log = logging.getLogger(__name__)

LOCKED_STATUSES = {"shipped", "delivered"}


def refund_order(order, amount_cents=None):
    if order["status"] in LOCKED_STATUSES:
        raise ValueError(f"cannot refund order in status {order['status']}")
    if order.get("refunded"):
        raise ValueError("already refunded")
    log.info("refund order_id=%s", order["id"])
    return {"order_id": order["id"], "refund_cents": order["paid_cents"]}
