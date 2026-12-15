"""Tests for currency.py that run without the internet."""

from unittest.mock import patch

import pytest

from currency import to_usd


def test_conversion_uses_the_rate():
    # Replace fetch_rate with a fake, only inside this block.
    with patch("currency.fetch_rate") as fake_rate:
        fake_rate.return_value = 1.5
        assert to_usd(10) == 15.0
        fake_rate.assert_called_once()  # was it really used?


def test_network_failure_is_reported():
    # side_effect makes the fake raise an error, like a broken network.
    with patch("currency.fetch_rate") as fake_rate:
        fake_rate.side_effect = ConnectionError("no network")
        with pytest.raises(ConnectionError):
            to_usd(10)
