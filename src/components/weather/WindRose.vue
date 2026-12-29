<template>
  <figure class="wr">
    <svg viewBox="-60 -60 120 120" class="wr-svg" role="img" :aria-label="label">
      <circle r="46" class="wr-ring" />
      <circle r="30" class="wr-ring wr-ring-in" />
      <g v-for="p in points" :key="p.abbr">
        <line :x1="p.x1" :y1="p.y1" :x2="p.x2" :y2="p.y2" class="wr-tick" :class="{ 'wr-tick-main': p.main }" />
        <text :x="p.tx" :y="p.ty" class="wr-lbl" :class="{ 'wr-lbl-n': p.abbr === 'N', 'wr-lbl-sm': !p.main && !p.half, 'wr-lbl-xs': p.half, 'wr-lbl-on': p.abbr === info.abbr }" text-anchor="middle" dominant-baseline="central">{{ p.abbr }}</text>
      </g>
      <g v-for="p in points" :key="'hit' + p.abbr" class="wr-hit" role="button" tabindex="0" :aria-label="t('weather.rose.open', { name: WINDS[p.abbr].name })"
         @click="openWind(p.abbr)" @keydown.enter.prevent="openWind(p.abbr)" @keydown.space.prevent="openWind(p.abbr)">
        <circle :cx="p.tx" :cy="p.ty" :r="p.half ? 7 : 10" fill="transparent" />
      </g>
      <circle v-if="info.calm" r="4" class="wr-calm" />
      <g v-else-if="info.arrow != null" class="wr-needle" :style="{ transform: `rotate(${info.arrow}deg)` }">
        <path d="M0 -34 L7 8 L0 3 L-7 8 Z" class="wr-arrow" transform="rotate(180)" />
      </g>
      <circle v-if="!info.calm" r="2.5" class="wr-hub" />
    </svg>
    <figcaption class="wr-cap">
      <span v-if="info.calm">{{ t('weather.wind.calm') }}</span>
      <span v-else-if="info.from">{{ t('weather.wind.from') }} <abbr :title="info.name">{{ info.abbr }}</abbr> · <b class="wr-wind">{{ info.wind }}</b> · <span class="wx-num">{{ info.deg }}°</span></span>
      <span v-else>{{ MISSING }}</span>
    </figcaption>
    <button type="button" class="wr-info m-press" :aria-label="t('weather.rose.info')" :title="t('weather.rose.info')" @click="openHistory"><Info :size="16" aria-hidden="true" /><span>{{ t('weather.rose.infoLabel') }}</span></button>
    <WindRoseSheet v-model="open" :mode="mode" :wind="sel" :current="sel === info.abbr" @select="openWind" @history="mode = 'history'" />
  </figure>
</template>

<script setup>
// Rosa dei venti: l'ago punta verso dove soffia il vento (deg + 180); il testo dice da dove arriva.
// Calmo = pallino al centro. Senza direzione solo la rosa vuota.
import { computed, ref } from 'vue'
import { Info } from 'lucide-vue-next'
import WindRoseSheet from './WindRoseSheet.vue'
import { WINDS } from '../../utils/windLore.js'
import { useI18n } from 'vue-i18n'
import { windInfo, MISSING } from '../../utils/weather.js'
const props = defineProps({ speed: { type: Number, default: null }, deg: { type: Number, default: null } })
const { t } = useI18n()
const info = computed(() => windInfo(props.speed, props.deg))
const open = ref(false), mode = ref('wind'), sel = ref(null)
function openWind(k) { sel.value = k; mode.value = 'wind'; open.value = true }
function openHistory() { sel.value = info.value.abbr; mode.value = 'history'; open.value = true }
const NAMES = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE', 'S', 'SSO', 'SO', 'OSO', 'O', 'ONO', 'NO', 'NNO']
const points = NAMES.map((abbr, i) => {
  const a = (i * 22.5 * Math.PI) / 180
  const main = i % 4 === 0
  const half = i % 2 === 1
  const r1 = main ? 40 : half ? 44 : 43
  const s = Math.sin(a), c = -Math.cos(a)
  return { abbr, main, half, x1: s * r1, y1: c * r1, x2: s * 46, y2: c * 46, tx: s * 53, ty: c * 53 }
})
const label = computed(() => info.value.calm ? t('weather.wind.calm') : info.value.from ? `${t('weather.wind.from')} ${info.value.wind} (${info.value.name}) · ${info.value.deg}°` : t('weather.missing'))
</script>

<style scoped>
.wr { position: relative; margin: 0; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.wr-svg { width: 100%; overflow: visible; max-width: 176px; height: auto; overflow: visible; }
.wr-ring { fill: none; stroke: rgb(var(--color-muted) / .45); stroke-width: 1; }
.wr-ring-in { stroke-dasharray: 2 3; }
.wr-tick { stroke: rgb(var(--color-muted)); stroke-width: 1; }
.wr-tick-main { stroke-width: 1.6; }
.wr-info { margin-top: 4px; min-height: 44px; padding: 0 12px 0 10px; gap: 6px; border: 1px solid rgb(var(--color-ocean-text) / .45); border-radius: 999px; background: rgb(var(--color-ocean-text) / .14); color: rgb(var(--color-ocean-text)); display: inline-flex; align-items: center; font-size: 0.9rem; font-weight: 600; cursor: pointer; }
.wr-lbl { font-size: 12px; font-weight: 700; fill: rgb(var(--color-muted)); }
.wr-hit { cursor: pointer; outline: none; }
.wr-hit:focus-visible circle { stroke: rgb(var(--color-ocean-text)); stroke-width: 1.2; }
.wr-info:focus-visible { outline: 2px solid rgb(var(--color-ocean-text)); border-radius: 12px; }
.wr-lbl-sm { font-size: 7.5px; font-weight: 600; }
.wr-lbl-xs { font-size: 5.5px; font-weight: 600; }
.wr-lbl-on { fill: rgb(var(--color-ocean-text)); }
.wr-lbl-n { fill: rgb(var(--color-foam)); }
.wr-needle { transform-origin: 0 0; transition: transform .4s ease; }
.wr-arrow { fill: rgb(var(--color-ocean-text)); }
.wr-hub { fill: rgb(var(--color-surface-2)); stroke: rgb(var(--color-ocean-text)); stroke-width: 1.2; }
.wr-calm { fill: rgb(var(--color-ocean-text)); }
.wr-cap { font-size: 0.9rem; color: rgb(var(--color-muted)); }
.wr-cap { text-align: center; }
.wr-wind { font-weight: 700; color: rgb(var(--color-ocean-text)); }
.wr-cap abbr { text-decoration: none; font-weight: 700; color: rgb(var(--color-foam)); }
@media (prefers-reduced-motion: reduce) { .wr-needle { transition: none; } }
</style>
