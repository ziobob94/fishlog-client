<template>
  <header class="topbar sticky z-[100] flex flex-wrap items-center gap-y-1 gap-x-0 pl-2 pr-3 sm:pl-3 sm:pr-4 py-2 border-b-2 border-border" :class="`tone-${tone}`"
    style="top: env(safe-area-inset-top)">
    <button
      class="tb-btn"
      :aria-label="t('nav.menu')"
      @click="$emit('toggle-sidebar')"
    >
      <Menu :size="22" aria-hidden="true" />
      <span>{{ t('nav.menuShort') }}</span>
    </button>
    <RouterLink to="/" class="max-sm:hidden inline-flex items-center ml-1" aria-label="FishLog"><FishLogo :size="30" /></RouterLink>

    <div class="ml-auto flex items-center gap-1">
      <RouterLink
        to="/chat"
        class="tb-btn relative"
        :aria-label="t('nav.chat')"
      >
        <MessageCircle :size="22" aria-hidden="true" />
        <span>{{ t('nav.chatShort') }}</span>
        <span v-if="chat.unreadCount" class="notif-dot">{{ chat.unreadCount > 99 ? '99+' : chat.unreadCount }}</span>
      </RouterLink>

      <RouterLink
        to="/notifications"
        class="tb-btn relative"
        :aria-label="t('notifications.title')"
      >
        <Bell :size="22" aria-hidden="true" />
        <span>{{ t('nav.notificationsShort') }}</span>
        <span v-if="notifications.unreadCount" class="notif-dot">{{ notifications.unreadCount }}</span>
      </RouterLink>

      <RouterLink to="/board" class="md:hidden tb-btn" :aria-label="t('nav.board')">
        <span class="topbar-avatar">
          <img v-if="auth.user?.avatar" :src="auth.user.avatar" alt="" />
          <span v-else>{{ userInitials.slice(0, 1) }}</span>
        </span>
        <span>{{ t('nav.meShort') }}</span>
      </RouterLink>

      <div class="relative max-md:hidden" ref="createWrapper">
        <button
          class="tb-btn tb-plus"
          :aria-label="plusTitle"
          @click="onPlusClick"
        >
          <Plus :size="22" aria-hidden="true" />
          <span>{{ t('nav.createShort') }}</span>
          <span v-if="sessions.ongoing && !onOngoingEditPage" class="absolute top-0.5 right-1 flex h-3 w-3">
            <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-sand/70"></span>
            <span class="relative inline-flex rounded-full h-3 w-3 bg-sand"></span>
          </span>
        </button>

        <div v-if="!pageAction && createMenuOpen" class="create-menu card">
          <RouterLink
            v-if="sessions.ongoing && !onOngoingEditPage"
            :to="{ path: `/session/${sessions.ongoing._id}/edit`, hash: '#section-catches' }"
            class="create-menu-item create-menu-item-accent"
            @click="createMenuOpen = false"
          >
            <Fish :size="16" /> {{ t('createMenu.resumeSession') }}
          </RouterLink>
          <RouterLink to="/new" class="create-menu-item" @click="createMenuOpen = false">
            <Fish :size="16" /> {{ t('createMenu.newSession') }}
          </RouterLink>
          <RouterLink :to="{ path: '/feed', query: { compose: '1' } }" class="create-menu-item" @click="createMenuOpen = false">
            <Newspaper :size="16" /> {{ t('createMenu.newPost') }}
          </RouterLink>
          <RouterLink to="/market/new" class="create-menu-item" @click="createMenuOpen = false">
            <ShoppingBag :size="16" /> {{ t('createMenu.newListing') }}
          </RouterLink>
          <RouterLink to="/chat" class="create-menu-item" @click="createMenuOpen = false">
            <MessageCircle :size="16" /> {{ t('createMenu.newMessage') }}
          </RouterLink>
          <RouterLink to="/chat/group/new" class="create-menu-item" @click="createMenuOpen = false">
            <UsersRound :size="16" /> {{ t('createMenu.newChatGroup') }}
          </RouterLink>
          <RouterLink :to="{ path: '/groups', query: { compose: '1' } }" class="create-menu-item" @click="createMenuOpen = false">
            <Users :size="16" /> {{ t('createMenu.newGroup') }}
          </RouterLink>
        </div>
      </div>
      <!-- Fishy è sempre l'ultimo a destra -->
      <FishyButton class="ml-1" />
    </div>

    <span
      v-if="!offline.online || offline.pendingCount || offline.hasErrors"
      class="text-xs font-mono px-2 py-1 rounded"
      :class="offline.hasErrors ? 'bg-danger/10 text-danger-text' : 'bg-surface-2 text-muted'"
      :title="statusTitle"
      style="display:inline-flex;align-items:center;gap:.3rem"
    >
      <template v-if="!offline.online"><WifiOff :size="14" /></template>
      <template v-else-if="offline.syncing"><RefreshCw :size="14" /></template>
      <template v-else-if="offline.hasErrors"><AlertTriangle :size="14" /></template>
      <template v-else><Hourglass :size="14" /></template>
      <template v-if="offline.pendingCount"> {{ offline.pendingCount }}</template>
    </span>
  </header>
