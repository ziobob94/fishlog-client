<template>
  <!-- Ora per ora (A11): un elenco, non una striscia da scorrere. Le prime ore, poi «Mostra le altre ore». -->
  <div class="sx">
    <div class="sx-seg" role="radiogroup" :aria-label="t('weather.hourly.span')" @keydown="onKey">
      <button v-for="n in SPANS" :key="n" :ref="el => (btns[n] = el)" type="button" role="radio" class="m-press" :aria-checked="span === n" :tabindex="span === n ? 0 : -1" @click="pickSpan(n)">{{ n === 24 ? t('weather.sx.next24') : t('weather.sx.hours', { n }) }}</button>
    </div>

    <div class="hs-box">
      <div class="hs-head" aria-hidden="true"><span>{{ t('weather.hourly.lHour') }}</span><span>{{ t('weather.hourly.lWind') }}</span><span>{{ t('weather.hourly.lRain') }}</span></div>
      <ol class="hs-list" :aria-label="t('weather.hourly.regionAll', { n: span })">
        <template v-for="(it, k) in shown" :key="it.key">
          <li v-if="it.type === 'day'" class="hs-day">{{ dayName(it.date) }}</li>
          <li v-else class="hs-row" :class="{ now: it.row === firstRow }">
            <b class="hs-h">{{ it.row.hour }}</b>
            <WeatherIcon :code="rowWmo(it.row)" :is-day="isDayAt(it.row.hour, sunOf(it.row.date)?.sunrise, sunOf(it.row.date)?.sunset)" :size="26" /><span class="wx-sr">{{ wmoLabel(rowWmo(it.row)) }}</span>
            <span class="hs-t">{{ fmt(it.row.temp) }}°</span>
            <span class="hs-w" :data-l="t('weather.hourly.lWind')">{{ fmt(it.row.windSpeed) }}<template v-if="from(it.row)">, {{ t('weather.sx.fromShort') }} {{ from(it.row) }}</template></span>
            <span class="hs-r" :data-l="t('weather.hourly.lRain')">{{ fmt(it.row.precipProbability) }}%</span>
            <span v-if="it.sun" class="hs-sun">{{ t(`weather.hourly.${it.sun.type}`) }} {{ it.sun.time }}</span>
          </li>
        </template>
      </ol>
    </div>
    <button v-if="items.length > FIRST" type="button" class="sx-btn m-press" :aria-expanded="all ? 'true' : 'false'" @click="all = !all"><component :is="all ? ChevronUp : ChevronDown" :size="22" aria-hidden="true" /> {{ all ? t('weather.sx.fewerHours') : t('weather.sx.moreHours') }}</button>

    <section v-if="sunCard" class="sx-card hs-sun-card">
      <span class="sx-o sx-o-sun" aria-hidden="true"><Sun :size="26" /></span>
      <span class="sx-rt"><b>{{ sunCard.title }}</b><span>{{ sunCard.sub }}</span></span>
    </section>
    <p class="sx-note">{{ t('weather.sx.hoursLegend') }}</p>
    <p v-if="hasExt" class="sx-note">{{ t(icon ? 'weather.hourly.sourceIcon' : 'weather.hourly.source') }}</p>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { ChevronDown, ChevronUp, Sun } from 'lucide-vue-next'
import WeatherIcon from '../../WeatherIcon.vue'
import { wmoLabel } from '../../weather-icons.js'
import { fmt, hmShort, compass, buildHourStream, rowWmo, isDayAt, usesIcon2i } from '../../../utils/weather.js'
import '../../../assets/weather-simple.css'

