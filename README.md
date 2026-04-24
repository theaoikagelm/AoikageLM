<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0a001a,100:7c3aed&height=200&section=header&text=AOIKAGE%20LM&fontSize=52&fontColor=ffffff&fontAlignY=38&desc=Solana%20LLM%20Token%20Trajectory%20Prediction&descAlignY=60&descColor=c084fc" />

[![Python](https://img.shields.io/badge/Python-3.10+-7c3aed?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Tests](https://img.shields.io/badge/Tests-98%20passing-22c55e?style=flat-square)](tests/)
[![FastAPI](https://img.shields.io/badge/FastAPI-oracle-7c3aed?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Vue 3](https://img.shields.io/badge/Vue%203-dashboard-7c3aed?style=flat-square&logo=vue.js&logoColor=white)](dashboard/)
[![License](https://img.shields.io/badge/License-MIT-7c3aed?style=flat-square)](LICENSE)

**LLM-powered token trajectory prediction on Solana.**
Five signal modules. One verdict. Horizon-aware forecasting.

**$AOIKA** — `B1pmcPwiLn3YN1sXbcQ271ngEQoavEB9MkDAqPpjpump`

</div>

---

## What It Does

AoikageLM reads raw token market signals — price momentum, whale positioning, liquidity depth, holder growth, social resonance — and runs them through a five-module scoring engine with optional Claude Haiku reasoning to produce trajectory predictions: **ORACLE → NULL**.

```
POST /predict  →  PredictionReport { verdict, confidence, horizon, metrics, signals }
```

---

## Verdicts

| Verdict | Confidence | What It Means |
|---------|-----------|---------------|
| `ORACLE`  | 90–100 | High-confidence trajectory. Strong multi-signal alignment. |
| `PROPHET` | 75–89  | Solid signal. Whale + momentum + social aligned. |
| `SEER`    | 60–74  | Partial signal. Watch for confirmation. |
| `WITNESS` | 40–59  | Mixed signals. No clear edge either way. |
| `BLIND`   | 20–39  | Signal noise. Risk/reward unfavorable. |
| `NULL`    | 0–19   | Dead or manipulated trajectory. No entry. |

---

## Prediction Signals

Five modules, each scored 0–100:

| Module | Weight | Measures |
|--------|--------|----------|
| **momentum_score** | 25% | 24h/1h price alignment, volume/mcap ratio |
| **signal_clarity** | 25% | 10-pattern check: breakout, whale accumulate, holder surge... |
| **social_resonance** | 20% | Holder growth rate, social mentions, dev activity |
| **liquidity_depth** | 20% | Liq/mcap ratio, sell pressure, pool size |
| **chain_sentiment** | 10% | Token age, whale net positioning, dev wallet behavior |

---

## Install

```bash
pip install aoikage-lm
```

Or from source:

```bash
git clone https://github.com/theaoikagelm/AoikageLM.git
cd AoikageLM
pip install -e ".[dev]"
```

---

## Usage

### Python

```python
from aoikage.models import TokenSignal
from aoikage.engine import AoikageEngine

engine = AoikageEngine()

signal = TokenSignal(
    token_address="YourTokenHere",
    price_change_1h=3.2,
    price_change_24h=18.5,
    volume_24h=1_800_000,
    holder_count=4500,
    new_holders_24h=320,
    liquidity_usd=250_000,
    social_mentions_24h=280,
    dev_wallet_activity=8,
    whale_accumulation=75_000,
    sell_pressure=0.28,
    age_days=9,
    market_cap=3_200_000,
)

report = engine.predict(signal)
print(report.verdict)       # PROPHET
print(report.confidence)    # 77.3
print(report.horizon)       # medium
for line in report.signals:
    print(line)
```

### REST API

```bash
uvicorn aoikage.server:app --reload
```

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"token_address":"YourToken","price_change_1h":3.2,"price_change_24h":18.5,"volume_24h":1800000,"holder_count":4500,"new_holders_24h":320,"liquidity_usd":250000,"social_mentions_24h":280,"dev_wallet_activity":8,"whale_accumulation":75000,"sell_pressure":0.28,"age_days":9,"market_cap":3200000}'
```

### Docker

```bash
docker compose up
# API → http://localhost:8000
# Dashboard → http://localhost:3000
```

---

## Architecture

```
TokenSignal (13 market signal fields)
       │
       ├─ MomentumAgent       → momentum_score   (price/volume trajectory)
       ├─ SentimentAgent      → social_resonance  (holder growth, social, dev)
       ├─ LiquidityAnalyzer   → liquidity_depth   (pool health, sell pressure)
       ├─ SignalAnalyzer       → signal_clarity    (10-pattern check)
       └─ ChainAnalyzer        → chain_sentiment   (age, whale, dev behavior)
              │
         AoikageEngine (weighted confidence score)
              │
         PredictionReport { prediction_id, verdict, confidence, horizon, metrics, signals }
```

---

## Prediction Output

```
[AOIKAGE-ID: B7C2A4F1]
[MOMENTUM] UPTREND — 24h: +18.5% | 1h: +3.2%
[SIGNAL] Active patterns: price_breakout, holder_surge, whale_accumulate, low_sell_pressure, dev_active
[CHAIN] Whale net accumulation: +$75,000
[VERDICT] PROPHET — 77.3
```

---

## Tests

```bash
pytest tests/ -v           # 98 tests
pytest tests/ --cov=aoikage
```

---

<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7c3aed,100:0a001a&height=80&section=footer" />
</div>
