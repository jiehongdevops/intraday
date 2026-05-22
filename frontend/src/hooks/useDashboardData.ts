import { useEffect } from 'react';
import { fetchPositions, fetchReview, fetchStock } from '../services/api';
import { useTradingStore } from '../store/tradingStore';
import { connectTickStream } from '../websocket/ticks';

export function useDashboardData() {
  const selectedCode = useTradingStore((state) => state.selectedCode);
  const setStock = useTradingStore((state) => state.setStock);
  const setPositions = useTradingStore((state) => state.setPositions);
  const setReview = useTradingStore((state) => state.setReview);
  const pushTick = useTradingStore((state) => state.pushTick);

  useEffect(() => {
    let cancelled = false;
    async function load() {
      const [stock, positions, review] = await Promise.all([
        fetchStock(selectedCode),
        fetchPositions(),
        fetchReview(),
      ]);
      if (!cancelled) {
        setStock(stock);
        setPositions(positions);
        setReview(review);
      }
    }
    void load();
    return () => {
      cancelled = true;
    };
  }, [selectedCode, setPositions, setReview, setStock]);

  useEffect(() => {
    const socket = connectTickStream(pushTick);
    return () => socket.close();
  }, [pushTick]);
}

