<template>
  <!-- Intestazione di Casa: prima le scritte, poi sotto il disegno (mare, sole e barchetta). Mai le scritte sopra il disegno: se sono più alte la testata cresce. -->
  <header class="hh">
    <div class="hh-top">
      <div class="hh-txt">
        <h1 class="hh-h">{{ greeting }}</h1>
        <p class="hh-date">{{ dateLabel }}</p>
      </div>
      <RouterLink to="/notifications" class="hh-act" :aria-label="t('notifications.title')">
        <span class="hh-o hh-bell"><Bell :size="26" aria-hidden="true" /></span>
        <span v-if="notifications.unreadCount" class="hh-num" aria-hidden="true">{{ notifications.unreadCount > 99 ? '99+' : notifications.unreadCount }}</span>
        {{ t('nav.notificationsShort') }}
      </RouterLink>
      <RouterLink to="/board" class="hh-act" :aria-label="t('nav.board')">
        <span class="hh-o hh-me">
          <img v-if="auth.user?.avatar" :src="auth.user.avatar" alt="" />
          <template v-else>{{ initial }}</template>
        </span>
        {{ t('nav.meShort') }}
      </RouterLink>
    </div>
    <svg class="hh-art" viewBox="0 0 1600 148" preserveAspectRatio="xMidYMid slice" width="100%" height="148" aria-hidden="true">
      <g transform="translate(0 -88)">
        <rect y="88" width="1600" height="148" fill="var(--sk)" />
        <g transform="translate(605 0)">
          <circle cx="226" cy="164" r="46" fill="var(--su)" />
          <g stroke="var(--su)" stroke-width="6" stroke-linecap="round"><path d="M226 106v-8M263 121l7-7M189 121l-7-7M171 148l-9-3M281 148l9-3" /></g>
        </g>
        <path d="M0 158q32-14 65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0V236H0Z" fill="var(--w1)" />
        <g class="hh-boat" transform="translate(635 66) scale(.7)">
          <path d="M70 150h66l-12 22H84Z" fill="#c8431b" stroke="#3a2418" stroke-width="3" stroke-linejoin="round" />
          <path d="M103 148V98l32 44H103Z" fill="#fff8ef" stroke="#3a2418" stroke-width="3" stroke-linejoin="round" />
          <path d="M97 142V110L78 142Z" fill="#ffc93c" stroke="#3a2418" stroke-width="3" stroke-linejoin="round" />
        </g>
        <path d="M0 180q32-14 65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0V236H0Z" fill="var(--w2)" />
        <path d="M0 204q32-14 65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0t65 0V236H0Z" fill="var(--bg)" />
      </g>
    </svg>
    <svg class="hh-wave" viewBox="0 0 390 22" preserveAspectRatio="none" aria-hidden="true"><path d="M0 10C30 1 60 1 100 9s80 12 120 4 70-12 110-4 40 4 60 1v12H0Z" fill="var(--bg)" /></svg>
  </header>
</template>

<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { Bell } from 'lucide-vue-next'
import { useAuthStore } from '../stores/auth.js'
import { useNotificationStore } from '../stores/notifications.js'
import { greetingKey } from '../utils/home.js'

const { t } = useI18n()
const auth = useAuthStore()
const notifications = useNotificationStore()
const name = computed(() => String(auth.user?.displayName || auth.user?.email || '').split(/[\s@]/)[0])
const initial = computed(() => (name.value || '?').charAt(0).toUpperCase())
const greeting = computed(() => t(`home.hero.${greetingKey(new Date().getHours())}`, { name: name.value }).replace(/,\s*$/, ''))
const dateLabel = computed(() => {
  const s = new Date().toLocaleDateString('it-IT', { weekday: 'long', day: 'numeric', month: 'long' })
  return s.charAt(0).toUpperCase() + s.slice(1)
})
</script>

<style scoped>
.hh { position: relative; margin: -1rem -1rem 0; overflow: hidden; background: var(--sk); }
.hh-art { display: block; width: 100%; height: 148px; }
.hh-top { display: flex; align-items: flex-start; gap: 8px; padding: calc(1rem + env(safe-area-inset-top)) 1rem 4px; }
.hh-txt { flex: 1 1 0; min-width: 0; }
.hh-h { font-size: 1.53rem; line-height: 1.1; margin: 0; color: var(--fg); overflow-wrap: break-word; }
.hh-date { margin: 4px 0 0; font-weight: 700; color: var(--fg2); }
.hh-act { position: relative; flex: none; display: flex; flex-direction: column; align-items: center; gap: 2px; min-width: 0; padding: 0 2px; font-size: 0.9rem; font-weight: 800; color: var(--fg); text-decoration: none; white-space: nowrap; }
.hh-wave { display: none; }
.hh-act:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; border-radius: 12px; }
.hh-o { width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; overflow: hidden; }
.hh-bell { background: var(--sf); color: var(--fg); }
.hh-me { background: var(--pb); color: var(--onp); font-weight: 900; font-size: 1.3rem; }
.hh-me img { width: 100%; height: 100%; object-fit: cover; }
.hh-num { position: absolute; top: -4px; right: 2px; min-width: 24px; height: 24px; padding: 0 5px; border-radius: 12px; background: #b3261e; color: #fff; font-size: 0.9rem; font-weight: 900; display: flex; align-items: center; justify-content: center; }
@media (min-width: 640px) { .hh { margin-left: -1.5rem; margin-right: -1.5rem; } .hh-top { padding-left: 1.5rem; padding-right: 1.5rem; } }
/* Sul computer Avvisi e Io stanno già nella barra in alto: qui solo saluto, data e il disegno intero */
@media (min-width: 768px) { .hh { margin: 0 0 16px; border-radius: 24px; } .hh-act { display: none; } .hh-top { padding-top: 20px; } }
@media (max-width: 767px) { :root[data-text='large'] .hh-h { font-size: 26px; } :root[data-text='xlarge'] .hh-h { font-size: 22px; } .hh-h { hyphens: none; word-break: keep-all; } .hh-act { font-size: 15px; } }
@media (prefers-reduced-motion: no-preference) { :root:not([data-motion='reduce']) .hh-boat { animation: hh-bob 3.2s ease-in-out infinite; transform-box: fill-box; } }
@keyframes hh-bob { 0%, 100% { translate: 0 0; } 50% { translate: 0 -4px; } }
</style>

<style>
/* Computer con il menu a sinistra (P1): fascia piatta del colore di Casa con l'onda, saluto a sinistra, Avvisi e Io a destra */
@media (min-width: 1024px) {
  html.desk-side .hh { margin: -2rem calc(-1 * var(--gut)) 1.75rem; border-radius: 0; overflow: visible; background: var(--b-casa); }
  html.desk-side .hh-art { display: none; }
  html.desk-side .hh-wave { display: block; position: absolute; left: 0; right: 0; bottom: -1px; width: 100%; height: 26px; pointer-events: none; }
  html.desk-side .hh-act { display: flex; }
  html.desk-side .hh-top { padding: 1.4rem var(--gut) 44px; }
  html.desk-side .hh-h { font-size: 2.4rem; }
}
</style>
