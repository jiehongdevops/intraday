# AI-Ready Context Window
## Intraday Day-Trading Dashboard & Shioaji Integration Specification
### Target Audience
GitHub Copilot / Cursor / Claude Code / RooCode / ChatGPT IDE Agents

### Primary Goal
Provide deterministic project context for AI coding assistants to reduce hallucinations, architectural drift, and invalid Taiwan stock market implementations.

---

# 1. Project Objective

Build a Taiwan stock intraday trading dashboard with:

- Real-time market updates
- Shioaji integration
- Order placement
- Position management
- Day-trading PnL tracking
- Forecast-vs-actual retrospective analytics

System priority:

1. Correct TWSE business logic
2. Deterministic backend validation
3. Realtime stability
4. AI-assistant-friendly architecture
5. Frontend responsiveness

---

# 2. Non-Goals

The following are explicitly OUT OF SCOPE for the current phase:

- Futures trading
- Options trading
- Crypto trading
- Automated strategy execution
- High-frequency trading (HFT)
- Multi-broker support
- Cross-market support
- Technical indicator engines
- AI model training pipeline
- Backtesting engine
- Portfolio optimization
- Risk engine
- Redis/Kafka distributed scaling

Do NOT generate architecture for these unless explicitly requested.

---

# 3. Technical Stack

## Frontend

- React 18
- TypeScript
- Tailwind CSS
- Zustand or Redux Toolkit
- WebSocket realtime updates

## Backend

- Python 3.10+
- FastAPI
- Shioaji SDK
- asyncio
- Pydantic v2

## Communication

### Initial Data

- REST API
- JSON over HTTP

### Realtime

- WebSocket
- Push-based streaming
- Tick interval target: 1 second

---

# 4. System Architecture

```text
Frontend Dashboard
    ↓ REST
FastAPI Backend
    ↓
Trading Service Layer
    ↓
Shioaji SDK

Realtime Flow:
Shioaji Callback Thread
    ↓
Thread-safe Queue
    ↓
Async Consumer Task
    ↓
Broadcast Manager
    ↓
WebSocket Clients
```

---

# 5. Immutable Taiwan Stock Market Rules

These rules are HARD REQUIREMENTS.

AI assistants MUST NOT replace these rules with U.S. market assumptions.

---

# 5.1 TWSE Tick Size Rules

## Valid Tick Size Function

```python
def get_taiwan_stock_tick_size(price: float) -> float:
    if price < 10:
        return 0.01
    elif price < 50:
        return 0.05
    elif price < 100:
        return 0.10
    elif price < 500:
        return 0.50
    elif price < 1000:
        return 1.00
    else:
        return 5.00
```

---

## Price Normalization

TWSE prices MUST align with valid tick increments.

Example:

```text
52.03 ❌ INVALID
52.05 ✅ VALID
```

Backend MUST validate ALL manual price inputs.

---

## Required Utility Functions

```python
def round_down_to_valid_tick(price: float) -> float:
    pass

def round_up_to_valid_tick(price: float) -> float:
    pass

def normalize_price(price: float, mode: str = "floor") -> float:
    pass
```

---

# 5.2 Limit Up / Limit Down Rules

TWSE daily limit is ±10%.

Implementation rules:

1. Compute raw theoretical price
2. Align to nearest legal tick price

---

## Correct Logic

```python
raw_limit_up = yesterday_close * 1.10
raw_limit_down = yesterday_close * 0.90

limit_up = round_down_to_valid_tick(raw_limit_up)
limit_down = round_up_to_valid_tick(raw_limit_down)
```

---

# 5.3 Trading Unit Rules

Current implementation only supports:

```text
Board Lot Trading
1 lot = 1000 shares
```

Odd-lot trading is NOT supported yet.

---

# 5.4 Day Trading Tax Rules

## Brokerage Fee

```text
price × quantity × 0.001425
```

May apply brokerage discount multiplier.

Typical example:

```text
0.001425 × 0.4
```

Fees apply on BOTH entry and exit.

---

## Transaction Tax

### Normal Spot Trading

```text
0.3% = 0.003
```

### Day Trading

```text
0.15% = 0.0015
```

Tax applies ONLY on exit.

---

# 6. Domain Models

---

# 6.1 AI Recommendation Model

```typescript
export interface AIRecommendation {
  code: string;
  name: string;

  strategy:
    | 'LONG_BREAKOUT'
    | 'SHORT_REVERSAL'
    | 'MOMENTUM_FLOW';

  description: string;

  ref_volume: number;

  entry_trigger: number;

  stop_loss: number;

  take_profit: number;
}
```

---

# 6.2 Order Request Model

```typescript
export interface ShioajiOrderRequest {
  code: string;

  action:
    | 'Buy'
    | 'Sell';

  price: number;

  lots: number;

  order_unit: 'BOARD_LOT';

  day_trading: boolean;
}
```

---

# 6.3 Position Model

```typescript
export interface Position {
  code: string;

  side:
    | 'LONG'
    | 'SHORT';

  entry_price: number;

  quantity: number;

  unrealized_pnl: number;

  realized_pnl: number;

  estimated_fee: number;

  estimated_tax: number;

  created_at: string;
}
```

