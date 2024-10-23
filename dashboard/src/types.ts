export type AoikageVerdict =
  | "ORACLE"
  | "PROPHET"
  | "SEER"
  | "WITNESS"
  | "BLIND"
  | "NULL";

export interface AoikageMetrics {
  momentum_score: number;
  signal_clarity: number;
  social_resonance: number;
  liquidity_depth: number;
  chain_sentiment: number;
}

export interface PredictionReport {
  prediction_id: string;
  token_address: string;
  verdict: AoikageVerdict;
  confidence: number;
  horizon: string;
  metrics: AoikageMetrics;
  signals: string[];
  timestamp: number;
}

export interface TokenSignal {
  token_address: string;
  price_change_1h: number;
  price_change_24h: number;
  volume_24h: number;
  holder_count: number;
  new_holders_24h: number;
  liquidity_usd: number;
  social_mentions_24h: number;
  dev_wallet_activity: number;
  whale_accumulation: number;
  sell_pressure: number;
  age_days: number;
  market_cap: number;
}
