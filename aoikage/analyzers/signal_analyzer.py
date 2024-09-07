from __future__ import annotations
from ..models import TokenSignal

_SIGNAL_PATTERNS: dict[str, object] = {
    "price_breakout":    lambda t: t.price_change_24h >= 25 and t.price_change_1h > 0,
    "holder_surge":      lambda t: t.holder_count > 0 and t.new_holders_24h / t.holder_count >= 0.08,
    "whale_accumulate":  lambda t: t.whale_accumulation > 50_000,
    "low_sell_pressure": lambda t: t.sell_pressure <= 0.25,
    "volume_spike":      lambda t: t.market_cap > 0 and t.volume_24h / t.market_cap >= 0.40,
    "dev_active":        lambda t: t.dev_wallet_activity >= 5,
    "social_buzz":       lambda t: t.social_mentions_24h >= 200,
    "young_token":       lambda t: t.age_days <= 14,
    "deep_liquidity":    lambda t: t.liquidity_usd >= 100_000,
    "reversal_signal":   lambda t: t.price_change_1h > 3 and t.price_change_24h < -5,
}


class SignalAnalyzer:
    """Pattern-based signal clarity — counts how many prediction signals are active."""

    def score(self, t: TokenSignal) -> float:
        passed = sum(1 for fn in _SIGNAL_PATTERNS.values() if fn(t))  # type: ignore[operator]
        return round(passed * 10.0, 1)

    def active_signals(self, t: TokenSignal) -> list[str]:
        return [name for name, fn in _SIGNAL_PATTERNS.items() if fn(t)]  # type: ignore[operator]