---

# 6.4 Trade Execution Model

```typescript
export interface TradeExecution {
  order_id: string;

  code: string;

  side:
    | 'BUY'
    | 'SELL';

  price: number;

  quantity: number;

  timestamp: string;
}
```

---

# 6.5 Daily Review Model

```typescript
export interface DailyReviewItem {
  code: string;

  name: string;

  strategy: string;

  planned: {
    entry_trigger: number;
    stop_loss: number;
    take_profit: number;
  };

  actual: {
    is_triggered: boolean;

    open_price: number | null;

    highest_price: number;

    lowest_price: number;

    close_price: number;

    max_potential_gain_pct: number;
  };

  metrics: {
    trigger_delay_sec: number;

    slippage_estimate: number;

    forecast_accuracy_score: number;
  };
}
```

---

# 7. Backend API Contracts

---

# 7.1 REST Endpoints

## Market Data

```text
GET /api/v1/stocks/{code}
```

---

## Positions

```text
GET /api/v1/positions
```

---

## Orders

```text
POST /api/v1/orders
```

Backend MUST validate:

- tick size
- limit up/down
- quantity
- trading session
- board-lot constraints

---

## Analytics

```text
GET /api/v1/analytics/review
```

---

# 7.2 WebSocket API

## Endpoint

```text
/ws/ticks
```

---

## Tick Payload

```json
{
  "type": "tick",
  "code": "2454",
  "close": 1250.0,
  "volume": 120
}
```

---

# 8. Realtime Pipeline Rules

---

# 8.1 Thread Safety

Shioaji callbacks occur on separate threads.

Callbacks MUST NOT:

- directly await async code
- access websocket clients directly
- mutate shared async state

---

# 8.2 Required Queue Pattern

```text
Shioaji Callback
    ↓
queue.Queue
    ↓
Async Consumer
    ↓
Broadcast Manager
    ↓
WebSocket Clients
```

---

# 8.3 Forbidden Patterns

DO NOT generate:

- busy-loop websocket broadcasting
- direct callback-to-websocket sends
- infinite while loops without sleep
- unbounded memory buffering
- global mutable websocket arrays without locking

---

# 9. PnL Calculation Rules

Backend is the SINGLE SOURCE OF TRUTH.

Frontend MUST treat displayed PnL as informational only.

---

## Unrealized PnL

```text
(CurrentPrice - EntryPrice)
× Quantity
- Estimated Fees
- Estimated Taxes
```

---

# 10. Forecast Analytics Rules

---

# 10.1 Trigger Detection

LONG strategy:

```python
highest_price >= entry_trigger
```

SHORT strategy:

```python
lowest_price <= entry_trigger
```

---

# 10.2 Maximum Potential Gain

If triggered:

LONG:

```python
(highest_price - entry_trigger)
/ entry_trigger
```

SHORT:

```python
(entry_trigger - lowest_price)
/ entry_trigger
```

---

# 10.3 Forecast Score

Current implementation:

```text
PLACEHOLDER ONLY
```

AI assistants MUST NOT invent proprietary scoring algorithms.

---

# 11. Frontend Constraints

---

# 11.1 Price Input Validation

Frontend MUST:

- reject invalid tick prices
- reject out-of-bound prices
- align increment/decrement buttons to tick size

---

# 11.2 Backend Authority

Backend is authoritative for:

- positions
- fees
- taxes
- order status
- trade execution
- PnL
- validation

Frontend MUST NOT override backend state.

---

# 11.3 UI Rendering Rules

DailyReviewPanel:

- Green:
  - triggered
  - max_potential_gain_pct > 1.5%

- Red:
  - stop loss reached

- Gray:
  - non-triggered

---

# 12. AI Assistant Instructions

---

# 12.1 Coding Expectations

Generated code should prioritize:

1. correctness
2. readability
3. deterministic validation
4. thread safety
5. maintainability

NOT premature optimization.

---

# 12.2 Forbidden Assumptions

DO NOT assume:

- U.S. stock rules
- decimal rounding validity
- odd-lot support
- crypto market conventions
- frontend-authoritative state
- websocket thread safety
- auto-generated indicators
- Redis/Kafka infrastructure

---

# 12.3 Testing Expectations

Generated backend code SHOULD include:

- unit tests
- validation tests
- tick-size edge-case tests
- limit-up/down tests
- realtime pipeline tests

---

# 13. Suggested Folder Structure

```text
backend/
├── app/
│   ├── api/
│   ├── services/
│   ├── websocket/
│   ├── models/
│   ├── schemas/
│   ├── trading/
│   ├── analytics/
│   └── utils/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   ├── hooks/
│   ├── store/
│   ├── services/
│   ├── websocket/
│   ├── types/
│   └── utils/
```

---

# 14. Future Expansion Notes

These are POSSIBLE future features.

DO NOT implement unless explicitly requested.

- Redis pub/sub
- Kafka
- Multi-user accounts
- Futures support
- Technical indicators
- Automated trading
- Historical replay
- Backtesting
- Strategy engine
- AI prediction models
- Risk management engine
- Multi-broker abstraction layer
