<template>
  <div class="gs-page">
    <!-- E8: che mese -->
    <template v-if="pickingMonth">
      <PageHeader :title="t('pesci.sp.whichMonth')" back tone="casa" />
      <div class="gs-months" role="radiogroup" :aria-label="t('species.season.pickMonth')" @keydown="onMonthKey">
        <button v-for="m in 12" :key="m" type="button" role="radio" class="gs-mo m-press" :aria-checked="m === chosen" :tabindex="m === chosen ? 0 : -1" :data-month="m" @click="chosen = m">{{ cap(monthName(m)) }}</button>
      </div>
      <div class="fs-bar"><div class="fs-bar-in">
        <button type="button" class="sx-btn sx-btn-main m-press" @click="pickMonth(chosen)"><Fish :size="22" aria-hidden="true" /> {{ t('pesci.sp.showFish') }}</button>
      </div></div>
    </template>

    <template v-else>
      <PageHeader :title="t('pesci.sp.title')" :subtitle="t('pesci.sp.sub')" back tone="casa" />

      <label class="gs-f">
        <span class="sr-only">{{ t('species.searchPlaceholder') }}</span>
        <span class="fs-inp-ic">
          <Search :size="22" aria-hidden="true" />
          <input v-model="query" type="search" class="fs-inp" :placeholder="t('pesci.sp.search')" @input="onInput" />
        </span>
      </label>

      <!-- Risultati di ricerca -->
      <template v-if="searching">
        <div v-if="loading" class="state-center"><div class="m-spinner"></div></div>
        <div v-else-if="!results.length" class="gs-empty">
          <Fishy expr="perplesso" :size="110" />
          <p>{{ t('species.noResults') }}</p>
          <button type="button" class="sx-btn m-press" @click="showSeason">{{ t('species.showSeason') }}</button>
        </div>
        <div v-else class="gs-sp-grid">
          <SpeciesTile v-for="r in results" :key="r._id" :to="speciesLink(displayName(r))" :name="displayName(r)" :line="r.matchedAlias || ''" :sub="r.scientificName" :image="r.imageUrl || ''" />
        </div>
      </template>

      <template v-else>
        <div class="fs-chips" role="group" :aria-label="t('species.tabsLabel')">
          <button type="button" :aria-pressed="tab === 'season'" @click="tab = 'season'">{{ t('pesci.sp.inSeason') }}</button>
          <button type="button" :aria-pressed="tab === 'all'" @click="tab = 'all'">{{ t('pesci.sp.all') }}</button>
        </div>

        <!-- Di stagione -->
        <template v-if="tab === 'season'">
          <div class="gs-sp-head">
            <h2 class="sx-h">{{ t('pesci.sp.inMonth', { month: monthName(month) }) }}</h2>
            <button type="button" class="fs-link m-press" @click="openMonths">{{ t('pesci.sp.changeMonth') }}</button>
          </div>

          <div v-if="!hasPlace" class="fs-banner" role="status">
            <MapPin :size="22" aria-hidden="true" />
            <span>{{ t('species.season.noPosition') }}</span>
            <button type="button" :disabled="locating" @click="enableLocation">{{ t('species.season.enable') }}</button>
          </div>
          <p v-if="geoError" class="fs-hint" role="status">{{ t('species.season.geoDenied') }}</p>
          <p v-if="offlineStamp" class="fs-banner" role="status"><WifiOff :size="22" aria-hidden="true" /><span>{{ t('species.season.offline', { time: offlineStamp }) }}</span></p>

          <div v-if="seasonState === 'loading'" class="state-center"><div class="m-spinner" role="status" :aria-label="t('common.loading')"></div></div>
          <div v-else-if="seasonState === 'error'" class="gs-empty" role="alert">
            <Fishy expr="offline" :size="110" />
            <p>{{ t('species.season.error') }}</p>
            <button type="button" class="sx-btn m-press" @click="loadSeason">{{ t('species.season.retry') }}</button>
          </div>
          <p v-else-if="seasonState === 'empty'" class="sx-note">{{ t('species.season.empty') }}</p>
          <div v-else class="gs-sp-grid">
            <SpeciesTile v-for="it in seasonItems" :key="it.name" :to="speciesLink(it.name)" :name="it.name" :line="it.minSizeCm ? t('pesci.sp.atLeast', { n: it.minSizeCm }) : (it.label || '')" :sub="it.userCatches ? t('species.season.mine', { n: it.userCatches }, it.userCatches) : ''" />
          </div>

          <p v-if="seasonState === 'ok'" class="sx-tip sx-tip-sea"><MapPin :size="22" aria-hidden="true" /><span>{{ zoneLabel }}. {{ t('pesci.sp.rough') }}</span></p>
          <p v-if="seasonState === 'ok'" class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /><span>{{ t('pesci.sp.tooShort') }}</span></p>
        </template>

        <!-- Tutti -->
        <template v-else>
          <div v-if="allLoading && !allItems.length" class="state-center"><div class="m-spinner"></div></div>
          <div v-else-if="allError && !allItems.length" class="gs-empty" role="alert">
            <Fishy expr="offline" :size="110" />
            <p>{{ t('species.season.error') }}</p>
            <button type="button" class="sx-btn m-press" @click="loadAll">{{ t('species.season.retry') }}</button>
          </div>
          <div v-else class="gs-sp-grid">
            <SpeciesTile v-for="r in allItems" :key="r._id || r.name" :to="speciesLink(displayName(r))" :name="displayName(r)" :sub="r.scientificName" :image="r.imageUrl || ''" />
          </div>
          <button v-if="allHasMore && allItems.length" type="button" class="sx-btn m-press" :disabled="allLoading" @click="loadAll"><ChevronDown :size="22" aria-hidden="true" /> {{ t('pesci.rank.more') }}</button>
        </template>
      </template>

      <!-- Manca un pesce? -->
      <div v-if="!reportOpen && !reported" class="gs-pair">
        <button type="button" class="sx-btn m-press" @click="reportOpen = true"><Send :size="22" aria-hidden="true" /> {{ t('pesci.sp.missing') }}</button>
      </div>
      <section v-if="reportOpen && !reported" class="sx-card">
        <h2 class="sx-t">{{ t('pesci.sp.missing') }}</h2>
        <p class="sx-p">{{ t('species.report.text') }}</p>
        <label class="gs-f">
          <span class="fs-lab">{{ t('pesci.sp.name') }}</span>
          <input v-model="reportName" type="text" class="fs-inp" maxlength="80" />
        </label>
        <button type="button" class="sx-btn sx-btn-main m-press" :disabled="!reportName.trim() || reporting" @click="report"><Send :size="22" aria-hidden="true" /> {{ t('pesci.sp.send') }}</button>
      </section>
      <p v-if="reported" class="sx-tip" role="status"><Check :size="22" aria-hidden="true" /><span>{{ t('species.reported') }}</span></p>
    </template>
  </div>
