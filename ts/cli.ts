#!/usr/bin/env node
import { TokenSignal, PredictionReport } from "./types";

const API_URL = process.env.AOIKAGE_API_URL ?? "http://localhost:8000";

async function predict(signal: TokenSignal): Promise<PredictionReport> {
  const res = await fetch(`${API_URL}/predict`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(signal),
  });
  if (!res.ok) throw new Error(`API error: ${res.status}`);
  return res.json() as Promise<PredictionReport>;
}

function printReport(r: PredictionReport): void {
  const bar = "═".repeat(56);
  console.log(`\n╔${bar}╗`);
  console.log(`║  AOIKAGE LM — TOKEN PREDICTION${" ".repeat(25)}║`);
  console.log(`╠${bar}╣`);
  console.log(`║  PRED-ID : ${r.prediction_id.padEnd(44)}║`);
  console.log(`║  TOKEN   : ${r.token_address.slice(0, 44).padEnd(44)}║`);
  console.log(`║  VERDICT : ${r.verdict.padEnd(44)}║`);
  console.log(`║  CONF    : ${r.confidence.toFixed(1).padEnd(44)}║`);
  console.log(`║  HORIZON : ${r.horizon.padEnd(44)}║`);
  console.log(`╠${bar}╣`);
  console.log(`║  METRICS${" ".repeat(47)}║`);
  const m = r.metrics;
  const pad = (label: string, val: number) =>
    `║  ${label.padEnd(20)}: ${val.toFixed(1).padEnd(33)}║`;
  console.log(pad("Momentum", m.momentum_score));
  console.log(pad("Signal Clarity", m.signal_clarity));
  console.log(pad("Social Resonance", m.social_resonance));
  console.log(pad("Liquidity Depth", m.liquidity_depth));
  console.log(pad("Chain Sentiment", m.chain_sentiment));
  console.log(`╠${bar}╣`);
  console.log(`║  SIGNALS${" ".repeat(47)}║`);
  for (const line of r.signals) {
    const chunks: string[] = [];
    let s = line;
    while (s.length > 44) { chunks.push(s.slice(0, 44)); s = s.slice(44); }
    chunks.push(s);
    for (const c of chunks) console.log(`║    ${c.padEnd(52)}║`);
  }
  console.log(`╚${bar}╝\n`);
}

async function main(): Promise<void> {
  const sample: TokenSignal = {
    token_address: process.argv[2] ?? "DEMO_TOKEN",
    price_change_1h: 3.2,
    price_change_24h: 18.5,
    volume_24h: 1_800_000,
    holder_count: 4500,
    new_holders_24h: 320,
    liquidity_usd: 250_000,
    social_mentions_24h: 280,
    dev_wallet_activity: 8,
    whale_accumulation: 75_000,
    sell_pressure: 0.28,
    age_days: 9,
    market_cap: 3_200_000,
  };

  try {
    console.log("Running AoikageLM prediction...");
    const report = await predict(sample);
    printReport(report);
  } catch (err) {
    console.error("Error:", (err as Error).message);
    process.exit(1);
  }
}

main();
