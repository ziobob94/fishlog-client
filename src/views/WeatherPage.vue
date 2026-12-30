<template>
  <div class="wx-page">
    <PageHeader :title="t('weather.title')" :subtitle="subtitle" back="/" />

    <WeatherPlaceBar :mode="mode" :place="store.place" :updated="updatedLabel" :offline="isOffline" :refreshing="store.refreshing" :start-open="route.query.modo === 'cerca'"
      @here="goHere" @search="mode = 'search'" @pick="onPick" @refresh="refresh" />

    <!-- Stati senza dati -->
    <section v-if="!store.data && state === 'loading'" aria-live="polite"><WeatherSkeleton /></section>

    <section v-else-if="!store.data && state === 'denied'" class="wx-block wx-state" role="alert">
      <MapPinOff :size="32" aria-hidden="true" /><h2 class="wx-h">{{ t('weather.denied.title') }}</h2><p>{{ t('weather.denied.text') }}</p>
      <div class="wx-actions"><button type="button" class="fl-btn1 m-press" @click="mode = 'search'">{{ t('weather.mode.search') }}</button>
        <button type="button" class="wx-icon-btn m-press" @click="helpOpen = true">{{ t('weather.help.open') }}</button></div>
    </section>

    <section v-else-if="!store.data && state === 'unavailable'" class="wx-block wx-state" role="alert">
      <MapPinOff :size="32" aria-hidden="true" /><h2 class="wx-h">{{ t('weather.unavailable.title') }}</h2><p>{{ t('weather.unavailable.text') }}</p>
      <div class="wx-actions"><button type="button" class="fl-btn1 m-press" @click="goHere">{{ t('weather.retry') }}</button>
        <button type="button" class="wx-icon-btn m-press" @click="mode = 'search'">{{ t('weather.mode.search') }}</button></div>
    </section>

    <section v-else-if="!store.data && state === 'offline'" class="wx-block wx-state" role="status">
      <WifiOff :size="32" aria-hidden="true" /><h2 class="wx-h">{{ t('weather.offline.title') }}</h2><p>{{ t('weather.offline.empty') }}</p>
    </section>

    <section v-else-if="!store.data && state === 'error'" class="wx-block wx-state" role="alert">
      <CloudOff :size="32" aria-hidden="true" /><h2 class="wx-h">{{ t('weather.error.title') }}</h2><p>{{ t('weather.error.text') }}</p>
      <button type="button" class="fl-btn1 m-press" @click="refresh(true)">{{ t('weather.retry') }}</button>
    </section>

    <section v-else-if="!store.data && !store.place && state === 'idle'" class="wx-block wx-state">
      <MapPin :size="32" aria-hidden="true" /><h2 class="wx-h">{{ t('weather.noPlace.title') }}</h2><p>{{ t('weather.noPlace.text') }}</p>
      <div class="wx-actions"><button type="button" class="fl-btn1 m-press" @click="goHere">{{ t('weather.mode.here') }}</button>
        <button type="button" class="wx-icon-btn m-press" @click="mode = 'search'">{{ t('weather.mode.search') }}</button></div>
    </section>

    <!-- Dati -->
    <template v-else-if="store.data">
      <div v-if="isOffline" class="wx-banner" role="status"><WifiOff :size="18" aria-hidden="true" style="flex:none;margin-top:2px" />
        <span><b>{{ t('weather.offline.title') }}</b> {{ t('weather.offline.banner', { time: updatedLabel }) }}</span></div>
      <div v-else-if="store.failed" class="wx-banner" role="status"><CloudOff :size="18" aria-hidden="true" style="flex:none;margin-top:2px" />
        <span>{{ t('weather.error.stale', { time: updatedLabel }) }} <button type="button" class="wx-link" style="min-height:44px" @click="refresh(true)">{{ t('weather.retry') }}</button></span></div>
      <div v-else-if="store.data.degraded" class="wx-banner" role="status"><CloudOff :size="18" aria-hidden="true" style="flex:none;margin-top:2px" /><span>{{ t('weather.degraded', { time: updatedLabel }) }}</span></div>
      <p v-if="partial" class="wx-note" role="status" style="margin:0">{{ t('weather.partial') }}</p>

      <!-- In breve: temperatura, pesci, le quattro cose che contano, le prossime ore -->
      <section class="wp-sum" :aria-label="t('weather.now.title')">
        <span class="wp-ic"><WeatherIcon :code="rowWmo(cur)" :is-day="cur.isDay !== false" :size="56" /></span>
        <div class="wp-tt">
          <p class="wp-temp"><span class="wx-num">{{ fmt(cur.temp) }}</span>°</p>
          <p class="wp-cond">{{ t('weather.summaryFeels', { cond: capital(rowLabel(cur, cur.description) || ''), n: fmt(cur.feelsLike) }) }}</p>
        </div>
      </section>

      <StayBanner :view="store.data" />
      <FishActivityCard summary />

      <ul class="wp-rows" role="list">
        <li><RouterLink to="/meteo/mare" class="wp-row m-press"><span class="wp-o wp-o-sea"><Waves :size="26" aria-hidden="true" /></span><span class="wp-rt"><b>{{ rows.sea.h }}</b><span>{{ rows.sea.s }}</span></span><ChevronRight :size="22" aria-hidden="true" /></RouterLink></li>
        <li><RouterLink to="/meteo/vento" class="wp-row m-press"><span class="wp-o wp-o-sea"><Wind :size="26" aria-hidden="true" /></span><span class="wp-rt"><b>{{ rows.wind.h }}</b><span>{{ rows.wind.s }}</span></span><ChevronRight :size="22" aria-hidden="true" /></RouterLink></li>
        <li><RouterLink to="/meteo/numeri" class="wp-row m-press"><span class="wp-o wp-o-sea"><Droplet :size="26" aria-hidden="true" /></span><span class="wp-rt"><b>{{ rows.rain.h }}</b><span>{{ rows.rain.s }}</span></span><ChevronRight :size="22" aria-hidden="true" /></RouterLink></li>
        <li><RouterLink to="/meteo/numeri" class="wp-row m-press"><span class="wp-o wp-o-sun"><Gauge :size="26" aria-hidden="true" /></span><span class="wp-rt"><b>{{ rows.press.h }}</b><span>{{ rows.press.s }}</span></span><ChevronRight :size="22" aria-hidden="true" /></RouterLink></li>
      </ul>

      <section v-if="nextHours.length" aria-labelledby="wp-next-h">
        <h2 id="wp-next-h" class="wp-h">{{ t('weather.nextHours') }}</h2>
        <ul class="wp-hours" role="list">
          <li v-for="(h, i) in nextHours" :key="h.key" class="wp-hr" :class="{ now: i === 0 }">
            <span class="wp-ht">{{ i === 0 ? t('weather.hourNow') : h.hour }}</span>
            <WeatherIcon :code="h.wmo" :is-day="h.isDay" :size="26" /><span class="wx-sr">{{ wmoLabel(h.wmo) }}</span>
            <span class="wp-hd wx-num">{{ fmt(h.temp) }}°</span>
            <span class="wp-hw">{{ wmoShort(h.wmo) }}</span>
          </li>
        </ul>
      </section>
      <div class="wp-jump">
        <RouterLink to="/meteo/ore" class="pb-b m-press"><Clock :size="22" aria-hidden="true" /> {{ t('weather.allHours') }}</RouterLink>
        <RouterLink to="/meteo/giorni" class="pb-b m-press"><CalendarDays :size="22" aria-hidden="true" /> {{ t('weather.nextDays') }}</RouterLink>
      </div>

      <FavoriteStar v-if="starPlace" :place="starPlace" as-switch />

      <p class="wx-note">{{ t('weather.disclaimer') }}</p>
      <p v-if="usesIcon2i(store.data)" class="wx-note">{{ t('weather.attribution.icon2i') }} <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener noreferrer">CC BY 4.0</a></p>
    </template>

    <LocationHelp v-model="helpOpen" />
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRoute } from 'vue-router'
import { MapPin, MapPinOff, WifiOff, CloudOff, Waves, Wind, Droplet, Gauge, Clock, CalendarDays, ChevronRight } from 'lucide-vue-next'
import WeatherIcon from '../components/WeatherIcon.vue'
import FishActivityCard from '../components/fishing/FishActivityCard.vue'
import { wmoLabel } from '../components/weather-icons.js'
import { capital } from '../utils/home.js'
import { waveHeightToSeaState, windState, waveDistance } from '../utils/sea.js'
import StayBanner from '../components/weather/StayBanner.vue'
import PageHeader from '../components/PageHeader.vue'
import FavoriteStar from '../components/favorites/FavoriteStar.vue'
import StaggerList from '../components/motion/StaggerList.vue'
import WeatherPlaceBar from '../components/weather/WeatherPlaceBar.vue'
import WeatherSkeleton from '../components/weather/WeatherSkeleton.vue'
import WeatherNow from '../components/weather/WeatherNow.vue'
import WeatherSea from '../components/weather/WeatherSea.vue'
import WeatherGlance from '../components/weather/WeatherGlance.vue'
import WeatherPressure from '../components/weather/WeatherPressure.vue'
import WeatherHourly from '../components/weather/WeatherHourly.vue'
import WeatherDaily from '../components/weather/WeatherDaily.vue'
import CompareForecast from '../components/weather/CompareForecast.vue'
import LocationHelp from '../components/weather/LocationHelp.vue'
import { useWeatherStore } from '../stores/weather.js'
import { isPartial, usesIcon2i, fmt, rowWmo, rowLabel, homeHours, windInfo, pressureState } from '../utils/weather.js'
import { reverseLabel } from '../utils/places.js'
import '../assets/weather.css'

