<template>
  <div class="home">
    <!-- Senza rete (M1): lo diciamo in cima, con quante cose aspettano di partire -->
    <p v-if="!online" class="off-bar" role="status"><WifiOff :size="26" aria-hidden="true" /> <span><b>{{ t('home.offline.title') }}</b> {{ t('home.offline.queue', { n: queued }, queued) }}</span></p>
    <HomeHero />

    <div class="home-grid">
      <div class="home-col">
        <!-- Giornata in corso: si riprende con un tocco (A2). Altrimenti il bottone grande e Fishy che saluta (A1). -->
        <section v-if="sessions.ongoing" class="ongoing" :aria-label="t('nav.ongoingSession')">
          <div class="on-top">
            <span class="on-thumb" aria-hidden="true"><Fish :size="34" /></span>
            <span class="on-txt">
              <span class="on-eyebrow">{{ forgotten ? t('home.ongoingForgotten', { h: elapsed.h }) : t('home.fishingFor', { time: spanText }) }}</span>
              <span class="on-name">{{ sessions.ongoing.title || sessions.ongoing.location?.name || t('session.untitled') }}</span>
              <span class="on-sum">{{ t('home.ongoingSummary', { fish: t('home.catchesCount', ongoingCatches), kg: totalKgLabel(sessions.ongoing.catches) }) }}</span>
            </span>
          </div>
          <RouterLink :to="{ path: `/session/${sessions.ongoing._id}/edit`, hash: '#section-catches' }" class="btn btn-main on-resume m-press"><FishIcon /> {{ t('home.resumeFish') }}</RouterLink>
          <FishyAsk />
        </section>
        <template v-else>
          <RouterLink to="/new" class="btn btn-main m-press"><FishIcon /> {{ t('home.start') }}</RouterLink>
          <section class="fishy-card" :class="{ 'fc-stay': stayNow }" :aria-label="t('fishy.title')">
            <div class="fc-top">
              <FishyAnimated state="idle" :size="76" class="fc-fish" />
              <p class="fc-say">{{ hello }}</p>
            </div>
            <FishyAsk />
          </section>
        </template>

        <HomeNowCard :quiet-stay="!sessions.ongoing && !!stayNow" />

        <!-- Solo sul computer (P1): i posti preferiti con il tempo di adesso -->
        <section class="desk-only" :aria-label="t('places.title')">
          <h2 class="desk-h">{{ t('places.title') }}</h2>
          <FavoritePlaces list go-weather />
        </section>
      </div>

      <div class="home-col">
        <!-- Solo sul computer (P1): la mappa di dove ho pescato -->
        <section class="desk-only" :aria-label="t('home.tiles.where')">
          <h2 class="desk-h">{{ t('home.tiles.where') }}</h2>
          <RouterLink to="/dove-ho-pescato" class="mapcard m-press">
            <svg viewBox="0 0 430 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
              <rect width="430" height="250" fill="#a2dcda" />
              <path d="M0 120c50-24 90 22 150-6s90-30 140-8 90 8 140-14v158H0Z" fill="#f4dcb0" />
              <path d="M0 160c60-16 100 14 170-4s120-14 260-2v96H0Z" fill="#e1eac4" />
              <path d="M170 250c4-50 36-70 30-108M330 250c-2-70 8-100 6-150" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" />
              <g fill="#fff" opacity=".7"><path d="M40 34q8-8 16 0t16 0" stroke="#fff" fill="none" stroke-width="3" /><path d="M250 20q8-8 16 0t16 0" stroke="#fff" fill="none" stroke-width="3" /></g>
              <g stroke="#3a2418" stroke-width="3"><path d="M90 110c-14-22-24-30-24-44a24 24 0 0 1 48 0c0 14-10 22-24 44Z" fill="#c8431b" /><circle cx="90" cy="66" r="9" fill="#fff" /><path d="M218 126c-14-22-24-30-24-44a24 24 0 0 1 48 0c0 14-10 22-24 44Z" fill="#0f6f73" /><circle cx="218" cy="82" r="9" fill="#fff" /><path d="M352 84c-14-22-24-30-24-44a24 24 0 0 1 48 0c0 14-10 22-24 44Z" fill="#0f6f73" /><circle cx="352" cy="40" r="9" fill="#fff" /></g>
            </svg>
            <span class="mapcard-t"><Globe :size="22" aria-hidden="true" /> {{ t('home.tiles.openMap') }}</span>
          </RouterLink>
        </section>

        <nav class="tiles" :aria-label="t('home.quick.title')">
          <RouterLink v-for="q in tiles" :key="q.key" :to="q.to" class="tile m-press" :style="{ background: `var(--b-${q.tone})` }">
            <span class="tile-o" aria-hidden="true"><component :is="q.icon" :size="24" /></span>
            <span class="tile-t">{{ t(`home.tiles.${q.key}`) }}</span>
          </RouterLink>
        </nav>

        <!-- Richieste di amicizia: compare solo quando ce ne sono -->
        <RouterLink v-if="pending" to="/friends" class="req m-press" :aria-label="t('home.quick.friendsRequests', { n: pending }, pending)">
          <UserPlus :size="22" aria-hidden="true" />
          <span>{{ t('home.quick.friendsRequests', { n: pending }, pending) }}</span>
          <span class="badge badge-danger" aria-hidden="true">{{ pending }}</span>
        </RouterLink>

        <button type="button" class="btn btn-secondary see-all m-press" @click="toggleSidebar && toggleSidebar()"><LayoutGrid :size="22" aria-hidden="true" /> {{ t('home.tiles.all') }}</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref, inject, onMounted, onBeforeUnmount, h } from 'vue'
