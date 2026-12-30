<template>
  <div :class="route.params.userId ? 'chat-page' : 'am'">
    <!-- Lista conversazioni (F7) -->
    <template v-if="!route.params.userId">
      <PageHeader :title="t('amici.chat.title')" back="/feed" tone="amici" />
      <label class="am-search">
        <Search :size="22" aria-hidden="true" />
        <input v-model="query" type="text" class="fs-inp" :aria-label="t('amici.chat.searchPlaceholder')" :placeholder="t('amici.chat.searchPlaceholder')" autocomplete="off" @input="onSearch" />
      </label>

      <!-- Ricerca attiva: amici già in chat (aprono il thread) e persone nuove (richiesta di amicizia). -->
      <ul v-if="query.trim().length >= 2" class="am-people" :aria-label="t('amici.chat.searchPlaceholder')">
        <template v-for="u in userStore.results" :key="u._id">
          <AmPerson v-if="statusFor(u._id) === 'friends'" :user="u">
            <button type="button" class="am-pill am-pill-sea" @click="goToThread(u._id)"><MessageCircle :size="20" aria-hidden="true" /> {{ t('chat.search.openChat') }}</button>
          </AmPerson>
          <AmPerson v-else :user="u" :to="`/users/${u._id}`">
            <button v-if="!statusFor(u._id)" type="button" class="am-pill" :disabled="requestStatus[u._id] === 'sending'" @click="sendRequest(u)">{{ t('amici.friends.addThem') }}</button>
            <span v-else class="am-badge am-badge-sea">{{ t(`friends.status.${statusFor(u._id)}`) }}</span>
          </AmPerson>
        </template>
        <li v-if="!userStore.loading && !userStore.results.length" class="sx-p" style="padding:16px">{{ t('chat.search.noResults') }}</li>
      </ul>

      <template v-else>
        <div v-if="chatStore.conversations.length" class="fs-chips" role="group" :aria-label="t('amici.chat.title')">
          <button type="button" :aria-pressed="filterMode === 'all'" @click="filterMode = 'all'">{{ t('amici.chat.filterAll') }}</button>
          <button type="button" :aria-pressed="filterMode === 'unread'" @click="filterMode = 'unread'">{{ t('chat.filters.unread') }}<span v-if="unreadConversationsCount">&nbsp;({{ unreadConversationsCount }})</span></button>
          <button type="button" :aria-pressed="filterMode === 'favorites'" @click="filterMode = 'favorites'">{{ t('chat.filters.favorites') }}<span v-if="favoriteConversationsCount">&nbsp;({{ favoriteConversationsCount }})</span></button>
          <button type="button" :aria-pressed="filterMode === 'groups'" @click="filterMode = 'groups'">{{ t('chat.filters.groups') }}<span v-if="groupConversationsCount">&nbsp;({{ groupConversationsCount }})</span></button>
        </div>

        <div v-if="chatStore.loading" class="state-center"><div class="m-spinner"></div></div>
        <p v-else-if="!chatStore.conversations.length" class="sx-card sx-p"><MessageCircle :size="32" aria-hidden="true" /> {{ t('amici.chat.empty') }}</p>
        <p v-else-if="!visibleConversations.length" class="sx-card sx-p">{{ t(emptyFilterKey) }}</p>

        <ul v-else class="am-people">
          <li v-for="c in visibleConversations" :key="c._id">
            <button type="button" class="am-chatrow" @click="goToConversation(c)">
              <UserAvatar :user="rowUser(c)" :size="56" plain />
              <span class="am-pt">
                <b>{{ c.type === 'group' ? c.name : (c.user?.displayName || c.user?.email) }}<Star v-if="c.favorite" :size="16" fill="currentColor" class="am-star" :aria-label="t('chat.favorite')" /></b>
                <span class="am-prev" :class="{ un: c.unreadCount }"><component :is="previewIcon(c)" v-if="previewIcon(c)" :size="16" aria-hidden="true" /> {{ previewText(c) }}</span>
              </span>
              <span class="am-chatmeta" :class="{ un: c.unreadCount }">
                <span>{{ formatRelativeTime(c.lastMessageAt) }}</span>
                <span v-if="c.unreadCount" class="am-count" :aria-label="t('amici.chat.unread', { n: c.unreadCount }, c.unreadCount)">{{ c.unreadCount }}</span>
              </span>
            </button>
          </li>
        </ul>

        <RouterLink to="/friends" class="sx-btn sx-btn-main"><Pencil :size="22" aria-hidden="true" /> {{ t('amici.chat.writeToSomeone') }}</RouterLink>
        <RouterLink to="/chat/group/new" class="sx-btn"><Users :size="22" aria-hidden="true" /> {{ t('amici.chat.newGroup') }}</RouterLink>
      </template>
    </template>

    <!-- Thread con un amico (F8) -->
    <template v-else>
      <PageHeader :title="friend ? (friend.displayName || friend.email) : '…'" back="/chat" tone="amici" />
      <div class="chat-body">
        <button v-if="currentConversation" type="button" class="sx-btn" :aria-pressed="!!currentConversation.favorite" @click="toggleFavorite(currentConversation)">
          <Star :size="20" :fill="currentConversation.favorite ? 'currentColor' : 'none'" aria-hidden="true" /> {{ t(currentConversation.favorite ? 'amici.chat.unfav' : 'amici.chat.fav') }}
        </button>
        <div v-if="threadError" class="error-banner"><AlertTriangle :size="16" /> {{ threadError }}</div>
        <div v-else-if="!conversationId" class="state-center"><div class="m-spinner"></div></div>
        <ChatThread v-else :conversation-id="conversationId" :partner="friend?.displayName || ''" />
      </div>
    </template>
  </div>
