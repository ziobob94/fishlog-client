<template>
  <!-- Quale posto? (A6): cerca, «Usa dove sono ora», «Scegli sulla mappa», oppure un mare intero. -->
  <div class="wx-page">
    <PageHeader :title="t('weather.which')" back="/meteo" />
    <div class="sx">
      <div class="wq-field">
        <PlaceInput ref="input" plain always-down v-model="query" :placeholder="t('weather.search.placeholder')" :lat="place?.lat ?? null" :lng="place?.lng ?? null" @place="onPlace" />
        <button v-if="query" type="button" class="wq-x m-press" :aria-label="t('weather.sx.clear')" @click="clear"><X :size="22" aria-hidden="true" /> <span class="wq-xw">{{ t('weather.sx.clear') }}</span></button>
      </div>

      <section v-if="found" class="sx-card wq-found" :aria-label="t('favorites.result')">
        <span class="sx-rt"><b>{{ found.name }}</b></span>
        <div class="wq-two">
          <button type="button" class="sx-btn m-press" @click="look(found)"><Waves :size="22" aria-hidden="true" /> {{ t('weather.sx.lookSea') }}</button>
          <FavoriteStar :place="{ name: found.name, lat: found.lat, lon: found.lng }" show-message labelled />
        </div>
      </section>

      <button type="button" class="sx-btn m-press" :aria-pressed="mode === 'here'" @click="here"><MapPin :size="22" aria-hidden="true" /> {{ t('weather.useHere') }}</button>
      <button type="button" class="sx-btn m-press" @click="input?.openMap()"><Globe :size="22" aria-hidden="true" /> {{ t('weather.sx.pickMap') }}</button>

      <h2 class="sx-h">{{ t('weather.wholeSea') }}</h2>
      <ul class="sx-list" role="list" :aria-label="t('weather.search.zones')">
        <li v-for="z in zones" :key="z.key">
          <button type="button" class="sx-row m-press" @click="look({ name: t(`home.zones.items.${z.key}`), lat: z.lat, lng: z.lng })">
            <span class="sx-o sx-o-sea" aria-hidden="true"><Waves :size="24" /></span>
            <span class="sx-rt"><b>{{ t(`home.zones.items.${z.key}`) }}</b></span>
            <ChevronRight :size="22" aria-hidden="true" class="sx-chev" />
          </button>
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { MapPin, Globe, Waves, ChevronRight, X } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import PlaceInput from '../components/form/PlaceInput.vue'
import FavoriteStar from '../components/favorites/FavoriteStar.vue'
import { useWeatherStore } from '../stores/weather.js'
import { reverseLabel } from '../utils/places.js'
import '../assets/weather.css'
import '../assets/weather-simple.css'

const { t } = useI18n()
const router = useRouter()
const store = useWeatherStore()
const place = computed(() => store.place)
const input = ref(null)
const query = ref(''), found = ref(null)
const zones = [
  { key: 'adriatic', lat: 43.6, lng: 14.0 }, { key: 'tyrrhenian', lat: 40.0, lng: 12.3 }, { key: 'ligurian', lat: 43.7, lng: 8.6 },
  { key: 'ionian', lat: 38.3, lat2: 0, lng: 17.3 }, { key: 'sicily', lat: 37.2, lng: 12.2 },
]
const onPlace = p => { if (p?.lat != null && p?.lng != null) found.value = { name: p.name || query.value, lat: p.lat, lng: p.lng } }
function clear() { query.value = ''; found.value = null }
async function look(p) {
  if (!p || p.lat == null || p.lng == null) return
  store.pickPlace(p); await store.load({ force: true })
  router.push('/meteo')
}
async function here() {
  if (!(await store.useHere())) return
  await store.load({ force: true })
  const p = store.place
  if (p && !p.name) { try { store.setName(await reverseLabel(p.lat, p.lng)) } catch { /* resta «La tua posizione» */ } }
  router.push('/meteo')
}
</script>

<style scoped>
.wq-field { position: relative; }
.wq-field :deep(.place-inp) { min-height: 58px; border-radius: 18px; border: 3px solid var(--bd2); font-size: 1.1rem; font-weight: 700; padding-right: 7.5rem; }
.wq-field :deep(.place-inp:focus) { border-color: var(--ac); }
.wq-x { position: absolute; right: 6px; top: 5px; display: flex; align-items: center; gap: 4px; min-height: 48px; padding: 0 10px; border: 0; background: none; color: var(--fg); font: inherit; font-weight: 800; cursor: pointer; }
.wq-x:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); border-radius: 12px; }
.wq-found { gap: 12px; }
.wq-found .sx-rt b { font-size: 1.15rem; }
.wq-two { display: grid; grid-template-columns: repeat(auto-fit, minmax(10rem, 1fr)); gap: 12px; }
</style>
