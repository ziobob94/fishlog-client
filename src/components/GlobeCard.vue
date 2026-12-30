<template>
  <div class="gs-page gs-where">
    <PageHeader :title="t('whereFished.title')" :subtitle="loading ? '' : t('pesci.where.sub', { n: places.length }, places.length)" back="/" tone="pesci" />

    <section class="gs-mapbox" :aria-label="t('globe.title')">
      <div ref="stage" class="globe-stage">
        <div ref="mapEl" class="globe-map" role="region" :aria-label="ariaLabel"></div>
        <div v-if="mapError" class="globe-fallback">{{ mapError }} <button type="button" class="globe-retry" @click="retryMap">{{ t('common.retry') }}</button></div>

        <!-- Posizione non attiva: permesso negato o posizione non disponibile -->
        <div v-if="geoState === 'denied' || geoState === 'unavailable'" class="globe-loc" role="alert">
          <button type="button" class="globe-popup-close" @click="geoState = ''"><X :size="22" aria-hidden="true" /><span class="sr-only">{{ t('common.close') }}</span></button>
          <strong class="globe-loc-title"><MapPinOff :size="22" aria-hidden="true" /> {{ t('home.globe.noPosition') }}</strong>
          <p>{{ geoState === 'denied' ? t('home.globe.locDeniedText') : t('home.globe.locUnavailableText') }}</p>
          <ol v-if="geoState === 'denied'" class="globe-loc-steps">
            <li v-for="n in 3" :key="n">{{ t(`weather.help.${platform}.s${n}`) }}</li>
          </ol>
          <div class="globe-loc-actions">
            <button v-if="geoState === 'unavailable'" type="button" class="sx-btn m-press" @click="activateLocation">{{ t('home.globe.locRetry') }}</button>
            <RouterLink :to="{ path: '/meteo', query: { modo: 'cerca' } }" class="sx-btn m-press"><Search :size="22" aria-hidden="true" /> {{ t('home.globe.pickPlace') }}</RouterLink>
          </div>
        </div>

        <!-- Le giornate del posto toccato -->
        <div v-if="selected" class="globe-popup" role="dialog" :aria-label="t('pesci.where.here2')">
          <button type="button" class="globe-popup-close" @click="selected = null"><X :size="22" aria-hidden="true" /><span class="sr-only">{{ t('common.close') }}</span></button>
          <ul class="globe-popup-list">
            <li v-for="s in selected.items" :key="s._id">
              <RouterLink :to="`/session/${s._id}`" class="globe-popup-item">
                <strong>{{ s.title || s.location?.name || t('session.untitled') }}</strong>
                <span>{{ fmtDate(s.date) }}, {{ s.totalCatches || 0 }} {{ t('pesci.stats.fish', {}, s.totalCatches || 0) }}</span>
              </RouterLink>
            </li>
          </ul>
        </div>
      </div>
    </section>

    <!-- I posti -->
    <div v-if="loading" class="state-center"><div class="m-spinner"></div></div>
    <p v-else-if="!places.length" class="sx-note">{{ t('pesci.where.empty') }}</p>
    <ul v-else class="sx-list" role="list">
      <li v-for="(p, i) in shownPlaces" :key="p.name">
        <button type="button" class="sx-row m-press" @click="goTo(p)">
          <span class="sx-o" :class="{ 'gs-o-main': i === 0 }" aria-hidden="true"><MapPin :size="24" /></span>
          <span class="sx-rt"><b>{{ p.name }}</b><span>{{ p.days }} {{ t('pesci.stats.days', {}, p.days) }}, {{ p.fish }} {{ t('pesci.stats.fish', {}, p.fish) }}</span></span>
          <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
        </button>
      </li>
    </ul>
    <button v-if="places.length > 3" type="button" class="sx-btn m-press" :aria-expanded="allPlaces" @click="allPlaces = !allPlaces">
      <component :is="allPlaces ? ChevronUp : ChevronDown" :size="22" aria-hidden="true" /> {{ allPlaces ? t('pesci.where.less') : t('pesci.where.more', { n: places.length - 3 }) }}
    </button>

    <div class="fs-two">
      <button type="button" class="sx-btn m-press" @click="zoomBy(1.3)"><Plus :size="22" aria-hidden="true" /> {{ t('pesci.where.closer') }}</button>
      <button type="button" class="sx-btn m-press" @click="zoomBy(1 / 1.3)"><Minus :size="22" aria-hidden="true" /> {{ t('pesci.where.farther') }}</button>
      <button type="button" class="sx-btn m-press" @click="activateLocation"><MapPin :size="22" aria-hidden="true" /> {{ t('pesci.where.here') }}</button>
      <button type="button" class="sx-btn m-press" :aria-pressed="basemap === 'sat'" @click="toggleBasemap"><Globe :size="22" aria-hidden="true" /> {{ basemap === 'sat' ? t('pesci.where.streets') : t('pesci.where.satellite') }}</button>
    </div>
    <button v-if="spots.length" type="button" class="sx-btn m-press" @click="showAll"><Fish :size="22" aria-hidden="true" /> {{ t('pesci.where.all') }}</button>
    <p class="sx-note gs-c">{{ t('globe.dragHint') }}</p>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/giornate-simple.css'