</template>

<script setup>
import { toInitials } from '../utils/initials.js'
import { toneOf } from '../utils/tone.js'
import { computed, onMounted, onBeforeUnmount, ref, watch } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import FishLogo from '../components/FishLogo.vue'
import FishyButton from '../components/FishyButton.vue'
import { Menu, Fish, WifiOff, RefreshCw, AlertTriangle, Hourglass, Plus, Bell, X, Newspaper, ShoppingBag, MessageCircle, Users, UsersRound } from 'lucide-vue-next'
import { useOfflineStore } from '../stores/offline.js'
import { useSessionStore } from '../stores/sessions.js'
import { useAuthStore } from '../stores/auth.js'
import { useNotificationStore } from '../stores/notifications.js'
import { useChatStore } from '../stores/chat.js'

defineEmits(['toggle-sidebar'])

const { t, locale } = useI18n()
const route = useRoute()
const tone = computed(() => toneOf(route.path))
const router = useRouter()
const offline = useOfflineStore()
const sessions = useSessionStore()
const userInitials = computed(() => toInitials(auth.user?.displayName || auth.user?.email || '?'))
const auth = useAuthStore()
const notifications = useNotificationStore()
const chat = useChatStore()

const notifPanelOpen = ref(false)
const notifWrapper = ref(null)
const createMenuOpen = ref(false)
const createWrapper = ref(null)

function toggleNotifications() {
  createMenuOpen.value = false
  notifPanelOpen.value = !notifPanelOpen.value
  if (notifPanelOpen.value) notifications.fetchNotifications()
}

function toggleCreateMenu() {
  notifPanelOpen.value = false
  createMenuOpen.value = !createMenuOpen.value
}

function handleOutsideClick(event) {
  if (notifPanelOpen.value && notifWrapper.value && !notifWrapper.value.contains(event.target)) {
    notifPanelOpen.value = false
  }
  if (createMenuOpen.value && createWrapper.value && !createWrapper.value.contains(event.target)) {
    createMenuOpen.value = false
  }
}

function onNotificationClick(n) {
  notifications.markRead(n._id)
  notifPanelOpen.value = false
}

function notificationLink(n) {
  if (n.type === 'chat_message') {
    if (n.data?.conversationType === 'group') return `/chat/group/${n.data.conversationId}`
    return `/chat/${n.actor?._id || ''}`
  }
  return '/friends'
}

