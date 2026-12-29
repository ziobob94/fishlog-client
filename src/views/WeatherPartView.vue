<template>
  <!-- Un passo più in là da «Che tempo fa»: il mare, il vento, gli altri numeri, ora per ora, i prossimi giorni, i pesci oggi.
       Stessi dati e stessi pezzi della pagina di prima, ognuno nella sua pagina. -->
  <div class="wx-page">
    <PageHeader :title="t(`weather.parts.${part}`)" :subtitle="subtitle" back="/meteo" />

    <section v-if="!store.data && state === 'loading'" aria-live="polite"><WeatherSkeleton /></section>
    <section v-else-if="!store.data" class="wx-block wx-state" role="status">
      <WifiOff v-if="state === 'offline'" :size="32" aria-hidden="true" /><CloudOff v-else :size="32" aria-hidden="true" />
      <h2 class="wx-h">{{ state === 'offline' ? t('weather.offline.title') : t('weather.error.title') }}</h2>
      <p>{{ state === 'offline' ? t('weather.offline.empty') : t('weather.error.text') }}</p>
      <RouterLink to="/meteo" class="fl-btn1 m-press">{{ t('weather.parts.back') }}</RouterLink>
    </section>

    <template v-else>
      <div v-if="isOffline" class="wx-banner" role="status"><WifiOff :size="18" aria-hidden="true" style="flex:none;margin-top:2px" />
        <span><b>{{ t('weather.offline.title') }}</b> {{ t('weather.offline.banner', { time: updatedLabel }) }}</span></div>
      <StayBanner v-if="part === 'sea' || part === 'wind'" :view="store.data" />

      <WeatherSea v-if="part === 'sea'" :view="store.data" :now-iso="nowIso" :today="today" />
      <WeatherNow v-else-if="part === 'wind'" :view="store.data" hide-top />
      <template v-else-if="part === 'numbers'">
        <WeatherGlance :view="store.data" />
        <WeatherPressure :view="store.data" :today="today" />
        <CompareForecast />
      </template>
      <WeatherHourly v-else-if="part === 'hours'" :view="store.data" :today="today" />
      <WeatherDaily v-else-if="part === 'days'" :view="store.data" :today="today" />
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
import StayBanner from '../components/weather/StayBanner.vue'
import WeatherSkeleton from '../components/weather/WeatherSkeleton.vue'
import WeatherNow from '../components/weather/WeatherNow.vue'
import WeatherSea from '../components/weather/WeatherSea.vue'
import WeatherGlance from '../components/weather/WeatherGlance.vue'
import WeatherPressure from '../components/weather/WeatherPressure.vue'
import WeatherHourly from '../components/weather/WeatherHourly.vue'
import WeatherDaily from '../components/weather/WeatherDaily.vue'
import CompareForecast from '../components/weather/CompareForecast.vue'
import FishActivityPage from '../components/fishing/FishActivityPage.vue'
import { useWeatherStore } from '../stores/weather.js'
import '../assets/weather.css'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const store = useWeatherStore()
const PARTS = { mare: 'sea', vento: 'wind', numeri: 'numbers', ore: 'hours', giorni: 'days', pesci: 'fish' }
const part = computed(() => PARTS[String(route.params.parte)] || 'sea')
const state = computed(() => store.status)
const isOffline = computed(() => store.offlineNow || (typeof navigator !== 'undefined' && !navigator.onLine))
const fmtClock = ms => new Date(ms).toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit', hour12: false })
const updatedLabel = computed(() => (store.savedAt ? fmtClock(store.savedAt) : ''))
const place = computed(() => store.place?.name || (store.place?.mode === 'here' ? t('weather.yourPosition') : ''))
const subtitle = computed(() => t(`weather.partsSub.${part.value}`, { place: place.value }).replace(/^,\s*/, ''))
const today = computed(() => store.data?.daily?.[0]?.date || '')
const nowIso = computed(() => { const h = store.data?.hourly?.[0]?.time; return h ? String(h).slice(0, 16) : null })

// Senza un posto scelto non c'è nulla da mostrare: si torna a «Che tempo fa», che chiede il posto.
onMounted(async () => {
  if (!store.place) { router.replace('/meteo'); return }
  await store.load()
})
</script>
