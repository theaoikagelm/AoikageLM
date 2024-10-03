import pytest
from aoikage.models import TokenSignal
from aoikage.analyzers.liquidity_analyzer import LiquidityAnalyzer
from aoikage.analyzers.signal_analyzer import SignalAnalyzer, _SIGNAL_PATTERNS
from aoikage.analyzers.chain_analyzer import ChainAnalyzer


def signal(**kw) -> TokenSignal:
    d = dict(
        token_address="AnalyzerCA",
        price_change_1h=2.0, price_change_24h=8.0,
        volume_24h=400_000, holder_count=2000,
        new_holders_24h=80, liquidity_usd=80_000,
        social_mentions_24h=120, dev_wallet_activity=5,
        whale_accumulation=20_000, sell_pressure=0.35,
        age_days=10, market_cap=900_000,
    )
    d.update(kw)
    return TokenSignal(**d)


class TestLiquidityAnalyzer:
    def setup_method(self): self.a = LiquidityAnalyzer()

    def test_returns_float(self):   assert isinstance(self.a.score(signal()), float)
    def test_range(self):           assert 0.0 <= self.a.score(signal()) <= 100.0

    def test_deep_liq_boosts(self):
        low  = self.a.score(signal(liquidity_usd=3_000))
        high = self.a.score(signal(liquidity_usd=600_000))
        assert high > low

    def test_thin_liq_penalized(self):
        v = self.a.score(signal(liquidity_usd=2_000, market_cap=500_000))
        assert v < 35

    def test_high_sell_pressure_penalized(self):
        low  = self.a.score(signal(sell_pressure=0.80))
        high = self.a.score(signal(sell_pressure=0.15))
        assert high > low

    def test_liq_ratio_low_penalized(self):
        v = self.a.score(signal(liquidity_usd=1_000, market_cap=500_000))
        assert v < 20

    def test_flags_thin_liq(self):
        flags = self.a.liquidity_flags(signal(liquidity_usd=3_000))
        assert any("$5k" in f or "5k" in f for f in flags)

    def test_flags_sell_pressure(self):
        flags = self.a.liquidity_flags(signal(sell_pressure=0.75))
        assert any("Sell" in f or "sell" in f.lower() for f in flags)

    def test_flags_clean_empty(self):
        flags = self.a.liquidity_flags(signal(
            liquidity_usd=200_000, market_cap=500_000, sell_pressure=0.25
        ))
        assert len(flags) == 0


class TestSignalAnalyzer:
    def setup_method(self): self.a = SignalAnalyzer()

    def test_returns_float(self):       assert isinstance(self.a.score(signal()), float)
    def test_range(self):               assert 0.0 <= self.a.score(signal()) <= 100.0

    def test_10_patterns_defined(self): assert len(_SIGNAL_PATTERNS) == 10

    def test_all_signals_pass(self):
        v = self.a.score(signal(
            price_change_24h=30.0, price_change_1h=3.0,
            new_holders_24h=200, holder_count=2000,
            whale_accumulation=100_000, sell_pressure=0.20,
            volume_24h=400_000, market_cap=900_000,
            dev_wallet_activity=8, social_mentions_24h=250,
            age_days=7, liquidity_usd=120_000,
        ))
        assert v >= 90

    def test_all_signals_fail(self):
        v = self.a.score(signal(
            price_change_24h=-5.0, price_change_1h=-1.0,
            new_holders_24h=0, holder_count=2000,
            whale_accumulation=-100_000, sell_pressure=0.80,
            volume_24h=10_000, market_cap=900_000,
            dev_wallet_activity=0, social_mentions_24h=0,
            age_days=90, liquidity_usd=3_000,
        ))
        assert v <= 10

    def test_active_signals_list(self):     assert isinstance(self.a.active_signals(signal()), list)

    def test_price_breakout_signal(self):
        s = self.a.active_signals(signal(price_change_24h=30.0, price_change_1h=4.0))
        assert "price_breakout" in s

    def test_no_breakout_on_down(self):
        s = self.a.active_signals(signal(price_change_24h=-5.0))
        assert "price_breakout" not in s

    def test_score_per_signal(self):
        none = self.a.score(signal(price_change_24h=-5.0, whale_accumulation=-1000,
                                   sell_pressure=0.80, volume_24h=500, market_cap=900_000,
                                   dev_wallet_activity=0, social_mentions_24h=0,
                                   age_days=90, new_holders_24h=0, liquidity_usd=3_000,
                                   price_change_1h=-1.0))
        one = self.a.score(signal(price_change_24h=30.0, price_change_1h=4.0,
                                  whale_accumulation=-1000, sell_pressure=0.80,
                                  volume_24h=500, market_cap=900_000,
                                  dev_wallet_activity=0, social_mentions_24h=0,
                                  age_days=90, new_holders_24h=0, liquidity_usd=3_000))
        assert one > none


class TestChainAnalyzer:
    def setup_method(self): self.a = ChainAnalyzer()

    def test_returns_float(self):   assert isinstance(self.a.score(signal()), float)
    def test_range(self):           assert 0.0 <= self.a.score(signal()) <= 100.0

    def test_whale_accumulation_boosts(self):
        low  = self.a.score(signal(whale_accumulation=-60_000))
        high = self.a.score(signal(whale_accumulation=150_000))
        assert high > low

    def test_whale_dump_penalized(self):
        v = self.a.score(signal(whale_accumulation=-80_000))
        assert v < 35

    def test_dev_active_boosts(self):
        dead = self.a.score(signal(dev_wallet_activity=0, age_days=30))
        live = self.a.score(signal(dev_wallet_activity=15, age_days=30))
        assert live > dead

    def test_old_abandoned_penalized(self):
        v = self.a.score(signal(age_days=200, dev_wallet_activity=0, whale_accumulation=0))
        assert v < 40

    def test_sweet_spot_age_boosts(self):
        old  = self.a.score(signal(age_days=200))
        good = self.a.score(signal(age_days=15))
        assert good > old
