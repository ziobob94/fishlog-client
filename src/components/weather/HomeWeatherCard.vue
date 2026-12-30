<template>
  <!-- Casa: una riga che dice com'è il mare oggi. Un tocco apre «Che tempo fa» (tutto il meteo, il cambio posto e l'aggiornamento). -->
  <section class="hw-card" :class="{ 'hw-embedded': embedded }" :aria-label="t('weather.card.label')" :aria-busy="state === 'loading' ? 'true' : undefined">
    <!-- Senza luogo -->
    <div v-if="state === 'noplace'" class="hw-empty">
      <MapPin :size="28" aria-hidden="true" class="hw-ico" />
      <h2 class="hw-title">{{ t('home.weather.noPlaceTitle') }}</h2>
      <p>{{ denied ? t('home.weather.deniedText') : t('home.weather.noPlaceText') }}</p>
      <button v-if="!denied" type="button" class="fl-btn1 m-press hw-cta" :disabled="activating" @click="activate"><MapPin :size="18" aria-hidden="true" /> {{ activating ? t('home.globe.locating') : t('home.weather.activatePosition') }}</button>
      <RouterLink :to="{ path: '/meteo', query: { modo: 'cerca' } }" class="m-press hw-cta" :class="denied ? 'fl-btn1' : 'fl-btn2 hw-link'"><Search :size="18" aria-hidden="true" /> {{ denied ? t('home.weather.pickPlace') : t('home.weather.search') }}</RouterLink>
    </div>

    <!-- Errore -->
    <div v-else-if="state === 'error'" class="hw-error" role="alert">
      <h2 class="hw-title hw-title-row"><TriangleAlert :size="20" aria-hidden="true" /> {{ t('weather.error.title') }}</h2>
      <p>{{ t('home.weather.errorHint') }}</p>
      <button type="button" class="fl-btn1 m-press hw-retry" @click="retry"><RefreshCw :size="18" aria-hidden="true" /> {{ t('weather.retry') }}</button>
    </div>

    <!-- Offline senza dati -->
    <div v-else-if="state === 'offlineEmpty'" class="hw-empty" role="status">
      <WifiOff :size="28" aria-hidden="true" class="hw-ico" />
      <h2 class="hw-title">{{ t('weather.offline.title') }}</h2>
      <p>{{ t('weather.offline.empty') }}</p>
    </div>

    <!-- Caricamento: solo scheletri -->
    <div v-else-if="state === 'loading'" class="hw-sk">
      <p class="wx-sr" role="status">{{ t('weather.loading') }}</p>
      <div class="m-skeleton" style="height:56px"></div>
    </div>

    <template v-else>
      <p v-if="offline" class="hw-banner" role="status"><WifiOff :size="16" aria-hidden="true" /> {{ t('home.weather.offlineBanner') }}</p>
      <p v-if="refreshFailed && !offline" class="hw-banner hw-banner-err" role="alert"><TriangleAlert :size="16" aria-hidden="true" /> {{ t('home.weather.refreshFailed') }}</p>
      <p v-if="stay && !quietStay" class="hw-stay" role="status"><TriangleAlert :size="22" aria-hidden="true" /> {{ stay }}</p>
      <RouterLink to="/meteo" class="hw-row m-press" :aria-label="t('home.card.open', { place })">
        <span class="hw-o" :class="{ 'hw-o-stay': stay }"><Wind v-if="stay" :size="30" aria-hidden="true" /><WeatherIcon v-else :code="s.wmo" :is-day="s.isDay" :size="30" /></span>
        <span class="hw-txt">
          <span class="hw-h">{{ headline }}</span>
          <span class="hw-s">
            <span v-if="offline" class="wx-num">{{ t('home.weather.staleLabel', { time: savedLabel }) }} · </span>{{ sub }}
          </span>
        </span>
        <ChevronRight :size="22" aria-hidden="true" class="hw-chev" />
      </RouterLink>
    </template>
  </section>
</template>

<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { MapPin, WifiOff, Search, RefreshCw, TriangleAlert, ChevronRight, Wind } from 'lucide-vue-next'
import WeatherIcon from '../WeatherIcon.vue'
import { fmt } from '../../utils/weather.js'
import { capital } from '../../utils/home.js'
import { waveHeightToSeaState, windState, stayText, waveDistance } from '../../utils/sea.js'
import { useHomeWeather } from '../../composables/useHomeWeather.js'
import '../../assets/weather.css'

