"""Checkout uses the same delivery pricing as the quote calculator."""

from quote import order_total_cents, rush_total_cents


def receipt_total_cents(subtotal_cents: int, method: str, *, rush: bool = False) -> int:
    """Return the receipt total. Rush orders use express pricing plus a rush surcharge."""
    if rush and method.strip().lower() == "express":
        return rush_total_cents(subtotal_cents)
    return order_total_cents(subtotal_cents, method)
