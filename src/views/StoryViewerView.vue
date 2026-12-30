<template>
  <!-- La tua storia (F16): una pagina, non lo schermo intero -->
  <div v-if="isOwn" class="am am-bar-sm">
    <PageHeader :title="t('amici.story.title')" :subtitle="stories.length ? t('amici.story.left', { n: hoursLeft }, hoursLeft) : ''" back="/board" tone="amici" />
    <div v-if="loading" class="state-center"><div class="m-spinner"></div></div>
    <template v-else-if="!stories.length">
      <p class="sx-card sx-p">{{ t('stories.noStories') }}</p>
      <RouterLink to="/story/new" class="sx-btn sx-btn-main"><Plus :size="22" aria-hidden="true" /> {{ t('amici.story.another') }}</RouterLink>
    </template>
    <template v-else>
      <div class="am-spre" :style="current.media?.type === 'photo' ? { backgroundImage: `url(${current.media.url})` } : null">
        <video v-if="current.media?.type === 'video'" :key="current._id" :src="current.media.url" class="am-spre-v" controls playsinline></video>
        <div class="am-spre-st">
          <StorySticker v-for="s in current.stickers" :key="s._id" :sticker="s" />
        </div>
      </div>
      <div v-if="stories.length > 1" class="am-two">
        <button type="button" class="sx-btn" :disabled="index === 0" @click="index--"><ChevronLeft :size="20" aria-hidden="true" /> {{ t('amici.story.prevOne') }}</button>
        <button type="button" class="sx-btn" :disabled="index >= stories.length - 1" @click="index++">{{ t('amici.story.nextOne') }} <ChevronRight :size="20" aria-hidden="true" /></button>
      </div>
      <p v-if="stories.length > 1" class="sx-note" role="status">{{ t('amici.story.nOfM', { n: index + 1, m: stories.length }) }}</p>
      <div class="sx-card am-views">
        <span class="sx-o sx-o-sea" aria-hidden="true"><Eye :size="24" /></span>
        <b>{{ t('amici.story.seenBy', { n: current.viewCount || 0 }, current.viewCount || 0) }}</b>
      </div>
      <RouterLink v-if="dayStk" :to="`/session/${dayStk.session}`" class="am-day">
        <span class="sx-o sx-o-sea" aria-hidden="true"><CalendarDays :size="24" /></span>
        <span class="sx-rt"><b>{{ t('stories.openSession') }}</b><span v-if="place">{{ place }}</span></span>
        <ChevronRight class="sx-chev" :size="24" aria-hidden="true" />
      </RouterLink>
      <RouterLink to="/story/new" class="sx-btn"><Plus :size="20" aria-hidden="true" /> {{ t('amici.story.another') }}</RouterLink>
      <button type="button" class="sx-btn am-btn-dg" @click="removeStory"><Trash2 :size="20" aria-hidden="true" /> {{ t('amici.story.deleteIt') }}</button>
    </template>
  </div>

  <!-- La storia di un altro (F5): schermo intero, con i gesti di sempre -->
  <div v-else class="viewer" :class="{ dragging: dragMode }" :style="dragStyle" @keydown.esc="close" @keydown.left="prev" @keydown.right="next" tabindex="-1" ref="root"
    @pointerdown="onDown" @pointermove="onMove" @pointerup="onUp" @pointercancel="onCancel" @contextmenu.prevent>
    <div v-if="loading" class="center"><div class="m-spinner"></div></div>
    <div v-else-if="!stories.length" class="center">
      <p>{{ t('stories.noStories') }}</p>
      <button type="button" class="vw-pill" @click="close">{{ t('stories.close') }}</button>
    </div>

    <div v-else class="stage" :key="stageKey" :class="enterClass">
      <div class="bg" :key="current._id" :class="{ plain: !current.media }">
        <template v-if="current.media?.type === 'photo'">
          <img class="blur" :src="current.media.url" alt="" aria-hidden="true" />
          <img class="main" :src="current.media.url" alt="" />
        </template>
        <video v-else-if="current.media?.type === 'video'" ref="video" :key="current._id" :src="current.media.url" autoplay playsinline @timeupdate="onVideoTime" @ended="next"></video>
        <svg v-else class="iso" viewBox="0 0 400 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
          <g fill="none" stroke="#7dd3fc" stroke-width="1.5"><path opacity=".2" d="M-40 140C120 60 300 100 420 240" /><path opacity=".14" d="M-60 600C80 420 300 460 440 680" /></g>
        </svg>
      </div>

      <header class="head">
        <div class="bars" aria-hidden="true">
          <span v-for="(s, i) in stories" :key="s._id" class="bar"><i :style="{ transform: `scaleX(${i < index ? 1 : i === index ? progress : 0})` }"></i></span>
        </div>
        <div class="top">
          <RouterLink :to="profileTo" class="avatar" :aria-label="author?.displayName" @click="paused = true"><UserAvatar :user="author" :size="48" plain /></RouterLink>
          <span class="who"><strong>{{ author?.displayName }}</strong><small>{{ ago(current.createdAt) }}<template v-if="place"> · {{ place }}</template></small></span>
          <button type="button" class="vw-pill" @click="close"><X :size="20" aria-hidden="true" /> {{ t('stories.close') }}</button>
        </div>
      </header>

      <footer class="bottom">
        <div v-if="current.stickers?.length" class="cap">
          <component :is="s.session ? RouterLink : 'p'" v-for="s in current.stickers" :key="s._id" :to="s.session ? `/session/${s.session}` : undefined" class="cap-l" :class="s.kind"><span v-if="s.kind === 'catch'" class="cap-e">{{ t('stories.hookLabel') }}</span> {{ s.label }}<small v-if="s.subtitle"> · {{ s.subtitle }}</small></component>
        </div>
        <div class="walk">
          <button type="button" class="vw-pill" @click="prev"><ChevronLeft :size="20" aria-hidden="true" /> {{ t('amici.story.prevOne') }}</button>
          <button type="button" class="vw-pill" @click="next">{{ t('amici.story.nextOne') }} <ChevronRight :size="20" aria-hidden="true" /></button>
        </div>
        <form class="reply" @submit.prevent="sendReply">
          <label class="sr-only" for="story-reply">{{ t('stories.reply', { name: author?.displayName || '' }) }}</label>
          <input id="story-reply" v-model="reply" type="text" class="vw-inp" :placeholder="t('stories.reply', { name: author?.displayName || '' })" autocomplete="off" @focus="paused = true" @blur="paused = false" />
          <button v-if="reply.trim()" type="submit" class="vw-btn vw-send">{{ t('amici.story.send') }}</button>
          <button v-else type="button" class="vw-btn" :class="{ on: current.liked }" :aria-pressed="current.liked" @click="like"><Heart :size="22" :fill="current.liked ? 'currentColor' : 'none'" aria-hidden="true" /> {{ t('stories.like') }}</button>
        </form>
      </footer>
    </div>
  </div>
