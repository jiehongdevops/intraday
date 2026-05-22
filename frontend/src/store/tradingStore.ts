import { create } from 'zustand';
import type { DailyReviewItem, Position, StockSnapshot, TickPayload } from '../types/trading';

interface TradingState {
  selectedCode: string;
  stock: StockSnapshot | null;
  positions: Position[];
  review: DailyReviewItem[];
  ticks: TickPayload[];
  setSelectedCode: (code: string) => void;
  setStock: (stock: StockSnapshot) => void;
  setPositions: (positions: Position[]) => void;
  setReview: (review: DailyReviewItem[]) => void;
  pushTick: (tick: TickPayload) => void;
}

export const useTradingStore = create<TradingState>((set) => ({
  selectedCode: '2330',
  stock: null,
  positions: [],
  review: [],
  ticks: [],
  setSelectedCode: (selectedCode) => set({ selectedCode }),
  setStock: (stock) => set({ stock }),
  setPositions: (positions) => set({ positions }),
  setReview: (review) => set({ review }),
  pushTick: (tick) => set((state) => ({ ticks: [tick, ...state.ticks].slice(0, 20) })),
}));