import { MapPinOff, Search, ChevronDown, ChevronUp, ChevronRight, MapPin, Plus, Minus, Globe, Fish, X } from 'lucide-vue-next'
import PageHeader from './PageHeader.vue'
import api from '../utils/api.js'
import { useWeatherStore } from '../stores/weather.js'
import { loadMap, placesStatus, placesMessage, reportMapError, resetPlaces } from '../utils/places.js'

const { t } = useI18n()
const weather = useWeatherStore()

// Mappa Google Maps JS (satellite con etichette / stradale), caricata solo qui; vedi utils/places.js.

// Accordion: parte aperto e ricorda la scelta sul dispositivo.
const open = ref(true)
const sessionsCount = ref(0)
const lastDate = ref(null)
const spots = ref([])
const loading = ref(true)
const allSessions = ref([])
const allPlaces = ref(false)
const selected = ref(null)
const me = ref(null)
// '' | 'asking' | 'denied' | 'unavailable'. Il permesso si chiede solo da activateLocation(), cioè da un tocco.
const geoState = ref('')
const platform = (() => {
  const ua = typeof navigator === 'undefined' ? '' : navigator.userAgent || ''
  if (/iPhone|iPad|iPod/i.test(ua) || (/Macintosh/i.test(ua) && navigator.maxTouchPoints > 1)) return 'ios'
  return /Android/i.test(ua) ? 'android' : 'desktop'
})()
const mapError = ref('')
const reduceMotion = ref(false)
const mapEl = ref(null)
const stage = ref(null)
const basemap = ref(readBasemap())
const gmErr = computed(() => placesStatus.error)

function readBasemap() {
  try { return localStorage.getItem('fishlog_basemap') === 'map' ? 'map' : 'sat' } catch { return 'sat' }
}

const summary = computed(() => {
  const n = t('home.globe.summary', { n: sessionsCount.value }, sessionsCount.value)
  return lastDate.value ? `${n} · ${t('home.globe.last', { date: fmtDate(lastDate.value) })}` : n
})
const ariaLabel = computed(() => t('globe.aria', { n: spots.value.length }, spots.value.length))
const fmtDate = d => new Date(d).toLocaleDateString('it-IT', { day: '2-digit', month: 'short', year: 'numeric' })
const markerLabel = m => m.items.length > 1
  ? t('globe.clusterLabel', { n: m.items.length })
  : (m.items[0].title || m.items[0].location?.name || t('session.untitled'))


// «Dove ho pescato»: le giornate raggruppate per posto
const places = computed(() => {
  const m = new Map()
  for (const s of allSessions.value) {
    const name = (s.location?.name || s.title || '').trim()
    if (!name) continue
    const p = m.get(name) || { name, days: 0, fish: 0, items: [], coords: null }
    p.days++; p.fish += s.totalCatches || (s.catches || []).length || 0; p.items.push(s)
    const c = s.location?.coords
    if (!p.coords && typeof c?.lat === 'number' && typeof c?.lng === 'number') p.coords = { lat: c.lat, lng: c.lng }
    m.set(name, p)
  }
  return [...m.values()].sort((a, b) => b.days - a.days || b.fish - a.fish)
})
const shownPlaces = computed(() => allPlaces.value ? places.value : places.value.slice(0, 3))
function goTo(p) {
  selected.value = { items: p.items }
  if (p.coords) fly(p.coords, 11)
}

let map = null
let meMarker = null
let spotMarkers = []

