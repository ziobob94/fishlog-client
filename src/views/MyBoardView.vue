<template>
  <div class="am am-bar-sm">
    <PageHeader :title="t('amici.me.title')" :subtitle="t('amici.me.sub')" back tone="io" />

    <ProfileHeader :user="auth.user" :own="ownStory" :stats="stats" />

    <div class="am-tabs" role="group" :aria-label="t('amici.me.tabsLabel')">
      <button v-for="tb in TABS" :key="tb.id" type="button" :aria-pressed="tab === tb.id" @click="setTab(tb.id)">{{ t(tb.label) }}</button>
    </div>

    <div v-if="infiniteLoading" class="am-grid" role="status" :aria-label="t('common.loading')">
      <span v-for="n in 6" :key="n" class="skeleton m-skeleton am-sk"></span>
    </div>

    <div v-else-if="loadError" class="sx-card" role="alert">
      <b class="sx-t">{{ t('posts.board.errorTitle') }}</b>
      <p class="sx-p">{{ t('posts.board.errorText') }}</p>
      <button type="button" class="sx-btn" @click="load">{{ t('common.retry') }}</button>
    </div>

    <div v-else-if="!items.length" class="sx-card">
      <p class="sx-p">{{ t(EMPTY[tab]) }}</p>
      <RouterLink v-if="tab === 'posts' || tab === 'events'" :to="`/post/new?type=${tab === 'events' ? 'event' : 'post'}&from=board`" class="sx-btn sx-btn-main">{{ t('amici.me.tellFirst') }}</RouterLink>
    </div>

    <template v-else>
      <PostGrid :items="items" />
      <InfiniteSentinel :active="hasMore" :loading="loadingMore" @trigger="loadMore" />
    </template>

    <p v-if="tab === 'saved'" class="sx-note">{{ t('amici.me.keptHint') }}</p>

    <button type="button" class="sx-btn" @click="menuOpen = true"><Settings :size="20" aria-hidden="true" /> {{ t('amici.me.more') }}</button>
    <ProfileMenu :open="menuOpen" @close="menuOpen = false" />
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Settings } from 'lucide-vue-next'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/amici-simple.css'
import PageHeader from '../components/PageHeader.vue'
import ProfileHeader from '../components/profile/ProfileHeader.vue'
import PostGrid from '../components/profile/PostGrid.vue'
import ProfileMenu from '../components/profile/ProfileMenu.vue'
import InfiniteSentinel from '../components/InfiniteSentinel.vue'
import { usePostStore } from '../stores/posts.js'
import { useSessionStore } from '../stores/sessions.js'
import { useAuthStore } from '../stores/auth.js'
import { useStoryStore } from '../stores/stories.js'
import { useInfiniteScroll } from '../composables/useInfiniteScroll.js'
import api from '../utils/api.js'

const { t } = useI18n()
const posts = usePostStore()
const sessions = useSessionStore()
const auth = useAuthStore()
const stories = useStoryStore()

const TABS = [
  { id: 'posts', label: 'amici.me.tabPosts' },
  { id: 'events', label: 'amici.me.tabEvents' },
  { id: 'sessions', label: 'amici.me.tabDays' },
  { id: 'saved', label: 'amici.me.tabKept' }
]
const EMPTY = { posts: 'amici.me.emptyPosts', events: 'amici.me.emptyEvents', sessions: 'amici.me.emptyDays', saved: 'amici.me.emptyKept' }
const tab = ref('posts')
const menuOpen = ref(false)
const loadError = ref(false)
const stats = ref({ sessionsCount: 0, catchesCount: 0, friendsCount: 0 })
const ownStory = computed(() => stories.groups.find(g => g.own) || null)

const pagesRef = computed(() => (tab.value === 'sessions' ? sessions.pagination?.pages : posts.pagination?.pages))
const { loading: infiniteLoading, loadingMore, hasMore, reset, loadMore } = useInfiniteScroll((page, { append }) => {
  if (tab.value === 'sessions') return sessions.fetchSessions({ page, mine: 'true' }, { append })
  if (tab.value === 'saved') return posts.fetchPosts({ scope: 'saved', page }, { append })
  return posts.fetchPosts({ author: auth.user?._id, page }, { append })
}, pagesRef)

const isVideo = m => (m?.mimetype || '').startsWith('video/')
const items = computed(() => {
  if (tab.value === 'sessions') {
    return sessions.sessions.map(s => ({
      id: s._id, to: `/session/${s._id}`, url: s.media?.[0]?.url, isVideo: isVideo(s.media?.[0]), multi: (s.media?.length || 0) > 1,
      session: true, date: s.date, place: s.title || s.location?.name || t('session.untitled'), text: s.title || s.location?.name || t('session.untitled'), label: s.title || s.location?.name || t('session.untitled')
    }))
  }
  const list = tab.value === 'events' ? posts.feed.filter(p => p.type === 'event') : tab.value === 'posts' ? posts.feed.filter(p => p.type !== 'event') : posts.feed
  return list.map(p => ({
    id: p._id, to: `/post/${p._id}`, url: p.media?.[0]?.url, isVideo: isVideo(p.media?.[0]), multi: (p.media?.length || 0) > 1,
    text: p.title || p.body, label: p.title || p.body
  }))
})

async function load() {
  loadError.value = false
  posts.error = null; sessions.error = null
  try { await reset() } catch { loadError.value = true }
  if ((tab.value === 'sessions' ? sessions.error : posts.error) && !items.value.length) loadError.value = true
}
function setTab(id) { tab.value = id; load() }

onMounted(async () => {
  load()
  stories.fetchRail()
  posts.markSeen('board')
  try { stats.value = (await api.get('/users/me/stats')).data } catch { /* conteggi accessori */ }
})
</script>

<style scoped>
.am-sk { aspect-ratio: 1; border-radius: 22px; }
</style>
