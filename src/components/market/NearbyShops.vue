<template>
  <section class="nb">
    <!-- Posizione: spiegazione prima di chiedere il permesso, poi ricerca per luogo come alternativa -->
    <div v-if="!origin && state !== 'loading'" class="nb-intro card">
      <MapPin :size="28" aria-hidden="true" />
      <h2 class="nb-h">{{ t(`nearby.${state === 'denied' ? 'denied' : state === 'unavailable' ? 'unavailable' : 'intro'}.title`) }}</h2>
      <p class="nb-p">{{ t(`nearby.${state === 'denied' ? 'denied' : state === 'unavailable' ? 'unavailable' : 'intro'}.text`) }}</p>
      <button v-if="state !== 'denied'" type="button" class="fl-btn1 m-press" @click="locate">
        <LocateFixed :size="16" aria-hidden="true" /> {{ t('nearby.useMyPosition') }}
      </button>
      <p v-if="state === 'denied'" class="nb-p nb-hint">{{ t('nearby.denied.how') }}</p>
      <div class="nb-search">
        <p class="nb-p">{{ t('nearby.orSearch') }}</p>
        <PlaceInput always-down v-model="query" :placeholder="t('nearby.searchPlaceholder')" @place="onPick" />
      </div>
    </div>

    <div v-else-if="state === 'loading'" class="state-center" role="status"><div class="m-spinner"></div><p class="nb-p">{{ t('nearby.searching') }}</p></div>

    <template v-else>
      <div class="nb-bar">
        <p class="nb-p">{{ originLabel }}</p>
        <button type="button" class="btn btn-ghost btn-sm" @click="reset"><LocateFixed :size="14" aria-hidden="true" /> {{ t('nearby.change') }}</button>
      </div>

      <div v-if="error" class="nb-err" role="alert">
        <p>{{ error }} <button v-if="!limited" type="button" class="nb-link" @click="search">{{ t('nearby.retry') }}</button></p>
        <details v-if="errorDetail" class="nb-detail"><summary>{{ t('nearby.technical') }}</summary><code>{{ errorDetail }}</code></details>
      </div>

      <div v-if="!error" v-show="!mapError" ref="mapEl" class="nb-map" role="region" :aria-label="t('nearby.mapLabel')"></div>
      <div v-if="!error && mapError" class="nb-err nb-maperr" role="status">
        <p>{{ mapError }}</p>
        <details v-if="mapErrorDetail" class="nb-detail"><summary>{{ t('nearby.technical') }}</summary><code>{{ mapErrorDetail }}</code></details>
      </div>

      <div v-if="!error && !shops.length" class="market-empty"><Store :size="20" /><p>{{ t('nearby.empty', { km: radiusKm }) }}</p></div>

      <ul v-else-if="!error" class="nb-list">
        <li v-for="s in shops" :key="s.id" class="nb-item card" :class="{ sel: s.id === selected }" @click="select(s, true)">
          <div class="nb-head">
            <h3 class="nb-name">{{ s.name }}</h3>
            <span class="badge badge-sand">{{ formatDistance(s.km) }}</span>
          </div>
          <p class="nb-p">{{ s.address }}</p>
          <p v-if="s.openNow !== null || todayHours(s.hours)" class="nb-p">
            <Clock :size="13" aria-hidden="true" />
            <strong v-if="s.openNow !== null" :class="s.openNow ? 'nb-open' : 'nb-closed'">{{ s.openNow ? t('nearby.open') : t('nearby.closed') }}</strong>
            <span v-if="todayHours(s.hours)"> · {{ todayHours(s.hours) }}</span>
          </p>
          <p v-if="s.rating" class="nb-p"><Star :size="13" aria-hidden="true" /> {{ String(s.rating).replace('.', ',') }} ({{ s.ratings }})</p>
          <div class="nb-actions">
            <a :href="directionsUrl(s)" target="_blank" rel="noopener" class="fl-btn1 m-press" @click.stop><Navigation :size="15" aria-hidden="true" /> {{ t('nearby.directions') }}</a>
            <a v-if="s.phone" :href="telHref(s.phone)" class="btn btn-ghost btn-sm" @click.stop><Phone :size="15" aria-hidden="true" /> {{ s.phone }}</a>
          </div>
        </li>
      </ul>
      <p v-if="shops.length" class="nb-credit">{{ t('nearby.credit') }}</p>
    </template>
  </section>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick } from 'vue'
