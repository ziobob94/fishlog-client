<template>
  <!-- Cerca tra i racconti (F13) -->
  <div v-if="showFilters" class="am am-bar am-over">
    <PageHeader :title="t('amici.search.title')" back tone="amici" />
    <div class="am">
      <div>
        <label for="f-author" class="fs-lab">{{ t('amici.search.who') }}</label>
        <span v-if="!selectedAuthor" class="fs-inp-ic">
          <Search :size="22" aria-hidden="true" />
          <input id="f-author" v-model="authorQuery" type="text" class="fs-inp" :placeholder="t('amici.search.whoPlaceholder')" autocomplete="off" @input="onAuthorSearch" />
        </span>
        <p v-else class="am-chip-x">{{ selectedAuthor.displayName || selectedAuthor.email }} <button type="button" @click="clearAuthor"><X :size="18" aria-hidden="true" /> {{ t('amici.search.remove') }}</button></p>
        <ul v-if="userResults.length" class="am-people" style="margin-top:10px">
          <li v-for="u in userResults" :key="u._id"><button type="button" class="am-pick" @click="pickAuthor(u)"><UserAvatar :user="u" :size="48" plain /><span class="am-pt"><b>{{ u.displayName || u.email }}</b></span></button></li>
        </ul>
      </div>

      <div>
        <label for="f-tag" class="fs-lab">{{ t('amici.search.word') }}</label>
        <span class="fs-inp-ic">
          <Tag :size="22" aria-hidden="true" />
          <input id="f-tag" v-model="tagText" type="text" class="fs-inp" :placeholder="t('amici.search.wordPlaceholder')" autocomplete="off" autocapitalize="none" @change="applyTag" @keydown.enter.prevent="applyTag" />
        </span>
        <p class="fs-hint">{{ t('amici.search.wordHint') }}</p>
      </div>

      <div>
        <span class="fs-lab" id="f-vis">{{ t('amici.search.visibility') }}</span>
        <div class="fs-chips" role="group" aria-labelledby="f-vis">
          <button v-for="v in VIS" :key="v.id" type="button" :aria-pressed="filters.visibility === v.id" @click="setVisibility(v.id)">{{ t(v.label) }}</button>
        </div>
      </div>

      <div class="am-datepair">
        <div>
          <label for="f-from" class="fs-lab">{{ t('amici.search.from') }}</label>
          <input id="f-from" v-model="filters.dateFrom" type="date" class="fs-inp" :title="t('posts.filters.dateFrom')" @change="reload" />
        </div>
        <div>
          <label for="f-to" class="fs-lab">{{ t('amici.search.to') }}</label>
          <input id="f-to" v-model="filters.dateTo" type="date" class="fs-inp" :title="t('posts.filters.dateTo')" @change="reload" />
        </div>
      </div>

      <template v-if="tab === 'event'">
        <h2 class="am-h">{{ t('amici.search.together') }}</h2>
        <div class="am-two">
          <button type="button" class="sx-btn" :disabled="locating" :aria-pressed="!!filters.near" @click="useMyLocation"><MapPin :size="20" aria-hidden="true" /> {{ t('amici.search.nearMe') }}</button>
          <button type="button" class="sx-btn" :aria-expanded="showLocationPicker" @click="showLocationPicker = !showLocationPicker"><Globe :size="20" aria-hidden="true" /> {{ t('amici.search.onMap') }}</button>
        </div>
        <div v-if="showLocationPicker" class="location-picker-wrap">
          <p class="fs-hint">{{ t('posts.filters.pickOnMapHint') }}</p>
          <LocationPicker :lat="pickerLat" :lng="pickerLng" :name="pickerName" :name-placeholder="t('posts.filters.searchLocationPlaceholder')" @update:lat="onPickLat" @update:lng="onPickLng" @update:name="v => pickerName = v" />
        </div>
        <p v-if="filters.near" class="am-chip-x">{{ t('posts.filters.locationSet') }} <button type="button" @click="clearLocation"><X :size="18" aria-hidden="true" /> {{ t('amici.search.remove') }}</button></p>
        <div v-if="filters.near" class="am-stepper" role="group" :aria-label="t('amici.search.upTo')">
          <b>{{ t('amici.search.upTo') }}</b>
          <div class="fs-mrow">
            <button type="button" class="fs-pm" :aria-label="t('amici.search.less')" :disabled="radiusIdx <= 0" @click="stepRadius(-1)"><Minus :size="30" aria-hidden="true" /></button>
            <span class="fs-val"><b class="num-big" style="font-size:46px;line-height:1">{{ filters.radiusKm }}</b><span>km</span></span>
            <button type="button" class="fs-pm" :aria-label="t('amici.search.more')" :disabled="radiusIdx >= RADII.length - 1" @click="stepRadius(1)"><Plus :size="30" aria-hidden="true" /></button>
          </div>
        </div>
        <div>
          <span class="fs-lab" id="f-sort">{{ t('amici.search.first') }}</span>
          <div class="fs-chips" role="group" aria-labelledby="f-sort">
            <button type="button" :aria-pressed="filters.sort === 'date'" @click="setSort('date')">{{ t('amici.search.soonest') }}</button>
            <button type="button" :aria-pressed="filters.sort === 'proximity'" :disabled="!filters.near" @click="setSort('proximity')">{{ t('amici.search.closest') }}</button>
          </div>
        </div>
      </template>

      <button type="button" class="sx-btn" @click="resetFilters"><X :size="20" aria-hidden="true" /> {{ t('amici.search.clearAll') }}</button>
    </div>
    <div class="fs-bar"><div class="fs-bar-in">
      <button type="button" class="sx-btn sx-btn-main" @click="router.back()"><Check :size="24" aria-hidden="true" /> {{ t('amici.search.show') }}</button>
    </div></div>
  </div>

  <!-- Amici (F1) -->
  <div v-else class="feed-page">
    <PageHeader :title="t('amici.feed.title')" :subtitle="t('amici.feed.sub')" tone="amici" />

    <div class="feed-scroll-am" data-scroll>
    <PullToRefresh :refreshing="refreshing" @refresh="doRefresh">
    <div class="am">
      <StoriesRail />

      <RouterLink :to="composeTo" class="sx-btn sx-btn-main"><Pencil :size="24" aria-hidden="true" /> {{ t('amici.feed.tell') }}</RouterLink>

      <div class="am-tiles3">
        <RouterLink to="/chat" class="am-tile3"><span class="sx-o sx-o-sea" aria-hidden="true"><MessageSquare :size="24" /></span><span class="am-lbl">{{ t('amici.feed.messages') }}</span><span v-if="chat.unreadCount" class="am-count" :aria-label="t('amici.chat.unread', { n: chat.unreadCount }, chat.unreadCount)">{{ chat.unreadCount }}</span></RouterLink>
        <RouterLink to="/friends" class="am-tile3"><span class="sx-o" aria-hidden="true" style="background:var(--b-amici)"><Users :size="24" /></span><span class="am-lbl">{{ t('amici.feed.friends') }}</span></RouterLink>
        <RouterLink to="/groups" class="am-tile3"><span class="sx-o" aria-hidden="true" style="background:var(--b-gare)"><Flag :size="24" /></span><span class="am-lbl">{{ t('amici.feed.groups') }}</span></RouterLink>
      </div>

      <div class="am-tabs" role="group" :aria-label="t('amici.feed.title')">
        <button v-for="tb in TABS" :key="tb.id" type="button" :aria-pressed="tab === tb.id" @click="setTab(tb.id)">{{ t(tb.label) }}</button>
      </div>

      <button type="button" class="sx-btn" @click="openFilters"><SlidersHorizontal :size="20" aria-hidden="true" /> {{ t('amici.feed.search') }}</button>

      <p v-if="activeTag" class="am-chip-x">#{{ activeTag }} <button type="button" :aria-label="t('posts.filters.clearHashtag')" @click="clearTag"><X :size="18" aria-hidden="true" /> {{ t('amici.search.remove') }}</button></p>

      <div v-if="infiniteLoading" class="state-center"><div class="m-spinner"></div></div>

      <div v-else-if="!store.feed.length" class="am-empty">
        <Newspaper :size="44" aria-hidden="true" />
        <h3>{{ t('posts.feed.empty.title') }}</h3>
        <p>{{ t('posts.feed.empty.text') }}</p>
      </div>

      <template v-else>
        <PostCard
          v-for="p in store.feed"
          :key="p._id"
          :post="p"
          @delete="onDelete"
          @close-event="onCloseEvent"
          @like="onLike"
          @save="po => store.toggleSave(po._id)"
        />
        <InfiniteSentinel :active="hasMore" :loading="loadingMore" @trigger="loadMore" />
      </template>
    </div>
    </PullToRefresh>
    </div>
  </div>