import { useI18n } from 'vue-i18n'
import FavoritePlaces from '../components/favorites/FavoritePlaces.vue'
import { WifiOff, Fish, Globe, MapPin, BookOpen, Trophy, Flag, UserPlus, LayoutGrid } from 'lucide-vue-next'
import { useSessionStore } from '../stores/sessions.js'
import { elapsedLabel, totalKgLabel } from '../utils/sessionTime.js'
import { useFriendStore } from '../stores/friends.js'
import { useAuthStore } from '../stores/auth.js'
import { useWeatherStore } from '../stores/weather.js'
import { useOnline } from '../composables/useOnline.js'
import { useFishyVoice } from '../composables/useFishyVoice.js'
import { spanParts } from '../utils/home.js'
import { waveHeightToSeaState, fishyStay, homeSeaKind } from '../utils/sea.js'
import HomeHero from '../components/HomeHero.vue'
import HomeNowCard from '../components/HomeNowCard.vue'
import FishyAsk from '../components/FishyAsk.vue'
import FishyAnimated from '../components/FishyAnimated.vue'

const { t } = useI18n()
const friends = useFriendStore()
const sessions = useSessionStore()
const auth = useAuthStore()
const weather = useWeatherStore()
const online = useOnline()
const { queued } = useFishyVoice()
const toggleSidebar = inject('toggleSidebar', null)
const pending = computed(() => friends.pendingCount)

// Il pesce del bottone «Pesca» (stesso disegno della barra in basso)
const FishIcon = () => h('svg', { viewBox: '0 0 24 24', width: 30, height: 30, fill: 'none', stroke: 'currentColor', 'stroke-width': 2.8, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'aria-hidden': 'true' }, [h('path', { d: 'M3 12c3-5 8-6 12-3l5.5-3v12L15 15c-4 3-9 2-12-3zM8 11.2h.01' })])

// Durata della giornata in corso: si aggiorna ogni 30 secondi
const now = ref(Date.now())
let tick = null
onMounted(() => { tick = setInterval(() => { now.value = Date.now() }, 30000) })
onBeforeUnmount(() => clearInterval(tick))
const elapsed = computed(() => {
  const [hh, m] = elapsedLabel(sessions.ongoing, now.value).split(':')
  return { h: Number(hh), m: Number(m) }
})
// Più di 12 ore: probabilmente si è dimenticato di terminarla, lo diciamo con garbo
const forgotten = computed(() => elapsed.value.h >= 12)
const spanText = computed(() => { const p = spanParts(elapsed.value.h, elapsed.value.m); return t(`home.${p.key}`, p.n) })
const ongoingCatches = computed(() => sessions.ongoing?.catches?.length || 0)

const firstName = computed(() => String(auth.user?.displayName || auth.user?.email || '').split(/[\s@]/)[0])
// Con vento forte o mare grosso Fishy non invita a pescare: dice di restare a terra (A15)
const stayNow = computed(() => {
  const d = weather.data
  return d ? fishyStay({ windSpeed: d.current?.windSpeed, windGust: d.current?.windGust, waveHeight: d.marine?.available ? d.marine.waveHeight : null }) : null
})
const hello = computed(() => {
  const st = stayNow.value
  if (st) return t(`home.fishyStay.${st.key}`, { name: firstName.value, sea: st.sea ? t(`sea.state.${st.sea}`).toLowerCase() : '', wind: st.wind ? t(`sea.wind.${st.wind}`).toLowerCase() : '' })
  const d = weather.data
  if (homeSeaKind(d) === 'unknown') return t('home.fishyHelloUnknown', { name: firstName.value })   // senza il dato non si invita a pescare
  const k = waveHeightToSeaState(d.marine?.available ? d.marine.waveHeight : null)
  return k ? t('home.fishyHello', { name: firstName.value, sea: t(`sea.state.${k}`).toLowerCase() }) : t('home.fishyHelloNoSea', { name: firstName.value })
})