</template>

<script setup>
import { toInitials } from '../utils/initials.js'
  import { ref, reactive, computed, watch, onMounted, onBeforeUnmount } from 'vue'
  import { useRoute, useRouter, RouterLink } from 'vue-router'
  import { useI18n } from 'vue-i18n'
  import { MessageCircle, AlertTriangle, Pencil, Users, Search, Star, Image, Video, Mic, MapPin, Paperclip } from 'lucide-vue-next'
  import { useChatStore } from '../stores/chat.js'
  import { useFriendStore } from '../stores/friends.js'
  import { useUserStore } from '../stores/users.js'
  import { useAuthStore } from '../stores/auth.js'
  import { useDebouncedFn } from '../composables/useDebouncedFn.js'
  import { useToast } from '../composables/useToast.js'
  import PageHeader from '../components/PageHeader.vue'
  import ChatThread from '../components/chat/ChatThread.vue'
  import AmPerson from '../components/amici/AmPerson.vue'
  import UserAvatar from '../components/UserAvatar.vue'
  import '../assets/weather-simple.css'
  import '../assets/fishing-simple.css'
  import '../assets/amici-simple.css'

  const { t } = useI18n()
  const route = useRoute()
  const router = useRouter()
  const chatStore = useChatStore()
  const friendStore = useFriendStore()
  const userStore = useUserStore()
  const auth = useAuthStore()
  const { toast } = useToast()

  const threadError = ref('')
  const conversationId = ref(null)

  // filtri "Tutte / Da leggere / Preferiti / Gruppi" sopra la lista conversazioni
  const filterMode = ref('all')
  const unreadConversationsCount = computed(() => chatStore.conversations.filter(c => c.unreadCount).length)
  const favoriteConversationsCount = computed(() => chatStore.conversations.filter(c => c.favorite).length)
  const groupConversationsCount = computed(() => chatStore.conversations.filter(c => c.type === 'group').length)
  const visibleConversations = computed(() => {
    if (filterMode.value === 'unread') return chatStore.conversations.filter(c => c.unreadCount)
    if (filterMode.value === 'favorites') return chatStore.conversations.filter(c => c.favorite)
    if (filterMode.value === 'groups') return chatStore.conversations.filter(c => c.type === 'group')
    return chatStore.conversations
  })
  const emptyFilterKey = computed(() => {
    if (filterMode.value === 'favorites') return 'chat.filters.noneFavorites'
    if (filterMode.value === 'groups') return 'chat.filters.noneGroups'
    return 'chat.filters.noneUnread'
  })

  function formatRelativeTime(date) {
    if (!date) return ''
    const d = new Date(date)
    const startOfDay = (x) => new Date(x.getFullYear(), x.getMonth(), x.getDate())
    const diffDays = Math.round((startOfDay(new Date()) - startOfDay(d)) / 86400000)

    if (diffDays === 0) return d.toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit' })
    if (diffDays === 1) return t('chat.yesterday')
    if (diffDays < 7) return d.toLocaleDateString('it-IT', { weekday: 'short' })
    return d.toLocaleDateString('it-IT', { day: '2-digit', month: '2-digit' })
  }

  // Spunta di stato solo sull'ultimo messaggio della conversazione, e solo
  // se l'ho mandato io: "letto" (doppia, blu) o "inviato" (singola). In un
  // gruppo readBy conta solo chi tra gli altri l'ha già letto.
  function messageTick(c) {
    const msg = c.lastMessage
    if (!msg || msg.deleted) return null
    const senderId = msg.sender?._id || msg.sender
    if (String(senderId) !== String(auth.user?._id)) return null
    return msg.readBy?.length ? 'read' : 'sent'
  }

  const PREVIEW_ICONS = { image: Image, video: Video, audio: Mic, location: MapPin, file: Paperclip }
  function previewIcon(c) {
    const m = c.lastMessage
    return m && !m.deleted ? PREVIEW_ICONS[m.type] || null : null
  }

  function previewText(c) {
    const lastMessage = c.lastMessage
    if (!lastMessage) return ''
    if (lastMessage.deleted) return t('chat.deletedMessage')

    const text = (() => {
      switch (lastMessage.type) {
        case 'image': return 'Foto'
        case 'video': return 'Video'
        case 'audio': return 'Messaggio vocale'
        case 'location': return 'Posizione'
        case 'file': return `${lastMessage.media?.originalName || 'File'}`
        default: return lastMessage.body
      }
    })()

    if (c.type !== 'group') return text
    const senderId = lastMessage.sender?._id || lastMessage.sender
    const senderName = String(senderId) === String(auth.user?._id)
      ? t('chat.group.you')
      : (lastMessage.sender?.displayName || lastMessage.sender?.email || '').split(' ')[0]
    return senderName ? `${senderName}: ${text}` : text
  }

  async function toggleFavorite(c) {
    const next = !c.favorite
    c.favorite = next // ottimistico: la stella risponde subito al tocco
    try {
      await chatStore.toggleFavorite(c._id, next)
    } catch {
      c.favorite = !next
    }
  }

  // ricerca amici per inviare richiesta direttamente dal pannello chat
  const query = ref('')
  const requestStatus = reactive({})

  function statusFor(userId) {
    if (requestStatus[userId] && requestStatus[userId] !== 'sending') return requestStatus[userId]
    if (friendStore.friends.some(f => f._id === userId)) return 'friends'
    if (friendStore.sent.some(r => r.recipient._id === userId)) return 'sent'
    if (friendStore.received.some(r => r.requester._id === userId)) return 'received'
    return requestStatus[userId] === 'sending' ? 'sending' : null
  }

  const runSearch = useDebouncedFn(async (q) => { await userStore.searchUsers(q) }, 350)

  function onSearch() {
    const q = query.value.trim()
    if (q.length < 2) { userStore.results = []; return }
    runSearch(q)
  }

  async function sendRequest(u) {
    requestStatus[u._id] = 'sending'
    const ok = await friendStore.sendRequest(u._id)
    if (ok) {
      requestStatus[u._id] = 'sent'
      await friendStore.fetchRequests()
    } else {
      delete requestStatus[u._id]
      toast(friendStore.error, { type: 'danger' })
    }
  }

  const currentConversation = computed(() => chatStore.conversations.find(c => c._id === conversationId.value))
  const friend = computed(() => friendStore.friends.find(f => f._id === route.params.userId) || (currentConversation.value?.type !== 'group' ? currentConversation.value?.user : null))

  const rowUser = c => c.type === 'group' ? { displayName: c.name, _id: c._id } : c.user

  function initials(u) {
    const name = u?.displayName || u?.email || '?'
return toInitials(name)
  }

  function goToThread(userId) {
    router.push(`/chat/${userId}`)
  }

  function goToConversation(c) {
    if (c.type === 'group') router.push(`/chat/group/${c._id}`)
    else goToThread(c.user._id)
  }

  async function resolveDirectConversation(userId) {
    threadError.value = ''
    conversationId.value = null
    try {
      conversationId.value = await chatStore.openConversationWith(userId)
    } catch (e) {
      threadError.value = e.response?.data?.error || t('common.error')
    }
  }

  watch(() => route.params.userId, (userId) => {
    if (userId) resolveDirectConversation(userId)
    else chatStore.fetchConversations()
  }, { immediate: true })

  onMounted(() => {
    friendStore.fetchFriends()
    friendStore.fetchRequests()
    chatStore.fetchConversations()
  })
</script>
<style scoped>
  .chat-page { display: flex; flex-direction: column; flex: 1; min-height: 0; }
  .chat-body { display: flex; flex-direction: column; gap: 12px; flex: 1; min-height: 0; max-width: 640px; margin-top: 4px; }
  .error-banner { @apply bg-danger/10 border border-danger rounded-sm text-danger-text px-4 py-3 mb-4 inline-flex items-center gap-2; }
</style>
