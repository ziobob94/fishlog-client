<template>
  <div class="am am-bar-sm">
    <PageHeader :title="user?.displayName || t('nav.profile')" :subtitle="user ? subtitle : ''" back tone="amici" />

    <div v-if="loading" class="state-center"><div class="m-spinner"></div></div>
    <p v-else-if="!user" class="sx-card sx-p">{{ t('friends.profile.notFound') }}</p>

    <template v-else>
      <div class="am-who">
        <UserAvatar :user="user" :size="116" plain />
        <ul v-if="user.stats" class="am-nums">
          <li><b>{{ user.stats.sessionsCount }}</b> {{ t('amici.profile.days', { n: user.stats.sessionsCount }, user.stats.sessionsCount) }}</li>
          <li><b>{{ user.stats.catchesCount }}</b> {{ t('amici.profile.fish', { n: user.stats.catchesCount }, user.stats.catchesCount) }}</li>
        </ul>
      </div>

      <RouterLink v-if="status === 'friends'" :to="`/chat/${route.params.id}`" class="sx-btn sx-btn-main"><MessageSquare :size="24" aria-hidden="true" /> {{ t('amici.profile.writeTo', { name: firstName }) }}</RouterLink>
      <button v-else-if="status === 'none'" type="button" class="sx-btn sx-btn-main" :disabled="acting" @click="onSend"><UserPlus :size="24" aria-hidden="true" /> {{ t('amici.profile.letsBeFriends') }}</button>
      <template v-else-if="status === 'sent'">
        <p class="sx-card sx-p"><b>{{ t('amici.profile.askSent') }}</b> {{ t('amici.friends.waiting') }}</p>
        <button type="button" class="sx-btn" :disabled="acting" @click="onCancel">{{ t('amici.profile.cancelAsk') }}</button>
      </template>
      <template v-else-if="status === 'received'">
        <p class="sx-card sx-p"><b>{{ user.displayName }}</b> {{ t('amici.friends.wantsToBe') }}</p>
        <div class="fs-bar-two">
          <button type="button" class="sx-btn sx-btn-main" :disabled="acting" @click="onAccept"><Check :size="22" aria-hidden="true" /> {{ t('amici.profile.accept') }}</button>
          <button type="button" class="sx-btn" :disabled="acting" @click="onCancel">{{ t('amici.friends.noThanks') }}</button>
        </div>
      </template>

      <ul class="sx-list">
        <li>
          <RouterLink :to="{ path: '/sessions', query: { user: String(route.params.id) } }" class="sx-row">
            <span class="sx-o sx-o-sea" aria-hidden="true"><CalendarDays :size="24" /></span>
            <span class="sx-rt"><b>{{ t('amici.profile.hisDays', { name: '' }).trim() }}</b><span>{{ t('amici.profile.daysSub') }}</span></span>
            <ChevronRight class="sx-chev" :size="24" aria-hidden="true" />
          </RouterLink>
        </li>
        <li>
          <RouterLink :to="`/utenti/${route.params.id}/catture`" class="sx-row">
            <span class="sx-o sx-o-sun" aria-hidden="true"><Trophy :size="24" /></span>
            <span class="sx-rt"><b>{{ t('amici.profile.hisFish') }}</b><span>{{ user.stats?.topSpecies?.[0]?.species || t('amici.profile.fishSub') }}</span></span>
            <ChevronRight class="sx-chev" :size="24" aria-hidden="true" />
          </RouterLink>
        </li>
        <li v-if="commonGroups.length">
          <RouterLink :to="`/groups?gruppo=${commonGroups[0]._id}`" class="sx-row">
            <span class="sx-o" aria-hidden="true"><Users :size="24" /></span>
            <span class="sx-rt"><b>{{ commonGroups.length > 1 ? t('amici.profile.groupsTogether', { n: commonGroups.length }) : t('amici.profile.groupTogether') }}</b><span>{{ commonGroups.map(g => g.name).join(', ') }}</span></span>
            <ChevronRight class="sx-chev" :size="24" aria-hidden="true" />
          </RouterLink>
        </li>
      </ul>

      <p v-if="status !== 'friends'" class="sx-tip"><Info :size="22" aria-hidden="true" /> {{ t('amici.profile.hint') }}</p>

      <h2 class="am-h">{{ t('amici.profile.hisPosts') }}</h2>
      <p v-if="!posts.feed.length" class="sx-card sx-p">{{ t('friends.profile.noPosts') }}</p>
      <div v-else class="am">
        <PostCard
          v-for="p in posts.feed" :key="p._id" :post="p"
          @delete="po => posts.deletePost(po._id)"
          @like="po => posts.toggleLike(po._id, auth.user?._id)"
          @save="po => posts.toggleSave(po._id)"
          @close-event="po => posts.setEventStatus(po._id, 'closed')"
        />
      </div>

      <button v-if="status === 'friends'" type="button" class="fs-link" :disabled="acting" @click="onRemove"><UserX :size="20" aria-hidden="true" /> {{ t('amici.profile.removeFriend') }}</button>
    </template>
  </div>
