<template>
  <!-- Il vento (A8): la rosa con lettere grandi da toccare, poi i tre numeri e la scheda del vento scelto. -->
  <div class="sx">
    <StayBanner :view="view" />
    <section class="sx-card ws-rose" :aria-label="t('weather.sx.roseLabel')">
      <div class="ws-wrap">
        <svg viewBox="-60 -60 120 120" class="ws-svg" aria-hidden="true">
          <circle r="46" fill="var(--b-casa)" />
          <path :d="star" fill="var(--w2)" stroke="var(--fg)" stroke-width="1.4" stroke-linejoin="round" />
          <path v-if="needle != null" d="M0 -40 L5 0 L0 6 L-5 0 Z" fill="var(--pb)" stroke="var(--fg)" stroke-width="1.4" stroke-linejoin="round" :transform="`rotate(${needle})`" />
          <circle r="4" fill="var(--sf)" stroke="var(--fg)" stroke-width="1.4" />
        </svg>
        <button v-for="p in main" :key="p.abbr" type="button" class="ws-l m-press" :class="{ on: sel === p.abbr }" :style="{ left: p.left, top: p.top }" :aria-pressed="sel === p.abbr ? 'true' : 'false'" :aria-label="`${p.abbr}: ${WINDS[p.abbr].name}`" @click="sel = p.abbr">{{ p.abbr }}</button>
      </div>
      <div v-if="mid" class="ws-mid" role="group" :aria-label="t('weather.sx.midWinds')">
        <button v-for="k in MIDS" :key="k" type="button" class="ws-chip m-press" :class="{ on: sel === k }" :aria-pressed="sel === k ? 'true' : 'false'" @click="sel = k">{{ k }}</button>
      </div>
      <p class="sx-p ws-hint">{{ t('weather.sx.tapLetter') }}</p>
    </section>

    <ul class="sx-kv">
      <li><span>{{ t('weather.sx.windFrom') }}</span><b>{{ fromName || missing }}</b></li>
      <li><span>{{ t('weather.sx.windSpeed') }}</span><b>{{ c.windSpeed == null ? missing : `${fmt(c.windSpeed)} km/h` }}</b></li>
      <li><span>{{ t('weather.sx.gust') }}</span><b>{{ c.windGust == null ? missing : `${fmt(c.windGust)} km/h` }}</b></li>
    </ul>

    <section v-if="w" class="sx-card" aria-live="polite">
      <h2 class="sx-t">{{ w.name }}</h2>
      <p class="sx-mu">{{ t('weather.wind.from') }} {{ w.from }} · {{ w.deg }}°<template v-if="sel === info.abbr"> · {{ t('weather.rose.now') }}</template></p>
      <p class="sx-p">{{ w.character }}</p>
      <p class="sx-p"><b>{{ t('weather.sx.forFishing') }}</b> {{ w.fishing }}</p>
    </section>

    <button type="button" class="sx-btn m-press" :aria-expanded="mid ? 'true' : 'false'" @click="mid = !mid"><Plus :size="22" aria-hidden="true" /> {{ mid ? t('weather.sx.hideMid') : t('weather.sx.showMid') }}</button>
    <RouterLink to="/meteo/storia" class="sx-btn m-press"><BookOpen :size="22" aria-hidden="true" /> {{ t('weather.sx.history') }}</RouterLink>

    <AllNumbers><WeatherNow :view="view" hide-top /></AllNumbers>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Plus, BookOpen } from 'lucide-vue-next'
import AllNumbers from './AllNumbers.vue'
import StayBanner from '../StayBanner.vue'
import WeatherNow from '../WeatherNow.vue'
import { WINDS } from '../../../utils/windLore.js'
import { fmt, windInfo, compass } from '../../../utils/weather.js'

const props = defineProps({ view: { type: Object, required: true } })
const { t } = useI18n()
const missing = t('sea.missing')
const c = computed(() => props.view.current)
const info = computed(() => windInfo(c.value.windSpeed, c.value.windDeg))
const fromName = computed(() => { const n = compass(c.value.windDeg)?.name; return n ? n.charAt(0).toUpperCase() + n.slice(1) : '' })
const MAIN = ['N', 'NE', 'E', 'SE', 'S', 'SO', 'O', 'NO']
const MIDS = ['NNE', 'ENE', 'ESE', 'SSE', 'SSO', 'OSO', 'ONO', 'NNO']
const route = useRoute()
const asked = String(route.query.vento || '')
const sel = ref(WINDS[asked] ? asked : (info.value.abbr || 'N'))
const mid = ref(MIDS.includes(sel.value))
const w = computed(() => WINDS[sel.value] || null)
const needle = computed(() => (info.value.calm || info.value.deg == null ? null : info.value.deg))   // l'ago punta da dove viene il vento (come la lettera evidenziata)
const main = MAIN.map((abbr, i) => {
  const a = (i * 45 * Math.PI) / 180
  return { abbr, left: `${50 + Math.sin(a) * 41}%`, top: `${50 - Math.cos(a) * 41}%` }
})
// Stella a otto punte: quattro lunghe (N E S O) e quattro corte
const star = (() => {
  const pts = []
  for (let i = 0; i < 16; i++) {
    const a = (i * 22.5 * Math.PI) / 180
    const r = i % 4 === 0 ? 36 : i % 2 === 0 ? 24 : 9
    pts.push(`${(Math.sin(a) * r).toFixed(1)} ${(-Math.cos(a) * r).toFixed(1)}`)
  }
  return `M${pts.join(' L')}Z`
})()
</script>

<style scoped>
.ws-rose { justify-items: center; gap: 12px; }
.ws-wrap { position: relative; width: min(100%, 330px); aspect-ratio: 1; }
.ws-svg { position: absolute; inset: 17%; width: 66%; height: 66%; }
.ws-l { position: absolute; width: 48px; height: 48px; margin: -24px 0 0 -24px; border-radius: 50%; border: 2px solid var(--bd2); background: var(--sf); color: var(--fg); font: inherit; font-weight: 900; cursor: pointer; padding: 0; }
.ws-l.on, .ws-chip.on { background: var(--pb); border-color: var(--pb); color: var(--onp); }
.ws-l:focus-visible, .ws-chip:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
.ws-mid { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
.ws-chip { min-width: 56px; min-height: 48px; padding: 0 10px; border-radius: 999px; border: 2px solid var(--bd2); background: var(--sf); color: var(--fg); font: inherit; font-weight: 900; cursor: pointer; }
.ws-hint { text-align: center; font-weight: 700; }
</style>
