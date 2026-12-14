"""Presentation. Only this module decides how a receipt looks."""

from pricing import order_total


def make_receipt(order):
    """Return the receipt for an order as text."""
    lines = []
    for name, quantity in order.items():
        lines.append(f"{quantity} x {name}")
    lines.append(f"Total: {order_total(order)} EUR")
    return "\n".join(lines)
