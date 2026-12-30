<template>
  <div class="gs-page" :class="{ 'gs-wide': deskSide && !filtersOpen }">
    <!-- D10: Scegli le giornate -->
    <template v-if="filtersOpen">
      <PageHeader :title="t('giornate.filters.title')"  back tone="gior" :fishy="false" />
      <SessionFilters v-model="filters" @reset="resetFilters" />
      <div class="fs-bar">
        <div class="fs-bar-in">
          <button type="button" class="sx-btn sx-btn-main m-press" @click="closeFilters"><Check :size="26" aria-hidden="true" /> {{ showLabel }}</button>
        </div>
      </div>
    </template>

    <!-- D1: Le mie giornate -->
    <template v-else>
      <PageHeader :title="otherUser ? t('giornate.list.otherTitle') : t('giornate.list.title')" :subtitle="total != null && !hasFilters ? t('giornate.list.count', { n: total }, total) : ''" tone="gior" />

      <div class="gs-wrap">
      <div class="gs-stack">
        <RouterLink v-if="store.ongoing && !otherUser" :to="newSessionTarget" class="gs-now m-press">
          <span class="gs-now-o" aria-hidden="true"><Fish :size="30" /></span>
          <span class="sx-rt"><b>{{ t('giornate.list.now') }}</b><span>{{ nowSub }}</span></span>
          <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
        </RouterLink>

        <label class="fs-inp-ic">
          <Search :size="22" aria-hidden="true" />
          <input v-model="filters.search" type="search" class="fs-inp" :placeholder="t('giornate.list.search')" :aria-label="t('giornate.list.search')" />
        </label>
        <button type="button" class="sx-btn m-press" @click="openFilters">
          <SlidersHorizontal :size="22" aria-hidden="true" /> {{ hasFilters ? t('giornate.list.pickOn') : t('giornate.list.pick') }}
        </button>

        <div v-if="infiniteLoading" class="state-center"><div class="m-spinner"></div></div>

        <div v-else-if="loadError" class="gs-empty" role="alert">
          <Fishy expr="perplesso" :size="120" />
          <p>{{ t('giornate.list.loadError') }}</p>
          <button type="button" class="sx-btn m-press" @click="reset"><RefreshCw :size="22" aria-hidden="true" /> {{ t('giornate.list.retry') }}</button>
        </div>

        <div v-else-if="!historySessions.length" class="gs-empty">
          <Fishy expr="riposo" :size="120" />
          <h2 class="sx-t">{{ hasFilters ? t('giornate.list.emptyFilter') : t('giornate.list.emptyTitle') }}</h2>
          <p class="sx-note">{{ hasFilters ? t('giornate.list.emptyFilterText') : (store.ongoing ? '' : t('giornate.list.emptyText')) }}</p>
          <button v-if="hasFilters" type="button" class="sx-btn m-press" @click="resetFilters"><X :size="22" aria-hidden="true" /> {{ t('giornate.filters.clear') }}</button>
          <RouterLink v-else-if="!otherUser" :to="newSessionTarget" class="sx-btn sx-btn-main m-press"><Fish :size="26" aria-hidden="true" /> {{ store.ongoing ? t('nav.ongoingSession') : t('home.empty.register') }}</RouterLink>
        </div>

        <template v-else>
          <section v-for="g in groups" :key="g.key" class="gs-month">
            <h2 class="sx-h">{{ g.label }}</h2>
            <SessionCard v-for="s in g.items" :key="s._id" :session="s" :selected="deskSide && picked && picked._id === s._id" @select="pick" />
          </section>
          <button v-if="hasMore" type="button" class="sx-btn m-press" :disabled="loadingMore" @click="loadMore">
            <span v-if="loadingMore" class="m-spinner" style="width:20px;height:20px"></span><ChevronDown v-else :size="22" aria-hidden="true" /> {{ t('giornate.list.more') }}
          </button>
        </template>
      </div>
      <!-- Solo sul computer (P2): la giornata scelta a destra -->
      <SessionPreview v-if="deskSide && picked" :key="picked._id" :session="picked" class="gs-prev" />
      </div>
    </template>
  </div>
</template>

