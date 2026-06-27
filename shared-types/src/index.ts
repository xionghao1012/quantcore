export interface BarData {
  datetime: string;
  symbol: string;
  open: number;
  high: number;
  low: number;
  close: number;
  volume: number;
  amount: number;
}

export interface BacktestRequest {
  strategyName: string;
  symbols: string[];
  startDate: string;
  endDate: string;
  initialCash: number;
  strategyParams?: Record<string, any>;
}

export interface BacktestResult {
  totalReturn: number;
  maxDrawdown: number;
  totalTrades: number;
  winRate: number;
  initialCash: number;
  finalValue: number;
  equityCurve: { date: number; value: number }[];
  trades: any[];
}

export interface Strategy {
  id: string;
  name: string;
  type: string;
  config: Record<string, any>;
  status: 'draft' | 'active' | 'paused' | 'stopped';
  createdAt: string;
}

export interface User {
  userId: string;
  email: string;
  username: string;
}

export type FeatureTier = 'open' | 'pro' | 'enterprise';