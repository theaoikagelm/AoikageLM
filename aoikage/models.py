from __future__ import annotations
import time
from dataclasses import dataclass, field
from enum import Enum


class AoikageVerdict(str, Enum):
    ORACLE    = "ORACLE"    # 90-100  — high-confidence long signal
    PROPHET   = "PROPHET"   # 75-89   — strong trajectory alignment
    SEER      = "SEER"      # 60-74   — partial signal, watch closely
    WITNESS   = "WITNESS"   # 40-59   — mixed, no edge
    BLIND     = "BLIND"     # 20-39   — signal noise, avoid
    NULL      = "NULL"      # 0-19    — no signal, dead trajectory


@dataclass
class TokenSignal:
    token_address: str
    price_change_1h: float       # % change, e.g. 5.2 or -3.1
    price_change_24h: float      # % change
    volume_24h: float            # USD
    holder_count: int
    new_holders_24h: int
    liquidity_usd: float
    social_mentions_24h: int
    dev_wallet_activity: int     # on-chain dev wallet tx count 24h
    whale_accumulation: float    # net whale buy volume 24h (can be negative)
    sell_pressure: float         # 0.0–1.0 ratio of sell txs
    age_days: int
    market_cap: float


@dataclass
class AoikageMetrics:
    momentum_score: float    # weight 0.25 — price/volume trajectory
    signal_clarity: float    # weight 0.25 — pattern confidence
    social_resonance: float  # weight 0.20 — social + holder growth
    liquidity_depth: float   # weight 0.20 — liquidity health
    chain_sentiment: float   # weight 0.10 — on-chain behavioral signals


@dataclass
class PredictionReport:
    prediction_id: str
    token_address: str
    verdict: AoikageVerdict
    confidence: float
    horizon: str             # "short" | "medium" | "long"
    metrics: AoikageMetrics
    signals: list[str] = field(default_factory=list)
    timestamp: float = field(default_factory=time.time)