</template>

<script setup>
import { useNoBottomNav } from '../composables/useNoBottomNav.js'
  import { computed, onMounted, onBeforeUnmount, reactive, ref, watch } from 'vue'
  import { useI18n } from 'vue-i18n'
  import { useRoute, useRouter } from 'vue-router'
  import { Newspaper, MapPin, Globe, X, Check, Search, Tag, Plus, Minus, Pencil, MessageSquare, Users, Flag, SlidersHorizontal } from 'lucide-vue-next'
  import { RouterLink } from 'vue-router'
  import PageHeader from '../components/PageHeader.vue'
  import UserAvatar from '../components/UserAvatar.vue'
  import '../assets/weather-simple.css'
  import '../assets/fishing-simple.css'
  import '../assets/amici-simple.css'
  import { toInitials } from '../utils/initials.js'
  import { normalizeTag } from '../utils/hashtags.js'
  import { usePostStore } from '../stores/posts.js'
  import { useStoryStore } from '../stores/stories.js'
  import { useChatStore } from '../stores/chat.js'
  import { useAuthStore } from '../stores/auth.js'
  import { useUserStore } from '../stores/users.js'
  import { useInfiniteScroll } from '../composables/useInfiniteScroll.js'
  import PullToRefresh from '../components/motion/PullToRefresh.vue'
  import StoriesRail from '../components/StoriesRail.vue'
  import PostCard from '../components/post/PostCard.vue'
  import LocationPicker from '../components/form/LocationPicker.vue'
  import InfiniteSentinel from '../components/InfiniteSentinel.vue'

  const { t } = useI18n()
  const route = useRoute()
  const router = useRouter()
  const store = usePostStore()
  const chat = useChatStore()
  const auth = useAuthStore()
  const userStore = useUserStore()

  const TABS = [
    { id: 'post', label: 'amici.feed.tabs.forYou' },
    { id: 'friends', label: 'amici.feed.tabs.friends' },
    { id: 'groups', label: 'amici.feed.tabs.groups' },
    { id: 'event', label: 'amici.feed.tabs.event' },
    { id: 'saved', label: 'amici.feed.tabs.saved' }
  ]
  const tab = ref('post')
  // Cerca tra i racconti è una schermata sua: sta nell'indirizzo (/feed?cerca=1), così «Indietro» la chiude.
  const showFilters = computed(() => route.query.cerca === '1')
  const VIS = [
    { id: '', label: 'amici.search.visAll' },
    { id: 'public', label: 'amici.search.visPublic' },
    { id: 'group', label: 'amici.search.visGroup' },
    { id: 'private', label: 'amici.search.visPrivate' }
  ]
  const RADII = [1, 5, 10, 15, 20, 25, 30, 50, 75, 100, 150, 200]
  const radiusIdx = computed(() => { const i = RADII.findIndex(r => r >= filters.radiusKm); return i < 0 ? RADII.length - 1 : i })
  function stepRadius(d) { filters.radiusKm = RADII[Math.min(RADII.length - 1, Math.max(0, radiusIdx.value + d))]; reload() }
  function setVisibility(v) { filters.visibility = v; reload() }
  function setSort(v) { filters.sort = v; reload() }
  function openFilters() { router.push({ path: '/feed', query: { ...route.query, cerca: '1' } }) }
  const tagText = ref('')
  function applyTag() {
    const n = normalizeTag(tagText.value)
    router.replace({ path: '/feed', query: { ...route.query, tag: n || undefined } })
  }
  const composeTo = computed(() => ({ path: '/post/new', query: tab.value === 'event' ? { type: 'event' } : {} }))
  const filters = reactive({
    visibility: '',
    dateFrom: '',
    dateTo: '',
    author: '',
    near: '',
    radiusKm: 25,
    sort: 'date'
  })

  // Filtro per hashtag: vive nell'URL (/feed?tag=spigola), così il link dal testo
  // di un post/commento, il tasto indietro e la condivisione funzionano da soli.
  const activeTag = computed(() => normalizeTag(Array.isArray(route.query.tag) ? route.query.tag[0] : route.query.tag))
  function clearTag() { tagText.value = ''; const q = { ...route.query }; delete q.tag; router.replace({ path: '/feed', query: q }) }
  watch(activeTag, (next, prev) => { tagText.value = next ? `#${next}` : ''; if (next !== prev) reload() })
  tagText.value = activeTag.value ? `#${activeTag.value}` : ''

  const authorQuery = ref('')
  const selectedAuthor = ref(null)
  const userResults = ref([])
  const locating = ref(false)
  let authorSearchTimer = null

  const showLocationPicker = ref(false)
  const pickerLat = ref(null)
  const pickerLng = ref(null)
  const pickerName = ref('')
  let pickCommitTimer = null

  watch(() => filters.near, (value) => {
    if (!value) { pickerLat.value = null; pickerLng.value = null; pickerName.value = ''; return }
    const [lat, lng] = value.split(',').map(Number)
    pickerLat.value = lat
    pickerLng.value = lng
  })

  function schedulePickCommit() {
    clearTimeout(pickCommitTimer)
    pickCommitTimer = setTimeout(() => {
      if (pickerLat.value != null && pickerLng.value != null) {
        filters.near = `${pickerLat.value},${pickerLng.value}`
        reload()
      }
    }, 0)
  }
  function onPickLat(v) { pickerLat.value = v; schedulePickCommit() }
  function onPickLng(v) { pickerLng.value = v; schedulePickCommit() }

  function clearLocation() {
    filters.near = ''
    showLocationPicker.value = false
    reload()
  }

  function buildParams() {
    const params = {}
    if (tab.value === 'post' || tab.value === 'event') params.type = tab.value
    else params.scope = tab.value
    if (filters.visibility) params.visibility = filters.visibility
    if (filters.dateFrom) params.dateFrom = filters.dateFrom
    if (filters.dateTo) params.dateTo = filters.dateTo
    if (filters.author) params.author = filters.author
    if (activeTag.value) params.tag = activeTag.value
    if (tab.value === 'event') {
      if (filters.near) params.near = filters.near
      if (filters.near && filters.radiusKm) params.radiusKm = filters.radiusKm
      params.sort = filters.sort
    }
    return params
  }

  const pagesRef = computed(() => store.pagination.pages)
  const { loading: infiniteLoading, loadingMore, hasMore, reset, loadMore } = useInfiniteScroll(
    (page, { append }) => store.fetchPosts({ ...buildParams(), page }, { append }),
    pagesRef
  )

  function reload() { return reset() }
  const stories = useStoryStore()
  const refreshing = ref(false)
  async function doRefresh() { refreshing.value = true; try { await Promise.all([reload(), stories.fetchRail()]) } finally { refreshing.value = false } }

  const initials = computed(() => toInitials(auth.user?.displayName || auth.user?.email || '?'))

  function setTab(value) {
    tab.value = value
    if (value !== 'event') {
      filters.near = ''
      filters.radiusKm = 25
      filters.sort = 'date'
      showLocationPicker.value = false
    }
    reload()
  }

  function onAuthorSearch() {
    clearTimeout(authorSearchTimer)
    authorSearchTimer = setTimeout(async () => {
      userResults.value = await userStore.searchUsers(authorQuery.value)
    }, 300)
  }

  function pickAuthor(u) {
    selectedAuthor.value = u
    filters.author = u._id
    authorQuery.value = ''
    userResults.value = []
    reload()
  }

  function clearAuthor() {
    selectedAuthor.value = null
    filters.author = ''
    reload()
  }

  function useMyLocation() {
    if (!navigator.geolocation) return
    locating.value = true
    navigator.geolocation.getCurrentPosition(
      pos => {
        const lat = parseFloat(pos.coords.latitude.toFixed(6))
        const lng = parseFloat(pos.coords.longitude.toFixed(6))
        filters.near = `${lat},${lng}`
        locating.value = false
        reload()
      },
      err => { locating.value = false; console.warn('GPS error', err) },
      { timeout: 10000, enableHighAccuracy: true }
    )
  }

  function resetFilters() {
    filters.visibility = ''
    filters.dateFrom = ''
    filters.dateTo = ''
    filters.author = ''
    filters.near = ''
    filters.radiusKm = 25
    filters.sort = 'date'
    selectedAuthor.value = null
    authorQuery.value = ''
    userResults.value = []
    showLocationPicker.value = false
    reload()
  }

  onMounted(() => {
    reload()
    store.markSeen('feed')
  })

  // Il tasto + della topbar, quando si è già su questa pagina, apre il form
  // tramite un cambio di query invece che con un evento diretto.
  watch(() => route.query.compose, (value) => {
    if (!value) return
    openCompose(true)
  }, { immediate: true })

  // La creazione del post sta in una pagina dedicata.
  function openCompose(replace = false) {
    const to = composeTo.value
    return replace === true ? router.replace(to) : router.push(to)
  }
  async function onDelete(post) { await store.deletePost(post._id) }
  async function onCloseEvent(post) { await store.setEventStatus(post._id, 'closed') }
  async function onLike(post) { await store.toggleLike(post._id, auth.user?._id) }

useNoBottomNav(() => showFilters.value)
</script>
<style scoped>
  .feed-page { display: flex; flex-direction: column; min-height: 0; padding-top: 0; flex: 1; }
</style>
