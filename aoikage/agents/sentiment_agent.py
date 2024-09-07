from __future__ import annotations
import os
from ..models import TokenSignal

_ORACLE_TOKENS = {"SOL", "JUP", "BONK", "WIF", "POPCAT"}
_DEAD_TOKENS   = {"SCAM", "RUG", "DUMP", "EXIT", "HONEY"}

_SENTIMENT_PROMPT = """\
You are AoikageLM, a Solana token trajectory prediction model.
Given the token signal data below, return ONLY a JSON object with:
  - "label": one of "bullish", "neutral", "bearish"
  - "reason": one sentence (max 12 words)

Token signal:
- 24h price change: {p24}%
- 1h price change: {p1}%
- New holders 24h: {nh}
- Social mentions 24h: {sm}
- Dev wallet activity: {dev}
- Whale accumulation: {whale} USD
- Sell pressure: {sp:.0%}
- Age: {age} days

Respond ONLY with JSON. No markdown."""


class SentimentAgent:
    """Social and on-chain sentiment scoring — holder growth and dev activity."""

    def __init__(self, api_key: str | None = None) -> None:
        self._key = api_key or os.getenv("ANTHROPIC_API_KEY", "")

    def score(self, t: TokenSignal) -> float:
        ticker = t.token_address.upper()
        if any(w in ticker for w in _ORACLE_TOKENS):
            base = 75.0
        elif any(w in ticker for w in _DEAD_TOKENS):
            base = 15.0
        else:
            base = self._heuristic(t)

        if self._key:
            try:
                base = self._claude_score(t, base)
            except Exception:
                pass
        return max(0.0, min(100.0, base))

    def _heuristic(self, t: TokenSignal) -> float:
        s = 40.0

        # new holder growth
        if t.holder_count > 0:
            growth = t.new_holders_24h / t.holder_count
            if growth >= 0.10:
                s += 20
            elif growth >= 0.05:
                s += 10
            elif growth < 0:
                s -= 15

        # social mentions
        if t.social_mentions_24h >= 500:
            s += 15
        elif t.social_mentions_24h >= 100:
            s += 8
        elif t.social_mentions_24h < 5:
            s -= 10

        # dev activity — devs still building is positive
        if t.dev_wallet_activity >= 10:
            s += 10
        elif t.dev_wallet_activity == 0 and t.age_days > 7:
            s -= 10

        return s

    def _claude_score(self, t: TokenSignal, fallback: float) -> float:
        import anthropic
        client = anthropic.Anthropic(api_key=self._key)
        prompt = _SENTIMENT_PROMPT.format(
            p24=t.price_change_24h, p1=t.price_change_1h,
            nh=t.new_holders_24h, sm=t.social_mentions_24h,
            dev=t.dev_wallet_activity, whale=t.whale_accumulation,
            sp=t.sell_pressure, age=t.age_days,
        )
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=80,
            messages=[{"role": "user", "content": prompt}],
        )
        import json
        data = json.loads(msg.content[0].text)
        label = data.get("label", "neutral")
        if label == "bullish":
            return min(100.0, fallback + 15)
        if label == "bearish":
            return max(0.0, fallback - 15)
        return fallback