</template>

<script>
// La pagina si ricrea quando cambia l'indirizzo (apre «Che mese?»): scheda e mese scelti restano qui
const mem = { month: null, tab: 'season' }
</script>

<script setup>
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/giornate-simple.css'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import SpeciesTile from '../components/giornate/SpeciesTile.vue'
import { ref, computed, watch, onMounted, onBeforeUnmount, nextTick } from 'vue'
import { useRoute } from 'vue-router'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Fish, Search, ChevronDown, MapPin, WifiOff, HelpCircle, Send, Check } from 'lucide-vue-next'
import { useSpecies } from '../composables/useSpecies.js'
import { useDebouncedFn } from '../composables/useDebouncedFn.js'
import { useWeatherStore } from '../stores/weather.js'
import { useOnline } from '../composables/useOnline.js'
import { getWeatherCache, putWeatherCache } from '../utils/offlineDb.js'
import { monthName, clockLabel } from '../utils/seasonal.js'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const { searchSpecies, reportMissingSpecies, fetchSeasonal, fetchAllSpecies } = useSpecies()
const weather = useWeatherStore()
const online = useOnline()

const speciesLink = (name) => `/species/${encodeURIComponent(name)}`
const displayName = (r) => r.commonNameIt || r.commonNameEn || r.scientificName || r.name
const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1)

// ── Ricerca ──
const query = ref('')
const results = ref([])
const loading = ref(false)
const searching = computed(() => query.value.trim().length >= 2)

