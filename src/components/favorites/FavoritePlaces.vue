<template>
  <!-- I miei posti (A5): un elenco con il tempo di ogni posto. Un tocco apre «Che tempo fa» per quel posto. -->
  <section class="fp sx" :aria-label="t('favorites.title')">
    <p v-if="offline" class="sx-tip" role="status"><WifiOff :size="22" aria-hidden="true" /> <span>{{ t('favorites.offlineBanner') }}</span></p>
    <p v-if="down" class="sx-note" role="status">{{ t('places.weatherDown') }}</p>
    <p v-if="loadingCards" class="wx-sr" role="status">{{ t('favorites.loadingCards') }}</p>

    <ul class="sx-list" role="list" :aria-busy="loadingCards ? 'true' : undefined">
      <li>
        <button type="button" class="sx-row m-press" @click="goHere">
          <span class="sx-o sx-o-sea" aria-hidden="true"><MapPin :size="24" /></span>
          <span class="sx-rt"><b>{{ t('places.hereNow') }}</b><span>{{ sub('here') }}</span></span>
          <span class="sx-side">{{ seaWord('here') }}</span>
          <ChevronRight :size="22" aria-hidden="true" class="sx-chev" />
        </button>
      </li>
      <li v-for="p in fav.places" :key="p.id">
        <button type="button" class="sx-row m-press" @click="pick(p)">
          <span class="sx-o sx-o-sea" aria-hidden="true"><MapPin :size="24" /></span>
          <span class="sx-rt"><b>{{ p.name }}</b><span>{{ sub(p.id) }}</span></span>
          <span class="sx-side">{{ seaWord(p.id) }}</span>
          <ChevronRight :size="22" aria-hidden="true" class="sx-chev" />
        </button>
      </li>
    </ul>

    <button v-if="down && !online" type="button" class="sx-btn m-press" disabled>{{ t('places.weatherDown') }}</button>
    <button v-else-if="down" type="button" class="sx-btn m-press" @click="retry"><RefreshCw :size="22" aria-hidden="true" /> {{ t('weather.retry') }}</button>

    <div v-if="fav.loaded && !fav.count" class="sx-card">
      <h2 class="sx-t">{{ t('favorites.emptyTitle') }}</h2>
      <p class="sx-p">{{ t('favorites.emptyText') }}</p>
    </div>

    <RouterLink v-if="!fav.limitReached" to="/meteo/posto" class="sx-btn sx-btn-main m-press"><Plus :size="24" aria-hidden="true" /> {{ t('favorites.addPlace') }}</RouterLink>
    <p v-else class="sx-note" role="status">{{ t('favorites.limit', { n: MAX }) }}</p>
    <RouterLink v-if="fav.count" to="/posti/ordine" class="sx-btn m-press"><Pencil :size="22" aria-hidden="true" /> {{ t('favorites.reorder') }}</RouterLink>
  </section>
</template>

<script setup>
import { computed, onMounted, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRouter } from 'vue-router'
import { WifiOff, MapPin, ChevronRight, Plus, Pencil, RefreshCw } from 'lucide-vue-next'
import { useFavoritesStore, HERE_ID } from '../../stores/favorites.js'
import { useWeatherStore } from '../../stores/weather.js'
import { useFishActivityStore } from '../../stores/fishActivity.js'
import { useOnline } from '../../composables/useOnline.js'
import { usePlaceView } from '../../composables/usePlaceView.js'
import { MAX_FAVORITES as MAX } from '../../utils/favorites.js'
import { waveHeightToSeaState, waveShort, placesCardsDown } from '../../utils/sea.js'
import { levelKey, validLevel } from '../../utils/fishActivity.js'
import '../../assets/weather-simple.css'

const { t } = useI18n()
const fav = useFavoritesStore()
const weather = useWeatherStore()
const fishAct = useFishActivityStore()
const online = useOnline()
const router = useRouter()
const place = usePlaceView()
const offline = computed(() => !online.value || fav.cardsStatus === 'offline')
const clock = ms => new Date(ms).toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit', hour12: false })
const down = computed(() => placesCardsDown(fav.cardsStatus))
const retry = () => { fav.loadCards(); loadFish() }
const loadingCards = computed(() => fav.cardsStatus === 'loading')

const pick = async p => { await place.view(p); router.push('/meteo') }
const goHere = async () => { await place.goHere(); router.push('/meteo') }
const card = id => fav.cards[id] || null
const num = v => (v == null || Number.isNaN(Number(v)) ? null : Math.round(Number(v)))
// «9°, vento 8, onde 30 cm, pesci così così»: solo i dati che ci sono; se manca tutto lo si dice
function sub(id) {
  const d = card(id)
  if (!d) return down.value ? t('places.weatherDown') : t('weather.loading')
  if (d.ok === false || d.temp == null) return t('favorites.noData')
  const f = fishAct.records[id]
  const lv = f?.ok ? validLevel(f.level) : null
  return [`${num(d.temp)}°`, d.windSpeed != null ? t('weather.sx.wind3', { n: num(d.windSpeed) }) : '', d.hasSea && d.waveHeight != null ? t('weather.sx.waves3', { w: waveShort(d.waveHeight) }) : '', lv ? t('weather.sx.fishWord', { word: t(`fishAct.simple.${levelKey(lv)}`).toLowerCase() }) : ''].filter(Boolean).join(', ')
}
const seaWord = id => { const d = card(id); const k = d?.hasSea ? waveHeightToSeaState(d.waveHeight) : ''; return k ? t(`sea.state.${k}`) : '' }

const loadFish = () => fishAct.load([...(fav.hereSpot ? [{ id: HERE_ID, ...fav.hereSpot }] : []), ...fav.places])
watch(() => weather.place, p => {
  if (p?.mode === 'here') { const h = fav.hereSpot; if (!h || h.lat !== p.lat || h.lon !== p.lng) { fav.setHere(p.lat, p.lng); fav.loadCards(); loadFish() } }
}, { immediate: true })
watch(() => fav.places.length, () => { fav.loadCards(); loadFish() })
watch(online, on => { if (on) { fav.loadCards(); loadFish() } })
onMounted(async () => { await fav.load(); fav.loadCards(); loadFish() })
</script>

<style scoped>
.fp { margin: 0; }
</style>
