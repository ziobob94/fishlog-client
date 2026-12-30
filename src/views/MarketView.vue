<template>
  <div class="mk" :class="{ 'mk-bar-pad': v === 'scelte' }">
    <!-- G10: Trova quello giusto -->
    <template v-if="v === 'scelte'">
      <PageHeader :title="t('market.find.title')" back :fishy="false" />
      <ListingFilters v-model="curFilters" v-model:view="view" :categories="store.categories" :show-location="fromEbay ? false : true" @reset="resetCur" />
      <div class="fs-bar mk-bar-up"><div class="fs-bar-in">
        <button type="button" class="sx-btn sx-btn-main m-press" @click="leaveFilters"><Check :size="26" :stroke-width="3" aria-hidden="true" /> {{ t('market.find.show') }}</button>
      </div></div>
    </template>

    <!-- G12: Negozi su FishLog -->
    <template v-else-if="v === 'negozi'">
      <PageHeader :title="t('market.shops.title')" :subtitle="t('market.shops.sub')" back />
      <label class="fs-inp-ic">
        <Search :size="26" aria-hidden="true" />
        <input v-model="shopSearch" type="search" class="fs-inp" :placeholder="t('market.shops.searchPlaceholder')" :aria-label="t('market.shops.searchPlaceholder')" />
      </label>
      <div v-if="shopsInfiniteLoading" class="mk-state" role="status"><div class="m-spinner"></div></div>
      <div v-else-if="loadError" class="mk-state"><p>{{ loadError }}</p><button type="button" class="sx-btn m-press" @click="shopsReload"><RefreshCw :size="22" aria-hidden="true" /> {{ t('common.retry') }}</button></div>
      <div v-else-if="!store.shops.length" class="mk-state"><Store :size="40" aria-hidden="true" /><p>{{ t('market.shops.empty') }}</p></div>
      <ul v-else class="sx-list" role="list">
        <li v-for="s in store.shops" :key="s._id"><ShopCard :shop="s" /></li>
      </ul>
      <InfiniteSentinel :active="shopsHasMore" :loading="shopsLoadingMore" @trigger="shopsLoadMore" />
      <RouterLink :to="{ path: '/market', query: { v: 'vicini' } }" class="sx-btn m-press"><MapPin :size="22" aria-hidden="true" /> {{ t('market.shops.findNearby') }}</RouterLink>
    </template>

    <!-- G3: Negozi vicini -->
    <template v-else-if="v === 'vicini'">
      <PageHeader :title="t('market.nearby.title')" :subtitle="nearLabel" back />
      <NearbyShops @label="l => nearLabel = l" />
    </template>

    <!-- G13: Su eBay -->
    <template v-else-if="v === 'ebay'">
      <PageHeader :title="t('market.external.title')" :subtitle="t('market.external.sub')" back />
      <label class="fs-inp-ic">
        <Search :size="26" aria-hidden="true" />
        <input :value="ebayFilters.search" type="search" class="fs-inp" :placeholder="t('market.filters.searchPlaceholder')" :aria-label="t('market.filters.searchPlaceholder')" @input="ebayFilters = { ...ebayFilters, search: $event.target.value }" />
      </label>
      <RouterLink :to="{ path: '/market', query: { v: 'scelte', da: 'ebay' } }" class="sx-btn m-press"><SlidersHorizontal :size="24" aria-hidden="true" /> {{ moreLabel }}</RouterLink>
      <div v-if="activeChips.length" class="mk-chips" role="group" :aria-label="t('market.filters.active')">
        <button v-for="f in activeChips" :key="f.key" type="button" class="mk-chip-x" :aria-label="t('market.filters.remove', { what: f.label })" @click="setFilter(f.key, '')">{{ f.label }} <X :size="18" aria-hidden="true" /></button>
      </div>
      <div v-if="ebayInfiniteLoading" class="mk-state" role="status"><div class="m-spinner"></div></div>
      <div v-else-if="loadError" class="mk-state"><p>{{ loadError }}</p><button type="button" class="sx-btn m-press" @click="ebayReload"><RefreshCw :size="22" aria-hidden="true" /> {{ t('common.retry') }}</button></div>
      <div v-else-if="!store.external.length" class="mk-state"><Globe :size="40" aria-hidden="true" /><p>{{ store.externalConfigured ? t('market.external.empty') : t('market.external.notConfigured') }}</p></div>
      <ul v-else class="sx-list" role="list">
        <li v-for="(l, i) in store.external" :key="`e-${i}`"><ExternalListingCard :listing="l" /></li>
      </ul>
      <InfiniteSentinel :active="ebayHasMore" :loading="ebayLoadingMore" @trigger="ebayLoadMore" />
      <!-- Diagnostica eBay, solo per admin. -->
      <p v-if="auth.user?.role === 'admin' && store.externalError" class="sx-note">{{ t('market.external.adminError', { error: store.externalError }) }}</p>
      <button type="button" class="sx-btn m-press" @click="survey.show()"><Star :size="24" aria-hidden="true" /> {{ t('market.external.prefs') }}</button>
    </template>

    <!-- G1: Mercatino -->
    <template v-else>
      <PageHeader :title="t('market.title')" :subtitle="t('market.sub')" />
      <div class="mk-split">
      <!-- Solo sul computer (P3): «Vendi» e tutte le scelte a sinistra, gli annunci a destra -->
      <aside v-if="deskSide" class="mk-side" :aria-label="t('market.find.title')">
        <RouterLink to="/market/new" class="sx-btn mk-btn-main m-press"><Camera :size="24" aria-hidden="true" /> {{ t('market.sell') }}</RouterLink>
        <RouterLink to="/market/mine" class="sx-btn m-press"><Tag :size="24" aria-hidden="true" /> {{ t('market.hub.mine') }}</RouterLink>
        <ListingFilters v-model="filters" v-model:view="view" :categories="store.categories" show-location @reset="resetFilters" />
      </aside>
      <div class="mk-main">
      <nav v-if="deskSide" class="mk-chips mk-tabs" :aria-label="t('market.hub.ebay')">
        <RouterLink :to="{ path: '/market' }">{{ t('market.tabs.listings') }}</RouterLink>
        <RouterLink :to="{ path: '/market', query: { v: 'negozi' } }">{{ t('market.hub.shops') }}</RouterLink>
        <RouterLink :to="{ path: '/market', query: { v: 'vicini' } }">{{ t('market.nearby.title') }}</RouterLink>
        <RouterLink :to="{ path: '/market', query: { v: 'ebay' } }">{{ t('market.hub.ebay') }}</RouterLink>
      </nav>
      <div class="mk-two mk-mob">
        <RouterLink to="/market/new" class="sx-btn mk-btn-main m-press"><Camera :size="24" aria-hidden="true" /> {{ t('market.sell') }}</RouterLink>
        <RouterLink :to="{ path: '/market', query: { v: 'vicini' } }" class="sx-btn m-press"><Store :size="24" aria-hidden="true" /> {{ t('market.nearby.title') }}</RouterLink>
      </div>

      <label class="fs-inp-ic">
        <Search :size="26" aria-hidden="true" />
        <input :value="filters.search" type="search" class="fs-inp" :placeholder="t('market.filters.searchPlaceholder')" :aria-label="t('market.filters.searchPlaceholder')" @input="setFilter('search', $event.target.value)" />
      </label>

      <div class="mk-chips mk-mob" role="group" :aria-label="t('market.filters.allCategories')">
        <button type="button" :aria-pressed="!filters.category" @click="setFilter('category', '')">{{ t('market.filters.all') }}</button>
        <button v-for="c in shownCategories" :key="c" type="button" :aria-pressed="filters.category === c" @click="setFilter('category', filters.category === c ? '' : c)">{{ t(`market.categories.${c}`) }}</button>
      </div>

      <RouterLink :to="{ path: '/market', query: { v: 'scelte' } }" class="sx-btn m-press mk-mob"><SlidersHorizontal :size="24" aria-hidden="true" /> {{ moreLabel }}</RouterLink>

      <div v-if="activeChips.length" class="mk-chips" role="group" :aria-label="t('market.filters.active')">
        <button v-for="f in activeChips" :key="f.key" type="button" class="mk-chip-x" :aria-label="t('market.filters.remove', { what: f.label })" @click="setFilter(f.key, '')">{{ f.label }} <X :size="18" aria-hidden="true" /></button>
      </div>

      <div v-if="listingsInfiniteLoading" class="mk-state" role="status"><div class="m-spinner"></div></div>
      <div v-else-if="loadError" class="mk-state"><p>{{ loadError }}</p><button type="button" class="sx-btn m-press" @click="listingsReload"><RefreshCw :size="22" aria-hidden="true" /> {{ t('common.retry') }}</button></div>
      <div v-else-if="!store.listings.length" class="mk-state">
        <Package :size="40" aria-hidden="true" />
        <p>{{ t('market.empty.text') }}</p>
        <button v-if="hasAnyFilter(filters)" type="button" class="sx-btn m-press" @click="resetFilters"><X :size="22" aria-hidden="true" /> {{ t('market.find.reset') }}</button>
      </div>
      <div v-else class="mk-grid" :class="`mk-${view}`">
        <ListingCard v-for="l in store.listings" :key="l._id" :listing="l" :view="view" />
      </div>
      <InfiniteSentinel :active="listingsHasMore" :loading="listingsLoadingMore" @trigger="listingsLoadMore" />

      <ul class="sx-list mk-mob" role="list">
        <li><RouterLink :to="{ path: '/market', query: { v: 'negozi' } }" class="sx-row m-press">
          <span class="sx-o sx-o-sun" aria-hidden="true"><Store :size="26" /></span>
          <span class="sx-rt"><b>{{ t('market.hub.shops') }}</b><span>{{ t('market.hub.shopsSub') }}</span></span>
          <ChevronRight :size="24" class="sx-chev" aria-hidden="true" />
        </RouterLink></li>
        <li><RouterLink :to="{ path: '/market', query: { v: 'ebay' } }" class="sx-row m-press">
          <span class="sx-o sx-o-sun" aria-hidden="true"><Globe :size="26" /></span>
          <span class="sx-rt"><b>{{ t('market.hub.ebay') }}</b></span>
          <ChevronRight :size="24" class="sx-chev" aria-hidden="true" />
        </RouterLink></li>
        <li><RouterLink to="/market/mine" class="sx-row m-press">
          <span class="sx-o sx-o-sea" aria-hidden="true"><Tag :size="26" /></span>
          <span class="sx-rt"><b>{{ t('market.hub.mine') }}</b><span v-if="mineLoaded">{{ t('market.hub.mineSub', { n: store.mine.length }, store.mine.length) }}</span></span>
          <ChevronRight :size="24" class="sx-chev" aria-hidden="true" />
        </RouterLink></li>
        <li><RouterLink to="/chat" class="sx-row m-press">
          <span class="sx-o" style="background: var(--b-amici)" aria-hidden="true"><MessageSquare :size="26" /></span>
          <span class="sx-rt"><b>{{ t('market.hub.messages') }}</b><span v-if="chat.unreadCount">{{ t('market.hub.messagesNew', { n: chat.unreadCount }, chat.unreadCount) }}</span></span>
          <span v-if="chat.unreadCount" class="mk-badge" aria-hidden="true">{{ chat.unreadCount }}</span>
          <ChevronRight :size="24" class="sx-chev" aria-hidden="true" />
        </RouterLink></li>
      </ul>
      </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import PageHeader from '../components/PageHeader.vue'
