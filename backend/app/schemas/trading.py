from datetime import datetime
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


class Strategy(str, Enum):
    LONG_BREAKOUT = "LONG_BREAKOUT"
    SHORT_REVERSAL = "SHORT_REVERSAL"
    MOMENTUM_FLOW = "MOMENTUM_FLOW"


class OrderAction(str, Enum):
    BUY = "Buy"
    SELL = "Sell"


class OrderUnit(str, Enum):
    BOARD_LOT = "BOARD_LOT"


class PositionSide(str, Enum):
    LONG = "LONG"
    SHORT = "SHORT"


class TradeSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class AIRecommendation(BaseModel):
    code: str
    name: str
    strategy: Strategy
    description: str
    ref_volume: int = Field(ge=0)
    entry_trigger: Decimal
    stop_loss: Decimal
    take_profit: Decimal


class ShioajiOrderRequest(BaseModel):
    code: str = Field(min_length=4, max_length=6)
    action: OrderAction
    price: Decimal = Field(gt=0)
    lots: int = Field(gt=0)
    order_unit: OrderUnit = OrderUnit.BOARD_LOT
    day_trading: bool = True

    @field_validator("code")
    @classmethod
    def code_must_be_digits(cls, value: str) -> str:
        if not value.isdigit():
            raise ValueError("code must contain digits only")
        return value


class Position(BaseModel):
    code: str
    side: PositionSide
    entry_price: Decimal
    quantity: int
    unrealized_pnl: Decimal
    realized_pnl: Decimal = Decimal("0")
    estimated_fee: Decimal
    estimated_tax: Decimal
    created_at: datetime


class TradeExecution(BaseModel):
    order_id: str
    code: str
    side: TradeSide
    price: Decimal
    quantity: int
    timestamp: datetime


class TickPayload(BaseModel):
    type: str = "tick"
    code: str
    close: Decimal
    volume: int

    model_config = ConfigDict(json_encoders={Decimal: float})


class StockSnapshot(BaseModel):
    code: str
    name: str
    yesterday_close: Decimal
    limit_up: Decimal
    limit_down: Decimal
    last_price: Decimal
    volume: int

