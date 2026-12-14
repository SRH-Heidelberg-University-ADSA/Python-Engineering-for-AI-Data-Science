"""Clean code: the same calculation written twice."""


# Hard to read: what are d, t, x and 0.19?
def calc(d):
    t = 0
    for x in d:
        t = t + x[0] * x[1]
    return t + t * 0.19


# Easy to read: the names explain the code.
VAT_RATE = 0.19  # a named constant replaces the "magic number"


def calculate_subtotal(items):
    """Return the price of all items before tax.

    Each item is a pair: (price, quantity).
    """
    subtotal = 0
    for price, quantity in items:
        subtotal = subtotal + price * quantity
    return subtotal


def calculate_total(items):
    """Return the price of all items including VAT."""
    subtotal = calculate_subtotal(items)
    return subtotal + subtotal * VAT_RATE
