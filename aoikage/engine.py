from __future__ import annotations
import hashlib
from .models import TokenSignal, AoikageVerdict, AoikageMetrics, PredictionReport
from .agents.momentum_agent import MomentumAgent
from .agents.sentiment_agent import SentimentAgent
from .analyzers.liquidity_analyzer import LiquidityAnalyzer
from .analyzers.signal_analyzer import SignalAnalyzer
from .analyzers.chain_analyzer import ChainAnalyzer


class AoikageEngine:
    def __init__(self, api_key: str | None = None) -> None:
        self._momentum  = MomentumAgent()
        self._sentiment = SentimentAgent(api_key)
        self._liquidity = LiquidityAnalyzer()
        self._signal    = SignalAnalyzer()
        self._chain     = ChainAnalyzer()

    def predict(self, t: TokenSignal) -> PredictionReport:
        momentum  = self._momentum.score(t)
        sentiment = self._sentiment.score(t)
        liquidity = self._liquidity.score(t)
        signal    = self._signal.score(t)
        chain     = self._chain.score(t)

        metrics = AoikageMetrics(
            momentum_score  = momentum,
            signal_clarity  = signal,
            social_resonance= sentiment,
            liquidity_depth = liquidity,
            chain_sentiment = chain,
        )

        confidence = round(
            momentum  * 0.25 +
            signal    * 0.25 +
            sentiment * 0.20 +
            liquidity * 0.20 +
            chain     * 0.10,
            2,
        )

        verdict  = self._verdict(confidence)
        pid      = self._prediction_id(t.token_address)
        horizon  = self._horizon(t)
        signals  = self._build_signals(t, metrics, verdict, pid)

        return PredictionReport(
            prediction_id = pid,
            token_address = t.token_address,
            verdict       = verdict,
            confidence    = confidence,
            horizon       = horizon,
            metrics       = metrics,
            signals       = signals,
        )

    @staticmethod
    def _verdict(score: float) -> AoikageVerdict:
        if score >= 90: return AoikageVerdict.ORACLE
        if score >= 75: return AoikageVerdict.PROPHET
        if score >= 60: return AoikageVerdict.SEER
        if score >= 40: return AoikageVerdict.WITNESS
        if score >= 20: return AoikageVerdict.BLIND
        return AoikageVerdict.NULL

    @staticmethod
    def _prediction_id(address: str) -> str:
        return hashlib.sha256(address.encode()).hexdigest()[:8].upper()

    @staticmethod
    def _horizon(t: TokenSignal) -> str:
        if t.price_change_1h > 5 and t.price_change_24h > 15:
            return "short"
        if t.age_days <= 30 and t.new_holders_24h > 0:
            return "medium"
        return "long"

    def _build_signals(
        self,
        t: TokenSignal,
        m: AoikageMetrics,
        verdict: AoikageVerdict,
        pid: str,
    ) -> list[str]:
        lines: list[str] = [f"[AOIKAGE-ID: {pid}]"]

        traj = self._momentum.trajectory_label(t)
        lines.append(f"[MOMENTUM] {traj.upper()} — 24h: {t.price_change_24h:+.1f}% | 1h: {t.price_change_1h:+.1f}%")

        active = self._signal.active_signals(t)
        if active:
            lines.append(f"[SIGNAL] Active patterns: {', '.join(active)}")

        flags = self._liquidity.liquidity_flags(t)
        lines.extend(flags)

        if t.whale_accumulation > 10_000:
            lines.append(f"[CHAIN] Whale net accumulation: +${t.whale_accumulation:,.0f}")
        elif t.whale_accumulation < -10_000:
            lines.append(f"[CHAIN] Whale net distribution: ${t.whale_accumulation:,.0f}")

        lines.append(f"[VERDICT] {verdict.value} — {m.momentum_score * 0.25 + m.signal_clarity * 0.25 + m.social_resonance * 0.20 + m.liquidity_depth * 0.20 + m.chain_sentiment * 0.10:.1f}")
        return lines
