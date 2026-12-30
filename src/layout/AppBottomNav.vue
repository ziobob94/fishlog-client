<template>
  <nav class="bottom-nav" :aria-label="t('nav.mainNavigation')">
    <RouterLink to="/" class="bottom-nav-item" :class="{ 'router-link-active': isHome }" exact-active-class="router-link-active">
      <AppIcon name="home" :size="26" :stroke="2.2" />
      <span>{{ t('nav.home') }}</span>
    </RouterLink>
    <RouterLink to="/sessions" class="bottom-nav-item">
      <AppIcon name="calendario" :size="26" :stroke="2.2" />
      <span>{{ t('nav.sessions') }}</span>
    </RouterLink>
    <!-- «Pesca» serve solo per pescare: apre «Dove peschi?», oppure la giornata in corso. -->
    <RouterLink :to="newSessionTarget" class="bottom-nav-item bottom-nav-fish" :class="{ 'router-link-active': route.path === '/new' }" :aria-label="t('nav.fish')">
      <span class="bottom-nav-fish-btn"><AppIcon name="uscite" :size="32" :stroke="2.2" /></span>
      <span>{{ t('nav.fish') }}</span>
    </RouterLink>
    <RouterLink to="/feed" class="bottom-nav-item" :class="{ 'router-link-active': isCommunity }">
      <AppIcon name="amici" :size="26" :stroke="2.2" />
      <span>{{ t('nav.community') }}</span>
      <span v-if="posts.unread.feed || chat.unreadCount" class="bottom-nav-dot"></span>
    </RouterLink>
    <RouterLink to="/market" class="bottom-nav-item">
      <AppIcon name="market" :size="26" :stroke="2.2" />
      <span>{{ t('nav.market') }}</span>
    </RouterLink>
  </nav>
</template>

<script setup>
import { computed } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import { useI18n } from 'vue-i18n'
import AppIcon from '../components/AppIcon.vue'
import { usePostStore } from '../stores/posts.js'
import { useChatStore } from '../stores/chat.js'
import { useSessionStore } from '../stores/sessions.js'

const { t } = useI18n()
const posts = usePostStore()
const chat  = useChatStore()
const sessions = useSessionStore()
const route = useRoute()

// Casa resta accesa anche in «Che tempo fa», «I miei posti» e «Dove ho pescato», che si aprono da lì
const isHome = computed(() => route.path === '/' || /^\/(meteo|posti|dove-ho-pescato)(\/|$)/.test(route.path))
// Amici raggruppa feed, bacheca, chat, gruppi e amici
const isCommunity = computed(() => /^\/(feed|board|chat|groups|friends|users)/.test(route.path))

const newSessionTarget = computed(() =>
  sessions.ongoing
    ? { path: `/session/${sessions.ongoing._id}/edit`, hash: '#section-catches' }
    : { path: '/new' }
)
</script>

<style scoped>
/* Solo mobile: su schermi più larghi resta la sidebar. */
.bottom-nav {
  @apply fixed bottom-0 inset-x-0 z-[150] grid grid-cols-5 items-end
         bg-surface border-t-2 border-border md:hidden;
  min-height: var(--bottom-nav-h);
  padding: 8px 4px calc(10px + env(safe-area-inset-bottom) * 0.3);
  /* Se iOS lascia una fascia sotto la barra fissa (PWA), la tinge come la barra. */
  box-shadow: 0 60px 0 0 rgb(var(--color-surface));
}

.bottom-nav-item {
  @apply relative flex flex-col items-center justify-center gap-0.5 min-h-[62px] px-0.5 text-foam no-underline transition-colors duration-base;
  font-size: max(15px, min(0.88rem, 3.9vw)); font-weight: 800; line-height: 1.1; border-radius: 18px; overflow-wrap: normal;
}
.bottom-nav-item:hover { @apply text-foam; }

.bottom-nav-item.router-link-active { background: var(--hi); }

/* «Pesca»: il bottone tondo al centro, corallo */
.bottom-nav-fish.router-link-active { background: transparent; }
.bottom-nav-fish-btn {
  @apply flex items-center justify-center w-[66px] h-[66px] rounded-full text-on-primary;
  background: var(--pb); border: 4px solid rgb(var(--color-surface)); box-shadow: 0 4px 0 var(--lip);
  margin-top: -32px;
}

.bottom-nav-dot {
  @apply absolute top-1.5 right-[calc(50%-20px)] w-3 h-3 rounded-full bg-danger;
  border: 2px solid rgb(var(--color-surface));
}
</style>