const { t } = useI18n()
const store = useWeatherStore()
const route = useRoute()
// ?modo=cerca (dalla Home: «Scegli un luogo a mano») apre subito la ricerca, senza chiedere la posizione.
const mode = ref(route.query.modo === 'cerca' || store.place?.mode === 'search' ? 'search' : 'here')
const helpOpen = ref(false)
const online = ref(typeof navigator === 'undefined' ? true : navigator.onLine)
window.addEventListener('online', () => { online.value = true; if (store.place) refresh(true) })
window.addEventListener('offline', () => { online.value = false })

const state = computed(() => store.status)
// Stella nell'header: salva o toglie il posto che si sta guardando (serve il nome: per «Qui» arriva dal reverse geocoding).
const starPlace = computed(() => (store.place && store.place.name ? { name: store.place.name, lat: store.place.lat, lon: store.place.lng } : null))
const isOffline = computed(() => !online.value || store.offlineNow)
const partial = computed(() => isPartial(store.data))
const fmtClock = ms => new Date(ms).toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit', hour12: false })
const updatedLabel = computed(() => (store.savedAt ? fmtClock(store.savedAt) : ''))
const placeLabel = computed(() => store.place?.name || (store.place?.mode === 'here' ? t('weather.yourPosition') : ''))
const subtitle = computed(() => [placeLabel.value, updatedLabel.value ? `${t('weather.updatedAt')} ${updatedLabel.value}` : ''].filter(Boolean).join(', '))
const cur = computed(() => store.data?.current || {})
const nextHours = computed(() => homeHours(store.data?.hourly, store.data?.daily).filter((_, i) => i % 2 === 0).slice(0, 5))
const wmoShort = wmo => String(wmoLabel(wmo) || '').toLowerCase().split(/[ ,]/)[0]
// Le quattro righe: ognuna porta alla sezione con tutti i numeri
const rows = computed(() => {
  const d = store.data, c = cur.value
  if (!d) return {}
  const sea = d.marine?.available ? waveHeightToSeaState(d.marine.waveHeight) : ''
  const ws = windState(c.windSpeed)
  const wi = windInfo(c.windSpeed, c.windDeg)
  const miss = key => t(`weather.rows.${key}`)
  const rp = c.precipProbability == null ? null : Number(c.precipProbability), rm = Number(c.precipMm)
  const rk = rp == null ? null : (rp >= 60 || rm >= 1 ? 'yes' : rp >= 25 ? 'maybe' : 'none')
  const pk = pressureState(d.fishing?.pressure?.trend, d.fishing?.pressure?.delta3h)
  const pword = pk.key ? t(`weather.pressure.${pk.key}${pk.strong ? 'Strong' : ''}`).toLowerCase() : ''
  return {
    sea: sea
      ? { h: t('weather.rows.sea', { sea: t(`sea.state.${sea}`).toLowerCase() }), s: t('sea.wavesDist', { wave: waveDistance(d.marine.waveHeight) }) }
      : { h: miss('noSea'), s: miss('noSeaSub') },
    wind: ws
      ? { h: t(`sea.wind.${ws}`), s: [wi.calm ? '' : capital(wi.wind || wi.name || wi.abbr || ''), t('weather.rows.windSub', { n: fmt(c.windSpeed) }), c.windGust != null ? t('weather.rows.windGust', { n: fmt(c.windGust) }) : ''].filter(Boolean).join(', ') }
      : { h: miss('windNone'), s: '' },
    rain: rk ? { h: t(`weather.rows.rain.${rk}`), s: t('weather.rows.rainSub', { n: fmt(rp) }) } : { h: miss('rainNone'), s: '' },
    press: pword ? { h: t('weather.rows.pressure', { word: pword }), s: t('weather.rows.pressureSub') } : { h: miss('pressureNone'), s: t('weather.rows.pressureSub') },
  }
})
const today = computed(() => store.data?.daily?.[0]?.date || '')
const nowIso = computed(() => { const h = store.data?.hourly?.[0]?.time; return h ? String(h).slice(0, 16) : null })

