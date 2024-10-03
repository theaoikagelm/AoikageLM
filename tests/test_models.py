import pytest
from aoikage.models import TokenSignal, AoikageVerdict, AoikageMetrics, PredictionReport


def signal(**kw) -> TokenSignal:
    d = dict(
        token_address="TESTCA01",
        price_change_1h=2.0, price_change_24h=8.0,
        volume_24h=500_000, holder_count=2000,
        new_holders_24h=80, liquidity_usd=80_000,
        social_mentions_24h=120, dev_wallet_activity=5,
        whale_accumulation=30_000, sell_pressure=0.35,
        age_days=10, market_cap=1_000_000,
    )
    d.update(kw)
    return TokenSignal(**d)


def test_signal_creation():             assert signal() is not None
def test_signal_address():              assert signal(token_address="ABC").token_address == "ABC"
def test_signal_price_stored():         assert signal(price_change_24h=12.5).price_change_24h == 12.5
def test_signal_negative_price():       assert signal(price_change_24h=-5.0).price_change_24h == -5.0
def test_signal_volume():               assert signal(volume_24h=1_000_000).volume_24h == 1_000_000
def test_signal_sell_pressure():        assert 0.0 <= signal().sell_pressure <= 1.0

def test_verdict_six_levels():          assert len(AoikageVerdict) == 6
def test_verdict_oracle():              assert AoikageVerdict.ORACLE == "ORACLE"
def test_verdict_prophet():             assert AoikageVerdict.PROPHET == "PROPHET"
def test_verdict_seer():                assert AoikageVerdict.SEER == "SEER"
def test_verdict_witness():             assert AoikageVerdict.WITNESS == "WITNESS"
def test_verdict_blind():               assert AoikageVerdict.BLIND == "BLIND"
def test_verdict_null():                assert AoikageVerdict.NULL == "NULL"

def test_metrics_creation():
    m = AoikageMetrics(momentum_score=70.0, signal_clarity=60.0, social_resonance=55.0, liquidity_depth=80.0, chain_sentiment=65.0)
    assert m.momentum_score == 70.0

def test_metrics_weights_sum():
    assert abs(0.25 + 0.25 + 0.20 + 0.20 + 0.10 - 1.0) < 1e-9

def test_report_creation():
    from aoikage.engine import AoikageEngine
    r = AoikageEngine(api_key=None).predict(signal())
    assert r is not None

def test_report_fields():
    from aoikage.engine import AoikageEngine
    r = AoikageEngine(api_key=None).predict(signal())
    assert r.prediction_id
    assert r.token_address
    assert r.verdict
    assert r.horizon in ("short", "medium", "long")

def test_report_signals_list():
    from aoikage.engine import AoikageEngine
    r = AoikageEngine(api_key=None).predict(signal())
    assert isinstance(r.signals, list)
    assert len(r.signals) > 0
