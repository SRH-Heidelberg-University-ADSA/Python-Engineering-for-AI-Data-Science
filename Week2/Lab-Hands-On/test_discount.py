"""Tests for discount.py. pytest finds files and functions named test_*."""

import pytest

from discount import apply_discount


def test_small_order_pays_full_price():
    assert apply_discount(50) == 50


# One test, several inputs: each pair is reported as a separate test.
@pytest.mark.parametrize("total, expected", [
    (99, 99),     # just below the limit
    (100, 90),    # exactly on the limit
    (200, 180),   # above the limit
])
def test_discount_limit(total, expected):
    assert apply_discount(total) == expected


def test_negative_total_is_rejected():
    # The test passes only if the code inside the block raises ValueError.
    with pytest.raises(ValueError):
        apply_discount(-1)


# A fixture prepares data. pytest passes it to any test that names it.
@pytest.fixture
def large_total():
    return 500


def test_large_order(large_total):
    assert apply_discount(large_total) == 450
