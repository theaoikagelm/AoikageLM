from __future__ import annotations
import os
from fastapi import FastAPI
from pydantic import BaseModel
from .models import AoikageVerdict, AoikageMetrics, PredictionReport
from .engine import AoikageEngine

app = FastAPI(title="AoikageLM", version="0.1.0")
_engine = AoikageEngine(api_key=os.getenv("ANTHROPIC_API_KEY"))


class TokenSignalIn(BaseModel):
    token_address: str
    price_change_1h: float
    price_change_24h: float
    volume_24h: float
    holder_count: int
    new_holders_24h: int
    liquidity_usd: float
    social_mentions_24h: int
    dev_wallet_activity: int
    whale_accumulation: float
    sell_pressure: float
    age_days: int
    market_cap: float


@app.post("/predict")
def predict(body: TokenSignalIn) -> dict:
    from .models import TokenSignal
    signal = TokenSignal(**body.model_dump())
    report = _engine.predict(signal)
    return {
        "prediction_id": report.prediction_id,
        "token_address": report.token_address,
        "verdict": report.verdict.value,
        "confidence": report.confidence,
        "horizon": report.horizon,
        "metrics": {
            "momentum_score":   report.metrics.momentum_score,
            "signal_clarity":   report.metrics.signal_clarity,
            "social_resonance": report.metrics.social_resonance,
            "liquidity_depth":  report.metrics.liquidity_depth,
            "chain_sentiment":  report.metrics.chain_sentiment,
        },
        "signals": report.signals,
        "timestamp": report.timestamp,
    }


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "model": "aoikage-lm", "version": "0.1.0"}
