"""Discount rule, developed test-first in section 5."""


def apply_discount(total):
    """Give 10 percent off orders of 100 EUR or more.

    Args:
        total (float): Order value in euros.

    Returns:
        float: The amount to pay.

    Raises:
        ValueError: If the total is negative.
    """
    if total < 0:
        raise ValueError("Total cannot be negative")
    if total >= 100:
        return total * 0.9
    return total
