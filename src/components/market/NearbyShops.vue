<template>
  <!-- G3 · Negozi vicini: mappa, scelte da toccare (aperti ora, da 4 stelle, con telefono, i migliori, quanto lontano) e un elenco con «Chiama» e «Portami lì». -->
  <section class="mk-nb">
    <!-- Posizione: spiegazione prima di chiedere il permesso, poi ricerca per luogo come alternativa -->
    <div v-if="!origin && state !== 'loading'" class="sx-card mk-nb-intro">
      <span class="sx-o sx-o-sea" aria-hidden="true"><MapPin :size="26" /></span>
      <h2 class="sx-t">{{ t(`nearby.${state === 'denied' ? 'denied' : state === 'unavailable' ? 'unavailable' : 'intro'}.title`) }}</h2>
      <p class="sx-p">{{ t(`nearby.${state === 'denied' ? 'denied' : state === 'unavailable' ? 'unavailable' : 'intro'}.text`) }}</p>
      <button v-if="state !== 'denied'" type="button" class="sx-btn sx-btn-main m-press" @click="locate">
        <LocateFixed :size="26" aria-hidden="true" /> {{ t('nearby.useMyPosition') }}
      </button>
      <p v-if="state === 'denied'" class="sx-note">{{ t('nearby.denied.how') }}</p>
      <div class="mk-nb-search">
        <label class="fs-lab" for="nb-q">{{ t('nearby.orSearch') }}</label>
        <PlaceInput id="nb-q" always-down plain v-model="query" :placeholder="t('nearby.searchPlaceholder')" @place="onPick" />
      </div>
    </div>

    <div v-else-if="state === 'loading'" class="mk-state" role="status"><div class="m-spinner"></div><p>{{ t('nearby.searching') }}</p></div>

    <template v-else>
      <div v-if="error" class="mk-err" role="alert">
        <p>{{ error }}</p>
        <button v-if="!limited" type="button" class="sx-btn m-press" @click="search"><RefreshCw :size="22" aria-hidden="true" /> {{ t('nearby.retry') }}</button>
        <details v-if="errorDetail" class="mk-err-d"><summary>{{ t('nearby.technical') }}</summary><code>{{ errorDetail }}</code></details>
      </div>

      <div v-if="!error" v-show="!mapError" ref="mapEl" class="mk-map" role="region" :aria-label="t('nearby.mapLabel')"></div>
      <div v-if="!error && mapError" class="mk-err" role="status">
        <p>{{ mapError }}</p>
        <details v-if="mapErrorDetail" class="mk-err-d"><summary>{{ t('nearby.technical') }}</summary><code>{{ mapErrorDetail }}</code></details>
      </div>

      <!-- Scelte: aperti ora, da 4 stelle, con telefono, i migliori; poi la distanza. Cambiarle non rifà la ricerca (tranne una distanza più larga di quella già cercata). -->
      <template v-if="!error">
        <div class="mk-chips" role="group" :aria-label="t('nearby.filters.label')">
          <button type="button" :aria-pressed="filters.openNow" @click="filters.openNow = !filters.openNow">{{ t('nearby.filters.openNow') }}</button>
          <button type="button" :aria-pressed="filters.minRating === 4" @click="filters.minRating = filters.minRating === 4 ? 0 : 4">{{ t('nearby.filters.rating4') }}</button>
          <button type="button" :aria-pressed="filters.withPhone" @click="filters.withPhone = !filters.withPhone">{{ t('nearby.filters.withPhone') }}</button>
          <button type="button" :aria-pressed="filters.sort === 'rating'" @click="filters.sort = filters.sort === 'rating' ? 'distance' : 'rating'">{{ t('nearby.filters.sortRating') }}</button>
        </div>
        <div>
          <span class="fs-lab" id="nb-far">{{ t('nearby.filters.radius') }}</span>
          <div class="mk-chips" role="radiogroup" aria-labelledby="nb-far">
            <button v-for="km in RADIUS_OPTIONS" :key="km" type="button" role="radio" :aria-checked="filters.radius === km" :aria-pressed="filters.radius === km" @click="setRadius(km)">{{ km }} km</button>
          </div>
        </div>
        <p class="sx-note" role="status">{{ t('nearby.filters.count', { n: shops.length }, shops.length) }}
          <button v-if="activeCount" type="button" class="fs-link nb-reset" @click="resetFilters">{{ t('nearby.filters.reset') }}</button></p>
      </template>

      <div v-if="!error && !shops.length" class="mk-state"><Store :size="40" aria-hidden="true" /><p>{{ all.length ? t('nearby.filters.none') : t('nearby.empty', { km: searchedKm }) }}</p></div>

      <ul v-else-if="!error" class="sx-list" role="list">
        <li v-for="s in shops" :key="s.id" class="mk-shop nb-item" :class="{ sel: s.id === selected }" @click="select(s, true)">
          <div class="mk-shop-top">
            <span class="sx-o sx-o-sea" aria-hidden="true"><Store :size="26" /></span>
            <span class="sx-rt">
              <b>{{ s.name }}</b>
              <span>{{ subLine(s) }}</span>
              <span v-if="s.address">{{ s.address }}</span>
              <span v-if="s.openNow !== null"><strong :class="s.openNow ? 'mk-open' : 'mk-closed'">{{ s.openNow ? t('nearby.open') : t('nearby.closed') }}</strong><template v-if="todayHours(s.hours)"> · {{ todayHours(s.hours) }}</template></span>
              <span v-else-if="todayHours(s.hours)">{{ todayHours(s.hours) }}</span>
            </span>
          </div>
          <div class="mk-shop-act">
            <a v-if="s.phone" :href="telHref(s.phone)" class="sx-btn m-press" @click.stop><Phone :size="22" aria-hidden="true" /> {{ t('nearby.call') }}</a>
            <a :href="directionsUrl(s)" target="_blank" rel="noopener" class="sx-btn m-press" :class="{ 'mk-wide': !s.phone }" @click.stop><MapPin :size="22" aria-hidden="true" /> {{ t('nearby.directions') }}</a>
          </div>
        </li>
      </ul>

      <button type="button" class="sx-btn m-press" @click="reset"><Search :size="22" aria-hidden="true" /> {{ t('nearby.change') }}</button>
      <p v-if="shops.length" class="sx-note">{{ t('nearby.credit') }}</p>
    </template>
  </section>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick } from 'vue'
