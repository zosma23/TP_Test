import pytest

from app.calculator import apply_discount, calculate_total, can_order


def test_calculate_total_adds_all_prices():
    assert calculate_total([10, 20, 30]) == 60


def test_calculate_total_empty_list_returns_zero():
    assert calculate_total([]) == 0


def test_can_order_when_stock_is_sufficient():
    assert can_order(10, 3) is True


def test_can_order_when_stock_is_insufficient():
    assert can_order(2, 5) is False


def test_apply_discount_returns_discounted_price():
    assert apply_discount(100, 20) == 80


@pytest.mark.parametrize("percent", [-10, 120])
def test_apply_discount_raises_error_for_invalid_percent(percent):
    with pytest.raises(ValueError):
        apply_discount(100, percent)
