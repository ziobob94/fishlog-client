<template>
  <!-- Intestazione di pagina (versione semplice): prima riga «Indietro» o «Menu» a sinistra e Fishy a destra (sempre l'ultimo),
       seconda riga il titolo intero con le altre azioni. Colore della parte dell'app e onda sotto (solo sul telefono). -->
  <Teleport v-if="!compact" to="#ph-slot" :disabled="!deskSide">
  <header class="page-header" :class="[`tone-${toneName}`, { 'page-header-sticky': sticky }]">
    <div class="ph-row1">
      <button v-if="back" type="button" class="ph-nav ph-back" @click="goBack">
        <component :is="closeIcon ? X : ArrowLeft" :size="22" aria-hidden="true" /><span>{{ t('common.backShort') }}</span>
      </button>
      <button v-else-if="toggleSidebar" type="button" class="ph-nav md:hidden" :aria-label="t('nav.menu')" @click="toggleSidebar">
        <Menu :size="22" aria-hidden="true" /><span>{{ t('nav.menuShort') }}</span>
      </button>
      <FishyButton v-if="fishy" class="ph-fishy" :always="fishy === 'always'" />
    </div>
    <div class="ph-row2">
      <h1 class="ph-title"><slot name="title">{{ title }}</slot></h1>
      <div class="ph-actions">
        <slot />
        <RouterLink v-if="bell" to="/notifications" class="ph-btn ph-bell" :aria-label="t('notifications.title')">
          <Bell :size="22" aria-hidden="true" />
          <span v-if="notifications.unreadCount" class="ph-dot" aria-hidden="true"></span>
        </RouterLink>
      </div>
      <!-- Sul computer, con il menu a sinistra, non c'è la barra in alto: Avvisi e Io stanno qui (P1–P4) -->
      <div class="ph-desk">
        <RouterLink to="/notifications" class="ph-btn">
          <span class="ph-o" aria-hidden="true"><Bell :size="22" /></span>
          <span v-if="notifications.unreadCount" class="ph-dot ph-dot-desk" aria-hidden="true"></span>
          {{ t('nav.notificationsShort') }}
        </RouterLink>
        <RouterLink to="/board" class="ph-btn">
          <span class="ph-o ph-me" aria-hidden="true"><img v-if="auth.user?.avatar" :src="auth.user.avatar" alt="" /><template v-else>{{ initial }}</template></span>
          {{ t('nav.meShort') }}
        </RouterLink>
      </div>
    </div>
    <p v-if="subtitle" class="ph-sub">{{ subtitle }}</p>
    <slot name="below" />
    <svg class="ph-wave" viewBox="0 0 390 22" preserveAspectRatio="none" aria-hidden="true"><path d="M0 10C30 1 60 1 100 9s80 12 120 4 70-12 110-4 40 4 60 1v12H0Z" fill="var(--bg)" /></svg>
  </header>
  </Teleport>
  <!-- Intestazione di flusso (moduli e conferme, senza barra in basso): niente Fishy -->
  <header v-else class="page-header page-header-compact" :class="`tone-${toneName}`">
    <button v-if="back" type="button" class="ph-nav" @click="goBack">
      <component :is="closeIcon ? X : ChevronLeft" :size="22" aria-hidden="true" /><span>{{ t('common.backShort') }}</span>
    </button>
    <h1 class="ph-title ph-title-compact"><slot name="title">{{ title }}</slot></h1>
    <div class="ph-actions">
      <slot />
    </div>
  </header>
</template>

<script setup>
import { toneOf } from '../utils/tone.js'
import { inject, computed } from 'vue'
import { useRouter, useRoute, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { ArrowLeft, ChevronLeft, X, Bell, Menu } from 'lucide-vue-next'
import { useNotificationStore } from '../stores/notifications.js'
import { useAuthStore } from '../stores/auth.js'
import FishyButton from './FishyButton.vue'
import { deskSide } from '../composables/useDeskSide.js'

// Intestazione di schermata del nuovo design: titolo grande per le schermate
// principali, freccia + titolo per quelle di secondo livello. Su mobile
// sostituisce la barra con il logo (che resta solo nella Home).
const props = defineProps({
  title: { type: String, default: '' },
  subtitle: { type: String, default: '' },     // sotto il titolo, una riga che dice cosa c'è
  back: { type: [Boolean, String], default: false },   // true = indietro, stringa = rotta
  closeIcon: { type: Boolean, default: false },
  bell: { type: Boolean, default: false },
  sticky: { type: Boolean, default: false },
  compact: { type: Boolean, default: false },  // intestazione di flusso: titolo 18px, riga sotto, freccia chevron
  tone: { type: String, default: '' },         // casa, pesca, gior, pesci, amici, merc, gare, io (di norma si capisce dal percorso)
  fishy: { type: [Boolean, String], default: true }      // Fishy in alto a destra (si nasconde da solo nei moduli, senza barra in basso, e sul computer, dove sta nella barra in alto)
})

const { t } = useI18n()
const router = useRouter()
const route = useRoute()
const toneName = computed(() => props.tone || toneOf(route.path))
const toggleSidebar = inject('toggleSidebar', null)
const notifications = useNotificationStore()
const auth = useAuthStore()
const initial = computed(() => (auth.user?.displayName || auth.user?.email || '?').trim().slice(0, 1).toUpperCase())

function goBack() {
  if (typeof props.back === 'string') router.push(props.back)
  else if (window.history.length > 1) router.back()
  else router.push('/')
}
</script>

<style scoped>
.page-header { position: relative; }
.ph-row1 { display: flex; align-items: center; justify-content: space-between; gap: 8px; min-height: 52px; }
.ph-row2 { display: flex; flex-wrap: wrap; align-items: flex-end; gap: 8px 12px; margin-top: 8px; }
.ph-title { @apply min-w-0 text-foam; flex: 1 1 9rem; font-size: 34px; line-height: 1.1; overflow-wrap: break-word; }
:root[data-text='large'] .ph-title:not(.ph-title-compact), :root[data-text='xlarge'] .ph-title:not(.ph-title-compact) { flex-basis: 100%; }
.ph-sub { margin: 4px 0 0; font-weight: 700; color: rgb(var(--color-foam)); overflow-wrap: break-word; }
.ph-title-compact { font-size: 1.3rem; }
.ph-actions { @apply flex items-center gap-1 ml-auto; flex-wrap: wrap; justify-content: flex-end; }
.ph-nav { @apply flex items-center gap-1.5 min-h-[48px] -ml-1 pl-2.5 pr-3.5 rounded-full cursor-pointer text-foam font-extrabold; background: var(--sf); border: 2px solid var(--bd2); font-size: 1.05rem; }
.ph-nav:hover { @apply bg-surface-2; }
.ph-fishy { margin-left: auto; }
/* Ogni icona ha la sua parola: se il bottone ha solo l'icona, sotto compare la sua etichetta */
.ph-dot { @apply absolute top-1.5 right-2.5 w-3 h-3 rounded-full bg-sand; border: 2px solid rgb(var(--color-surface)); }
.ph-wave { display: none; position: absolute; left: 0; right: 0; bottom: -1px; width: 100%; height: 22px; pointer-events: none; }
.page-header { @apply mb-3; }
.page-header-compact { @apply flex items-center gap-2 -mx-4 sm:-mx-6 -mt-6 sm:-mt-8 mb-5 px-2 border-b-2 border-border bg-ink; min-height: 64px; position: sticky; top: env(safe-area-inset-top); z-index: 30; }
.page-header-compact .ph-title { flex: 1; font-size: 1.2rem; font-family: var(--font-sans); font-weight: 800; }
/* Sul telefono: fascia colorata a tutta larghezza con l'onda */
@media (max-width: 767px) {
  .page-header:not(.page-header-compact) {
    background: var(--tone, var(--b-casa)); margin: -1rem -1rem 1rem; padding: calc(1rem + env(safe-area-inset-top)) 1rem 28px 1rem;
  }
  .ph-wave { display: block; }
}
@media (min-width: 640px) and (max-width: 767px) { .page-header:not(.page-header-compact) { margin: -1rem -1.5rem 1rem; padding-top: calc(1rem + env(safe-area-inset-top)); padding-left: 1.5rem; padding-right: 1.5rem; } }
/* Sul computer Fishy e «Menu» stanno nella barra in alto; «Indietro» resta */
@media (min-width: 768px) { .ph-row1 .ph-fishy { display: none; } .ph-row1:not(:has(.ph-back)) { display: none; } .ph-title { font-size: 2.1rem; } }
.tone-casa { --tone: var(--b-casa); } .tone-pesca { --tone: var(--b-pesca); } .tone-gior { --tone: var(--b-gior); } .tone-pesci { --tone: var(--b-pesci); }
.tone-amici { --tone: var(--b-amici); } .tone-merc { --tone: var(--b-merc); } .tone-gare { --tone: var(--b-gare); } .tone-io { --tone: var(--b-io); }
.ph-desk { display: none; }
</style>

<style>
/* Sul computer con il menu a sinistra (html.desk-side): fascia colorata a tutta larghezza della colonna, con l'onda,
   titolo e sottotitolo a sinistra, Avvisi e Io a destra (P1–P4). */
html.desk-side .page-header:not(.page-header-compact) {
  /* sale in #ph-slot (App.vue), a tutta la larghezza della colonna; --gut è il margine laterale della pagina */
  background: var(--tone, var(--b-casa)); margin: -2rem calc(-1 * var(--gut)) 1.75rem; padding: 1.4rem var(--gut) 40px;
}
html.desk-side .page-header:not(.page-header-compact) .ph-wave { display: block; height: 26px; }
html.desk-side .page-header:not(.page-header-compact) .ph-row1:has(.ph-back) { display: flex; }
html.desk-side .page-header:not(.page-header-compact) .ph-row2 { margin-top: 0; align-items: flex-start; flex-wrap: nowrap; }
html.desk-side .page-header:not(.page-header-compact) .ph-title { flex: 1 1 auto; font-size: 2.4rem; }
html.desk-side .page-header:not(.page-header-compact) .ph-row1 { min-height: 0; margin-bottom: 8px; }
html.desk-side .ph-desk { display: flex; align-items: flex-start; gap: 4px; position: absolute; top: 1.2rem; right: var(--gut); }
html.desk-side .page-header:not(.page-header-compact) .ph-title { padding-right: 9rem; }
html.desk-side .page-header:not(.page-header-compact) .ph-sub { padding-right: 9rem; }
html.desk-side .ph-desk .ph-btn { color: var(--fg); }
.ph-o { display: flex; align-items: center; justify-content: center; width: 48px; height: 48px; border-radius: 50%; background: var(--sf); color: var(--fg); }
.ph-me { background: var(--pb); color: var(--onp); font-weight: 900; font-size: 1.4rem; overflow: hidden; }
.ph-me img { width: 100%; height: 100%; object-fit: cover; }
html.desk-side .ph-desk .ph-btn { gap: 4px; }
html.desk-side .ph-dot-desk { top: 2px; right: 6px; }
@media (max-width: 1023px) { .ph-desk { display: none !important; } }
/* Globale: vale anche per i bottoni passati nello slot delle pagine */
.ph-btn {
  position: relative; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; min-width: 48px; min-height: 52px; padding: 0 6px; border-radius: 16px; color: rgb(var(--color-foam)); background: transparent; border: 0; cursor: pointer; text-decoration: none; font-weight: 800;
  font-size: 0.882rem; line-height: 1.05;
}
.ph-btn[aria-label]::after { content: attr(aria-label); white-space: nowrap; text-align: center; }
</style>