import { useI18n } from 'vue-i18n'
import { watch } from 'vue'
import { MapPin, LocateFixed, Phone, Store, Search, RefreshCw } from 'lucide-vue-next'
import PlaceInput from '../form/PlaceInput.vue'
import { loadMap, reportMapError, hasGoogleKey, placesStatus } from '../../utils/places.js'
import api from '../../utils/api.js'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'
import '../../assets/market-simple.css'
import { findFishingShops, classifyPlacesError, formatDistance, directionsUrl, telHref, todayHours, applyFilters, activeFilterCount, RADIUS_OPTIONS, DEFAULT_FILTERS } from '../../utils/fishingShops.js'

// Negozi di pesca ed esche vicino a te (Google Places). La posizione si chiede solo dopo un tocco esplicito.
const { t } = useI18n()
const state = ref('idle')           // idle | asking→loading | denied | unavailable | ready
const origin = ref(null)            // {lat, lng, name?}
const query = ref('')
const all = ref([])                 // risultati dell'ultima ricerca Places (raggio searchedKm)
const searchedKm = ref(DEFAULT_FILTERS.radius)
const filters = ref({ ...DEFAULT_FILTERS })
const shops = computed(() => applyFilters(all.value, filters.value))
const activeCount = computed(() => activeFilterCount(filters.value))
const error = ref('')
const selected = ref('')
const limited = ref(false)
const errorDetail = ref('')
const mapError = ref(''), mapErrorDetail = ref('')
const mapEl = ref(null)
let map = null, markers = new Map()

const emit = defineEmits(['label'])
const originLabel = computed(() => origin.value?.name ? t('nearby.near', { place: origin.value.name }) : t('nearby.nearMe'))
// Sotto il titolo della pagina: «Vicino a Senigallia» (o «Vicino alla tua posizione»).
watch(originLabel, l => emit('label', origin.value ? l : ''), { immediate: true })
watch(origin, o => { if (!o) emit('label', '') })
// «4,6 stelle, a 800 m»
const subLine = s => [s.rating ? t(s.ratings ? 'nearby.starsVotes' : 'nearby.stars', { n: String(s.rating).replace('.', ','), c: s.ratings }) : '', t('nearby.away', { d: formatDistance(s.km) })].filter(Boolean).join(', ')

async function locate() {
  if (!navigator.geolocation) { state.value = 'unavailable'; return }
  try { if ((await navigator.permissions?.query({ name: 'geolocation' }))?.state === 'denied') { state.value = 'denied'; return } } catch { /* Safari: si chiede direttamente */ }
  state.value = 'loading'
  navigator.geolocation.getCurrentPosition(
    p => { origin.value = { lat: p.coords.latitude, lng: p.coords.longitude }; search() },
    e => { state.value = e?.code === 1 ? 'denied' : 'unavailable' },
    { timeout: 15000, maximumAge: 60000 })
}
function onPick(p) { if (p?.lat == null) return; origin.value = { lat: p.lat, lng: p.lng, name: p.name }; search() }
function reset() { origin.value = null; all.value = []; error.value = ''; state.value = 'idle'; map = null; markers = new Map() }

