<template>
  <div class="app">
    <header class="app-header">
      <h1>AOIKAGE LM</h1>
      <p class="tagline">Solana Token Trajectory Prediction — LLM Signal Intelligence</p>
    </header>

    <main class="main">
      <form class="scan-form" @submit.prevent="predict">
        <input
          v-model="tokenAddress"
          class="token-input"
          placeholder="Enter token address..."
          required
        />
        <button type="submit" class="predict-btn" :disabled="loading">
          {{ loading ? "PREDICTING..." : "PREDICT" }}
        </button>
      </form>

      <div v-if="error" class="error-box">{{ error }}</div>

      <div v-if="reports.length" class="reports-grid">
        <PredictionCard v-for="r in reports" :key="r.prediction_id" :report="r" />
      </div>

      <div v-if="!reports.length && !loading" class="empty-state">
        Enter a token address to run trajectory prediction.
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";
import PredictionCard from "./PredictionCard.vue";
import type { PredictionReport, TokenSignal } from "./types";

const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

const tokenAddress = ref("");
const reports = ref<PredictionReport[]>([]);
const loading = ref(false);
const error = ref("");

async function predict(): Promise<void> {
  loading.value = true;
  error.value = "";
  const signal: TokenSignal = {
    token_address: tokenAddress.value,
    price_change_1h: 2.5,
    price_change_24h: 12.0,
    volume_24h: 900_000,
    holder_count: 3500,
    new_holders_24h: 180,
    liquidity_usd: 120_000,
    social_mentions_24h: 200,
    dev_wallet_activity: 6,
    whale_accumulation: 40_000,
    sell_pressure: 0.30,
    age_days: 11,
    market_cap: 2_000_000,
  };
  try {
    const res = await fetch(`${API_URL}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(signal),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const report: PredictionReport = await res.json();
    reports.value = [report, ...reports.value.slice(0, 11)];
  } catch (e) {
    error.value = (e as Error).message;
  } finally {
    loading.value = false;
  }
}
</script>

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #03030a; color: #c9d1f0; font-family: "JetBrains Mono", monospace; min-height: 100vh; }
</style>

<style scoped>
.app { max-width: 1200px; margin: 0 auto; padding: 24px 16px; }
.app-header { text-align: center; margin-bottom: 32px; }
.app-header h1 { font-size: 2.2rem; font-weight: 700; letter-spacing: 5px; color: #c084fc; }
.tagline { font-size: 0.72rem; color: #5a5f7a; margin-top: 6px; }
.scan-form { display: flex; gap: 12px; margin-bottom: 24px; }
.token-input { flex: 1; padding: 10px 14px; background: #07070f; border: 1px solid #1a1a2e; border-radius: 6px; color: #c9d1f0; font-size: 0.85rem; font-family: inherit; }
.token-input:focus { outline: none; border-color: #c084fc; }
.predict-btn { padding: 10px 24px; background: #c084fc; border: none; border-radius: 6px; color: #07070f; font-weight: 700; font-family: inherit; cursor: pointer; letter-spacing: 1px; }
.predict-btn:disabled { opacity: 0.5; cursor: not-allowed; }
.error-box { background: #1a1a2e; border: 1px solid #f87171; color: #f87171; padding: 10px 14px; border-radius: 6px; margin-bottom: 16px; font-size: 0.8rem; }
.reports-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(360px, 1fr)); gap: 16px; }
.empty-state { text-align: center; color: #374151; font-size: 0.8rem; padding: 60px 0; }
</style>
