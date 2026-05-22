import type { DailyReviewItem, Position, ShioajiOrderRequest, StockSnapshot } from '../types/trading';

async function readJson<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const payload = await response.json().catch(() => ({}));
    throw new Error(payload.detail ?? `HTTP ${response.status}`);
  }
  return response.json() as Promise<T>;
}

export async function fetchStock(code: string): Promise<StockSnapshot> {
  return readJson<StockSnapshot>(await fetch(`/api/v1/stocks/${code}`));
}

export async function fetchPositions(): Promise<Position[]> {
  return readJson<Position[]>(await fetch('/api/v1/positions'));
}

export async function fetchReview(): Promise<DailyReviewItem[]> {
  return readJson<DailyReviewItem[]>(await fetch('/api/v1/analytics/review'));
}

export async function placeOrder(order: ShioajiOrderRequest) {
  return readJson(
    await fetch('/api/v1/orders', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(order),
    }),
  );
}