async function search() {
  const km = filters.value.radius
  state.value = 'loading'; error.value = ''; errorDetail.value = ''; mapError.value = ''; mapErrorDetail.value = ''; selected.value = ''
  if (!hasGoogleKey()) return fail(new Error('missing-key'))
  try {
    // Via libera dal server: conta la ricerca e applica i limiti impostati dall'admin (429 = limite raggiunto).
    try { await api.post('/places/search') }
    catch (e) {
      if (e?.response?.status === 429) { all.value = []; error.value = e.response.data?.error || t('nearby.limit'); state.value = 'ready'; limited.value = true; return }
      if (e?.response) throw e   // errore del server (non 429): si mostra l'errore; senza risposta (rete) si prosegue
    }
    limited.value = false
    all.value = await findFishingShops(origin.value, km)
    searchedKm.value = km
  } catch (e) { all.value = []; return fail(e) }
  state.value = 'ready'
  await nextTick()
  if (!error.value) drawMap()
}

// Raggio: se è già dentro l'area cercata basta filtrare; se è più largo serve una nuova ricerca (conta nel limite).
function setRadius(km) {
  filters.value.radius = km
  if (km > searchedKm.value && origin.value) search()
}
function resetFilters() { filters.value = { ...DEFAULT_FILTERS, radius: Math.min(DEFAULT_FILTERS.radius, searchedKm.value) } }

async function drawMap() {
  if (!mapEl.value) return
  mapError.value = ''; mapErrorDetail.value = ''
  try {
    const { Map: GMap } = await loadMap()   // GMap: non oscurare il Map di JavaScript (serve per i segnaposto)
    if (!mapEl.value) return                // il contenitore può sparire durante l'attesa (cambio luogo, nuova ricerca)
    const g = window.google.maps
    map = new GMap(mapEl.value, { center: origin.value, zoom: 11, gestureHandling: 'cooperative', zoomControl: true, mapTypeControl: false, streetViewControl: false, fullscreenControl: false, clickableIcons: false })
    new g.Marker({ position: origin.value, map, title: t('nearby.you'), icon: { path: g.SymbolPath.CIRCLE, scale: 8, fillColor: '#0ea5e9', fillOpacity: 1, strokeColor: '#fff', strokeWeight: 2 } })
    markers = new Map()
    refreshMarkers()
  } catch (e) {
    // Un errore della mappa non deve nascondere la lista: si mostra solo un avviso al posto della mappa.
    reportMapError(e)
    const { kind, detail } = classifyPlacesError(e, placesStatus)
    console.error('[nearby-shops:map]', kind, detail)
    mapError.value = kind === 'unknown' ? t('nearby.mapError') : t(`nearby.err.${kind}`, { origin: location.origin })
    mapErrorDetail.value = detail
    map = null
  }
}

// Segnaposto dei soli negozi visibili (si richiama a ogni cambio di filtro, senza toccare Google Places).
function refreshMarkers() {
  if (!map || !window.google?.maps) return
  const g = window.google.maps
  markers.forEach(m => m.setMap(null)); markers = new Map()
  const bounds = new g.LatLngBounds(origin.value)
  shops.value.forEach(s => {
    const m = new g.Marker({ position: { lat: s.lat, lng: s.lng }, map, title: s.name })
    m.addListener('click', () => select(s, false))
    markers.set(s.id, m); bounds.extend({ lat: s.lat, lng: s.lng })
  })
  if (shops.value.length) map.fitBounds(bounds, 40)
}
watch(shops, () => refreshMarkers())

// Messaggio specifico per causa (chiave mancante, dominio non consentito, API non abilitata…) + dettaglio tecnico espandibile.
function fail(e) {
  const { kind, detail } = classifyPlacesError(e, placesStatus)
  console.error('[nearby-shops]', kind, detail)
  error.value = t(`nearby.err.${kind}`, { origin: location.origin })
  errorDetail.value = kind === 'missingKey' ? '' : detail
  state.value = 'ready'
}

function select(s, fromList) {
  selected.value = s.id
  map?.panTo({ lat: s.lat, lng: s.lng })
  if (!fromList) document.querySelector('.nb-item.sel')?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
}

onMounted(async () => {
  // Con il permesso già concesso si parte da soli; altrimenti si spiega e si aspetta il tocco.
  try { if ((await navigator.permissions?.query({ name: 'geolocation' }))?.state === 'granted') locate() } catch { /* ignora */ }
})
onUnmounted(() => { map = null; markers = new Map() })
</script>

<style scoped>
.mk-nb { display: grid; gap: 16px; min-width: 0; }
.mk-nb-intro { justify-items: start; }
.mk-nb-search { display: grid; gap: 4px; width: 100%; }
.mk-shop-act .mk-wide { grid-column: 1 / -1; }
.nb-reset { display: inline-flex; min-height: 48px; }
.mk-err-d code { display: block; margin-top: 6px; }
</style>
