from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP


def _decimal(value: float | int | str | Decimal) -> Decimal:
    return Decimal(str(value))


def get_taiwan_stock_tick_size(price: float | Decimal) -> Decimal:
    value = _decimal(price)
    if value < Decimal("10"):
        return Decimal("0.01")
    if value < Decimal("50"):
        return Decimal("0.05")
    if value < Decimal("100"):
        return Decimal("0.10")
    if value < Decimal("500"):
        return Decimal("0.50")
    if value < Decimal("1000"):
        return Decimal("1.00")
    return Decimal("5.00")


def round_down_to_valid_tick(price: float | Decimal) -> Decimal:
    value = _decimal(price)
    tick = get_taiwan_stock_tick_size(value)
    units = (value / tick).to_integral_value(rounding=ROUND_FLOOR)
    return (units * tick).quantize(tick)


def round_up_to_valid_tick(price: float | Decimal) -> Decimal:
    value = _decimal(price)
    tick = get_taiwan_stock_tick_size(value)
    units = (value / tick).to_integral_value(rounding=ROUND_CEILING)
    return (units * tick).quantize(tick)


def normalize_price(price: float | Decimal, mode: str = "floor") -> Decimal:
    if mode == "floor":
        return round_down_to_valid_tick(price)
    if mode == "ceil":
        return round_up_to_valid_tick(price)
    if mode == "nearest":
        value = _decimal(price)
        tick = get_taiwan_stock_tick_size(value)
        units = (value / tick).to_integral_value(rounding=ROUND_HALF_UP)
        return (units * tick).quantize(tick)
    raise ValueError("mode must be one of: floor, ceil, nearest")


def is_valid_tick_price(price: float | Decimal) -> bool:
    value = _decimal(price)
    return value == normalize_price(value, "nearest")


def calculate_limit_prices(yesterday_close: float | Decimal) -> tuple[Decimal, Decimal]:
    close = _decimal(yesterday_close)
    raw_limit_up = close * Decimal("1.10")
    raw_limit_down = close * Decimal("0.90")
    return round_down_to_valid_tick(raw_limit_up), round_up_to_valid_tick(raw_limit_down)


def is_within_daily_limits(price: float | Decimal, yesterday_close: float | Decimal) -> bool:
    value = _decimal(price)
    limit_up, limit_down = calculate_limit_prices(yesterday_close)
    return limit_down <= value <= limit_up

