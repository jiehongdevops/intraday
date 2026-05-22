from datetime import datetime, time
from decimal import Decimal
from zoneinfo import ZoneInfo
from uuid import uuid4

from app.schemas.trading import OrderAction, ShioajiOrderRequest, TradeExecution, TradeSide
from app.services.market_data import get_stock_snapshot
from app.utils.twse import is_valid_tick_price, is_within_daily_limits

TAIPEI_TZ = ZoneInfo("Asia/Taipei")
BOARD_LOT_SIZE = 1000


class OrderValidationError(ValueError):
    """Raised when an order violates deterministic trading rules."""


def is_regular_trading_session(now: datetime | None = None) -> bool:
    current = now or datetime.now(TAIPEI_TZ)
    if current.weekday() >= 5:
        return False
    return time(9, 0) <= current.time() <= time(13, 30)


def validate_order_request(order: ShioajiOrderRequest, now: datetime | None = None) -> None:
    if order.order_unit.value != "BOARD_LOT":
        raise OrderValidationError("only board-lot trading is supported")
    if order.lots <= 0:
        raise OrderValidationError("lots must be greater than zero")
    if not is_regular_trading_session(now):
        raise OrderValidationError("orders are accepted only during TWSE regular session")
    snapshot = get_stock_snapshot(order.code)
    if snapshot is None:
        raise OrderValidationError("unknown stock code")
    if not is_valid_tick_price(order.price):
        raise OrderValidationError("price does not align with TWSE tick size")
    if not is_within_daily_limits(order.price, snapshot.yesterday_close):
        raise OrderValidationError("price is outside daily limit up/down bounds")


def place_order(order: ShioajiOrderRequest, now: datetime | None = None) -> TradeExecution:
    validate_order_request(order, now)
    quantity = order.lots * BOARD_LOT_SIZE
    side = TradeSide.BUY if order.action == OrderAction.BUY else TradeSide.SELL
    return TradeExecution(
        order_id=str(uuid4()),
        code=order.code,
        side=side,
        price=order.price,
        quantity=quantity,
        timestamp=now or datetime.now(TAIPEI_TZ),
    )
