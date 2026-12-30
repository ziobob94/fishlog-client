<template>
  <div class="gs-page gs-rank">
    <PageHeader :title="headTitle" :subtitle="headSub" :back="backTo" tone="pesci" />

    <div v-if="notFound" class="gs-empty"><Fishy expr="perplesso" :size="120" /><p>{{ t('catchesRanking.notFound') }}</p></div>

    <!-- Errore -->
    <section v-else-if="error && !data" class="gs-empty" role="alert">
      <Fishy expr="offline" :size="120" />
      <h2 class="sx-h">{{ t('catchesRanking.error.title') }}</h2>
      <p>{{ t('catchesRanking.error.text') }}</p>
      <button type="button" class="sx-btn sx-btn-main m-press" @click="load()"><RefreshCw :size="22" aria-hidden="true" /> {{ t('catchesRanking.error.retry') }}</button>
    </section>

    <div v-else-if="loading && !data" class="state-center" aria-busy="true"><div class="m-spinner"></div></div>

    <template v-else-if="data">
      <!-- Nessun pesce -->
      <section v-if="!data.totals.catches && !species && period === 'all'" class="gs-empty">
        <Fishy expr="riposo" :size="120" />
        <h2 class="sx-h">{{ t('pesci.rank.emptyTitle') }}</h2>
        <p>{{ isSelf ? t('pesci.rank.emptyMine') : t('catchesRanking.empty.textOther') }}</p>
        <RouterLink v-if="isSelf" to="/new" class="sx-btn sx-btn-main m-press"><Plus :size="22" aria-hidden="true" /> {{ t('catchesRanking.empty.cta') }}</RouterLink>
      </section>

      <!-- E1: i miei pesci -->
      <template v-else-if="overview">
        <section v-if="record" class="gs-rec">
          <Trophy :size="30" aria-hidden="true" />
          <h2>{{ isSelf ? t('pesci.rank.recordMine') : t('pesci.rank.recordOther') }}</h2>
          <img v-if="recordArt" :src="recordArt" alt="" draggable="false" />
          <Fish v-else :size="72" aria-hidden="true" />
          <RouterLink :to="`/session/${record.sessionId}`" class="gs-rec-t">{{ record.species }}<template v-if="record.lengthCm">, {{ fmtCm(record.lengthCm) }} cm</template></RouterLink>
          <p>{{ [record.weightKg ? fmtKg(record.weightKg) + ' kg' : '', fmtDate(record.date), record.location].filter(Boolean).join(', ') }}</p>
        </section>

        <RouterLink :to="{ query: { fila: 1 } }" class="sx-btn m-press"><Trophy :size="22" aria-hidden="true" /> {{ t('pesci.rank.line') }}</RouterLink>

        <h2 class="sx-h">{{ isSelf ? t('pesci.rank.allMine') : t('pesci.rank.allOther') }}</h2>
        <ul class="sx-list" role="list">
          <li v-for="s in data.data" :key="s.species">
            <RouterLink :to="{ query: { fila: 1, specie: s.species } }" class="sx-row m-press">
              <FishThumb :species="s.species" large />
              <span class="sx-rt"><b>{{ s.species }}</b><span class="gs-b">{{ t('pesci.rank.taken', { n: s.count ?? 1 }, s.count ?? 1) }}</span><span v-if="s.recordLengthCm ?? s.lengthCm">{{ t('pesci.rank.longest', { n: fmtCm(s.recordLengthCm ?? s.lengthCm) }) }}</span></span>
              <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
            </RouterLink>
          </li>
        </ul>

        <div v-if="isSelf" class="fs-two">
          <RouterLink to="/stats" class="sx-btn m-press"><BarChart3 :size="22" aria-hidden="true" /> {{ t('pesci.rank.numbers') }}</RouterLink>
          <RouterLink to="/dove-ho-pescato" class="sx-btn m-press"><Globe :size="22" aria-hidden="true" /> {{ t('pesci.rank.map') }}</RouterLink>
        </div>
      </template>

      <!-- E7: in fila -->
      <template v-else>
        <div class="gs-filters">
          <div class="gs-f">
            <span id="rk-sort" class="fs-lab">{{ t('pesci.rank.sortBy') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="rk-sort">
              <button v-for="s in SORTS" :key="s" type="button" :aria-pressed="sort === s" @click="setSort(s)">{{ t(`pesci.rank.sort.${s}`) }}</button>
            </div>
          </div>
          <div class="gs-f">
            <span id="rk-when" class="fs-lab">{{ t('pesci.rank.when') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="rk-when">
              <button v-for="p in periodOptions" :key="p.value" type="button" :aria-pressed="period === p.value" @click="period = p.value">{{ p.label }}</button>
            </div>
          </div>
          <div v-if="sort !== 'species'" class="gs-f">
            <span id="rk-which" class="fs-lab">{{ t('pesci.rank.which') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="rk-which">
              <button type="button" :aria-pressed="!species" @click="setSpecies('')">{{ t('pesci.rank.allFish') }}</button>
              <button v-for="s in data.species" :key="s.species" type="button" :aria-pressed="sameSpecies(s.species)" @click="setSpecies(s.species)">{{ s.species }}</button>
            </div>
          </div>
        </div>

        <!-- Per specie -->
        <ul v-if="sort === 'species'" class="sx-list" role="list">
          <li v-for="(s, i) in data.data" :key="s.species">
            <button type="button" class="sx-row m-press" @click="pickSpecies(s.species)">
              <span class="gs-pos" aria-hidden="true">{{ i + 1 }}</span>
              <FishThumb :species="s.species" />
              <span class="sx-rt"><b>{{ s.species }}</b><span class="gs-b">{{ t('pesci.rank.taken', { n: s.count ?? 1 }, s.count ?? 1) }}</span><span>{{ t('pesci.rank.biggest', { kg: fmtKg(s.recordWeightKg), cm: fmtCm(s.recordLengthCm) }) }}</span></span>
              <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
            </button>
          </li>
        </ul>

        <!-- Per peso / lunghezza -->
        <template v-else>
          <p v-if="!rows.length" class="sx-note">{{ t('catchesRanking.empty.textOther') }}</p>
          <ul v-else class="sx-list" role="list">
            <li v-for="(c, i) in rows" :key="c.catchId">
              <RouterLink :to="`/session/${c.sessionId}`" class="sx-row m-press" :aria-label="t('catchesRanking.openCatch', { species: c.species, pos: i + 1 })">
                <span class="gs-pos" aria-hidden="true">{{ i + 1 }}</span>
                <span class="fs-thumb" aria-hidden="true"><img v-if="c.photoUrl" :src="c.photoUrl" alt="" loading="lazy" draggable="false" /><img v-else-if="fishArtUrl(c.species)" :src="fishArtUrl(c.species)" alt="" class="fs-art" draggable="false" /><Fish v-else :size="34" /></span>
                <span class="sx-rt"><b>{{ c.species }}</b><span class="gs-b">{{ sizeOf(c) }}</span><span>{{ [fmtDate(c.date), c.location].filter(Boolean).join(', ') }}</span></span>
                <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
              </RouterLink>
            </li>
          </ul>
          <template v-if="data.hasMore || loadingMore">
            <button type="button" class="sx-btn m-press" :disabled="loadingMore" @click="loadMore"><ChevronDown :size="22" aria-hidden="true" /> {{ t('pesci.rank.more') }}</button>
            <p class="gs-c sx-note-t">{{ t('pesci.rank.shown', { shown: items.length, total: data.total }) }}</p>
          </template>
        </template>
      </template>
    </template>
  </div>
</template>

<script setup>
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/giornate-simple.css'
import { ref, computed, watch, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { RefreshCw, Plus, Fish, Trophy, ChevronRight, ChevronDown, BarChart3, Globe } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import FishThumb from '../components/fishing/FishThumb.vue'
import { useUserStore } from '../stores/users.js'
import { useAuthStore } from '../stores/auth.js'
import { SORTS, rankCatches, normSpecies, fmtKg, fmtCm } from '../utils/catchesRanking.js'
import { fishArtUrl } from '../utils/fishArt.js'

const { t } = useI18n()
const route = useRoute()
const userStore = useUserStore()
const auth = useAuthStore()

const data = ref(null)
const items = ref([])
const loading = ref(false)
const loadingMore = ref(false)
const error = ref(false)
const notFound = ref(false)
const sort = ref('weight')
const species = ref('')
const period = ref('all')
let seq = 0

const userId = computed(() => String(route.params.id))
const isSelf = computed(() => userId.value === auth.user?._id)
// Senza «fila» si vede il riepilogo (E1); con «fila» l'elenco in classifica (E7)
const overview = computed(() => !route.query.fila)
const backTo = computed(() => !overview.value ? true : (isSelf.value ? '/board' : `/users/${userId.value}`))
const who = computed(() => data.value?.user?.displayName || '')
const headTitle = computed(() => overview.value
  ? (isSelf.value ? t('pesci.rank.titleMine') : t('pesci.rank.titleOther', { name: who.value }))
  : t('pesci.rank.titleLine'))
const headSub = computed(() => {
  const d = data.value
  if (!d?.totals) return ''
  if (overview.value) return t('pesci.rank.sub', { n: d.totals.catches, k: d.totals.species })
  return isSelf.value ? t('pesci.rank.subLineMine', { n: d.total ?? d.totals.catches }, d.total ?? d.totals.catches) : t('pesci.rank.subLineOther', { name: who.value })
})
const record = computed(() => data.value?.record || null)
const recordArt = computed(() => fishArtUrl(record.value?.species))
const year = new Date().getFullYear()
const periodOptions = computed(() => [
  { value: 'all', label: t('pesci.rank.always') },
  { value: '30d', label: t('catchesRanking.period.30d') },
  { value: String(year), label: t('catchesRanking.period.year', { year }) }
])

// Il server ordina e filtra; qui si riapplica la stessa logica alle righe già caricate
// così il cambio peso/lunghezza o specie è immediato mentre arriva la risposta.
const rows = computed(() => rankCatches(items.value, { sort: sort.value, species: species.value }))

const sameSpecies = s => normSpecies(s) === normSpecies(species.value)
const fmtDate = d => d ? new Date(d).toLocaleDateString('it-IT', { day: 'numeric', month: 'long', ...(new Date(d).getFullYear() !== year ? { year: 'numeric' } : {}) }) : ''
const sizeOf = c => [c.weightKg != null ? `${fmtKg(c.weightKg)} kg` : '', c.lengthCm != null ? `${fmtCm(c.lengthCm)} cm` : ''].filter(Boolean).join(', ')

function params(page = 1) {
  return { sort: overview.value ? 'species' : sort.value, period: overview.value ? 'all' : period.value, page, species: !overview.value && species.value ? species.value : undefined }
}

async function load() {
  const mine = ++seq
  loading.value = true; error.value = false; notFound.value = false
  try {
    const res = await userStore.fetchUserCatches(userId.value, params())
    if (mine !== seq) return
    data.value = res
    items.value = overview.value || sort.value === 'species' ? [] : res.data
  } catch (e) {
    if (mine !== seq) return
    if (e.response?.status === 404) notFound.value = true
    else { error.value = true; data.value = null }
  } finally {
    if (mine === seq) loading.value = false
  }
}

async function loadMore() {
  const mine = seq
  loadingMore.value = true
  try {
    const res = await userStore.fetchUserCatches(userId.value, params(data.value.page + 1))
    if (mine !== seq) return
    const seen = new Set(items.value.map(c => c.catchId))
    items.value = [...items.value, ...res.data.filter(c => !seen.has(c.catchId))]
    data.value = { ...data.value, page: res.page, hasMore: res.hasMore, total: res.total }
  } catch { /* resta la lista già caricata: si può ritentare */ } finally { loadingMore.value = false }
}

function setSort(s) { if (sort.value !== s) { sort.value = s; if (s === 'species') species.value = ''; load() } }
function setSpecies(s) { species.value = s; load() }
function pickSpecies(s) { sort.value = 'weight'; species.value = s; load() }

// Lo stato nasce dall'indirizzo: «?fila=1&specie=Spigola» apre l'elenco già filtrato
function fromRoute() {
  sort.value = 'weight'; period.value = 'all'
  species.value = overview.value ? '' : String(route.query.specie || '')
}
watch(period, () => load())
watch(() => [route.query.fila, route.query.specie], () => { fromRoute(); load() })
watch(userId, () => { data.value = null; fromRoute(); load() })
onMounted(() => { fromRoute(); load() })
</script>
