<template>
  <!-- Il mare (A7): prima la frase e il grafico delle onde, poi la marea, poi l'elenco. Quello che resta sta in «Tutti i numeri». -->
  <div class="sx">
    <p v-if="!m.available" class="sx-card sx-p">{{ t('weather.sea.none') }}</p>
    <template v-else>
      <StayBanner :view="view" />
      <section v-if="waves.points.length" class="sx-card" aria-labelledby="sx-w">
        <h2 id="sx-w" class="sx-t">{{ t('weather.sx.waves') }}</h2>
        <p class="sx-p">{{ seaSentence }}</p>
        <SimpleChart :values="waves.points.map(p => p.height)" :ticks="hourTicks(waves.points, t('weather.sx.now'))" :mark-index="waves.maxIndex" :mark-text="waveShort(waves.max)" :label="t('weather.sea.waveAria', { max: fmt(waves.max, 1), time: hhmm(waves.maxTime), first: fmt(waves.points[0].height, 1), last: fmt(waves.points[waves.points.length - 1].height, 1) })" />
      </section>

      <section v-if="tides" class="sx-card" aria-labelledby="sx-ti">
        <h2 id="sx-ti" class="sx-t">{{ t('weather.sx.tide') }}</h2>
        <p class="sx-p">{{ tideSentence }}</p>
        <SimpleChart :values="tides.series.map(s => s.height)" :ticks="hourTicks(tides.series)" :mark-index="tideMax" :mark-text="`${Math.round(tides.series[tideMax].height * 100)} cm`" :zero="false" :label="t('weather.sea.tideAria', { summary: tideSentence })" />
      </section>
      <p v-else class="sx-note">{{ t('weather.sea.noTides') }}</p>

      <ul class="sx-kv">
        <li><span>{{ t('weather.sx.wave') }}</span><b>{{ waveLine }}</b></li>
        <li><span>{{ t('weather.sea.swell') }}</span><b>{{ m.swellHeight == null ? missing : waveShort(m.swellHeight) }}</b></li>
        <li><span>{{ t('weather.sx.water') }}</span><b>{{ m.seaTemp == null ? missing : t('weather.sx.degrees', { n: fmt(m.seaTemp) }) }}</b></li>
        <li v-if="m.currentSpeed != null"><span>{{ t('weather.sea.current') }}</span><b>{{ fmt(m.currentSpeed, 1) }} km/h{{ heading ? ` ${t('weather.sea.toward')} ${heading}` : '' }}</b></li>
      </ul>
      <p class="sx-note">{{ t('weather.sx.seaNote') }}</p>
    </template>

    <AllNumbers><WeatherSea :view="view" :now-iso="nowIso" :today="today" /></AllNumbers>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import SimpleChart from './SimpleChart.vue'
import AllNumbers from './AllNumbers.vue'
import StayBanner from '../StayBanner.vue'
import WeatherSea from '../WeatherSea.vue'
import { fmt, hhmm, waveSeries, fromNow, compass } from '../../../utils/weather.js'
import { waveHeightToSeaState, waveShort, SEA_ORDER } from '../../../utils/sea.js'
import { hourTicks } from './ticks.js'

const props = defineProps({ view: { type: Object, required: true }, nowIso: { type: String, default: null }, today: { type: String, default: '' } })
const { t } = useI18n()
const m = computed(() => props.view.marine)
const missing = t('sea.missing')
const waves = computed(() => waveSeries(fromNow(m.value.waves, props.nowIso, 25)))
const seaWord = k => t(`sea.state.${k}`)

const seaSentence = computed(() => {
  const pts = waves.value.points
  const now = waveHeightToSeaState(pts[0].height), later = waveHeightToSeaState(waves.value.max)
  const lo = waveHeightToSeaState(Math.min(...pts.map(p => p.height)))
  if (SEA_ORDER.indexOf(later) > SEA_ORDER.indexOf(now)) return t('weather.sx.seaRise', { sea: seaWord(now) })
  if (SEA_ORDER.indexOf(lo) < SEA_ORDER.indexOf(now)) return t('weather.sx.seaFall', { sea: seaWord(now) })
  return t('weather.sx.seaSame', { sea: seaWord(now) })
})

// Marea: le prossime 24 ore
const tides = computed(() => {
  const tt = m.value.tides
  if (!tt) return null
  const series = fromNow(tt.series, props.nowIso, 25).filter(s => Number.isFinite(s.height))
  return series.length > 3 ? { ...tt, series } : null
})
const tideMax = computed(() => { let k = 0; tides.value.series.forEach((s, i) => { if (s.height > tides.value.series[k].height) k = i }); return k })
const tideSentence = computed(() => {
  const s = tides.value.series
  const d = s[1].height - s[0].height
  const dir = t(`weather.sx.tide${d > 0.005 ? 'Up' : d < -0.005 ? 'Down' : 'Flat'}`)
  const first = (tides.value.extremes || []).find(e => String(e.time) > String(s[0].time))
  return first ? `${dir} ${t(first.type === 'alta' ? 'weather.sx.tideHighAt' : 'weather.sx.tideLowAt', { time: hhmm(first.time) })}` : dir
})

const waveLine = computed(() => {
  const h = m.value.waveHeight
  if (h == null) return missing
  const from = compass(m.value.waveDeg)
  const per = m.value.wavePeriod
  return [waveShort(h), per != null ? t('weather.sx.everySec', { n: fmt(per) }) : '', from ? `${t('weather.sx.from')} ${from.name}` : ''].filter(Boolean).join(' ')
})
const heading = computed(() => compass(m.value.currentDeg)?.name ?? null)
</script>