const runSearch = useDebouncedFn(async (q) => {
  loading.value = true
  try { results.value = await searchSpecies(q) } catch { results.value = [] } finally { loading.value = false }
}, 350)
function onInput() {
  const q = query.value.trim()
  if (q.length < 2) { results.value = []; loading.value = false; return }
  loading.value = true
  runSearch(q)
}
function showSeason() { query.value = ''; results.value = []; tab.value = 'season' }

// ── «Manca un pesce?» ──
const reportOpen = ref(false), reportName = ref(''), reporting = ref(false), reported = ref(false)
watch(reportOpen, v => { if (v && !reportName.value) reportName.value = query.value.trim() })
async function report() {
  reporting.value = true
  try { await reportMissingSpecies(reportName.value.trim()); reported.value = true } catch { /* il pulsante resta attivo per riprovare */ } finally { reporting.value = false }
}

// ── Schede ──
const tab = ref(mem.tab)
watch(tab, v => { mem.tab = v })

// ── «Di stagione» ──
const month = ref(mem.month || new Date().getMonth() + 1)
const chosen = ref(month.value)
// «Che mese?» è una pagina: sta nell'indirizzo, così «Indietro» la chiude
const pickingMonth = computed(() => !!route.query.mese)
function openMonths() { chosen.value = month.value; router.push({ query: { mese: 1 } }) }
const seasonItems = ref([])
const zone = ref('italia')
const seasonState = ref('loading') // loading | ok | empty | error
const offlineStamp = ref('')
const geoError = ref(false), locating = ref(false)
const hasPlace = computed(() => weather.hasPlace)
const zoneLabel = computed(() => t(`species.season.zone.${zone.value}`))
const cacheKey = () => weather.place
  ? `seasonal:${Number(weather.place.lat).toFixed(1)},${Number(weather.place.lng).toFixed(1)}:${month.value}`
  : `seasonal:italia:${month.value}`
async function loadSeason() {
  seasonState.value = 'loading'; offlineStamp.value = ''
  const key = cacheKey()
  try {
    const d = await fetchSeasonal({ month: month.value, lat: weather.place?.lat, lng: weather.place?.lng })
    seasonItems.value = d.data || d.species || []; zone.value = d.zone || 'italia'
    seasonState.value = seasonItems.value.length ? 'ok' : 'empty'
    putWeatherCache({ key, data: d, savedAt: Date.now() }).catch(() => {})
  } catch (e) {
    let rec = null
    try { rec = await getWeatherCache(key) } catch { /* IndexedDB non disponibile */ }
    if (rec?.data?.data?.length) {
      seasonItems.value = rec.data.data; zone.value = rec.data.zone || 'italia'; seasonState.value = 'ok'
      if (!online.value || !e?.response) offlineStamp.value = clockLabel(rec.savedAt)
    } else seasonState.value = 'error'
  }
}
async function enableLocation() {
  locating.value = true; geoError.value = false
  const ok = await weather.useHere()
  locating.value = false
  if (!ok) { geoError.value = true; return }
  loadSeason()
}
function pickMonth(m) { month.value = m; mem.month = m; router.back(); loadSeason() }
function onMonthKey(e) {
  const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]
  if (!d) return
  e.preventDefault()
  const m = ((chosen.value - 1 + d + 12) % 12) + 1
  chosen.value = m
  nextTick(() => document.querySelector(`.gs-mo[data-month="${m}"]`)?.focus())
}

// ── «Tutti» ──
const allItems = ref([]), allPage = ref(0), allHasMore = ref(true), allLoading = ref(false), allError = ref(false)
async function loadAll() {
  if (allLoading.value || !allHasMore.value) return
  allLoading.value = true; allError.value = false
  try {
    const d = await fetchAllSpecies(allPage.value + 1)
    const list = Array.isArray(d) ? d : (d.data || [])
    allItems.value.push(...list); allPage.value = d.page || allPage.value + 1; allHasMore.value = !!d.hasMore
  } catch { allError.value = true } finally { allLoading.value = false }
}
watch(tab, (v) => { if (v === 'all' && !allItems.value.length) loadAll() })
onMounted(loadSeason)
watch(pickingMonth, v => document.documentElement.classList.toggle('no-bottom-nav', v), { immediate: true })
onBeforeUnmount(() => document.documentElement.classList.remove('no-bottom-nav'))
</script>