const tiles = [
  { key: 'fish',        to: '/stats',           icon: Fish,     tone: 'pesci' },
  { key: 'where',       to: '/dove-ho-pescato', icon: Globe,    tone: 'pesca' },
  { key: 'places',      to: '/posti',           icon: MapPin,   tone: 'casa' },
  { key: 'species',     to: '/species',         icon: BookOpen, tone: 'gior' },
  { key: 'leaderboard', to: '/classifica',      icon: Trophy,   tone: 'merc' },
  { key: 'gare',        to: '/gare',            icon: Flag,     tone: 'gare' }
]
</script>

<style scoped>
@media (max-width: 767px) { .home { padding-bottom: calc(16px + var(--bottom-nav-h) + env(safe-area-inset-bottom)); } }
.off-bar { display: flex; align-items: center; gap: 12px; margin: -16px -16px 0; padding: calc(12px + env(safe-area-inset-top)) 16px 12px; background: var(--sunb); color: var(--fg); font-weight: 600; line-height: 1.3; }
.off-bar b { display: block; font-weight: 800; }
.off-bar svg { flex: none; }
@media (min-width: 640px) { .off-bar { margin: -16px -24px 0; } }
@media (min-width: 768px) { .off-bar { margin: 0 0 16px; border-radius: 20px; } }
.off-bar + .hh { margin-top: 0; }
/* Solo computer con il menu a sinistra */
.desk-only { display: none; }
.desk-h { font-size: 1.6rem; margin: 0 0 10px; }
.mapcard { display: block; border-radius: 28px; overflow: hidden; border: 3px solid var(--bd2); line-height: 0; }
.mapcard { position: relative; }
.mapcard-t { position: absolute; left: 12px; bottom: 12px; display: inline-flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 16px; border-radius: 24px; background: var(--sf); border: 2px solid var(--bd2); color: var(--fg); font-weight: 800; line-height: 1.2; }
.mapcard svg { display: block; width: 100%; height: auto; aspect-ratio: 430 / 250; }

.home-grid { display: grid; gap: 16px; margin-top: 16px; }
.home-col { display: grid; gap: 16px; align-content: start; min-width: 0; }
@media (max-width: 400px) { :root[data-text='xlarge'] .tiles { grid-template-columns: minmax(0, 1fr); } }
@media (min-width: 768px) { .home-grid { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 24px; align-items: start; } }

.btn-main { display: flex; align-items: center; justify-content: center; gap: 10px; text-decoration: none; padding: 10px 18px; line-height: 1.15; text-align: center; }
.fishy-card { display: grid; gap: 10px; padding: 12px 12px 14px; border-radius: 26px; background: var(--b-pesca); }
.fishy-card.fc-stay { background: var(--dgb); }
.fc-top { display: flex; align-items: center; gap: 10px; }
.fc-fish { flex: none; }
.fc-say { margin: 0; font-size: 1.06rem; font-weight: 800; line-height: 1.3; color: var(--fg); min-width: 0; overflow-wrap: break-word; }

.ongoing { display: grid; gap: 10px; padding: 14px; border-radius: 26px; background: var(--b-pesca); border: 3px solid var(--sun); }
.on-top { display: flex; align-items: center; gap: 12px; }
.on-thumb { width: 64px; height: 64px; border-radius: 18px; display: flex; align-items: center; justify-content: center; flex: none; background: var(--b-casa); color: var(--ac); }
.on-txt { display: flex; flex-direction: column; min-width: 0; color: var(--fg); }
.on-eyebrow { font-weight: 700; font-size: 0.95rem; line-height: 1.25; }
.on-name { font-family: var(--font-display); font-weight: 800; font-size: 1.4rem; line-height: 1.1; overflow-wrap: break-word; }
.on-sum { font-weight: 800; }

.tiles { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.tile { display: flex; flex-direction: column; justify-content: space-between; gap: 14px; min-height: 110px; padding: 14px; border-radius: 24px; color: var(--fg); text-decoration: none; }
.tile:focus-visible, .req:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
.tile-o { width: 48px; height: 48px; border-radius: 50%; background: var(--sf); display: flex; align-items: center; justify-content: center; }
.tile-t { font-weight: 800; font-size: 1.06rem; line-height: 1.2; overflow-wrap: break-word; }
.req { display: flex; align-items: center; gap: 10px; min-height: 56px; padding: 8px 16px; border-radius: 20px; background: var(--sf); border: 2px solid var(--bd2); color: var(--fg); font-weight: 800; text-decoration: none; }
.req span:nth-of-type(1) { flex: 1; }
.see-all { display: flex; align-items: center; justify-content: center; gap: 10px; width: 100%; min-height: 58px; border-radius: 20px; font-size: 1.06rem; font-weight: 800; }
</style>

<style>
@media (min-width: 1024px) { html.desk-side .desk-only { display: block; } }
</style>
