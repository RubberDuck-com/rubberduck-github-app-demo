"""Checkout uses the same delivery pricing as the quote calculator."""

import delivery_quote as quote


def receipt_total_cents(subtotal_cents: int, method: str, *, rush: bool = False) -> int:
    """Return the receipt total. Rush orders use express pricing plus a rush surcharge."""
    if rush:
        return quote.rush_total_cents(subtotal_cents)
    return quote.order_total_cents(subtotal_cents, method)
