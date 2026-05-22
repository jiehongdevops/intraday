import { Minus, Plus, Send } from 'lucide-react';
import { FormEvent, useMemo, useState } from 'react';
import { placeOrder } from '../services/api';
import { useTradingStore } from '../store/tradingStore';
import { isValidTickPrice, isWithinLimits, nextTick, previousTick } from '../utils/twse';

export function OrderTicket() {
  const stock = useTradingStore((state) => state.stock);
  const selectedCode = useTradingStore((state) => state.selectedCode);
  const [action, setAction] = useState<'Buy' | 'Sell'>('Buy');
  const [price, setPrice] = useState(0);
  const [lots, setLots] = useState(1);
  const [status, setStatus] = useState('');

  const validation = useMemo(() => {
    if (!stock) return '等待行情資料';
    if (price <= 0) return '請輸入價格';
    if (!isValidTickPrice(price)) return '價格不符合 TWSE tick';
    if (!isWithinLimits(price, Number(stock.limit_down), Number(stock.limit_up))) return '價格超出漲跌停';
    if (lots < 1) return '張數至少為 1';
    return '';
  }, [lots, price, stock]);

  async function submit(event: FormEvent) {
    event.preventDefault();
    if (validation) {
      setStatus(validation);
      return;
    }
    try {
      const result = await placeOrder({
        code: selectedCode,
        action,
        price,
        lots,
        order_unit: 'BOARD_LOT',
        day_trading: true,
      });
      setStatus(`委託送出 ${String((result as { order_id?: string }).order_id ?? '')}`);
    } catch (error) {
      setStatus(error instanceof Error ? error.message : '下單失敗');
    }
  }

  return (
    <form className="panel order-ticket" onSubmit={submit}>
      <div className="panel-title">
        <Send size={18} />
        <h2>下單</h2>
      </div>
      <div className="segmented">
        <button type="button" className={action === 'Buy' ? 'active buy' : ''} onClick={() => setAction('Buy')}>買進</button>
        <button type="button" className={action === 'Sell' ? 'active sell' : ''} onClick={() => setAction('Sell')}>賣出</button>
      </div>
      <label>
        價格
        <div className="stepper">
          <button type="button" aria-label="decrease price" onClick={() => setPrice(previousTick(price || Number(stock?.last_price ?? 0)))}>
            <Minus size={16} />
          </button>
          <input value={price || ''} onChange={(event) => setPrice(Number(event.target.value))} inputMode="decimal" />
          <button type="button" aria-label="increase price" onClick={() => setPrice(nextTick(price || Number(stock?.last_price ?? 0)))}>
            <Plus size={16} />
          </button>
        </div>
      </label>
      <label>
        張數
        <input value={lots} min={1} type="number" onChange={(event) => setLots(Number(event.target.value))} />
      </label>
      <button className="primary" type="submit" disabled={Boolean(validation)}>送出委託</button>
      <p className={validation ? 'warn' : 'status'}>{status || validation || 'BOARD_LOT / day trading'}</p>
    </form>
  );
}