</template>

<script setup>
import { confirmDialog } from '../composables/useConfirm.js'
import UserAvatar from '../components/UserAvatar.vue'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/amici-simple.css'
import PageHeader from '../components/PageHeader.vue'
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { CalendarDays, Trophy, Users, MessageSquare, UserPlus, Check, UserX, ChevronRight, Info } from 'lucide-vue-next'
import { useUserStore } from '../stores/users.js'
import { useFriendStore } from '../stores/friends.js'
import { usePostStore } from '../stores/posts.js'
import { useAuthStore } from '../stores/auth.js'
import PostCard from '../components/post/PostCard.vue'

const { t } = useI18n()
const route = useRoute()
const userStore   = useUserStore()
const friendStore = useFriendStore()
const posts       = usePostStore()
const auth        = useAuthStore()
const router      = useRouter()

const user         = ref(null)
const loading      = ref(true)
const status       = ref('none')
const requestId    = ref(null)
const commonGroups = ref([])
const acting       = ref(false)

const memberSince = computed(() => user.value?.createdAt ? new Date(user.value.createdAt).toLocaleDateString('it-IT', { month: 'long', year: 'numeric' }) : '')
const subtitle = computed(() => [user.value?.location?.name, memberSince.value && t('amici.profile.since', { date: memberSince.value })].filter(Boolean).join(', '))
const firstName = computed(() => (user.value?.displayName || user.value?.email || '').split(' ')[0])

async function load() {
  const id = route.params.id
  // Il proprio profilo è la bacheca: niente azioni di amicizia verso se stessi.
  if (auth.user?._id && String(id) === String(auth.user._id)) { router.replace('/board'); return }
  loading.value = true
  const [u, st, groups] = await Promise.all([
    userStore.fetchUser(id),
    friendStore.fetchStatus(id),
    friendStore.fetchCommonGroups(id),
    posts.fetchPosts({ author: id })
  ])
  user.value = u
  status.value = st.status
  requestId.value = st.requestId || null
  commonGroups.value = groups
  loading.value = false
}

onMounted(load)

async function onSend() {
  acting.value = true
  const ok = await friendStore.sendRequest(route.params.id)
  if (ok) status.value = 'sent'
  acting.value = false
}

async function onCancel() {
  if (!requestId.value) return
  acting.value = true
  await friendStore.declineRequest(requestId.value)
  status.value = 'none'
  requestId.value = null
  acting.value = false
}

async function onAccept() {
  if (!requestId.value) return
  acting.value = true
  await friendStore.acceptRequest(requestId.value)
  status.value = 'friends'
  acting.value = false
}

async function onRemove() {
  if (!(await confirmDialog(t('friends.actions.confirmRemove', { name: user.value?.displayName || user.value?.email })))) return
  acting.value = true
  await friendStore.removeFriend(route.params.id)
  status.value = 'none'
  acting.value = false
}
</script>

<style scoped>
.am-who { display: flex; align-items: center; gap: 20px; }
.am-nums { list-style: none; margin: 0; padding: 0; display: grid; gap: 6px; font-size: 1.2rem; }
.am-nums b { font-family: var(--font-display); font-size: 1.9rem; font-weight: 800; }
</style>