<script setup>
import PageHeader from '../components/PageHeader.vue'
import { useNoBottomNav } from '../composables/useNoBottomNav.js'
import Fishy from '../components/Fishy.vue'
import { ref, computed, watch, onMounted, onBeforeUnmount } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { catchCountOf as countOf } from '../utils/catchCount.js'
import { Fish, Search, SlidersHorizontal, ChevronRight, ChevronDown, Check, X, RefreshCw } from 'lucide-vue-next'
import { useSessionStore } from '../stores/sessions.js'
import { useInfiniteScroll } from '../composables/useInfiniteScroll.js'
import { useDebouncedFn } from '../composables/useDebouncedFn.js'
import { groupByMonth } from '../utils/giornate.js'
import SessionCard    from '../components/SessionCard.vue'
import SessionPreview from '../components/giornate/SessionPreview.vue'
import { deskSide } from '../composables/useDeskSide.js'
import SessionFilters from '../components/SessionFilters.vue'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/giornate-simple.css'

const { t } = useI18n()
const store = useSessionStore()
const route = useRoute()
const router = useRouter()
// /sessions?user=ID: uscite di un altro utente (il server restituisce solo quelle visibili a chi guarda)
const otherUser = computed(() => (route.query.user ? String(route.query.user) : ''))

const filters = ref({ search: '', technique: '', dateFrom: '', dateTo: '' })
const hasFilters = computed(() => !!(filters.value.search || filters.value.technique || filters.value.dateFrom || filters.value.dateTo))
const loadError = ref(false)

const historySessions = computed(() =>
  store.sessions.filter(s => !store.ongoing || s._id !== store.ongoing._id)
)
const groups = computed(() => groupByMonth(historySessions.value))
// P2: la giornata mostrata a destra (di partenza la più recente)
const pickedId = ref('')
const picked = computed(() => historySessions.value.find(s => s._id === pickedId.value) || historySessions.value[0] || null)
const pick = s => { pickedId.value = s._id }
const total = computed(() => store.pagination?.total ?? null)

const newSessionTarget = computed(() =>
  store.ongoing
    ? { path: `/session/${store.ongoing._id}/edit`, hash: '#section-catches' }
    : { path: '/new' }
)
const nowSub = computed(() => {
  const o = store.ongoing, n = countOf(o)
  const fish = n != null ? t('giornate.list.fish', { n }, n) : ''
  return [o.location?.name || o.title || t('session.untitled'), fish].filter(Boolean).join(', ')
})

// D10 si apre sulla stessa pagina (?scegli=1): «Indietro» del telefono torna all'elenco
const filtersOpen = computed(() => route.query.scegli === '1')
useNoBottomNav(() => filtersOpen.value)
function openFilters() { router.push({ path: route.path, query: { ...route.query, scegli: '1' } }) }
function closeFilters() {
  if (window.history.state?.back) router.back()
  else { const q = { ...route.query }; delete q.scegli; router.replace({ path: route.path, query: q }) }
}
const showLabel = computed(() => {
  const n = total.value
  if (n == null || !hasFilters.value) return t('giornate.filters.showAll')
  return n === 0 ? t('giornate.filters.showNone') : n === 1 ? t('giornate.filters.showOne') : t('giornate.filters.show', { n })
})

const pagesRef = computed(() => store.pagination.pages)
const { loading: infiniteLoading, loadingMore, hasMore, reset: baseReset, loadMore } = useInfiniteScroll(
  (page, { append }) => store.fetchSessions({
    page,
    mine:      otherUser.value ? undefined : 'true',
    userId:    otherUser.value || undefined,
    search:    filters.value.search    || undefined,
    technique: filters.value.technique || undefined,
    dateFrom:  filters.value.dateFrom  || undefined,
    dateTo:    filters.value.dateTo    || undefined
  }, { append }),
  pagesRef
)
async function reset() {
  loadError.value = false
  store.error = null
  try { await baseReset() } catch { loadError.value = true }
  if (store.error && !store.sessions.length) loadError.value = true
}

const debouncedReset = useDebouncedFn(() => reset(), 320)

watch(filters, debouncedReset, { deep: true })
watch(otherUser, () => reset())

function resetFilters() {
  filters.value = { search: '', technique: '', dateFrom: '', dateTo: '' }
  reset()
}

onMounted(() => {
  reset()
  store.fetchOngoing()
})
</script>
