"""Product data. Only this module knows where prices are stored."""

_PRICES = {"book": 20.0, "pen": 2.0, "bag": 35.0}


def get_price(name):
    """Return the price of one product."""
    if name not in _PRICES:
        raise ValueError("Unknown product: " + name)
    return _PRICES[name]
