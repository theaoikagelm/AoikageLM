# AoikageLM — Project Context

## What is this

Solana LLM agent prediction engine. Reads token market signals and generates trajectory forecasts using five weighted scoring modules + optional Claude Haiku reasoning. Outputs ORACLE → NULL verdicts with a confidence score and prediction horizon.

"Aoikage" — blue shadow. The model sees what the market hasn't priced in yet.

## Stack

- **Python 3.10+** — Core prediction engine, 98 tests
- **TypeScript** — CLI prediction client
- **Vue 3** — Real-time prediction dashboard
- **FastAPI** — REST oracle (`POST /predict`)
- **Docker** — Container deployment

## Verdicts

| Verdict | Score | Signal |
|---------|-------|--------|
| ORACLE  | 90–100 | High-confidence long trajectory |
| PROPHET | 75–89  | Strong alignment, act on it |
| SEER    | 60–74  | Partial signal, worth watching |
| WITNESS | 40–59  | Mixed — no clear edge |
| BLIND   | 20–39  | Noise — avoid entry |
| NULL    | 0–19   | Dead trajectory |

## Core Metrics (0–100)

- **momentum_score** (25%) — Price/volume trajectory strength and consistency
- **signal_clarity** (25%) — 10-pattern check: breakout, holder surge, whale accumulate, etc.
- **social_resonance** (20%) — Holder growth, social mentions, dev activity
- **liquidity_depth** (20%) — Liq/mcap ratio, sell pressure, pool health
- **chain_sentiment** (10%) — Age, whale net positioning, dev wallet activity

## Key Files

| Path | Role |
|------|------|
| `aoikage/models.py` | TokenSignal, AoikageVerdict, AoikageMetrics, PredictionReport |
| `aoikage/engine.py` | AoikageEngine — runs prediction, returns PredictionReport |
| `aoikage/agents/momentum_agent.py` | Price/volume momentum scoring |
| `aoikage/agents/sentiment_agent.py` | Sentiment + Claude Haiku fallback |
| `aoikage/analyzers/liquidity_analyzer.py` | Liquidity depth + flags |
| `aoikage/analyzers/signal_analyzer.py` | 10-pattern signal check |
| `aoikage/analyzers/chain_analyzer.py` | On-chain behavioral scoring |
| `aoikage/server.py` | FastAPI POST /predict |
| `ts/cli.ts` | TypeScript CLI oracle |
| `dashboard/` | Vue 3 dashboard |

## Running

```bash
pip install -e .
uvicorn aoikage.server:app --reload
```

## Testing

```bash
pytest tests/ -v           # 98 tests
pytest tests/ --cov=aoikage
```
