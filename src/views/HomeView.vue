<template>
  <div class="home">
    <!-- «Oggi»: un saluto e una sola azione grande. Il resto è sotto. -->
    <header class="today">
      <h1 class="today-hi">{{ greeting }}</h1>
      <p class="today-sub">{{ t('home.today.sub') }}</p>
      <RouterLink v-if="!sessions.ongoing" to="/new" class="today-cta m-press">
        <Fish :size="28" aria-hidden="true" />
        <span class="today-cta-t">
          <strong>{{ t('home.today.cta') }}</strong>
          <small>{{ t('home.today.ctaSub') }}</small>
        </span>
        <ChevronRight :size="22" aria-hidden="true" />
      </RouterLink>
    </header>

    <!-- Uscita in corso: in cima, solo se attiva. Riprendi con un tocco. -->
    <RouterLink v-if="sessions.ongoing" :to="{ path: `/session/${sessions.ongoing._id}/edit`, hash: '#section-catches' }" class="ongoing-panel">
      <span class="pulse-dot" aria-hidden="true"></span>
      <span class="ongoing-text">
        <span class="ongoing-eyebrow">{{ forgotten ? t('home.ongoingForgotten', { h: elapsed.h }) : t('home.ongoingElapsed', { h: elapsed.h, m: elapsed.m }) }}</span>
        <span class="ongoing-name">{{ sessions.ongoing.title || sessions.ongoing.location?.name || t('session.untitled') }}</span>
        <span class="ongoing-meta">{{ t('home.ongoingCatches', ongoingCatches) }}</span>
      </span>
      <span class="btn-sand">{{ t('sessions.resume') }}</span>
    </RouterLink>

    <!-- Mobile: una colonna. Desktop: a sinistra «adesso» e le località, a destra le pescate. -->
    <div class="home-grid">
      <div class="home-col">
        <HomeNowCard />
        <FavoritePlaces />
      </div>
      <div class="home-col">
        <!-- Accordion «Le tue pescate» (mappamondo): chiuso o aperto, ricorda la scelta -->
        <GlobeCard />
      </div>
    </div>

    <!-- Una sola riga di scorciatoie: il resto è nel menu. -->
    <nav class="shortcuts" :aria-label="t('home.quick.title')">
      <RouterLink v-for="q in visibleShortcuts" :key="q.to" :to="q.to" class="shortcut m-press" :aria-label="q.key === 'friends' && pending ? t('home.quick.friendsRequests', { n: pending }) : undefined">
        <component :is="q.icon" :size="20" aria-hidden="true" />
        <span class="shortcut-t">{{ t(`home.quick.${q.key}`) }}</span>
        <span v-if="q.key === 'friends' && pending" class="badge badge-danger" aria-hidden="true">{{ pending }}</span>
      </RouterLink>
    </nav>
  </div>
</template>

<script setup>
import { computed, ref, onMounted, onBeforeUnmount } from 'vue'
import { useI18n } from 'vue-i18n'
import { BookOpen, BarChart3, Trophy, Flag, UserPlus, Fish, ChevronRight } from 'lucide-vue-next'
import { useAuthStore } from '../stores/auth.js'
import { useSessionStore } from '../stores/sessions.js'
import { elapsedLabel } from '../utils/sessionTime.js'
import { useFriendStore } from '../stores/friends.js'
import HomeNowCard from '../components/HomeNowCard.vue'
import GlobeCard from '../components/GlobeCard.vue'
import FavoritePlaces from '../components/favorites/FavoritePlaces.vue'

const { t } = useI18n()
const friends = useFriendStore()
const sessions = useSessionStore()
const pending = computed(() => friends.pendingCount)
const auth = useAuthStore()
// Saluto in base all'ora, con il nome di battesimo se c'è
const greeting = computed(() => {
  const h = new Date().getHours()
  const key = h < 5 ? 'night' : h < 12 ? 'morning' : h < 18 ? 'afternoon' : 'evening'
  const first = (auth.user?.displayName || '').trim().split(/\s+/)[0]
  return first ? t(`home.today.${key}Name`, { name: first }) : t(`home.today.${key}`)
})

