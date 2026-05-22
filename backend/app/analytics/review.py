from decimal import Decimal

from pydantic import BaseModel

from app.schemas.trading import Strategy


class PlannedPrices(BaseModel):
    entry_trigger: Decimal
    stop_loss: Decimal
    take_profit: Decimal


class ActualPrices(BaseModel):
    is_triggered: bool
    open_price: Decimal | None
    highest_price: Decimal
    lowest_price: Decimal
    close_price: Decimal
    max_potential_gain_pct: Decimal


class ReviewMetrics(BaseModel):
    trigger_delay_sec: int
    slippage_estimate: Decimal
    forecast_accuracy_score: Decimal


class DailyReviewItem(BaseModel):
    code: str
    name: str
    strategy: str
    planned: PlannedPrices
    actual: ActualPrices
    metrics: ReviewMetrics


def is_triggered(strategy: Strategy, entry_trigger: Decimal, highest_price: Decimal, lowest_price: Decimal) -> bool:
    if strategy == Strategy.SHORT_REVERSAL:
        return lowest_price <= entry_trigger
    return highest_price >= entry_trigger


def max_potential_gain_pct(
    strategy: Strategy,
    entry_trigger: Decimal,
    highest_price: Decimal,
    lowest_price: Decimal,
) -> Decimal:
    if not is_triggered(strategy, entry_trigger, highest_price, lowest_price):
        return Decimal("0")
    if strategy == Strategy.SHORT_REVERSAL:
        return (entry_trigger - lowest_price) / entry_trigger
    return (highest_price - entry_trigger) / entry_trigger


def build_review_item(
    code: str,
    name: str,
    strategy: Strategy,
    planned: PlannedPrices,
    open_price: Decimal | None,
    highest_price: Decimal,
    lowest_price: Decimal,
    close_price: Decimal,
) -> DailyReviewItem:
    triggered = is_triggered(strategy, planned.entry_trigger, highest_price, lowest_price)
    return DailyReviewItem(
        code=code,
        name=name,
        strategy=strategy.value,
        planned=planned,
        actual=ActualPrices(
            is_triggered=triggered,
            open_price=open_price,
            highest_price=highest_price,
            lowest_price=lowest_price,
            close_price=close_price,
            max_potential_gain_pct=max_potential_gain_pct(
                strategy,
                planned.entry_trigger,
                highest_price,
                lowest_price,
            ),
        ),
        metrics=ReviewMetrics(
            trigger_delay_sec=0,
            slippage_estimate=Decimal("0"),
            forecast_accuracy_score=Decimal("0"),
        ),
    )

