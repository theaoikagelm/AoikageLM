import pytest
from aoikage.models import TokenSignal
from aoikage.agents.momentum_agent import MomentumAgent
from aoikage.agents.sentiment_agent import SentimentAgent


def signal(**kw) -> TokenSignal:
    d = dict(
        token_address="AgentCA",
        price_change_1h=2.0, price_change_24h=8.0,
        volume_24h=400_000, holder_count=2000,
        new_holders_24h=80, liquidity_usd=60_000,
        social_mentions_24h=100, dev_wallet_activity=4,
        whale_accumulation=20_000, sell_pressure=0.35,
        age_days=10, market_cap=900_000,
    )
    d.update(kw)
    return TokenSignal(**d)


class TestMomentumAgent:
    def setup_method(self): self.a = MomentumAgent()

    def test_returns_float(self):       assert isinstance(self.a.score(signal()), float)
    def test_range(self):               assert 0.0 <= self.a.score(signal()) <= 100.0

    def test_strong_up_boosts(self):
        low  = self.a.score(signal(price_change_24h=-5.0))
        high = self.a.score(signal(price_change_24h=35.0))
        assert high > low

    def test_collapse_penalized(self):
        v = self.a.score(signal(price_change_24h=-30.0, price_change_1h=-5.0))
        assert v < 35

    def test_consistent_up_boosts(self):
        mixed = self.a.score(signal(price_change_1h=-2.0, price_change_24h=10.0))
        aligned = self.a.score(signal(price_change_1h=3.0, price_change_24h=10.0))
        assert aligned > mixed

    def test_dead_volume_penalized(self):
        dead = self.a.score(signal(volume_24h=1_000, market_cap=1_000_000))
        live = self.a.score(signal(volume_24h=600_000, market_cap=1_000_000))
        assert live > dead

    def test_trajectory_breakout(self):
        assert self.a.trajectory_label(signal(price_change_24h=30.0, price_change_1h=5.0)) == "breakout"

    def test_trajectory_collapse(self):
        assert self.a.trajectory_label(signal(price_change_24h=-25.0)) == "collapse"

    def test_trajectory_uptrend(self):
        assert self.a.trajectory_label(signal(price_change_24h=15.0)) == "uptrend"

    def test_trajectory_sideways(self):
        assert self.a.trajectory_label(signal(price_change_24h=3.0)) == "sideways"


class TestSentimentAgent:
    def setup_method(self): self.a = SentimentAgent(api_key=None)

    def test_returns_float(self):       assert isinstance(self.a.score(signal()), float)
    def test_range(self):               assert 0.0 <= self.a.score(signal()) <= 100.0

    def test_high_social_boosts(self):
        low  = self.a.score(signal(social_mentions_24h=2))
        high = self.a.score(signal(social_mentions_24h=600))
        assert high > low

    def test_holder_growth_boosts(self):
        low  = self.a.score(signal(new_holders_24h=5,   holder_count=2000))
        high = self.a.score(signal(new_holders_24h=250, holder_count=2000))
        assert high > low

    def test_dev_active_boosts(self):
        dead = self.a.score(signal(dev_wallet_activity=0, age_days=30))
        live = self.a.score(signal(dev_wallet_activity=15, age_days=30))
        assert live > dead

    def test_no_social_penalized(self):
        v = self.a.score(signal(social_mentions_24h=0, dev_wallet_activity=0, age_days=30))
        assert v < 45
