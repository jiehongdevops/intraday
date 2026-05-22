import { ClipboardCheck } from 'lucide-react';
import { useTradingStore } from '../store/tradingStore';

function reviewClass(gainPct: number, triggered: boolean): string {
  if (!triggered) return 'muted';
  if (gainPct > 0.015) return 'positive';
  return 'negative';
}

export function DailyReviewPanel() {
  const review = useTradingStore((state) => state.review);
  return (
    <section className="panel review-panel">
      <div className="panel-title">
        <ClipboardCheck size={18} />
        <h2>預測回顧</h2>
      </div>
      <div className="review-list">
        {review.map((item) => {
          const gain = Number(item.actual.max_potential_gain_pct);
          return (
            <article key={item.code} className={`review-item ${reviewClass(gain, item.actual.is_triggered)}`}>
              <div>
                <strong>{item.code} {item.name}</strong>
                <span>{item.strategy}</span>
              </div>
              <div>
                <span>觸發 {item.actual.is_triggered ? 'YES' : 'NO'}</span>
                <strong>{(gain * 100).toFixed(2)}%</strong>
              </div>
            </article>
          );
        })}
      </div>
    </section>
  );
}

