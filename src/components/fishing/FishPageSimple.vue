<template>
  <!-- I pesci oggi (A12): il livello in parole, quando sono più attivi, cosa conta. Stessi dati del foglio di prima. -->
  <div class="sx">
    <section class="sx-card" aria-labelledby="fp-w">
      <h2 id="fp-w" class="fp-word">{{ word }} <FishMeter :level="rec.level" fish /></h2>
      <p class="sx-p">{{ t(`fishAct.advice.${key}`) }}</p>
      <p v-if="staleTime" class="sx-mu" role="status">{{ t('fishAct.offlineStale', { time: staleTime }) }}</p>
    </section>

    <section class="sx-card" aria-labelledby="fp-h">
      <h2 id="fp-h" class="sx-t">{{ t('fishAct.pageHours') }}</h2>
      <p v-if="detail.loading" class="sx-mu" role="status">{{ t('fishAct.loading') }}</p>
      <template v-else-if="act">
        <div class="fp-bars" role="img" :aria-label="chartAria">
          <i v-for="b in bars" :key="b.h" :class="{ top: b.top, now: b.now }" :style="{ height: `${b.pct}%` }"></i>
        </div>
        <div class="fp-ax" aria-hidden="true"><span v-for="h in [0, 6, 12, 18, 24]" :key="h" :style="{ left: `${(h / 24) * 100}%` }">{{ h }}</span></div>
        <p class="sx-p fp-win">{{ winText }}</p>
        <p v-if="sunLine" class="sx-mu">{{ sunLine }}</p>
      </template>
      <p v-else class="sx-mu">{{ t('fishAct.chartMissing') }}</p>
    </section>

    <h2 class="sx-h">{{ t('fishAct.pageFactors') }}</h2>
    <ul class="sx-list">
      <li v-for="f in factors" :key="f.key" class="fp-f">
        <span class="sx-o sx-o-sea" aria-hidden="true"><component :is="ICON[f.key]" :size="24" /></span>
        <span class="sx-rt">
          <b>{{ t(`fishAct.factors.${f.key}`) }}</b>
          <span>{{ f.detail || f.text }}</span>
          <span v-if="f.detail && f.text && !same(f)" class="fp-txt">{{ f.text }}</span>
        </span>
        <span class="sx-side" :class="`sx-${f.effect === 'up' ? 'up' : f.effect === 'down' ? 'down' : 'same'}`">{{ t(`fishAct.effect.${f.effect}`) }}</span>
      </li>
    </ul>

    <p class="sx-tip"><CircleHelp :size="24" aria-hidden="true" /> <span>{{ t('fishAct.pageNote') }}</span></p>
    <button type="button" class="sx-btn m-press" aria-haspopup="dialog" @click="howOpen = true"><Info :size="22" aria-hidden="true" /> {{ t('fishAct.how') }}</button>

    <BottomSheet v-model="howOpen" :label="t('fishAct.howTitle')">
      <div class="fp-how">
        <h2 class="sx-t">{{ t('fishAct.howTitle') }}</h2>
        <p class="sx-p">{{ t('fishAct.howP1') }}</p>
        <ul><li v-for="(x, i) in howList" :key="i">{{ x }}</li></ul>
        <p class="sx-p">{{ t('fishAct.howP2') }}</p>
        <button type="button" class="sx-btn m-press" @click="howOpen = false">{{ t('fishAct.close') }}</button>
      </div>
    </BottomSheet>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { Info, CircleHelp, Sun, Waves, Gauge, Wind, Droplet } from 'lucide-vue-next'
import BottomSheet from '../motion/BottomSheet.vue'
import FishMeter from './FishMeter.vue'
import { useWeatherStore } from '../../stores/weather.js'
import { levelKey, visibleFactors, factorDetail } from '../../utils/fishActivity.js'
import { hhmm } from '../../utils/weather.js'
import '../../assets/weather-simple.css'

const props = defineProps({ rec: { type: Object, required: true }, staleTime: { type: String, default: '' } })
const { t, tm } = useI18n()
const weather = useWeatherStore()
const howOpen = ref(false)
const detail = ref({ loading: true, data: null })
const ICON = { light: Sun, tide: Waves, pressure: Gauge, wind: Wind, waterTemp: Droplet }

const key = computed(() => levelKey(props.rec.level))
const word = computed(() => t(`fishAct.simple.${key.value}`))
const howList = computed(() => tm('fishAct.howList'))
const act = computed(() => detail.value.data?.activity || null)
// Tutti e cinque i motivi, ciascuno con il suo testo: il dato di adesso (se c'è) e la spiegazione del server.
const factors = computed(() => {
  const text = new Map((act.value?.factors || []).map(f => [f.key, f.text]))
  return visibleFactors(props.rec.factors, 5).map(f => {
    const d = factorDetail(f.key, weather.data)
    return { ...f, text: text.get(f.key) || '', detail: d ? t(`fishAct.factorShort.${d.id}`, d.params || {}) : '' }
  })
})

const bars = computed(() => {
  const hs = (act.value?.hours || []).filter(h => h.level != null)
  const best = Math.max(0, ...hs.map(h => h.level))
  const bestHour = hs.find(h => h.level === best)?.hour
  return hs.map(h => ({ h: h.hour, pct: 14 + h.level * 17, top: h.hour === bestHour && best > 0, now: h.hour === props.rec.hour }))
})
const same = f => f.text.replace(/[.\s]+$/, '').toLowerCase() === f.detail.toLowerCase()
const hh = s => String(s).replace(/:00$/, '').replace(/^0/, '')
const winText = computed(() => {
  const w = act.value?.windows || []
  if (!w.length) return t('fishAct.windowNone')
  const s = w.map(x => t('fishAct.fromTo', { from: hh(x.from), to: hh(x.to) })).join(` ${t('weather.sx.and')} `)
  return s.charAt(0).toUpperCase() + s.slice(1)
})
const chartAria = computed(() => t('fishAct.chartAria', { windows: winText.value, level: word.value.toLowerCase() }))
const sunLine = computed(() => {
  const d = weather.data?.daily?.[0]
  return d?.sunrise && d?.sunset ? t('fishAct.sunLine', { a: hhmm(d.sunrise), b: hhmm(d.sunset) }) : ''
})

onMounted(async () => {
  const r = await weather.loadFishing(props.rec.date)
  detail.value = { loading: false, data: r.data }
})
</script>

<style scoped>
.fp-word { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; margin: 0; font-family: var(--font-display); font-weight: 800; font-size: 1.6rem; line-height: 1.15; }
.fp-bars { display: grid; grid-template-columns: repeat(24, minmax(0, 1fr)); align-items: end; gap: 3px; height: 120px; margin-top: 6px; }
.fp-bars i { display: block; border-radius: 4px 4px 0 0; background: var(--w2); min-height: 6px; }
.fp-bars i.top { background: var(--pb); }
.fp-bars i.now { outline: 2px solid var(--fg); outline-offset: 1px; }
.fp-ax { position: relative; height: 1.5rem; font-weight: 700; color: var(--fg2); }
.fp-ax span { position: absolute; top: 0; transform: translateX(-50%); }
.fp-ax span:first-child { transform: none; } .fp-ax span:last-child { transform: translateX(-100%); }
.fp-win { font-weight: 800; }
.fp-f { display: flex; align-items: center; gap: 14px; padding: 10px 14px; min-height: 68px; }
.fp-txt { font-size: 0.95rem; }
.fp-how { display: grid; gap: 12px; padding-top: 4px; }
.fp-how ul { margin: 0; padding-left: 20px; display: grid; gap: 6px; line-height: 1.4; }
</style>
