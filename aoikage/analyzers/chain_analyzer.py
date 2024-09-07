from __future__ import annotations
from ..models import TokenSignal


class ChainAnalyzer:
    """On-chain behavioral sentiment — age, dev activity, whale positioning."""

    def score(self, t: TokenSignal) -> float:
        s = 40.0

        # token age — sweet spot is 3–60 days
        if 3 <= t.age_days <= 60:
            s += 15   # active launch window
        elif t.age_days > 180:
            s -= 10   # old and forgotten
        elif t.age_days < 1:
            s -= 15   # too new, no signal

        # whale net positioning
        if t.whale_accumulation >= 100_000:
            s += 20
        elif t.whale_accumulation >= 10_000:
            s += 10
        elif t.whale_accumulation < -50_000:
            s -= 25   # whales dumping
        elif t.whale_accumulation < 0:
            s -= 8

        # dev wallet activity
        if t.dev_wallet_activity >= 10:
            s += 10
        elif t.dev_wallet_activity == 0 and t.age_days > 14:
            s -= 15   # devs abandoned

        return max(0.0, min(100.0, s))
