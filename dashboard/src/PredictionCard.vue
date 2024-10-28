<template>
  <div class="pred-card" :class="verdictClass">
    <div class="card-header">
      <span class="pred-id">{{ report.prediction_id }}</span>
      <span class="verdict-badge">{{ report.verdict }}</span>
    </div>
    <div class="token-addr">{{ report.token_address }}</div>
    <div class="conf-row">
      <span class="conf-label">CONFIDENCE</span>
      <span class="conf-value">{{ report.confidence.toFixed(1) }}</span>
      <span class="horizon-badge">{{ report.horizon.toUpperCase() }}</span>
    </div>
    <div class="metrics-grid">
      <div v-for="(val, key) in report.metrics" :key="key" class="metric-item">
        <span class="metric-label">{{ formatKey(key) }}</span>
        <div class="metric-bar">
          <div class="metric-fill" :style="{ width: val + '%' }" />
        </div>
        <span class="metric-val">{{ val.toFixed(0) }}</span>
      </div>
    </div>
    <ul class="signal-list">
      <li v-for="(line, i) in report.signals" :key="i">{{ line }}</li>
    </ul>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue";
import type { PredictionReport } from "./types";

const props = defineProps<{ report: PredictionReport }>();

const verdictClass = computed(() => ({
  "v-oracle":  props.report.verdict === "ORACLE",
  "v-prophet": props.report.verdict === "PROPHET",
  "v-seer":    props.report.verdict === "SEER",
  "v-witness": props.report.verdict === "WITNESS",
  "v-blind":   props.report.verdict === "BLIND",
  "v-null":    props.report.verdict === "NULL",
}));

function formatKey(k: string): string {
  return k.replace(/_/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
}
</script>

<style scoped>
.pred-card {
  background: #07070f;
  border: 1px solid #1a1a2e;
  border-radius: 8px;
  padding: 18px;
  font-family: "JetBrains Mono", monospace;
  color: #c9d1f0;
}
.card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
.pred-id { font-size: 1rem; font-weight: 700; letter-spacing: 2px; }
.verdict-badge { padding: 2px 10px; border-radius: 4px; font-size: 0.72rem; font-weight: 600; background: currentColor; color: #07070f; }
.token-addr { font-size: 0.68rem; color: #5a5f7a; margin-bottom: 12px; word-break: break-all; }
.conf-row { display: flex; align-items: center; gap: 12px; margin-bottom: 14px; }
.conf-label { font-size: 0.65rem; color: #5a5f7a; }
.conf-value { font-size: 1.9rem; font-weight: 700; flex: 1; }
.horizon-badge { font-size: 0.65rem; border: 1px solid currentColor; padding: 2px 8px; border-radius: 4px; }
.metrics-grid { display: flex; flex-direction: column; gap: 5px; margin-bottom: 12px; }
.metric-item { display: grid; grid-template-columns: 140px 1fr 34px; align-items: center; gap: 8px; }
.metric-label { font-size: 0.63rem; color: #9aa0ba; }
.metric-bar { height: 3px; background: #1a1a2e; border-radius: 2px; overflow: hidden; }
.metric-fill { height: 100%; background: currentColor; border-radius: 2px; opacity: 0.7; }
.metric-val { font-size: 0.68rem; text-align: right; }
.signal-list { list-style: none; padding: 0; margin: 0; font-size: 0.62rem; color: #9aa0ba; }
.signal-list li { padding: 2px 0; border-top: 1px solid #1a1a2e; }
.v-oracle  { border-color: #c084fc; color: #c084fc; }
.v-prophet { border-color: #60a5fa; color: #60a5fa; }
.v-seer    { border-color: #34d399; color: #34d399; }
.v-witness { border-color: #fbbf24; color: #fbbf24; }
.v-blind   { border-color: #f87171; color: #f87171; }
.v-null    { border-color: #374151; color: #4b5563; }
</style>
