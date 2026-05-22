import { DailyReviewPanel } from '../components/DailyReviewPanel';
import { MarketPanel } from '../components/MarketPanel';
import { OrderTicket } from '../components/OrderTicket';
import { PositionsPanel } from '../components/PositionsPanel';
import { useDashboardData } from '../hooks/useDashboardData';

export function DashboardPage() {
  useDashboardData();
  return (
    <main className="shell">
      <header className="topbar">
        <div>
          <h1>Intraday TWSE Dashboard</h1>
          <span>FastAPI / Shioaji-ready / WebSocket</span>
        </div>
        <div className="session-pill">TWSE Regular Session</div>
      </header>
      <div className="dashboard-grid">
        <MarketPanel />
        <OrderTicket />
        <PositionsPanel />
        <DailyReviewPanel />
      </div>
    </main>
  );
}