import { deskSide } from '../composables/useDeskSide.js'
import { ref, computed, watch, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import { Camera, Store, Search, SlidersHorizontal, X, Check, Package, Globe, Tag, MessageSquare, ChevronRight, MapPin, Star, RefreshCw } from 'lucide-vue-next'
import { useListView } from '../composables/useListView.js'
import { useMarketFilters } from '../composables/useMarketFilters.js'
import { useMarketSurvey } from '../composables/useMarketSurvey.js'
import { useMarketStore } from '../stores/market.js'
import { useChatStore } from '../stores/chat.js'
import { useAuthStore } from '../stores/auth.js'
import { useInfiniteScroll } from '../composables/useInfiniteScroll.js'
import { useDebouncedFn } from '../composables/useDebouncedFn.js'
import ListingCard         from '../components/market/ListingCard.vue'
import ListingFilters      from '../components/market/ListingFilters.vue'
import ExternalListingCard from '../components/market/ExternalListingCard.vue'
import ShopCard            from '../components/market/ShopCard.vue'
import NearbyShops         from '../components/market/NearbyShops.vue'
import InfiniteSentinel    from '../components/InfiniteSentinel.vue'
import { reverseGeocode } from '../utils/places.js'
import { activeFilterKeys, hasAnyFilter, homeCategories, EMPTY_FILTERS } from '../utils/marketFlow.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/market-simple.css'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const { view } = useListView()
const store = useMarketStore()
const chat = useChatStore()
const auth  = useAuthStore()
const survey = useMarketSurvey()
const { filters, ebayFilters, shopSearch } = useMarketFilters()

// Le pagine del mercatino sono la stessa rotta con ?v=: scelte (G10), negozi (G12), vicini (G3), ebay (G13).
const v = computed(() => ['scelte', 'negozi', 'vicini', 'ebay'].includes(route.query.v) ? route.query.v : '')
const fromEbay = computed(() => route.query.da === 'ebay')
const nearLabel = ref('')
const loadError = ref('')
const zip = ref('')
async function safe(fn) { loadError.value = ''; try { await fn() } catch { loadError.value = t('market.loadError') } }

// ── scelte: quelle degli annunci o quelle di eBay (G10 si apre per tutte e due) ──
const curFilters = computed({
  get: () => (fromEbay.value ? ebayFilters.value : filters.value),
  set: val => { if (fromEbay.value) ebayFilters.value = val; else filters.value = val }
})
const shownCategories = computed(() => homeCategories(store.categories, filters.value.category))
const activeChips = computed(() => {
  const f = v.value === 'ebay' ? ebayFilters.value : filters.value
  const label = { condition: t(`market.condition.${f.condition}`), location: f.location, priceMin: t('market.filters.from', { n: f.priceMin }), priceMax: t('market.filters.upTo', { n: f.priceMax }) }
  return activeFilterKeys(f).map(key => ({ key, label: label[key] }))
})
const moreLabel = computed(() => activeChips.value.length ? t('market.moreChoicesN', { n: activeChips.value.length }) : t('market.moreChoices'))
function setFilter(key, value) {
  const target = v.value === 'ebay' ? ebayFilters : filters
  target.value = { ...target.value, [key]: value }
}
function resetFilters() { filters.value = EMPTY_FILTERS(); listingsReload() }
function resetEbay() { ebayFilters.value = { search: '', category: '', condition: '', priceMin: '', priceMax: '' } }
function resetCur() { if (fromEbay.value) resetEbay(); else filters.value = EMPTY_FILTERS() }
function leaveFilters() {
  if (window.history.state?.back) router.back()
  else router.push(fromEbay.value ? { path: '/market', query: { v: 'ebay' } } : '/market')
}

// ── annunci ──
const {
  loading: listingsInfiniteLoading, loadingMore: listingsLoadingMore,
  hasMore: listingsHasMore, reset: listingsReset, loadMore: listingsLoadMore
} = useInfiniteScroll(
  (page, { append }) => store.fetchListings({
    page,
    search:    filters.value.search    || undefined,
    category:  filters.value.category  || undefined,
    condition: filters.value.condition || undefined,
    location:  filters.value.location  || undefined,
    priceMin:  filters.value.priceMin  || undefined,
    priceMax:  filters.value.priceMax  || undefined
  }, { append }),
  computed(() => store.pagination.pages)
)
const listingsReload = () => safe(listingsReset)
const debouncedListings = useDebouncedFn(() => { if (!v.value) listingsReload() }, 320)
watch(filters, debouncedListings, { deep: true })

// ── negozi ──
const { loading: shopsInfiniteLoading, loadingMore: shopsLoadingMore, hasMore: shopsHasMore, reset: shopsReset, loadMore: shopsLoadMore } = useInfiniteScroll(
  (page, { append }) => store.fetchShops({ page, search: shopSearch.value || undefined }, { append }),
  computed(() => store.shopsPagination.pages)
)
const shopsReload = () => safe(shopsReset)
const debouncedShops = useDebouncedFn(() => { if (v.value === 'negozi') shopsReload() }, 320)
watch(shopSearch, debouncedShops)

// ── eBay ──
const { loading: ebayInfiniteLoading, loadingMore: ebayLoadingMore, hasMore: ebayHasMore, reset: ebayReset, loadMore: ebayLoadMore } = useInfiniteScroll(
  (page, { append }) => store.fetchExternal({
    page,
    search:    ebayFilters.value.search    || undefined,
    category:  ebayFilters.value.category  || undefined,
    condition: ebayFilters.value.condition || undefined,
    priceMin:  ebayFilters.value.priceMin  || undefined,
    priceMax:  ebayFilters.value.priceMax  || undefined,
    zip:       zip.value                   || undefined
  }, { append }),
  computed(() => store.externalPagination.pages)
)
const ebayReload = () => safe(ebayReset)
const debouncedEbay = useDebouncedFn(() => { if (v.value === 'ebay') ebayReload() }, 320)
watch(ebayFilters, debouncedEbay, { deep: true })

// Codice postale via geolocalizzazione, solo per stimare meglio le spese di consegna nei risultati eBay: se l'utente
// nega il permesso, la ricerca funziona comunque (solo meno «localizzata»). Si chiede solo aprendo la pagina di eBay.
function detectZip() {
  if (!navigator.geolocation) return
  navigator.geolocation.getCurrentPosition(async (pos) => {
    try {
      const p = await reverseGeocode(pos.coords.latitude, pos.coords.longitude)
      if (p?.postalCode) { zip.value = p.postalCode; if (store.external.length) ebayReload() }
    } catch { /* nessun blocco: la ricerca esterna funziona anche senza zip */ }
  }, () => {}, { timeout: 5000 })
}

const mineLoaded = ref(false)
onMounted(() => {
  if (!store.categories.length) store.fetchCategories().catch(() => {})
  if (v.value === '') {
    listingsReload()
    store.fetchMine().then(() => { mineLoaded.value = true }).catch(() => {})
  } else if (v.value === 'negozi') shopsReload()
  else if (v.value === 'ebay') { ebayReload(); detectZip() }
})
</script>
