import { Activity, RefreshCw } from 'lucide-react';
import { useTradingStore } from '../store/tradingStore';

export function MarketPanel() {
  const stock = useTradingStore((state) => state.stock);
  const selectedCode = useTradingStore((state) => state.selectedCode);
  const setSelectedCode = useTradingStore((state) => state.setSelectedCode);
  const ticks = useTradingStore((state) => state.ticks);

  return (
    <section className="panel market-panel">
      <div className="panel-title">
        <Activity size={18} />
        <h2>即時行情</h2>
        <select value={selectedCode} onChange={(event) => setSelectedCode(event.target.value)} aria-label="stock code">
          <option value="2330">2330 台積電</option>
          <option value="2454">2454 聯發科</option>
          <option value="2317">2317 鴻海</option>
        </select>
      </div>
      {stock ? (
        <div className="quote-grid">
          <div>
            <span>名稱</span>
            <strong>{stock.name}</strong>
          </div>
          <div>
            <span>成交</span>
            <strong>{Number(stock.last_price).toLocaleString()}</strong>
          </div>
          <div>
            <span>漲停</span>
            <strong className="up">{Number(stock.limit_up).toLocaleString()}</strong>
          </div>
          <div>
            <span>跌停</span>
            <strong className="down">{Number(stock.limit_down).toLocaleString()}</strong>
          </div>
          <div>
            <span>成交量</span>
            <strong>{stock.volume.toLocaleString()}</strong>
          </div>
        </div>
      ) : (
        <div className="loading"><RefreshCw size={16} /> 載入中</div>
      )}
      <div className="tick-strip">
        {ticks.length === 0 ? <span>等待 tick stream</span> : ticks.map((tick, index) => (
          <span key={`${tick.code}-${index}`}>{tick.code} {Number(tick.close).toLocaleString()} / {tick.volume}</span>
        ))}
      </div>
    </section>
  );
}

