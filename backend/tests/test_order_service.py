from datetime import datetime
from decimal import Decimal
from zoneinfo import ZoneInfo

import pytest

from app.schemas.trading import OrderAction, ShioajiOrderRequest
from app.services.order_service import BOARD_LOT_SIZE, OrderValidationError, place_order, validate_order_request

SESSION_TIME = datetime(2026, 5, 22, 10, 0, tzinfo=ZoneInfo("Asia/Taipei"))


def test_board_lot_order_places_quantity_in_shares() -> None:
    order = ShioajiOrderRequest(code="2330", action=OrderAction.BUY, price=Decimal("995"), lots=2)
    execution = place_order(order, SESSION_TIME)
    assert execution.quantity == 2 * BOARD_LOT_SIZE
    assert execution.side == "BUY"


def test_invalid_tick_order_rejected() -> None:
    order = ShioajiOrderRequest(code="2454", action=OrderAction.BUY, price=Decimal("1251"), lots=1)
    with pytest.raises(OrderValidationError, match="tick size"):
        validate_order_request(order, SESSION_TIME)


def test_out_of_session_order_rejected() -> None:
    order = ShioajiOrderRequest(code="2330", action=OrderAction.BUY, price=Decimal("995"), lots=1)
    after_close = datetime(2026, 5, 22, 15, 0, tzinfo=ZoneInfo("Asia/Taipei"))
    with pytest.raises(OrderValidationError, match="regular session"):
        validate_order_request(order, after_close)

