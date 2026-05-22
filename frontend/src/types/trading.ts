export type Strategy = 'LONG_BREAKOUT' | 'SHORT_REVERSAL' | 'MOMENTUM_FLOW';
export type OrderAction = 'Buy' | 'Sell';

export interface StockSnapshot {
  code: string;
  name: string;
  yesterday_close: string;
  limit_up: string;
  limit_down: string;
  last_price: string;
  volume: number;
}

export interface ShioajiOrderRequest {
  code: string;
  action: OrderAction;
  price: number;
  lots: number;
  order_unit: 'BOARD_LOT';
  day_trading: boolean;
}

export interface Position {
  code: string;
  side: 'LONG' | 'SHORT';
  entry_price: string;
  quantity: number;
  unrealized_pnl: string;
  realized_pnl: string;
  estimated_fee: string;
  estimated_tax: string;
  created_at: string;
}

export interface TickPayload {
  type: 'tick';
  code: string;
  close: string;
  volume: number;
}

export interface DailyReviewItem {
  code: string;
  name: string;
  strategy: Strategy;
  planned: {
    entry_trigger: string;
    stop_loss: string;
    take_profit: string;
  };
  actual: {
    is_triggered: boolean;
    open_price: string | null;
    highest_price: string;
    lowest_price: string;
    close_price: string;
    max_potential_gain_pct: string;
  };
  metrics: {
    trigger_delay_sec: number;
    slippage_estimate: string;
    forecast_accuracy_score: string;
  };
}