import { useI18n } from 'vue-i18n'
import { MapPin, LocateFixed, Navigation, Phone, Clock, Star, Store } from 'lucide-vue-next'
import PlaceInput from '../form/PlaceInput.vue'
import { loadMap, reportMapError, hasGoogleKey, placesStatus } from '../../utils/places.js'
import api from '../../utils/api.js'
import { findFishingShops, classifyPlacesError, formatDistance, directionsUrl, telHref, todayHours, SHOP_RADIUS_M } from '../../utils/fishingShops.js'

// Negozi di pesca ed esche vicino a te (Google Places). La posizione si chiede solo dopo un tocco esplicito.
const { t } = useI18n()
const radiusKm = SHOP_RADIUS_M / 1000
const state = ref('idle')           // idle | asking→loading | denied | unavailable | ready
const origin = ref(null)            // {lat, lng, name?}
const query = ref('')
const shops = ref([])
const error = ref('')
const selected = ref('')
const limited = ref(false)
const errorDetail = ref('')
const mapError = ref(''), mapErrorDetail = ref('')
const mapEl = ref(null)
let map = null, markers = new Map()

const originLabel = computed(() => origin.value?.name ? t('nearby.near', { place: origin.value.name }) : t('nearby.nearMe'))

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
function reset() { origin.value = null; shops.value = []; error.value = ''; state.value = 'idle'; map = null; markers = new Map() }

async function search() {
  state.value = 'loading'; error.value = ''; errorDetail.value = ''; mapError.value = ''; mapErrorDetail.value = ''; selected.value = ''
  if (!hasGoogleKey()) return fail(new Error('missing-key'))
  try {
    // Via libera dal server: conta la ricerca e applica i limiti impostati dall'admin (429 = limite raggiunto).
    try { await api.post('/places/search') }
    catch (e) {
      if (e?.response?.status === 429) { shops.value = []; error.value = e.response.data?.error || t('nearby.limit'); state.value = 'ready'; limited.value = true; return }
      if (e?.response) throw e   // errore del server (non 429): si mostra l'errore; senza risposta (rete) si prosegue
    }
    limited.value = false
    shops.value = await findFishingShops(origin.value)
  } catch (e) { shops.value = []; return fail(e) }
  state.value = 'ready'
  await nextTick()
  if (!error.value) drawMap()
}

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
    const bounds = new g.LatLngBounds(origin.value)
    shops.value.forEach(s => {
      const m = new g.Marker({ position: { lat: s.lat, lng: s.lng }, map, title: s.name })
      m.addListener('click', () => select(s, false))
      markers.set(s.id, m); bounds.extend({ lat: s.lat, lng: s.lng })
    })
    if (shops.value.length) map.fitBounds(bounds, 40)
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
.nb-intro { @apply flex flex-col items-center text-center gap-3 p-6; }
.nb-h { @apply text-lg font-bold; }
.nb-p { @apply text-muted text-sm; }
.nb-hint { @apply text-xs; }
.nb-search { @apply w-full mt-2; text-align: left; }
.nb-bar { @apply flex items-center justify-between gap-2 mb-3; }
.nb-map { height: 260px; width: 100%; border-radius: 12px; overflow: hidden; border: 1px solid rgb(var(--color-border)); background: rgb(var(--color-surface-2)); margin-bottom: 12px; }
.nb-list { @apply grid gap-3; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); }
.nb-item { @apply p-4 cursor-pointer flex flex-col gap-1; }
.nb-item.sel { @apply border-ocean; }
.nb-head { @apply flex items-start justify-between gap-2; }
.nb-name { @apply font-bold text-sm; }
.nb-p svg { display: inline; vertical-align: -2px; margin-right: 2px; }
.nb-open { color: rgb(34 197 94); }
.nb-closed { color: rgb(248 113 113); }
.nb-actions { @apply flex flex-wrap items-center gap-2 mt-2; }
.nb-err { @apply text-sm; color: rgb(248 113 113); }
.nb-maperr { @apply mb-3; }
.nb-detail { @apply mt-2 text-xs text-muted; }
.nb-detail code { @apply block mt-1 break-words; }
.nb-link { @apply underline; }
.nb-credit { @apply text-muted text-xs mt-3 text-center; }
</style>