const props = defineProps({ view: { type: Object, required: true }, today: { type: String, default: '' } })
const { t } = useI18n()
const SPANS = [24, 48], FIRST = 10
const span = ref(24), all = ref(false)
const btns = {}
const items = computed(() => buildHourStream(props.view, span.value))
const shown = computed(() => {
  if (all.value) return items.value
  let hours = 0
  return items.value.filter(i => (i.type === 'day' ? hours > 0 && hours < FIRST : (hours++, hours <= FIRST)))
})
const firstRow = computed(() => items.value.find(i => i.type === 'hour')?.row)
const icon = computed(() => usesIcon2i(props.view))
const hasExt = computed(() => items.value.some(i => i.type === 'hour' && i.row.source === 'open-meteo'))
const sunOf = date => props.view.daily.find(d => d.date === date) || null
const from = r => compass(r.windDeg)?.abbr || ''
const dayName = date => { const d = new Date(`${date}T12:00:00Z`); const s = d.toLocaleDateString('it-IT', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' }); return date === props.today ? t('weather.sx.today') : date === props.view.daily[1]?.date ? t('weather.sx.tomorrowCap') : s.charAt(0).toUpperCase() + s.slice(1) }
function pickSpan(n) { span.value = n; all.value = false }
function onKey(e) {
  const i = SPANS.indexOf(span.value)
  const next = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? SPANS[Math.min(i + 1, SPANS.length - 1)] : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? SPANS[Math.max(i - 1, 0)] : null
  if (next == null) return
  e.preventDefault(); pickSpan(next); btns[next]?.focus()
}
// Tramonto di oggi e alba di domani, come nel disegno; se il sole è già tramontato, prima l'alba.
const sunCard = computed(() => {
  const d = props.view.daily || []
  const set = d[0]?.sunset, rise = d[1]?.sunrise
  const nowH = props.view.hourly?.[0]?.time
  const past = set && nowH && String(nowH).slice(0, 16) >= String(set).slice(0, 16)
  if (set && !past) return { title: t('weather.sx.sunsetAt', { time: hmShort(set) }), sub: rise ? t('weather.sx.sunriseTomorrow', { time: hmShort(rise) }) : '' }
  if (rise) return { title: t('weather.sx.sunriseTomorrowAt', { time: hmShort(rise) }), sub: d[1]?.sunset ? t('weather.sx.sunsetTomorrow', { time: hmShort(d[1].sunset) }) : '' }
  return null
})
</script>

<style scoped>
.hs-box { border-radius: 24px; background: var(--sf); border: 2px solid var(--bd); overflow: hidden; }
.hs-head, .hs-row { display: grid; grid-template-columns: 2.2rem 1.9rem minmax(3rem, 3.4rem) 1fr 3.4rem; align-items: center; gap: 8px; }
.hs-head { padding: 10px 14px; font-weight: 700; color: var(--fg2); border-bottom: 2px solid var(--bd); }
.hs-head span:nth-child(1) { grid-column: 1 / 4; } .hs-head span:nth-child(2) { grid-column: 4; } .hs-head span:nth-child(3) { grid-column: 5; text-align: right; }
.hs-list { list-style: none; margin: 0; padding: 0; }
.hs-row { padding: 10px 14px; min-height: 56px; border-top: 2px solid var(--bd); position: relative; }
.hs-list > :first-child { border-top: 0; }
.hs-row.now { background: var(--sunb); }
.hs-h { font-weight: 800; font-size: 1.06rem; }
.hs-t { font-family: var(--font-display); font-weight: 800; font-size: 1.3rem; }
.hs-w { font-weight: 600; min-width: 0; overflow-wrap: break-word; }
.hs-r { text-align: right; font-weight: 600; }
.hs-sun { grid-column: 1 / -1; font-weight: 800; color: var(--sunt); }
.hs-day { padding: 10px 14px; background: var(--sf2); font-weight: 800; border-top: 2px solid var(--bd); }
.hs-sun-card { grid-auto-flow: column; grid-template-columns: auto 1fr; align-items: center; gap: 14px; }

:root[data-text='large'] .hs-head, :root[data-text='xlarge'] .hs-head { display: none; }
:root[data-text='large'] .hs-row, :root[data-text='xlarge'] .hs-row { grid-template-columns: 2.4rem 2rem 1fr; row-gap: 4px; }
:root[data-text='large'] .hs-w, :root[data-text='xlarge'] .hs-w { grid-column: 1 / -1; }
:root[data-text='large'] .hs-w::before, :root[data-text='xlarge'] .hs-w::before { content: attr(data-l) ' '; font-weight: 800; }
:root[data-text='large'] .hs-r, :root[data-text='xlarge'] .hs-r { grid-column: 1 / -1; text-align: left; }
:root[data-text='large'] .hs-r::before, :root[data-text='xlarge'] .hs-r::before { content: attr(data-l) ' '; font-weight: 800; }
</style>