const cssRgb = (v, fb) => { try { const x = getComputedStyle(document.documentElement).getPropertyValue(v).trim(); return x ? `rgb(${x.split(/[ ,]+/).join(',')})` : fb } catch { return fb } }
const svgUrl = (svg) => 'data:image/svg+xml;charset=UTF-8,' + encodeURIComponent(svg)
function pinIcon(count) {
  const r = count > 1 ? 15 : 11, w = r * 2 + 6
  const fill = cssRgb('--color-sand', '#f59e0b'), stroke = cssRgb('--color-ink', '#0b1b2b'), txt = cssRgb('--color-on-primary', '#0b1b2b')
  const label = count > 1 ? `<text x="${w / 2}" y="${w / 2 + 4.5}" text-anchor="middle" font-family="sans-serif" font-weight="800" font-size="13" fill="${txt}">${count}</text>` : ''
  return { url: svgUrl(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${w}"><circle cx="${w / 2}" cy="${w / 2}" r="${r}" fill="${fill}" stroke="${stroke}" stroke-width="3"/>${label}</svg>`), size: w }
}
function meIcon() {
  const fill = cssRgb('--color-ocean', '#0ea5e9')
  return svgUrl(`<svg xmlns="http://www.w3.org/2000/svg" width="26" height="26"><circle cx="13" cy="13" r="12" fill="${fill}" fill-opacity=".28"/><circle cx="13" cy="13" r="8" fill="${fill}" stroke="#fff" stroke-width="3"/></svg>`)
}

// Raggruppa i segnaposto vicini nello spazio schermo e ricrea i marker.
function refreshMarkers() {
  const g = window.google?.maps
  if (!map || !g || !map.getProjection()) return
  spotMarkers.forEach(m => m.setMap(null))
  spotMarkers = []
  const scale = 2 ** map.getZoom()
  const proj = map.getProjection()
  const groups = []
  for (const s of spots.value) {
    const { lng, lat } = s.location.coords
    const pt = proj.fromLatLngToPoint(new g.LatLng(lat, lng))
    const x = pt.x * scale, y = pt.y * scale
    const near = groups.find(q => Math.hypot(q.x - x, q.y - y) < 24)
    if (near) near.items.push(s)
    else groups.push({ x, y, lng, lat, items: [s] })
  }
  for (const q of groups) {
    const ic = pinIcon(q.items.length)
    const m = new g.Marker({ position: { lat: q.lat, lng: q.lng }, map, title: markerLabel(q), icon: { url: ic.url, scaledSize: new g.Size(ic.size, ic.size), anchor: new g.Point(ic.size / 2, ic.size / 2) } })
    m.addListener('click', () => { selected.value = q })
    spotMarkers.push(m)
  }
}

function setMeMarker() {
  const g = window.google?.maps
  if (!map || !g || !me.value) return
  meMarker?.setMap(null)
  meMarker = new g.Marker({ position: me.value, map, zIndex: 1000, clickable: false, icon: { url: meIcon(), scaledSize: new g.Size(26, 26), anchor: new g.Point(13, 13) } })
}

function fly(center, zoom) {
  if (!map) return
  map.panTo(center)
  if (zoom && map.getZoom() < zoom) map.setZoom(zoom)
}

function zoomBy(f) { map?.setZoom(map.getZoom() + (f > 1 ? 1 : -1)) }

function showAll() {
  const g = window.google?.maps
  if (!map || !g || !spots.value.length) return
  const bounds = new g.LatLngBounds()
  spots.value.forEach(s => bounds.extend({ lat: s.location.coords.lat, lng: s.location.coords.lng }))
  map.fitBounds(bounds, 60)
  g.event.addListenerOnce(map, 'idle', () => { if (map.getZoom() > 8) map.setZoom(8) })
}

// Tocco su «Attiva la posizione» / «Vai alla mia posizione». Con il permesso già negato non si richiama il browser
// (iOS e Chrome non ripropongono la richiesta): si mostrano subito i passaggi per riattivarlo.
async function activateLocation() {
  if (geoState.value === 'asking') return
  selected.value = null
  if (me.value) { geoState.value = ''; fly(me.value, 8); return }
  if (!navigator.geolocation) { geoState.value = 'unavailable'; return }
  try {
    const p = await navigator.permissions?.query({ name: 'geolocation' })
    if (p?.state === 'denied') { geoState.value = 'denied'; return }
  } catch { /* Permissions API assente (Safari più vecchi): si chiede direttamente */ }
  geoState.value = 'asking'
  navigator.geolocation.getCurrentPosition(
    (pos) => {
      geoState.value = ''
      me.value = { lat: pos.coords.latitude, lng: pos.coords.longitude }
      setMeMarker()
      fly(me.value, 8)
      // La Home mostra il meteo di questo luogo.
      if (!weather.place) { weather.setPlace({ name: '', lat: me.value.lat, lng: me.value.lng, mode: 'here' }); weather.load().catch(() => {}) }
    },
    (err) => { geoState.value = err?.code === 1 ? 'denied' : 'unavailable' },
    { timeout: 15000, maximumAge: 60000 }
  )
}

const mapType = () => (basemap.value === 'sat' ? 'hybrid' : 'roadmap')
function toggleBasemap() {
  basemap.value = basemap.value === 'sat' ? 'map' : 'sat'
  try { localStorage.setItem('fishlog_basemap', basemap.value) } catch { /* ignora */ }
}
watch(basemap, () => map?.setMapTypeId(mapType()))

async function initMap() {
  try {
    const { Map } = await loadMap()
    map = new Map(mapEl.value, {
      center: { lat: 42, lng: 12.5 }, zoom: 4, mapTypeId: mapType(),
      disableDefaultUI: true, clickableIcons: false, keyboardShortcuts: false,
      gestureHandling: 'cooperative', tilt: 0, rotateControl: false
    })
    map.addListener('idle', refreshMarkers)
    window.google.maps.event.addListenerOnce(map, 'tilesloaded', () => { refreshMarkers(); setMeMarker(); showAll() })
  } catch (e) {
    reportMapError(e)
    mapError.value = placesMessage(t) || t('globe.mapError')
  }
}
function retryMap() { resetPlaces(); mapError.value = ''; map = null; initMap() }
watch(() => [placesStatus.error, placesStatus.code], () => { if (placesStatus.error) mapError.value = placesMessage(t) })

onMounted(async () => {
  const forced = document.documentElement.getAttribute('data-motion')
  reduceMotion.value = forced === 'reduce' ? true : forced === 'full' ? false : !!window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  if (!import.meta.env.VITE_GOOGLE_MAPS_KEY) mapError.value = t('placeInput.keyMissing')
  if (open.value) initMap()
  try {
    const { data } = await api.get('/sessions', { params: { mine: true, limit: 200 } })
    const all = data.data || []
    allSessions.value = all
    sessionsCount.value = all.length
    lastDate.value = all.reduce((m, x) => (x.date && (!m || new Date(x.date) > new Date(m)) ? x.date : m), null)
    spots.value = (data.data || []).filter(s =>
      typeof s.location?.coords?.lat === 'number' && typeof s.location?.coords?.lng === 'number')
    refreshMarkers()
    if (spots.value.length) showAll()
  } catch { /* la mappa resta senza segnaposto */ }
  finally { loading.value = false }
})
// La mappa si crea alla prima apertura (in un contenitore chiuso non ha dimensioni); ogni cambio di misura (apertura) la riadatta.
watch(open, v => { if (v && !map && mapEl.value) initMap() })
let resizeObs = null
onMounted(() => {
  if (typeof ResizeObserver === 'undefined' || !stage.value) return
  resizeObs = new ResizeObserver(() => { if (map && window.google?.maps && stage.value.clientHeight) window.google.maps.event.trigger(map, 'resize') })
  resizeObs.observe(stage.value)
})
onBeforeUnmount(() => { resizeObs?.disconnect(); spotMarkers.forEach(m => m.setMap(null)); meMarker?.setMap(null); map = null })
</script>

<style scoped>
.gs-mapbox { min-width: 0; }
.globe-stage { position: relative; border-radius: 28px; overflow: hidden; border: 2px solid var(--bd); width: 100%; min-width: 0; height: 340px; background: var(--b-casa); }
.globe-map { position: absolute; inset: 0; }
.globe-fallback { position: absolute; left: 12px; right: 12px; bottom: 12px; border-radius: 16px; background: var(--sf); border: 2px solid var(--bd); padding: 12px; font-weight: 700; color: var(--fg); }
.globe-retry { margin-left: 6px; min-height: 48px; padding: 0 8px; font: inherit; font-weight: 800; color: var(--ac); background: none; border: 0; text-decoration: underline; cursor: pointer; }
.globe-popup, .globe-loc { position: absolute; left: 10px; right: 10px; bottom: 10px; z-index: 10; border-radius: 20px; background: var(--sf); border: 2px solid var(--bd2); padding: 12px 56px 12px 14px; color: var(--fg); max-height: 80%; overflow-y: auto; }
.globe-popup-close { position: absolute; right: 2px; top: 2px; width: 48px; height: 48px; display: flex; align-items: center; justify-content: center; background: none; border: 0; color: var(--fg); cursor: pointer; }
.globe-popup-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 2px; }
.globe-popup-item { display: grid; min-height: 48px; align-content: center; color: var(--fg); text-decoration: none; }
.globe-popup-item span { color: var(--fg2); }
.globe-loc p { margin: 4px 0 0; }
.globe-loc-title { display: inline-flex; align-items: center; gap: 8px; }
.globe-loc-steps { margin: 8px 0; padding-left: 22px; }
.globe-loc-actions { display: grid; gap: 8px; margin-top: 10px; }
.gs-o-main { background: var(--pb); color: var(--onp); }
button.sx-row { width: 100%; font: inherit; text-align: left; }
</style>