async function nameIt() { // nome del luogo per «Qui» (reverse geocoding), solo se manca
  const p = store.place
  if (p && !p.name) store.setName(await reverseLabel(p.lat, p.lng))
}
async function goHere() {
  mode.value = 'here'
  if (await store.useHere()) { await store.load({ force: true }); nameIt() }
}
async function onPick(p) {
  if (!p || p.lat == null || p.lng == null) return
  store.pickPlace(p); await store.load({ force: true })
}
async function refresh(force = true) { store.clearFlags(); await store.load({ force }) }

onMounted(async () => {
  if (store.place) { await store.load(); nameIt() } // dato recente → nessuna chiamata
  else if (mode.value === 'here') await goHere()
})
watch(mode, m => { if (m === 'search' && store.status === 'denied') store.status = 'idle' })
</script>

<style scoped>
.wp-sum { display: flex; align-items: center; gap: 16px; padding: 4px 0; }
.wp-ic { width: 88px; height: 88px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex: none; background: var(--sunb); color: var(--sunt); }
.wp-temp { font-family: var(--font-display); font-weight: 800; font-size: 3.4rem; line-height: 1; margin: 0; }
.wp-cond { margin: 4px 0 0; font-weight: 800; font-size: 1.12rem; line-height: 1.25; }
.wp-rows { list-style: none; margin: 0; padding: 0; border-radius: 24px; border: 2px solid var(--bd); background: var(--sf); overflow: hidden; }
.wp-rows li + li { border-top: 2px solid var(--bd); }
.wp-row { text-decoration: none; display: flex; align-items: center; gap: 14px; width: 100%; min-height: 76px; padding: 12px 14px; border: 0; background: none; color: var(--fg); font: inherit; text-align: left; cursor: pointer; }
.wp-row:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: -3px; }
.wp-o { width: 52px; height: 52px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex: none; }
.wp-o-sea { background: var(--b-casa); color: var(--ac); }
.wp-o-sun { background: var(--sunb); color: var(--sunt); }
.wp-rt { display: flex; flex-direction: column; flex: 1; min-width: 0; }
.wp-rt b { font-size: 1.12rem; font-weight: 800; line-height: 1.2; }
.wp-rt span { color: rgb(var(--color-muted)); font-weight: 600; line-height: 1.3; overflow-wrap: break-word; }
.wp-h { font-size: 1.5rem; margin: 8px 0 10px; }
.wp-all { margin-top: 20px; }
.wp-hours { list-style: none; margin: 0; padding: 10px 6px; display: flex; gap: 2px; border-radius: 24px; border: 2px solid var(--bd); background: var(--sf); overflow-x: auto; }
.wp-hr { flex: 1 0 4.2rem; display: flex; flex-direction: column; align-items: center; gap: 4px; padding: 8px 4px; border-radius: 18px; text-align: center; }
.wp-hr.now { background: var(--hi); }
.wp-ht { font-weight: 800; }
.wp-hd { font-weight: 900; font-size: 1.15rem; }
.wp-hw { font-size: 0.9rem; font-weight: 700; color: rgb(var(--color-muted)); }
.wp-jump { display: grid; gap: 12px; }
.pb-b { text-decoration: none; display: flex; align-items: center; justify-content: center; gap: 8px; min-height: 58px; padding: 8px 8px; border-radius: 20px; border: 2px solid var(--bd2); background: var(--sf); color: var(--fg); font: inherit; font-size: 1.06rem; font-weight: 800; cursor: pointer; }
.pb-b:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
</style>
