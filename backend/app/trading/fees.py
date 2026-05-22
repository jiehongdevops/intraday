from decimal import Decimal


BROKERAGE_FEE_RATE = Decimal("0.001425")
NORMAL_TRANSACTION_TAX_RATE = Decimal("0.003")
DAY_TRADING_TRANSACTION_TAX_RATE = Decimal("0.0015")


def calculate_brokerage_fee(
    price: Decimal,
    quantity: int,
    discount_multiplier: Decimal = Decimal("1"),
) -> Decimal:
    return price * Decimal(quantity) * BROKERAGE_FEE_RATE * discount_multiplier


def calculate_transaction_tax(price: Decimal, quantity: int, day_trading: bool) -> Decimal:
    rate = DAY_TRADING_TRANSACTION_TAX_RATE if day_trading else NORMAL_TRANSACTION_TAX_RATE
    return price * Decimal(quantity) * rate


def calculate_round_trip_costs(
    entry_price: Decimal,
    exit_price: Decimal,
    quantity: int,
    day_trading: bool,
    discount_multiplier: Decimal = Decimal("1"),
) -> tuple[Decimal, Decimal]:
    entry_fee = calculate_brokerage_fee(entry_price, quantity, discount_multiplier)
    exit_fee = calculate_brokerage_fee(exit_price, quantity, discount_multiplier)
    tax = calculate_transaction_tax(exit_price, quantity, day_trading)
    return entry_fee + exit_fee, tax


def calculate_unrealized_pnl(
    side: str,
    entry_price: Decimal,
    current_price: Decimal,
    quantity: int,
    day_trading: bool = True,
    discount_multiplier: Decimal = Decimal("1"),
) -> Decimal:
    gross = (current_price - entry_price) * Decimal(quantity)
    if side.upper() == "SHORT":
        gross = -gross
    estimated_fees, estimated_tax = calculate_round_trip_costs(
        entry_price,
        current_price,
        quantity,
        day_trading,
        discount_multiplier,
    )
    return gross - estimated_fees - estimated_tax

