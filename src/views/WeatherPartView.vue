<template>
  <!-- Un passo più in là da «Che tempo fa»: il mare, il vento, gli altri numeri, ora per ora, i prossimi giorni, i pesci oggi.
       Stessi dati e stessi pezzi della pagina di prima, ognuno nella sua pagina. -->
  <div class="wx-page">
    <PageHeader :title="t(`weather.parts.${part}`)" :subtitle="subtitle" :back="part === 'history' ? '/meteo/vento' : '/meteo'" />

    <WindHistory v-if="part === 'history'" />
    <section v-else-if="!store.data && state === 'loading'" aria-live="polite"><WeatherSkeleton /></section>
    <section v-else-if="!store.data" class="wx-block wx-state" role="status">
      <WifiOff v-if="state === 'offline'" :size="32" aria-hidden="true" /><CloudOff v-else :size="32" aria-hidden="true" />
      <h2 class="wx-h">{{ state === 'offline' ? t('weather.offline.title') : t('weather.error.title') }}</h2>
      <p>{{ state === 'offline' ? t('weather.offline.empty') : t('weather.error.text') }}</p>
      <RouterLink to="/meteo" class="fl-btn1 m-press">{{ t('weather.parts.back') }}</RouterLink>
    </section>

    <template v-else>
      <div v-if="isOffline" class="wx-banner" role="status"><WifiOff :size="18" aria-hidden="true" style="flex:none;margin-top:2px" />
        <span><b>{{ t('weather.offline.title') }}</b> {{ t('weather.offline.banner', { time: updatedLabel }) }}</span></div>

      <SeaSimple v-if="part === 'sea'" :view="store.data" :now-iso="nowIso" :today="today" />
      <WindSimple v-else-if="part === 'wind'" :view="store.data" />
      <NumbersSimple v-else-if="part === 'numbers'" :view="store.data" :today="today" />
      <HoursSimple v-else-if="part === 'hours'" :view="store.data" :today="today" />
      <DaysSimple v-else-if="part === 'days'" :view="store.data" :today="today" />
      <FishActivityPage v-else-if="part === 'fish'" />

      <p class="wx-note">{{ t('weather.disclaimer') }}</p>
    </template>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRoute, useRouter } from 'vue-router'
import { WifiOff, CloudOff } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import WeatherSkeleton from '../components/weather/WeatherSkeleton.vue'
import SeaSimple from '../components/weather/simple/SeaSimple.vue'
import WindSimple from '../components/weather/simple/WindSimple.vue'
import NumbersSimple from '../components/weather/simple/NumbersSimple.vue'
import HoursSimple from '../components/weather/simple/HoursSimple.vue'
import DaysSimple from '../components/weather/simple/DaysSimple.vue'
import WindHistory from '../components/weather/simple/WindHistory.vue'
import { compass, windInfo } from '../utils/weather.js'
import { windState } from '../utils/sea.js'
import { WINDS } from '../utils/windLore.js'
import FishActivityPage from '../components/fishing/FishActivityPage.vue'
import { useWeatherStore } from '../stores/weather.js'
import '../assets/weather.css'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const store = useWeatherStore()
const PARTS = { mare: 'sea', vento: 'wind', numeri: 'numbers', ore: 'hours', giorni: 'days', pesci: 'fish', storia: 'history' }
const part = computed(() => PARTS[String(route.params.parte)] || 'sea')
const state = computed(() => store.status)
const isOffline = computed(() => store.offlineNow || (typeof navigator !== 'undefined' && !navigator.onLine))
const fmtClock = ms => new Date(ms).toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit', hour12: false })
const updatedLabel = computed(() => (store.savedAt ? fmtClock(store.savedAt) : ''))
const place = computed(() => store.place?.name || (store.place?.mode === 'here' ? t('weather.yourPosition') : ''))
const subtitle = computed(() => {
  if (part.value === 'wind' && store.data) {
    const c = store.data.current, n = compass(c.windDeg)?.name, ws = windState(c.windSpeed)
    if (n && ws && !windInfo(c.windSpeed, c.windDeg).calm) return t('weather.sx.windSub', { name: WINDS_NAME(c.windDeg), word: t(`sea.wind.${ws}`).toLowerCase() })
  }
  return t(`weather.partsSub.${part.value}`, { place: place.value }).replace(/^,\s*/, '')
})
const WINDS_NAME = deg => WINDS[compass(deg)?.abbr]?.name || ''
const today = computed(() => store.data?.daily?.[0]?.date || '')
const nowIso = computed(() => { const h = store.data?.hourly?.[0]?.time; return h ? String(h).slice(0, 16) : null })

// Senza un posto scelto non c'è nulla da mostrare: si torna a «Che tempo fa», che chiede il posto.
onMounted(async () => {
  if (part.value === 'history') return
  if (!store.place) { router.replace('/meteo'); return }
  await store.load()
})
</script>
