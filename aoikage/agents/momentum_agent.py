from __future__ import annotations
from ..models import TokenSignal


class MomentumAgent:
    """Price and volume momentum scoring — trajectory strength and consistency."""

    def score(self, t: TokenSignal) -> float:
        s = 40.0

        # 24h price momentum
        if t.price_change_24h >= 30:
            s += 25
        elif t.price_change_24h >= 10:
            s += 15
        elif t.price_change_24h >= 0:
            s += 5
        elif t.price_change_24h < -20:
            s -= 20
        elif t.price_change_24h < -10:
            s -= 10

        # 1h momentum alignment with 24h
        if t.price_change_1h > 0 and t.price_change_24h > 0:
            s += 10   # consistent upward trajectory
        elif t.price_change_1h < 0 and t.price_change_24h < 0:
            s -= 10   # consistent downward
        elif t.price_change_1h > 5 and t.price_change_24h < 0:
            s += 5    # reversal signal

        # volume relative to market cap
        if t.market_cap > 0:
            vol_ratio = t.volume_24h / t.market_cap
            if vol_ratio >= 0.50:
                s += 15   # high turnover — active interest
            elif vol_ratio >= 0.20:
                s += 7
            elif vol_ratio < 0.02:
                s -= 15   # dead volume

        return max(0.0, min(100.0, s))

    def trajectory_label(self, t: TokenSignal) -> str:
        if t.price_change_24h >= 30 and t.price_change_1h > 0:
            return "breakout"
        if t.price_change_24h >= 10:
            return "uptrend"
        if t.price_change_24h < -20:
            return "collapse"
        if t.price_change_24h < -10:
            return "downtrend"
        return "sideways"
