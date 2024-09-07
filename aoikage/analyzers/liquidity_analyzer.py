from __future__ import annotations
from ..models import TokenSignal


class LiquidityAnalyzer:
    """Liquidity depth scoring — pool health and depth relative to market cap."""

    def score(self, t: TokenSignal) -> float:
        s = 40.0

        # absolute liquidity floor
        if t.liquidity_usd >= 500_000:
            s += 25
        elif t.liquidity_usd >= 100_000:
            s += 15
        elif t.liquidity_usd >= 20_000:
            s += 5
        elif t.liquidity_usd < 5_000:
            s -= 25   # nearly unexitable

        # liquidity vs market cap ratio
        if t.market_cap > 0:
            liq_ratio = t.liquidity_usd / t.market_cap
            if liq_ratio >= 0.20:
                s += 15   # well-backed
            elif liq_ratio >= 0.08:
                s += 7
            elif liq_ratio < 0.02:
                s -= 20   # honeypot-like depth

        # sell pressure penalty
        if t.sell_pressure >= 0.70:
            s -= 15
        elif t.sell_pressure <= 0.30:
            s += 10

        return max(0.0, min(100.0, s))

    def liquidity_flags(self, t: TokenSignal) -> list[str]:
        flags: list[str] = []
        if t.liquidity_usd < 5_000:
            flags.append("[WARN] Liquidity under $5k — exit risk critical")
        if t.market_cap > 0 and t.liquidity_usd / t.market_cap < 0.02:
            flags.append("[WARN] Liq/mcap ratio <2% — potential honeypot")
        if t.sell_pressure >= 0.70:
            flags.append(f"[WARN] Sell pressure {t.sell_pressure:.0%} — distribution detected")
        return flags
