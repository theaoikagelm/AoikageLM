import pytest
import time
from aoikage.models import TokenSignal, AoikageVerdict
from aoikage.engine import AoikageEngine


def signal(**kw) -> TokenSignal:
    d = dict(
        token_address="EngineCA01",
        price_change_1h=2.0, price_change_24h=8.0,
        volume_24h=500_000, holder_count=3000,
        new_holders_24h=100, liquidity_usd=80_000,
        social_mentions_24h=150, dev_wallet_activity=5,
        whale_accumulation=30_000, sell_pressure=0.35,
        age_days=12, market_cap=1_200_000,
    )
    d.update(kw)
    return TokenSignal(**d)


@pytest.fixture
def engine():
    return AoikageEngine(api_key=None)


def test_predict_returns_report(engine):        assert engine.predict(signal()) is not None
def test_report_verdict_type(engine):           assert isinstance(engine.predict(signal()).verdict, AoikageVerdict)
def test_report_pid_8chars(engine):             assert len(engine.predict(signal()).prediction_id) == 8
def test_report_pid_uppercase(engine):          r = engine.predict(signal()); assert r.prediction_id == r.prediction_id.upper()
def test_report_confidence_range(engine):       r = engine.predict(signal()); assert 0.0 <= r.confidence <= 100.0
def test_report_signals_not_empty(engine):      assert len(engine.predict(signal()).signals) > 0
def test_report_signals_has_verdict(engine):    assert any("VERDICT" in l for l in engine.predict(signal()).signals)
def test_report_contract_preserved(engine):
    r = engine.predict(signal(token_address="UNIQUEAOI"))
    assert r.token_address == "UNIQUEAOI"

def test_report_timestamp_set(engine):
    r = engine.predict(signal())
    assert r.timestamp >= time.time() - 2

def test_null_for_dead_token(engine):
    r = engine.predict(signal(
        price_change_1h=-15.0, price_change_24h=-40.0,
        volume_24h=500, holder_count=50,
        new_holders_24h=-5, liquidity_usd=1_000,
        social_mentions_24h=0, dev_wallet_activity=0,
        whale_accumulation=-80_000, sell_pressure=0.90,
        age_days=200, market_cap=10_000,
    ))
    assert r.verdict in (AoikageVerdict.NULL, AoikageVerdict.BLIND)

def test_oracle_for_strong_signal(engine):
    r = engine.predict(signal(
        price_change_1h=8.0, price_change_24h=45.0,
        volume_24h=5_000_000, holder_count=8000,
        new_holders_24h=900, liquidity_usd=800_000,
        social_mentions_24h=800, dev_wallet_activity=15,
        whale_accumulation=200_000, sell_pressure=0.15,
        age_days=7, market_cap=4_000_000,
    ))
    assert r.verdict in (AoikageVerdict.ORACLE, AoikageVerdict.PROPHET, AoikageVerdict.SEER)

def test_different_tokens_different_ids(engine):
    r1 = engine.predict(signal(token_address="AAA"))
    r2 = engine.predict(signal(token_address="BBB"))
    assert r1.prediction_id != r2.prediction_id

def test_metrics_all_in_range(engine):
    m = engine.predict(signal()).metrics
    for v in [m.momentum_score, m.signal_clarity, m.social_resonance, m.liquidity_depth, m.chain_sentiment]:
        assert 0.0 <= v <= 100.0

def test_horizon_short_on_breakout(engine):
    r = engine.predict(signal(price_change_1h=8.0, price_change_24h=20.0))
    assert r.horizon == "short"

def test_horizon_long_on_old_token(engine):
    r = engine.predict(signal(price_change_1h=0.5, price_change_24h=1.0, age_days=90))
    assert r.horizon == "long"

def test_liq_warn_in_signals(engine):
    r = engine.predict(signal(liquidity_usd=1_000, sell_pressure=0.80))
    assert any("WARN" in l for l in r.signals)

def test_momentum_signal_in_report(engine):
    r = engine.predict(signal(price_change_24h=35.0, price_change_1h=6.0))
    assert any("MOMENTUM" in l for l in r.signals)
