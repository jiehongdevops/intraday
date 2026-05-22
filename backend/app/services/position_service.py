from datetime import datetime
from decimal import Decimal

from app.schemas.trading import Position, PositionSide
from app.trading.fees import calculate_brokerage_fee, calculate_transaction_tax, calculate_unrealized_pnl


def sample_positions() -> list[Position]:
    quantity = 1000
    entry_price = Decimal("990")
    current_price = Decimal("995")
    return [
        Position(
            code="2330",
            side=PositionSide.LONG,
            entry_price=entry_price,
            quantity=quantity,
            unrealized_pnl=calculate_unrealized_pnl("LONG", entry_price, current_price, quantity),
            realized_pnl=Decimal("0"),
            estimated_fee=calculate_brokerage_fee(entry_price, quantity) + calculate_brokerage_fee(current_price, quantity),
            estimated_tax=calculate_transaction_tax(current_price, quantity, day_trading=True),
            created_at=datetime.fromisoformat("2026-05-22T09:15:00+08:00"),
        )
    ]

