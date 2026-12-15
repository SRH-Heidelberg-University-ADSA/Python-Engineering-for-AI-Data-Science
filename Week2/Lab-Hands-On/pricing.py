"""Price calculations. No printing and no data storage here."""

from catalog import get_price


def order_total(order):
    """Calculate the total price of an order.

    Args:
        order (dict): Product names mapped to quantities.

    Returns:
        float: The total price in euros.

    Raises:
        ValueError: If a product does not exist.

    Example:
        >>> order_total({"book": 2, "pen": 1})
        42.0
    """
    total = 0.0
    for name, quantity in order.items():
        total = total + get_price(name) * quantity
    return total