// Durata dell'uscita in corso: si aggiorna ogni 30 secondi
const now = ref(Date.now())
let tick = null
onMounted(() => { tick = setInterval(() => { now.value = Date.now() }, 30000) })
onBeforeUnmount(() => clearInterval(tick))
const elapsed = computed(() => {
  const [h, m] = elapsedLabel(sessions.ongoing, now.value).split(':')
  return { h: Number(h), m: m }
})
// Più di 12 ore: probabilmente si è dimenticato di terminarla, lo diciamo con garbo
const forgotten = computed(() => elapsed.value.h >= 12)
const ongoingCatches = computed(() => sessions.ongoing?.catches?.length || 0)

const shortcuts = [
  { key: 'species',     to: '/species',    icon: BookOpen },
  { key: 'stats',       to: '/stats',      icon: BarChart3 },
  { key: 'leaderboard', to: '/classifica', icon: Trophy },
  { key: 'gare',        to: '/gare',       icon: Flag },
  { key: 'friends',     to: '/friends',    icon: UserPlus }
]
// «Amici» compare solo quando ci sono richieste in attesa
const visibleShortcuts = computed(() => shortcuts.filter(q => q.key !== 'friends' || pending.value > 0))
</script>

<style scoped>
/* Spazio in fondo: il pulsante di Fishy (56 px fisso a 16 px sopra la tab bar) non copre l'ultimo contenuto. */
@media (max-width: 767px) { .home { padding-bottom: calc(56px + 16px + var(--bottom-nav-h) + env(safe-area-inset-bottom)); } }

.today { margin-bottom: 16px; }
.today-hi { @apply font-display font-bold text-foam; font-size: 1.75rem; line-height: 1.2; margin: 4px 0 2px; }
.today-sub { @apply text-muted; margin: 0 0 14px; font-size: 1rem; }
.today-cta {
  @apply flex items-center gap-4 w-full rounded-2xl bg-ocean text-on-primary no-underline;
  min-height: 80px; padding: 16px 20px; box-sizing: border-box; box-shadow: 0 6px 18px rgb(var(--color-ocean) / .28);
}
.today-cta-t { @apply flex flex-col flex-1 min-w-0; }
.today-cta-t strong { font-size: 1.25rem; font-weight: 800; }
.today-cta-t small { font-size: .9rem; opacity: .9; }
.today-cta:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
.home-grid { display: grid; gap: 16px; margin-bottom: 16px; }
.home-col { display: grid; gap: 16px; align-content: start; min-width: 0; }
@media (min-width: 768px) { .home-grid { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 24px; align-items: start; } }
.home-col :deep(.globe-card) { margin-bottom: 0; }
.home-col :deep(.fp) { margin-bottom: 0; }

.ongoing-panel {
  @apply flex items-center gap-3 p-4 mb-4 rounded-xl border border-sand no-underline text-foam;
  background: rgb(var(--color-sand) / 0.1);
}
.ongoing-panel:focus-visible { outline: 2px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
.ongoing-text { @apply flex flex-col min-w-0 flex-1; }
.ongoing-eyebrow { @apply text-xs font-bold uppercase text-sand-text; letter-spacing: 0.08em; }
.ongoing-name { @apply font-bold truncate; }
.ongoing-meta { @apply text-xs text-muted; }
.btn-sand { @apply inline-flex items-center justify-center min-h-[44px] px-5 rounded-xl bg-sand text-on-primary font-bold shrink-0; }
.pulse-dot { @apply inline-flex h-3 w-3 rounded-full bg-sand shrink-0; }

.shortcuts { display: grid; grid-template-columns: repeat(auto-fit, minmax(96px, 1fr)); gap: 8px; }
.shortcut {
  @apply relative flex flex-col items-center justify-center gap-1 min-h-[64px] px-2 py-2 rounded-xl border border-border bg-surface
         text-foam text-xs font-bold no-underline text-center transition-colors duration-base;
}
.shortcut svg { @apply text-ocean-text; }
.shortcut:hover { @apply border-ocean; }
.shortcut:focus-visible { outline: 2px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
.shortcut .badge { position: absolute; top: 4px; right: 6px; }
</style>
