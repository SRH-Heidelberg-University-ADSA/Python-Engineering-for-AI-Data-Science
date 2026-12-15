"""Currency conversion that depends on a web service."""

from urllib.request import urlopen


def fetch_rate():
    """Download the current EUR to USD rate (needs the internet).

    The address is a placeholder: tests must never really call it.
    """
    response = urlopen("https://example.com/eur-usd")
    return float(response.read())


def to_usd(euros):
    """Convert euros to US dollars."""
    return round(euros * fetch_rate(), 2)
