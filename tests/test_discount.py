import pytest

from discount import apply_discount, total


def test_ten_percent_off():
    assert apply_discount(200, 10) == 180


def test_no_discount():
    assert apply_discount(50, 0) == 50


def test_rejects_bad_percent():
    with pytest.raises(ValueError):
        apply_discount(50, 150)


def test_rejects_negative_percent():
    with pytest.raises(ValueError):
        apply_discount(50, -1)


def test_rejects_percent_over_100():
    with pytest.raises(ValueError):
        apply_discount(50, 101)


def test_full_discount_returns_zero():
    assert apply_discount(50, 100) == 0


def test_total():
    assert total([1.10, 2.20]) == 3.30
