<template>
  <!-- Altri numeri (A9): la pressione in parole e grafico, la luna, l'elenco e il confronto con un altro sito. -->
  <div class="sx">
    <section class="sx-card" aria-labelledby="nm-p">
      <h2 id="nm-p" class="sx-t">{{ pressTitle }}</h2>
      <p v-if="press.key" class="sx-p">{{ t(`weather.sx.pressTell.${press.key}`) }}</p>
      <SimpleChart v-if="pValues.length > 3" :values="pValues" :ticks="pTicks" :mark-index="nowIndex" :mark-text="`${fmt(f.pressure.value ?? c.pressure)} hPa`" color="var(--sun)" :zero="false" :label="pressTitle" />
    </section>

    <section class="sx-card nm-moon" aria-labelledby="nm-m">
      <MoonIcon :phase="f.moon.phase" :illumination="f.moon.illumination" :label="moonName" />
      <div class="nm-mt">
        <h2 id="nm-m" class="sx-t">{{ moonName }}</h2>
        <p class="sx-p">{{ t('weather.sx.moonLit', { n: percent(f.moon.illumination) }) }}</p>
      </div>
    </section>

    <ul class="sx-kv">
      <li><span>{{ t('weather.glance.dawn') }}</span><b>{{ f.sunrise ? hmShort(f.sunrise) : missing }}</b></li>
      <li><span>{{ t('weather.glance.dusk') }}</span><b>{{ f.sunset ? hmShort(f.sunset) : missing }}</b></li>
      <li><span>{{ t('weather.sx.daylight') }}</span><b>{{ light ? t('weather.sx.hoursMin', { h: light.hours, m: light.minutes }) : missing }}</b></li>
      <li><span>{{ t('weather.now.humidity') }}</span><b>{{ c.humidity == null ? missing : `${fmt(c.humidity)}%` }}</b></li>
      <li><span>{{ t('weather.now.clouds') }}</span><b>{{ c.cloudCover == null ? missing : `${fmt(c.cloudCover)}%` }}</b></li>
      <li><span>{{ t('weather.sx.uv') }}</span><b>{{ c.uvIndex == null ? missing : `${fmt(c.uvIndex)}${uv ? `, ${uv}` : ''}` }}</b></li>
      <li><span>{{ t('weather.sx.rainExpected') }}</span><b>{{ rain }}</b></li>
    </ul>

    <component :is="offline ? 'div' : 'a'" class="sx-card nm-cmp" v-bind="offline ? {} : { href: url, target: '_blank', rel: 'noopener noreferrer' }">
      <span class="sx-o sx-o-sun" aria-hidden="true"><Link2 :size="26" /></span>
      <span class="sx-rt"><b>{{ t('weather.sx.compareTitle') }}</b><span>{{ offline ? t('weather.compare.offline') : t('weather.sx.compareSub') }}</span></span>
      <ChevronRight v-if="!offline" :size="22" aria-hidden="true" class="sx-chev" />
    </component>

    <AllNumbers>
      <WeatherGlance :view="view" />
      <WeatherPressure :view="view" :today="today" />
      <CompareForecast />
    </AllNumbers>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { Link2, ChevronRight } from 'lucide-vue-next'
import SimpleChart from './SimpleChart.vue'
import AllNumbers from './AllNumbers.vue'
import MoonIcon from '../MoonIcon.vue'
import WeatherGlance from '../WeatherGlance.vue'
import WeatherPressure from '../WeatherPressure.vue'
import CompareForecast from '../CompareForecast.vue'
import { fmt, hmShort, mmText, percent, moonLabel, daylight, uvLabel, pressureState } from '../../../utils/weather.js'
import { useWeatherStore } from '../../../stores/weather.js'
import { threeBmeteoUrl } from '../../../utils/threeBmeteo.js'
import { useOnline } from '../../../composables/useOnline.js'

const props = defineProps({ view: { type: Object, required: true }, today: { type: String, default: '' } })
const { t } = useI18n()
const store = useWeatherStore()
const online = useOnline()
const offline = computed(() => !online.value)
const url = computed(() => threeBmeteoUrl(store.place))
const missing = t('sea.missing')
const c = computed(() => props.view.current)
const f = computed(() => props.view.fishing)
const press = computed(() => pressureState(f.value.pressure.trend, f.value.pressure.delta3h))
const pressTitle = computed(() => (press.value.key ? t(`weather.sx.pressTitle.${press.value.key}`) : t('weather.sx.pressMissing')))
const moonName = computed(() => { const l = moonLabel(f.value.moon.phase); return /^(crescente|calante)$/i.test(l) ? `Luna ${l.toLowerCase()}` : l })
const light = computed(() => daylight(f.value.sunrise, f.value.sunset))
const uv = computed(() => { const l = uvLabel(c.value.uvIndex); return l ? ({ basso: 'bassi', moderato: 'moderati', alto: 'alti', 'molto alto': 'molto alti' }[l] || l) : '' })
const rain = computed(() => {
  const p = c.value.precipProbability, mm = c.value.precipMm
  if (p == null && mm == null) return missing
  return [p != null ? t('weather.sx.rainProb', { n: fmt(p) }) : '', mm != null ? `${mmText(mm)} mm` : ''].filter(Boolean).join(', ')
})

// Grafico: le ultime 6 ore e le prossime 24
const past = computed(() => f.value.pressure.history6h || [])
const next = computed(() => (props.view.hourly || []).filter(h => Number.isFinite(h.pressure)).slice(0, 7).map(h => h.pressure))
const pValues = computed(() => [...past.value, ...next.value])
const nowIndex = computed(() => Math.max(past.value.length, 0))
const pTicks = computed(() => [{ i: 0, text: t('weather.sx.sixAgo') }, { i: nowIndex.value, text: t('weather.sx.now') }, { i: pValues.value.length - 1, text: t('weather.sx.in6') }])
</script>

<style scoped>
.nm-moon { grid-template-columns: auto 1fr; align-items: center; gap: 16px; }
.nm-moon :deep(svg) { width: 72px; height: 72px; color: var(--sunt); }
.nm-mt { display: grid; gap: 4px; min-width: 0; }
.nm-cmp { grid-auto-flow: column; grid-template-columns: auto 1fr auto; align-items: center; gap: 14px; text-decoration: none; color: var(--fg); }
a.nm-cmp:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
</style>
