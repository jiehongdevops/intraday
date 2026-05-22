from decimal import Decimal

import pytest

from app.utils.twse import (
    calculate_limit_prices,
    get_taiwan_stock_tick_size,
    is_valid_tick_price,
    normalize_price,
    round_down_to_valid_tick,
    round_up_to_valid_tick,
)


@pytest.mark.parametrize(
    ("price", "tick"),
    [
        ("9.99", "0.01"),
        ("10", "0.05"),
        ("50", "0.10"),
        ("100", "0.50"),
        ("500", "1.00"),
        ("1000", "5.00"),
    ],
)
def test_tick_size_boundaries(price: str, tick: str) -> None:
    assert get_taiwan_stock_tick_size(Decimal(price)) == Decimal(tick)


def test_tick_validation_rejects_invalid_increment() -> None:
    assert not is_valid_tick_price(Decimal("52.03"))
    assert is_valid_tick_price(Decimal("52.00"))
    assert is_valid_tick_price(Decimal("52.10"))


def test_price_normalization_modes() -> None:
    assert round_down_to_valid_tick(Decimal("52.03")) == Decimal("52.00")
    assert round_up_to_valid_tick(Decimal("52.03")) == Decimal("52.10")
    assert normalize_price(Decimal("52.06"), "nearest") == Decimal("52.10")


def test_limit_prices_align_to_required_direction() -> None:
    limit_up, limit_down = calculate_limit_prices(Decimal("52.03"))
    assert limit_up == Decimal("57.20")
    assert limit_down == Decimal("46.85")