defineProps({ embedded: { type: Boolean, default: false }, quietStay: { type: Boolean, default: false } }) // quietStay: l'avviso lo dice già Fishy // dentro HomeNowCard: niente riquadro proprio
const { t } = useI18n()
const { activate, activating, denied, state, offline, summary, placeName, savedLabel, retry, refreshFailed } = useHomeWeather()
const s = computed(() => summary.value)
const place = computed(() => placeName.value || t('weather.yourPosition'))
const sea = computed(() => waveHeightToSeaState(s.value?.wave?.height))
const cond = computed(() => String(s.value?.condition || '').toLowerCase())
const land = computed(() => !!s.value && !s.value.wave)   // lago, fiume, entroterra: il mare non c'è
const headline = computed(() => land.value ? (wind.value ? t('home.card.landToday', { cond: cond.value, wind: t(`sea.windShort.${wind.value}`) }) : t('home.card.landTodayNoWind', { cond: cond.value })) : sea.value ? t('home.card.seaToday', { sea: t(`sea.state.${sea.value}`).toLowerCase() }) : t('home.card.noSea'))
const wind = computed(() => windState(s.value?.wind?.speed))
const sub = computed(() => land.value ? t('home.card.landSub', { temp: fmt(s.value?.temp) }) : stay.value && wind.value
  ? t('home.card.subStay', { wave: waveDistance(s.value?.wave?.height), wind: t(`sea.windShort.${wind.value}`), n: Math.round(s.value?.wind?.speed) })
  : wind.value
  ? t('home.card.sub', { cond: capital(cond.value), wind: t(`sea.windShort.${wind.value}`), temp: fmt(s.value?.temp) })
  : t('home.card.subNoWind', { cond: capital(cond.value), temp: fmt(s.value?.temp) }))
// «Meglio restare a terra»: vento da 29 km/h, raffiche da 50, mare molto mosso o agitato
const stay = computed(() => stayText(t, { windSpeed: s.value?.wind?.speed, windGust: s.value?.wind?.gust, waveHeight: s.value?.wave?.height }))
</script>

<style scoped>
.hw-card { display: grid; gap: 12px; min-width: 0; }
.hw-card:not(.hw-embedded) { padding: 12px 16px 14px; border-radius: 24px; background: rgb(var(--color-surface)); border: 2px solid rgb(var(--color-border)); }
.hw-row { display: flex; align-items: center; gap: 14px; min-height: 76px; padding: 12px 14px; text-decoration: none; color: rgb(var(--color-foam)); }
.hw-row:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: -3px; border-radius: 22px; }
.hw-o { width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex: none; background: var(--sunb); color: var(--sunt); }
.hw-txt { display: flex; flex-direction: column; min-width: 0; flex: 1; }
.hw-h { font-weight: 800; font-size: 1.12rem; line-height: 1.2; overflow-wrap: break-word; }
.hw-s { color: rgb(var(--color-muted)); font-weight: 600; line-height: 1.3; overflow-wrap: break-word; }
.hw-o-stay { background: var(--dgb); color: var(--dg); }
.hw-chev { flex: none; color: rgb(var(--color-foam)); }
.hw-empty, .hw-error, .hw-sk { display: grid; gap: 10px; justify-items: start; padding: 14px; }
.hw-sk { justify-items: stretch; }
.hw-ico { color: rgb(var(--color-ocean-text)); }
.hw-title { font-family: var(--font-sans); font-weight: 800; font-size: 1.12rem; margin: 0; }
.hw-title-row { display: flex; align-items: center; gap: 8px; }
.hw-empty p, .hw-error p { margin: 0; color: rgb(var(--color-muted)); }
.hw-cta, .hw-retry { display: inline-flex; align-items: center; justify-content: center; gap: 8px; min-height: 52px; padding: 0 20px; border-radius: 18px; text-decoration: none; font-weight: 800; cursor: pointer; }
.hw-stay { display: flex; align-items: flex-start; gap: 10px; margin: 0; padding: 12px 14px; background: var(--dgb); color: var(--dg); font-weight: 800; line-height: 1.3; }
.hw-stay svg { flex: none; margin-top: 1px; }
.hw-banner { display: flex; align-items: center; gap: 8px; margin: 0; padding: 10px 14px; border-radius: 14px; border: 1px solid rgb(var(--color-sand-text)); background: rgb(var(--color-sand) / .12); font-weight: 600; }
.hw-banner svg { color: rgb(var(--color-sand-text)); flex: none; }
.hw-banner-err { border-color: rgb(var(--color-danger-text)); background: rgb(var(--color-danger) / .1); }
.hw-banner-err svg { color: rgb(var(--color-danger-text)); }
</style>
