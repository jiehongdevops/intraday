export function getTaiwanStockTickSize(price: number): number {
  if (price < 10) return 0.01;
  if (price < 50) return 0.05;
  if (price < 100) return 0.1;
  if (price < 500) return 0.5;
  if (price < 1000) return 1;
  return 5;
}

function decimalPlaces(value: number): number {
  const [, fraction = ''] = value.toString().split('.');
  return fraction.length;
}

export function normalizePrice(price: number, mode: 'floor' | 'ceil' | 'nearest' = 'floor'): number {
  const tick = getTaiwanStockTickSize(price);
  const units = price / tick;
  const normalizedUnits = mode === 'ceil' ? Math.ceil(units) : mode === 'nearest' ? Math.round(units) : Math.floor(units);
  return Number((normalizedUnits * tick).toFixed(decimalPlaces(tick)));
}

export function isValidTickPrice(price: number): boolean {
  return Number.isFinite(price) && price === normalizePrice(price, 'nearest');
}

export function nextTick(price: number): number {
  const tick = getTaiwanStockTickSize(price);
  return normalizePrice(price + tick, 'ceil');
}

export function previousTick(price: number): number {
  const tick = getTaiwanStockTickSize(price);
  return normalizePrice(Math.max(0, price - tick), 'floor');
}

export function isWithinLimits(price: number, limitDown: number, limitUp: number): boolean {
  return price >= limitDown && price <= limitUp;
}

