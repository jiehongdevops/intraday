import { BriefcaseBusiness } from 'lucide-react';
import { useTradingStore } from '../store/tradingStore';

export function PositionsPanel() {
  const positions = useTradingStore((state) => state.positions);
  return (
    <section className="panel table-panel">
      <div className="panel-title">
        <BriefcaseBusiness size={18} />
        <h2>部位</h2>
      </div>
      <table>
        <thead>
          <tr>
            <th>代號</th>
            <th>方向</th>
            <th>進場</th>
            <th>股數</th>
            <th>PnL</th>
          </tr>
        </thead>
        <tbody>
          {positions.map((position) => (
            <tr key={position.code}>
              <td>{position.code}</td>
              <td>{position.side}</td>
              <td>{Number(position.entry_price).toLocaleString()}</td>
              <td>{position.quantity.toLocaleString()}</td>
              <td className={Number(position.unrealized_pnl) >= 0 ? 'up' : 'down'}>
                {Number(position.unrealized_pnl).toLocaleString(undefined, { maximumFractionDigits: 0 })}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