</template>

<script setup>
import { confirmDialog } from '../composables/useConfirm.js'
import { ref, computed, watch, onMounted, onBeforeUnmount } from 'vue'
import { useRoute, useRouter, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { X, Heart, Plus, Trash2, Eye, CalendarDays, ChevronRight, ChevronLeft } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import UserAvatar from '../components/UserAvatar.vue'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/amici-simple.css'
import api from '../utils/api.js'
import StorySticker from '../components/StorySticker.vue'
import { useAuthStore } from '../stores/auth.js'
import { useStoryStore } from '../stores/stories.js'
import { useToast } from '../composables/useToast.js'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const auth = useAuthStore()
const store = useStoryStore()
const { toast } = useToast()

const DURATION = 5000
const HOLD_MS = 220      // tenere premuto oltre questo tempo = pausa
const SLOP = 10          // sotto questa distanza (px) è un tap, non un gesto
const CLOSE_DIST = 110   // swipe giù: distanza minima per chiudere
const USER_DIST = 70     // swipe laterale: distanza minima per cambiare utente
const loading = ref(true)
const author = ref(null)
const profileTo = computed(() => isOwn.value ? '/board' : `/users/${author.value?._id || ''}`)
const stories = ref([])
const index = ref(0)
const progress = ref(0)
const paused = ref(false)
const reply = ref('')
const video = ref(null)
const root = ref(null)
let timer = null
const enterClass = ref('')
const stageKey = ref('')
const cache = new Map()   // utenti già scaricati: il cambio è istantaneo, senza schermo vuoto
let startAtEnd = false
let loadToken = 0

const meId = computed(() => String(auth.user?._id || auth.user?.id))
const isOwn = computed(() => String(route.params.userId) === meId.value)
const current = computed(() => stories.value[index.value])
const hoursLeft = computed(() => {
  const c = current.value
  if (!c) return 0
  return Math.max(0, Math.ceil((new Date(c.createdAt).getTime() + 86400000 - Date.now()) / 3600000))
})
const dayStk = computed(() => current.value?.stickers?.find(x => x.session) || null)
const place = computed(() => current.value?.stickers?.find(s => s.kind === 'place')?.label || '')

function ago(d) {
  const mins = Math.max(0, Math.round((Date.now() - new Date(d).getTime()) / 60000))
  if (mins < 1) return t('stories.justNow')
  return mins < 60 ? t('stories.agoMin', { n: mins }) : t('stories.ago', { n: Math.round(mins / 60) })
}

async function fetchCached(id) {
  const key = String(id)
  if (!cache.has(key)) cache.set(key, store.fetchUser(key).catch(e => { cache.delete(key); throw e }))
  return cache.get(key)
}
function prefetchNeighbours() {
  for (const step of [1, -1]) {
    const id = neighbour(step)
    if (!id) continue
    fetchCached(id).then(d => { const m = d?.stories?.[0]?.media; if (m?.type === 'photo') new Image().src = m.url }).catch(() => {})
  }
}

async function load(userId) {
  const token = ++loadToken
  // Se c'è già una storia a schermo la teniamo finché la nuova non è pronta: niente schermo vuoto tra un utente e l'altro.
  if (!stories.value.length) loading.value = true
  try {
    const data = await fetchCached(userId)
    if (token !== loadToken) return
    author.value = data.author
    stories.value = data.stories
    const firstUnseen = stories.value.findIndex(s => !s.seen)
    index.value = startAtEnd ? stories.value.length - 1 : (firstUnseen > -1 ? firstUnseen : 0)
    progress.value = 0
    stageKey.value = String(userId)
  } catch { if (token === loadToken) { stories.value = []; author.value = null } }
  if (token !== loadToken) return
  startAtEnd = false
  loading.value = false
  root.value?.focus()
  prefetchNeighbours()
}

onMounted(async () => {
  if (!store.groups.length) store.fetchRail()
  document.addEventListener('visibilitychange', onVisibility)
  startTimer()
})
watch(() => route.params.userId, id => { if (id) load(id) }, { immediate: true })
function onVisibility() { hidden = document.hidden }
let hidden = false
onBeforeUnmount(() => { clearInterval(timer); clearTimeout(holdTimer); document.removeEventListener('visibilitychange', onVisibility) })

// Osserva la storia corrente (non solo l'indice): al primo caricamento l'indice
// può restare 0 e un watch sull'indice non scatterebbe, quindi la prima storia
// non verrebbe mai segnata come vista.
watch(() => current.value?._id, () => {
  progress.value = 0
  if (current.value && !current.value.seen) { store.markViewed(current.value._id); current.value.seen = true }
}, { immediate: true })

function startTimer() {
  clearInterval(timer)
  timer = setInterval(() => {
    if (paused.value || hidden || !current.value) return
    if (current.value.media?.type === 'video') return
    progress.value += 50 / DURATION
    if (progress.value >= 1) next()
  }, 50)
}
function onVideoTime() {
  const v = video.value
  if (v?.duration) progress.value = v.currentTime / v.duration
}
// Sequenza degli utenti come nella fila: la tua storia, poi le altre.
const order = computed(() => {
  const gs = store.groups
  return [...gs.filter(g => g.own), ...gs.filter(g => !g.own)].map(g => String(g.author._id))
})
// L'elenco degli utenti può arrivare dopo la prima storia: appena c'è, scalda i vicini.
watch(order, () => { if (!loading.value) prefetchNeighbours() })
function neighbour(step) {
  const i = order.value.indexOf(String(route.params.userId))
  return i < 0 ? null : order.value[i + step] || null
}
function goUser(step) {
  const id = neighbour(step)
  if (!id) return false
  enterClass.value = step > 0 ? 'enter-next' : 'enter-prev'
  startAtEnd = step < 0
  router.replace(`/stories/${id}`)
  return true
}
function next() {
  if (index.value < stories.value.length - 1) index.value++
  else if (!goUser(1)) close()
}
function prev() {
  if (index.value > 0) index.value--
  else if (progress.value > 0.05 || !goUser(-1)) progress.value = 0
}
function close() { router.back() }

// ── Gesti: tap ai lati, tieni premuto per fermare, swipe laterale = utente, swipe giù = chiudi ──
const dragMode = ref(null)   // 'x' | 'y' | null
const dragX = ref(0)
const dragY = ref(0)
const dragStyle = computed(() => {
  if (dragMode.value === 'y') {
    const k = Math.min(1, Math.max(0, dragY.value) / 400)
    return { transform: `translateY(${Math.max(0, dragY.value)}px) scale(${1 - (1 - 0.94) * k})`, borderRadius: `${k * 24}px` }
  }
  if (dragMode.value === 'x') return { transform: `translateX(${dragX.value * 0.5}px)` }
  return null
})
let g = null
let holdTimer = null
let holding = false

function pauseHold(on) {
  holding = on
  paused.value = on
  const v = video.value
  if (v) on ? v.pause() : v.play?.().catch(() => {})
}
function onDown(e) {
  if (e.button > 0 || !e.isPrimary || loading.value || !stories.value.length) return
  if (e.target.closest('.head, .bottom, .stickers a')) return
  g = { x: e.clientX, y: e.clientY, t: performance.now(), id: e.pointerId }
  clearTimeout(holdTimer)
  holdTimer = setTimeout(() => pauseHold(true), HOLD_MS)
}
function onMove(e) {
  if (!g || e.pointerId !== g.id) return
  const dx = e.clientX - g.x, dy = e.clientY - g.y
  if (!dragMode.value) {
    if (Math.hypot(dx, dy) < SLOP) return
    clearTimeout(holdTimer)
    dragMode.value = Math.abs(dy) > Math.abs(dx) ? 'y' : 'x'
    if (dragMode.value === 'y' && dy < 0) { dragMode.value = null; g = null; if (holding) pauseHold(false); return }
    root.value?.setPointerCapture?.(e.pointerId)
    paused.value = true
  }
  dragX.value = dx; dragY.value = dy
}
function endGesture() { clearTimeout(holdTimer); g = null; dragMode.value = null; dragX.value = 0; dragY.value = 0 }
function onUp(e) {
  if (!g || e.pointerId !== g.id) return
  const dx = e.clientX - g.x, dy = e.clientY - g.y
  const mode = dragMode.value, wasHolding = holding
  const tap = !mode && !wasHolding
  const w = window.innerWidth
  endGesture()
  if (mode === 'y' && dy > CLOSE_DIST) { close(); return }
  if (mode === 'x' && Math.abs(dx) > USER_DIST) {
    paused.value = false
    if (!goUser(dx < 0 ? 1 : -1)) { /* nessun altro utente: resta qui */ }
    return
  }
  pauseHold(false)
  if (tap) (e.clientX < w * 0.35 ? prev : next)()
}
function onCancel() { endGesture(); pauseHold(false) }

async function like() {
  const liked = await store.toggleLike(current.value._id)
  if (liked !== null) current.value.liked = liked
}

async function sendReply() {
  const text = reply.value.trim()
  if (!text) return
  try {
    const { data: conv } = await api.get(`/chat/with/${route.params.userId}`)
    await api.post(`/chat/${conv._id}/messages`, { body: `↩ ${t('stories.replyPrefix')}: ${text}` })
    reply.value = ''
    toast(t('stories.replySent'), { type: 'success' })
  } catch (e) {
    toast(e.response?.data?.error || e.message, { type: 'error' })
  }
}

async function removeStory() {
  if (!(await confirmDialog(t('stories.deleteConfirm')))) return
  await store.remove(current.value._id)
  stories.value.splice(index.value, 1)
  if (!stories.value.length) close(); else if (index.value >= stories.value.length) index.value = stories.value.length - 1
}
</script>

<style scoped>
.viewer { position: fixed; inset: 0; z-index: 250; background: #000; color: #fff; outline: none; overflow: hidden;
  touch-action: none; -webkit-user-select: none; user-select: none; -webkit-touch-callout: none;
  transition: transform var(--motion-base) var(--ease-spring); }
.viewer.dragging { transition: none; }
.stage { position: absolute; inset: 0; }
.stage.enter-next { animation: story-in-next var(--motion-slow) var(--ease-enter); }
.stage.enter-prev { animation: story-in-prev var(--motion-slow) var(--ease-enter); }
.bg { animation: story-fade var(--motion-fast) var(--ease-enter); }
@keyframes story-fade { from { opacity: 0; } }
@keyframes story-in-next { from { opacity: 0; transform: translateX(var(--dist-lg)); } }
@keyframes story-in-prev { from { opacity: 0; transform: translateX(calc(var(--dist-lg) * -1)); } }
.vw-inp { -webkit-user-select: text; user-select: text; }
.center { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px; }
.bg { position: absolute; inset: 0; background: radial-gradient(120% 80% at 70% 0%, #1b3a5c, #0b1623); }
.bg img, .bg video { width: 100%; height: 100%; object-fit: cover; display: block; }
.bg img { position: absolute; inset: 0; }
.bg img.blur { filter: blur(28px) brightness(.7); transform: scale(1.15); }
.bg img.main { object-fit: contain; }
.iso { width: 100%; height: 100%; }
/* in alto e in basso due barre scure piene: il testo si legge su qualsiasi foto */
.head { position: absolute; left: 0; right: 0; top: 0; z-index: 4; background: #3d3128; padding: calc(12px + env(safe-area-inset-top)) 16px 14px; display: grid; gap: 12px; }
.bars { display: flex; gap: 8px; }
.bar { flex: 1; height: 8px; border-radius: 5px; background: rgba(255,255,255,.28); overflow: hidden; }
.bar i { display: block; height: 100%; background: #fff; transform-origin: left; will-change: transform; border-radius: 5px; }
.top { display: flex; align-items: center; gap: 12px; }
.avatar { flex: none; display: block; border-radius: 50%; }
.who { flex: 1; min-width: 0; display: flex; flex-direction: column; }
.who-name { color: inherit; text-decoration: none; }
.who strong { font-size: 1.15rem; font-weight: 800; overflow-wrap: break-word; }
.who small { font-size: 1rem; opacity: .9; overflow-wrap: break-word; }
.vw-pill { flex: none; display: inline-flex; align-items: center; justify-content: center; gap: 6px; min-height: 52px; padding: 0 20px; border-radius: 999px; border: 2px solid #fff; background: none; color: #fff; font: inherit; font-weight: 800; cursor: pointer; }
.bottom { position: absolute; left: 0; right: 0; bottom: 0; padding: 16px 16px calc(16px + env(safe-area-inset-bottom)); z-index: 4; background: #3d3128; display: grid; gap: 12px; }
.cap { display: grid; gap: 4px; }
.walk { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.walk .vw-pill { min-height: 48px; }
.cap-l { margin: 0; color: #fff; text-decoration: none; font-weight: 800; font-size: 1.3rem; line-height: 1.2; overflow-wrap: break-word; }
a.cap-l { display: block; padding: 12px 0; text-decoration: underline; text-underline-offset: 4px; }
.cap-l.place, .cap-l.water { font-size: 1.06rem; font-weight: 700; }
.cap-e { display: inline-block; font-size: 15px; font-weight: 800; color: #ffd37a; }
.cap-l small { font-size: 1rem; font-weight: 600; opacity: .9; }
.reply { display: flex; align-items: stretch; gap: 12px; }
.vw-inp { flex: 1; min-width: 0; min-height: 64px; padding: 0 18px; border-radius: 20px; border: 2px solid #fff; background: none; color: #fff; font: inherit; font-size: 1.06rem; font-weight: 600; box-sizing: border-box; }
.vw-inp::placeholder { color: rgba(255,255,255,.92); opacity: 1; }
.vw-inp:focus { outline: 3px solid #ffd37a; outline-offset: 2px; }
.vw-btn { flex: none; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; min-width: 96px; min-height: 64px; padding: 4px 12px; border-radius: 20px; border: 2px solid #fff; background: none; color: #fff; font: inherit; font-size: 1rem; font-weight: 800; cursor: pointer; }
.vw-btn.on { background: #fff; color: #3d3128; }
.vw-send { background: var(--pb); border-color: var(--pb); color: var(--onp); }
.vw-btn:focus-visible, .vw-pill:focus-visible { outline: 3px solid #ffd37a; outline-offset: 2px; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
.am-views { display: flex; align-items: center; flex-direction: row; gap: 14px; font-size: 1.3rem; }
</style>
