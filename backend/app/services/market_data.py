from decimal import Decimal

from app.schemas.trading import StockSnapshot
from app.utils.twse import calculate_limit_prices


_STOCKS = {
    "2330": ("台積電", Decimal("975"), Decimal("995"), 18234),
    "2454": ("聯發科", Decimal("1250"), Decimal("1245"), 7351),
    "2317": ("鴻海", Decimal("189.5"), Decimal("191.0"), 21492),
}


def get_stock_snapshot(code: str) -> StockSnapshot | None:
    row = _STOCKS.get(code)
    if row is None:
        return None
    name, yesterday_close, last_price, volume = row
    limit_up, limit_down = calculate_limit_prices(yesterday_close)
    return StockSnapshot(
        code=code,
        name=name,
        yesterday_close=yesterday_close,
        limit_up=limit_up,
        limit_down=limit_down,
        last_price=last_price,
        volume=volume,
    )

