from decimal import Decimal

from fastapi import APIRouter, HTTPException

from app.analytics.review import PlannedPrices, build_review_item
from app.schemas.trading import ShioajiOrderRequest, Strategy
from app.services.market_data import get_stock_snapshot
from app.services.order_service import OrderValidationError, place_order
from app.services.position_service import sample_positions

router = APIRouter()


@router.get("/stocks/{code}")
async def stock_snapshot(code: str):
    snapshot = get_stock_snapshot(code)
    if snapshot is None:
        raise HTTPException(status_code=404, detail="stock not found")
    return snapshot


@router.get("/positions")
async def positions():
    return sample_positions()


@router.post("/orders")
async def orders(order: ShioajiOrderRequest):
    try:
        return place_order(order)
    except OrderValidationError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get("/analytics/review")
async def analytics_review():
    return [
        build_review_item(
            code="2454",
            name="聯發科",
            strategy=Strategy.LONG_BREAKOUT,
            planned=PlannedPrices(
                entry_trigger=Decimal("1250"),
                stop_loss=Decimal("1215"),
                take_profit=Decimal("1295"),
            ),
            open_price=Decimal("1235"),
            highest_price=Decimal("1265"),
            lowest_price=Decimal("1220"),
            close_price=Decimal("1245"),
        )
    ]