function formatTime(date) {
  return new Date(date).toLocaleString(locale.value, { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' })
}

// Sei già sulla pagina di modifica dell'uscita in corso: inutile mostrare
// anche l'icona di scorciatoia nella topbar.
const onOngoingEditPage = computed(() =>
  sessions.ongoing && route.path === `/session/${sessions.ongoing._id}/edit`
)

// Alcune pagine hanno una loro "azione principale" (nuova pescata, nuovo
// post, nuovo annuncio, nuovo gruppo): lì il tasto + la esegue subito
// invece di aprire il menu generico, così non serve più un pulsante
// dedicato ripetuto nella pagina stessa.
const pageAction = computed(() => {
  switch (route.name) {
    case 'sessions':
      return () => router.push(sessions.ongoing
        ? { path: `/session/${sessions.ongoing._id}/edit`, hash: '#section-catches' }
        : '/new')
    case 'feed':
      return () => router.push({ path: '/feed', query: { compose: '1' } })
    case 'groups':
      return () => router.push({ path: '/groups', query: { compose: '1' } })
    case 'market':
    case 'market-mine':
      return () => router.push('/market/new')
    default:
      return null
  }
})

const plusTitle = computed(() => {
  switch (route.name) {
    case 'sessions': return sessions.ongoing ? t('nav.ongoingSession') : t('home.newSession')
    case 'feed': return t('createMenu.newPost')
    case 'groups': return t('groups.newGroup')
    case 'market':
    case 'market-mine': return t('market.newListing')
    default: return t('createMenu.title')
  }
})

function onPlusClick() {
  if (pageAction.value) { pageAction.value(); return }
  toggleCreateMenu()
}

// Un'azione mappata o una navigazione altrove non deve lasciare il menu
// aperto sopra la pagina successiva.
watch(() => route.fullPath, () => { createMenuOpen.value = false; notifPanelOpen.value = false })

onMounted(() => {
  if (auth.isLoggedIn) sessions.fetchOngoing()
  document.addEventListener('click', handleOutsideClick)
})
onBeforeUnmount(() => document.removeEventListener('click', handleOutsideClick))

const statusTitle = computed(() => {
  if (!offline.online) return t('offline.offlineBanner')
  if (offline.hasErrors) return t('offline.errorBanner')
  if (offline.syncing) return t('offline.syncingBanner', { n: offline.pendingCount })
  if (offline.pendingCount) return t('offline.pendingBanner', { n: offline.pendingCount })
  return ''
})
</script>

<style scoped>
.topbar { background: var(--tone, var(--b-casa)); }
.tone-casa { --tone: var(--b-casa); } .tone-pesca { --tone: var(--b-pesca); } .tone-gior { --tone: var(--b-gior); } .tone-pesci { --tone: var(--b-pesci); }
.tone-amici { --tone: var(--b-amici); } .tone-merc { --tone: var(--b-merc); } .tone-gare { --tone: var(--b-gare); } .tone-io { --tone: var(--b-io); }
@media (min-width: 768px) { .topbar { background: rgb(var(--color-ink)); } }
/* Onda sotto la barra in alto (solo telefono) */
.topbar::after { content: ''; position: absolute; left: 0; right: 0; top: 100%; height: 16px; pointer-events: none;
  background: var(--tone, var(--b-casa)); -webkit-mask: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 390 16' preserveAspectRatio='none'%3E%3Cpath d='M0 0h390v6c-30 9-60 9-100 1S210 0 170 7 90 16 0 7Z'/%3E%3C/svg%3E") 0 0 / 100% 100% no-repeat; mask: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 390 16' preserveAspectRatio='none'%3E%3Cpath d='M0 0h390v6c-30 9-60 9-100 1S210 0 170 7 90 16 0 7Z'/%3E%3C/svg%3E") 0 0 / 100% 100% no-repeat; }
@media (min-width: 768px) { .topbar::after { display: none; } }
/* Ogni icona ha la sua parola sotto; area di tocco almeno 48 px */
.tb-btn {
  @apply flex flex-col items-center justify-center gap-0.5 min-w-[48px] min-h-[52px] px-1 rounded-xl bg-transparent border-none cursor-pointer no-underline text-foam font-extrabold;
  font-size: 0.882rem; line-height: 1;
}
.tb-btn:hover { @apply bg-surface-2 text-foam; }
.topbar-avatar {
  @apply flex items-center justify-center w-[26px] h-[26px] rounded-full text-on-primary font-extrabold overflow-hidden no-underline;
  background: var(--pb); font-size: 0.882rem;
}
.topbar-avatar img { @apply w-full h-full object-cover; }
.notif-dot {
  @apply absolute top-0 bg-danger text-white font-extrabold rounded-full px-1.5 py-0.5 leading-none;
  left: calc(50% + 6px); font-size: 0.88rem; min-width: 22px; text-align: center;
}
.notif-panel {
  @apply fixed right-3 max-h-96 overflow-y-auto z-[110] p-0;
  top: 3.75rem;
  width: min(20rem, calc(100vw - 1.5rem));
}
.notif-panel-header {
  @apply flex items-center justify-between px-3 py-2 border-b border-border gap-2;
}
.notif-panel-header h4 { @apply font-semibold text-sm; }
.notif-panel-actions { @apply flex items-center gap-1; }
.notif-list { @apply divide-y divide-border; }
.notif-row {
  @apply flex items-center gap-1 hover:bg-surface-2 transition-colors;
}
.notif-row.unread { @apply bg-ocean/5; }
.notif-row-link {
  @apply flex-1 min-w-0 flex flex-col gap-0.5 px-3 py-2 text-sm no-underline text-inherit;
}
.notif-row.unread .notif-row-link { @apply font-medium; }
.notif-remove {
  @apply flex items-center justify-center w-12 h-12 mr-2 rounded text-muted bg-transparent border-none
         cursor-pointer hover:text-danger-text hover:bg-danger/10 transition-colors shrink-0;
}

.create-menu {
  @apply fixed right-3 z-[110] p-1.5 flex flex-col gap-0.5;
  top: 3.75rem;
  width: min(14rem, calc(100vw - 1.5rem));
}
.create-menu-item {
  @apply flex items-center gap-2.5 px-3 py-2 rounded-sm text-sm font-semibold text-foam no-underline
         hover:bg-surface-2 transition-colors;
}
.create-menu-item-accent {
  @apply text-ink;
  background: var(--sand);
}
.create-menu-item-accent:hover {
  opacity: .9;
}
</style>