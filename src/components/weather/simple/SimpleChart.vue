<template>
  <!-- Grafico corto, senza scorrere di lato: area e linea nel disegno, scritte e puntino in HTML (così restano sempre da 15 px). -->
  <figure class="sc" role="img" :aria-label="label">
    <div class="sc-plot" :style="{ height: `${height}px` }">
      <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
        <path :d="area" :fill="color" fill-opacity=".28" />
        <path :d="line" fill="none" :stroke="color" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke" />
      </svg>
      <template v-if="mark">
        <span class="sc-dot" :style="{ left: `${mark.x}%`, top: `${mark.y}%` }" aria-hidden="true"></span>
        <span class="sc-val" :style="{ left: `${clampX(mark.x)}%`, top: `${Math.max(mark.y - 4, 0)}%` }" aria-hidden="true">{{ markText }}</span>
      </template>
    </div>
    <div class="sc-ax" aria-hidden="true">
      <span v-for="(l, k) in labels" :key="k" :style="{ left: `${l.x}%` }" :class="{ first: l.x <= 1, last: l.x >= 99 }">{{ l.text }}</span>
    </div>
  </figure>
</template>

<script setup>
import { computed } from 'vue'
// values: i numeri da disegnare (uno per ora); ticks: [{ i, text }] le scritte sotto; markIndex: il punto da evidenziare con markText.
const props = defineProps({
  values: { type: Array, required: true }, ticks: { type: Array, default: () => [] },
  markIndex: { type: Number, default: -1 }, markText: { type: String, default: '' },
  color: { type: String, default: 'var(--w2)' }, height: { type: Number, default: 110 },
  label: { type: String, default: '' }, zero: { type: Boolean, default: true }, // zero: la scala parte da 0
})
const n = computed(() => props.values.length)
const range = computed(() => {
  const v = props.values.filter(x => Number.isFinite(x))
  if (!v.length) return { lo: 0, hi: 1 }
  const hi = Math.max(...v), lo = props.zero ? Math.min(0, ...v) : Math.min(...v)
  return { lo, hi: hi === lo ? lo + 1 : hi }
})
const X = i => (n.value > 1 ? (i / (n.value - 1)) * 100 : 0)
const Y = v => 90 - ((v - range.value.lo) / (range.value.hi - range.value.lo)) * 74
const pts = computed(() => props.values.map((v, i) => (Number.isFinite(v) ? [X(i), Y(v)] : null)).filter(Boolean))
const line = computed(() => (pts.value.length ? `M${pts.value.map(p => `${p[0].toFixed(2)} ${p[1].toFixed(2)}`).join(' L')}` : ''))
const area = computed(() => (pts.value.length ? `${line.value} L${pts.value[pts.value.length - 1][0]} 100 L${pts.value[0][0]} 100Z` : ''))
const mark = computed(() => { const v = props.values[props.markIndex]; return Number.isFinite(v) ? { x: X(props.markIndex), y: Y(v) } : null })
const labels = computed(() => props.ticks.map(t => ({ x: X(t.i), text: t.text })))
const clampX = x => Math.min(Math.max(x, 8), 92)
</script>

<style scoped>
.sc { margin: 0; }
.sc-plot { position: relative; }
.sc-plot svg { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.sc-dot { position: absolute; width: 12px; height: 12px; margin: -6px 0 0 -6px; border-radius: 50%; background: var(--pb); border: 2px solid var(--sf); }
.sc-val { position: absolute; transform: translate(-50%, -100%); font-weight: 800; font-size: 0.95rem; white-space: nowrap; color: var(--fg); }
.sc-ax { position: relative; height: 1.6rem; margin-top: 4px; font-size: 0.95rem; font-weight: 700; color: var(--fg2); }
.sc-ax span { position: absolute; top: 0; transform: translateX(-50%); white-space: nowrap; }
.sc-ax span.first { transform: none; } .sc-ax span.last { transform: translateX(-100%); }
</style>
