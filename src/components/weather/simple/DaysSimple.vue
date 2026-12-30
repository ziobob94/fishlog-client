<template>
  <!-- Prossimi giorni (A10): una riga per giorno con parole, poi «In poche parole». -->
  <div class="sx">
    <h2 id="ds-q" class="ds-q">{{ t('weather.sx.howManyDays') }}</h2>
    <div class="ds-seg" role="radiogroup" aria-labelledby="ds-q" @keydown="onKey">
      <button v-for="n in DAY_CHOICES" :key="n" :ref="el => (btns[n] = el)" type="button" role="radio" class="m-press" :aria-checked="days === n" :tabindex="days === n ? 0 : -1" @click="pick(n)">{{ n }}</button>
    </div>

    <ol class="sx-list">
      <template v-for="(d, i) in rows" :key="d.date">
        <li v-if="i === LESS_RELIABLE_FROM" class="ds-split" role="separator">{{ t('weather.daily.lessReliable') }}</li>
        <li>
          <RouterLink :to="{ name: 'weather-day', params: { date: d.date } }" class="sx-row m-press">
            <span class="sx-o sx-o-sun" aria-hidden="true"><WeatherIcon :code="rowWmo(d)" :size="28" /></span>
            <span class="sx-rt">
              <b>{{ dayName(d.date, i) }}</b>
              <span>{{ cond(d) }}</span>
              <span class="ds-l3">{{ line3(d) }}</span>
            </span>
            <span class="ds-temp"><b>{{ fmt(d.tempMax) }}°</b><span>{{ fmt(d.tempMin) }}°</span></span>
            <ChevronRight :size="22" aria-hidden="true" class="sx-chev" />
          </RouterLink>
        </li>
      </template>
    </ol>

    <h2 class="sx-h">{{ t('weather.sx.inShort') }}</h2>
    <ul class="sx-kv">
      <li><span>{{ t('weather.sx.hotCold') }}</span><b>{{ sum.tempMin == null ? missing : t('weather.sx.fromTo', { a: fmt(sum.tempMin), b: fmt(sum.tempMax) }) }}</b></li>
      <li><span>{{ t('weather.sx.rainDays') }}</span><b>{{ sum.rainDays == null ? missing : sum.rainDays }}</b></li>
      <li><span>{{ t('weather.sx.rainTotal') }}</span><b>{{ sum.rainTotal == null ? missing : `${fmt(sum.rainTotal)} mm` }}<template v-if="sum.rainPartial"> *</template></b></li>
      <li><span>{{ t('weather.sx.windMax') }}</span><b>{{ sum.windMax == null ? missing : `${fmt(sum.windMax)} km/h` }}</b></li>
      <li v-if="view.marine.available"><span>{{ t('weather.sx.waveMax') }}</span><b>{{ sum.waveMax == null ? missing : waveDistance(sum.waveMax) }}</b></li>
    </ul>
    <p class="sx-note">{{ t('weather.sx.daysNote') }}</p>
    <p v-if="days > LESS_RELIABLE_FROM" class="sx-note">{{ t('weather.daily.source') }}</p>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { ChevronRight } from 'lucide-vue-next'
import WeatherIcon from '../../WeatherIcon.vue'
import { wmoLabel } from '../../weather-icons.js'
import { fmt, rowWmo, periodSummary, readDays, saveDays, DAY_CHOICES, LESS_RELIABLE_FROM } from '../../../utils/weather.js'
import { windState, waveShort, waveDistance } from '../../../utils/sea.js'
import '../../../assets/weather-simple.css'

const props = defineProps({ view: { type: Object, required: true }, today: { type: String, default: '' } })
const { t } = useI18n()
const missing = t('sea.missing')
const days = ref(readDays())
const btns = {}
const rows = computed(() => props.view.daily.slice(0, days.value))
const sum = computed(() => periodSummary(props.view.daily, days.value))
function pick(n) { days.value = n; saveDays(n) }
function onKey(e) {
  const i = DAY_CHOICES.indexOf(days.value)
  const next = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? DAY_CHOICES[Math.min(i + 1, DAY_CHOICES.length - 1)] : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? DAY_CHOICES[Math.max(i - 1, 0)] : null
  if (next == null) return
  e.preventDefault(); pick(next); btns[next]?.focus()
}
function dayName(date, i) {
  if (i === 0) return t('weather.sx.today')
  if (i === 1) return t('weather.sx.tomorrowCap')
  const s = new Date(`${date}T12:00:00Z`).toLocaleDateString('it-IT', { weekday: 'long', timeZone: 'UTC' })
  return `${s.charAt(0).toUpperCase()}${s.slice(1)} ${date.slice(8).replace(/^0/, '')}`
}
// Una parola per il cielo; se c'è molto vento lo si dice con la stessa scala dell'app
function cond(d) {
  const ws = windState(d.windSpeed)
  return ws === 'molto' || ws === 'forte' ? t(`sea.wind.${ws}`) : wmoLabel(rowWmo(d))
}
function line3(d) {
  const parts = []
  if (props.view.marine.available && d.waveHeightMax != null) parts.push(t('weather.sx.waves3', { w: waveShort(d.waveHeightMax) }))
  parts.push(t('weather.sx.wind3', { n: fmt(d.windSpeed) }))
  if (d.precipProbability != null) parts.push(t('weather.sx.rain3', { n: fmt(d.precipProbability) }))
  return parts.join(', ')
}
</script>

<style scoped>
.ds-q { font-size: 1.06rem; font-family: var(--font-sans); font-weight: 800; margin: 0 0 -8px; }
.ds-seg { display: flex; gap: 10px; }
.ds-seg button { width: 52px; height: 52px; border-radius: 50%; border: 2px solid var(--bd2); background: var(--sf); color: var(--fg); font: inherit; font-weight: 900; cursor: pointer; }
.ds-seg button[aria-checked='true'] { background: var(--fg); border-color: var(--fg); color: var(--bg); }
.ds-seg button:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
.ds-l3 { font-size: 0.95rem; }
.ds-temp { flex: none; display: flex; flex-direction: column; align-items: flex-end; }
.ds-temp b { font-family: var(--font-display); font-weight: 800; font-size: 1.4rem; line-height: 1; }
.ds-temp span { color: var(--fg2); font-weight: 700; }
.ds-split { padding: 10px 14px; background: var(--sf2); font-weight: 800; color: var(--fg2); }
</style>
