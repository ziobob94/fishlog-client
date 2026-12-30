<template>
  <div class="gs-page gs-detail">
    <div v-if="store.loading && !session" class="state-center"><div class="m-spinner"></div></div>

    <template v-else-if="!session">
      <PageHeader :title="t('giornate.day.notFound')" back="/sessions" tone="gior" />
      <div class="gs-empty">
        <Fishy expr="perplesso" :size="120" />
        <p>{{ store.error ? t('giornate.day.loadError') : t('giornate.day.notFoundText') }}</p>
        <button v-if="store.error" type="button" class="sx-btn m-press" @click="reload"><RefreshCw :size="22" aria-hidden="true" /> {{ t('giornate.day.retry') }}</button>
        <RouterLink to="/sessions" class="sx-btn m-press"><ChevronLeft :size="22" aria-hidden="true" /> {{ t('giornate.day.back') }}</RouterLink>
      </div>
    </template>

    <template v-else>
      <div v-if="session._pending" class="fs-banner" role="status"><Hourglass :size="22" aria-hidden="true" /><span>{{ t('offline.sessionPendingNotice') }}</span></div>

      <!-- D11: Tutti i numeri -->
      <template v-if="view === 'numeri'">
        <PageHeader :title="t('giornate.day.allNumbers')" :subtitle="subLine" back tone="gior" />
        <section v-for="g in numberGroups" :key="g.id" class="gs-group">
          <h2 class="sx-h">{{ g.title }}</h2>
          <ul class="sx-kv"><li v-for="r in g.rows" :key="r.l"><span>{{ r.l }}</span><b>{{ r.v }}</b></li></ul>
        </section>
        <p v-if="!numberGroups.length" class="sx-note">{{ t('giornate.numbers.none') }}</p>
        <RouterLink v-if="isOwner && !session._pending" :to="`/session/${session._id}/edit`" class="sx-btn m-press"><Pencil :size="22" aria-hidden="true" /> {{ t('giornate.day.change') }}</RouterLink>
      </template>

      <!-- D17: Foto e video della giornata -->
      <template v-else-if="view === 'foto'">
        <PageHeader :title="t('giornate.photo.title')" :subtitle="t('giornate.photo.sub')" back tone="gior" />
        <MediaUploader :session-id="session._id" :media="session.media || []" @update="reload" />
      </template>

      <!-- D3: Un pesce -->
      <template v-else-if="view === 'pesce'">
        <PageHeader :title="theCatch ? theCatch.species : t('giornate.catch.gone')" :subtitle="theCatch ? catchWhen : ''" back tone="gior" />
        <div v-if="!theCatch" class="gs-empty"><Fishy expr="perplesso" :size="120" /><p>{{ t('giornate.catch.goneText') }}</p></div>
        <template v-else>
          <CatchGallery v-if="catchMedia.length" ref="catchGal" variant="hero" :media="theCatch.media" :can-delete="canEditCatch" :meta="viewerMeta(theCatch)" @remove="removeCatchMedia(theCatch, $event)" />
          <div v-else class="gs-hero gs-hero-art"><img v-if="artOf(theCatch.species)" :src="artOf(theCatch.species)" alt="" /><Fish v-else :size="72" aria-hidden="true" /></div>

          <div v-if="catchMedia.length > 1 || canEditCatch" class="gs-thumbs">
            <button v-for="(m, i) in catchMedia" :key="m._id || m.url" type="button" class="gs-th" :class="{ on: i === 0 }" :aria-label="t('catchGallery.open', { n: i + 1, total: catchMedia.length })" @click="catchGal?.open(i, $event.currentTarget)"><CatchThumb :media="[m]" fluid /></button>
            <MediaUploader v-if="canEditCatch" class="gs-th" variant="tile" :session-id="session._id" :media="theCatch.media || []" :upload-url="`/media/upload/${session._id}/catch/${theCatch._id}`" :item-base-url="`/media/${session._id}/catch/${theCatch._id}`" @update="reload" />
          </div>

          <div v-if="theCatch.lengthCm != null || theCatch.weightKg != null" class="gs-tiles">
            <div v-if="theCatch.lengthCm != null"><b>{{ num(theCatch.lengthCm) }}<small>cm</small></b><span>{{ t('giornate.catch.length') }}</span></div>
            <div v-if="theCatch.weightKg != null"><b>{{ num(theCatch.weightKg) }}<small>kg</small></b><span>{{ t('giornate.catch.weight') }}</span></div>
          </div>

          <ul class="sx-list" role="list">
            <li>
              <div class="sx-row">
                <span class="sx-o sx-o-sun" aria-hidden="true"><Heart :size="24" /></span>
                <span class="sx-rt"><b>{{ theCatch.released ? t('giornate.catch.released') : t('giornate.catch.kept') }}</b><span>{{ theCatch.released ? t('giornate.catch.releasedSub') : t('giornate.catch.keptSub') }}</span></span>
              </div>
            </li>
            <li v-if="rank">
              <RouterLink :to="rankLink" class="sx-row m-press">
                <span class="sx-o sx-o-sun" aria-hidden="true"><Trophy :size="24" /></span>
                <span class="sx-rt"><b>{{ rank === 1 ? t('giornate.catch.rank1', { sp: theCatch.species.toLowerCase() }) : t('giornate.catch.rankN', { n: rank }) }}</b><span>{{ t('giornate.catch.rankSub') }}</span></span>
                <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
              </RouterLink>
            </li>
            <li>
              <RouterLink :to="`/species/${encodeURIComponent(theCatch.species)}`" class="sx-row m-press">
                <span class="sx-o" aria-hidden="true"><BookOpen :size="24" /></span>
                <span class="sx-rt"><b>{{ t('giornate.catch.about') }}</b><span>{{ t('giornate.catch.aboutSub') }}</span></span>
                <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
              </RouterLink>
            </li>
          </ul>

          <section v-if="catchRows.length" class="gs-group">
            <h2 class="sx-h">{{ t('giornate.catch.details') }}</h2>
            <ul class="sx-kv"><li v-for="r in catchRows" :key="r.l"><span>{{ r.l }}</span><b>{{ r.v }}</b></li></ul>
          </section>
          <section v-if="theCatch.notes" class="sx-card"><h2 class="sx-t">{{ t('giornate.catch.notes') }}</h2><p class="sx-p gs-pre">{{ theCatch.notes }}</p></section>

          <RouterLink v-if="canEditCatch" :to="`/session/${session._id}/catch/${catchIndex}`" class="sx-btn m-press"><Pencil :size="22" aria-hidden="true" /> {{ t('giornate.catch.fix') }}</RouterLink>
          <button v-if="canEditCatch" type="button" class="fs-link fs-link-dg" @click="askDelCatch = true">{{ t('giornate.catch.del') }}</button>
          <AskSheet v-model="askDelCatch" :title="t('giornate.catch.askTitle')" :text="t('giornate.catch.askText')" :safe="t('giornate.catch.askKeep')" :risky="t('giornate.catch.askYes')" :busy="busy" @yes="deleteCatch" />
        </template>
      </template>

      <!-- D2: Una giornata -->
      <template v-else>
        <PageHeader :title="title" :subtitle="subLine" back="/sessions" tone="gior" />

        <div v-if="change" class="fs-banner" role="status">
          <Check :size="22" aria-hidden="true" /><span>{{ t(`catchPage.${change.kind}`) }}</span>
          <button type="button" :disabled="undoing" @click="undoChange">{{ t('giornate.day.undo') }}</button>
        </div>

        <CatchGallery v-if="allMedia.length" variant="hero" :media="allMedia" :meta="{ title, when: subLine }" />
        <div v-else class="gs-hero gs-hero-art"><img v-if="heroArt" :src="heroArt" alt="" /><Fish v-else :size="72" aria-hidden="true" /></div>

        <div class="gs-tiles">
          <div><b>{{ session.catches?.length ?? session.totalCatches ?? 0 }}</b><span>{{ t('giornate.day.fish') }}</span></div>
          <div v-if="kgTotal > 0"><b>{{ kgLabel(kgTotal) }}</b><span>{{ t('giornate.day.kg') }}</span></div>
          <div v-if="duration"><b>{{ duration.value }}</b><span>{{ t(`giornate.day.${duration.unit}`) }}</span></div>
        </div>

        <section v-if="session.rating || session.notes" class="sx-card gs-how">
          <div v-if="session.rating" class="fs-fishycard">
            <Fishy :expr="session.rating >= 3 ? 'contento' : 'riposo'" :size="84" />
            <div>
              <h2>{{ t(`fishing.close.h${session.rating}`) }}</h2>
              <div class="gs-stars" role="img" :aria-label="`${session.rating}/5`">
                <svg v-for="n in 5" :key="n" viewBox="0 0 24 24" :class="{ on: n <= session.rating }" aria-hidden="true"><path d="M12 3l2.7 5.8 6.3.7-4.7 4.3 1.3 6.2L12 16.9 6.4 20l1.3-6.2L3 9.5l6.3-.7z" /></svg>
              </div>
            </div>
          </div>
          <h2 v-else class="sx-t">{{ t('giornate.day.notes') }}</h2>
          <p v-if="session.notes" class="sx-p gs-pre">«{{ session.notes }}»</p>
        </section>

        <p v-if="session.record" class="sx-tip"><Trophy :size="22" aria-hidden="true" /><span>{{ t('giornate.day.record', { n: num(session.record.lengthCm) }) }}</span></p>

        <ul class="sx-kv">
          <li v-if="session.technique"><span>{{ t('giornate.day.kind') }}</span><b>{{ cap(session.technique) }}</b></li>
          <li><span>{{ t('giornate.day.seen') }}</span><b>{{ seenLabel }}</b></li>
        </ul>

        <section class="gs-group" id="section-catches">
          <h2 class="sx-h">{{ t('giornate.day.fishHead') }}</h2>
          <p v-if="!session.catches?.length" class="sx-note">{{ t('giornate.day.noFish') }}</p>
          <ul v-else class="sx-list" role="list">
            <li v-for="(c, ci) in session.catches" :key="c._id || ci" :ref="el => { if (c._id && c._id === change?.catchId) hlEl = el }" :class="{ 'gs-hl': c._id && c._id === change?.catchId }">
              <button type="button" class="sx-row m-press" @click="openCatch(c)">
                <FishThumb :species="c.species" :media="c.media" />
                <span class="sx-rt"><b>{{ c.species }}</b><span class="gs-sum">{{ catchSummary(c) }}</span><span v-if="c.time">{{ t('giornate.day.at', { time: clock(c.time) }) }}</span></span>
                <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
              </button>
            </li>
          </ul>
          <RouterLink v-if="canAddCatch" :to="`/session/${session._id}/catch/new`" class="sx-btn m-press"><Plus :size="22" aria-hidden="true" /> {{ t('giornate.day.addFish') }}</RouterLink>
        </section>

        <section v-if="seaWeather.length" class="gs-group">
          <h2 class="sx-h">{{ t('giornate.day.seaWeather') }}</h2>
          <ul class="sx-list" role="list">
            <li v-for="r in seaWeather" :key="r.k">
              <div class="sx-row">
                <span class="sx-o" :class="r.cls" aria-hidden="true"><component :is="r.icon" :size="24" /></span>
                <span class="sx-rt"><b>{{ r.t }}</b><span>{{ r.s }}</span></span>
              </div>
            </li>
          </ul>
        </section>
        <RouterLink v-if="numberGroups.length" :to="{ query: { numeri: '1' } }" class="sx-btn m-press"><Gauge :size="22" aria-hidden="true" /> {{ t('giornate.day.allNumbers') }}</RouterLink>

        <MapDisplay v-if="session.location?.coords?.lat && session.location?.coords?.lng" :lat="session.location.coords.lat" :lng="session.location.coords.lng" class="gs-map" :aria-label="t('giornate.day.mapAlt')" />

        <ul v-if="isOwner && !session._pending" class="sx-list" role="list"><li>
          <RouterLink :to="{ query: { foto: '1' } }" class="sx-row m-press">
            <span class="sx-o sx-o-sun" aria-hidden="true"><Camera :size="24" /></span>
            <span class="sx-rt"><b>{{ t('giornate.day.photoRow') }}</b><span>{{ dayMediaN ? t('giornate.day.photoRowSub', { n: dayMediaN }) : t('giornate.day.photoRowNone') }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </RouterLink>
        </li></ul>

        <div v-if="isOwner" class="fs-two gs-pair">
          <RouterLink :to="`/session/${session._id}/edit`" class="sx-btn m-press"><Pencil :size="22" aria-hidden="true" /> {{ t('giornate.day.change') }}</RouterLink>
          <button v-if="!session._pending" type="button" class="sx-btn m-press" @click="showShare = true"><Share2 :size="22" aria-hidden="true" /> {{ t('giornate.day.send') }}</button>
        </div>
      </template>
    </template>

    <ShareSessionSheet v-if="showShare" :session="session" @close="showShare = false" @changed="onShareChanged" />
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch, nextTick } from 'vue'
import { useRoute, useRouter, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Hourglass, Share2, Pencil, Camera, ChevronLeft, ChevronRight, Plus, Fish, Check, Trophy, Heart, BookOpen, Gauge, RefreshCw, Sun, Waves, Droplets } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import FishThumb from '../components/fishing/FishThumb.vue'
import MediaUploader from '../components/MediaUploader.vue'
import CatchThumb from '../components/CatchThumb.vue'
import CatchGallery from '../components/CatchGallery.vue'
import MapDisplay from '../components/MapDisplay.vue'
import ShareSessionSheet from '../components/ShareSessionSheet.vue'
import AskSheet from '../components/giornate/AskSheet.vue'
import { lastCatchChange, clearLastCatchChange, setLastCatchChange } from '../composables/useUndoCatch.js'
import { useToast } from '../composables/useToast.js'
import { useSessionStore } from '../stores/sessions.js'
import { useUserStore } from '../stores/users.js'
import { useAuthStore } from '../stores/auth.js'
import { visibleMedia } from '../utils/catchMedia.js'
import { sessionMinutes } from '../utils/sessionTime.js'
import { waveDistance, windState } from '../utils/sea.js'
import { fishArtUrl } from '../utils/fishArt.js'
import { num, cap, kgLabel, totalKg, dayLong, clock, durationTile, windName, metres, seconds } from '../utils/giornate.js'
import api from '../utils/api.js'
import { confirmDialog } from '../composables/useConfirm.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/giornate-simple.css'

const { t } = useI18n()
const store  = useSessionStore()
const users  = useUserStore()
const auth   = useAuthStore()
const route  = useRoute()
const router = useRouter()
const { toast } = useToast()

// Solo l'autore può modificare/eliminare (il server applica lo stesso controllo).
// Le uscite offline in coda non hanno ancora un autore dal server: sono sempre mie.
const isOwner = computed(() => {
  const s = store.current
  if (!s) return false
  if (s._pending || !s.userId) return true
  const me = auth.user?._id || auth.user?.id
  return String(s.userId?._id || s.userId) === String(me)
})
const session = computed(() => store.current)
const showShare = ref(false)
const busy = ref(false)
function onShareChanged(token) { if (store.current) store.current = { ...store.current, shareToken: token || undefined } }

// Una sola pagina con quattro viste: la giornata (D2), un pesce (D3), tutti i numeri (D11), foto e video (D17).
// Stanno nell'indirizzo (?pesce=, ?numeri=, ?foto=) così «Indietro» torna alla vista prima.
const view = computed(() => route.query.pesce ? 'pesce' : route.query.numeri ? 'numeri' : route.query.foto ? 'foto' : 'giornata')
function openCatch(c) { router.push({ query: { pesce: c._id || String(session.value.catches.indexOf(c)) } }) }
function closeSub() { const q = { ...route.query }; delete q.pesce; router.replace({ query: q }) }

const title = computed(() => session.value?.title || session.value?.location?.name || t('session.untitled'))
const subLine = computed(() => {
  const s = session.value
  if (!s) return ''
  const day = dayLong(s.date)
  const from = clock(s.startTime), to = s.status === 'closed' ? clock(s.endTime) : ''
  const time = from && to ? t('giornate.day.timeFrom', { from, to }) : from ? t('giornate.day.timeFromOnly', { from }) : ''
  return [day, time].filter(Boolean).join(', ')
})
const kgTotal = computed(() => totalKg(session.value?.catches))
const duration = computed(() => durationTile(sessionMinutes(session.value)))
const dayMedia = computed(() => visibleMedia(session.value?.media))
const dayMediaN = computed(() => dayMedia.value.length)
const allMedia = computed(() => [...dayMedia.value, ...(session.value?.catches || []).flatMap(c => visibleMedia(c.media))])
const heroArt = computed(() => {
  const list = [...(session.value?.catches || [])].sort((a, b) => (Number(b.weightKg) || 0) - (Number(a.weightKg) || 0))
  return fishArtUrl(list[0]?.species)
})
const artOf = fishArtUrl
const seenLabel = computed(() => ({ private: t('giornate.day.seenPrivate'), users: t('giornate.day.seenUsers'), group: t('giornate.day.seenGroup') }[session.value?.visibility] || t('giornate.day.seenPrivate')))

// Solo sulle uscite concluse del proprietario: aggiungere/modificare un pesce non cambia lo stato della giornata.
const canAddCatch = computed(() => isOwner.value && session.value?.status === 'closed' && !session.value?._pending)

// ── Ultima modifica a un pesce: evidenzia e offre «Rimetti com'era» ──
const change = computed(() => lastCatchChange.value?.sessionId === route.params.id ? lastCatchChange.value : null)
const undoing = ref(false)
let hlEl = null, undoTimer = null
watch(change, async c => {
  clearTimeout(undoTimer)
  if (!c) return
  undoTimer = setTimeout(clearLastCatchChange, 12000)
  await nextTick()
  hlEl?.scrollIntoView?.({ block: 'center', behavior: window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' })
}, { immediate: true })
onBeforeUnmount(() => { clearTimeout(undoTimer); clearLastCatchChange() })
async function undoChange() {
  const c = change.value
  if (!c) return
  undoing.value = true
  const payload = { catches: c.previous.catches }
  if (c.previous.startTime !== undefined) payload.startTime = c.previous.startTime
  if (c.previous.endTime !== undefined) payload.endTime = c.previous.endTime
  const res = await store.updateSession(route.params.id, payload)
  undoing.value = false
  clearLastCatchChange()
  toast(res ? t('catchPage.undone') : t('catchPage.undoFailed'), { type: res ? 'success' : 'error' })
}

// ── Un pesce (D3) ──
const catchIndex = computed(() => {
  const id = String(route.query.pesce || ''), list = session.value?.catches || []
  const i = list.findIndex(c => c._id === id)
  return i >= 0 ? i : (/^\d+$/.test(id) && list[Number(id)] ? Number(id) : -1)
})
const theCatch = computed(() => (catchIndex.value >= 0 ? session.value.catches[catchIndex.value] : null))
const catchMedia = computed(() => visibleMedia(theCatch.value?.media))
const catchGal = ref(null)
const canEditCatch = computed(() => canAddCatch.value && !!theCatch.value)
const catchWhen = computed(() => [dayLong(session.value.date), theCatch.value?.time ? t('giornate.day.at', { time: clock(theCatch.value.time) }) : ''].filter(Boolean).join(', '))
function viewerMeta(c) {
  const parts = [c.lengthCm != null ? `${num(c.lengthCm)} cm` : '', c.weightKg != null ? `${num(c.weightKg)} kg` : ''].filter(Boolean)
  return { title: c.species, measures: parts.join(', '), when: [dayLong(session.value?.date), c.time ? clock(c.time) : '', session.value?.location?.name].filter(Boolean).join(', ') }
}
function catchSummary(c) {
  const parts = []
  if (c.lengthCm != null && c.lengthCm !== '') parts.push(`${num(c.lengthCm)} cm`)
  if (c.weightKg != null && c.weightKg !== '') parts.push(`${num(c.weightKg)} kg`)
  return parts.join(', ') || t('giornate.day.noMeasure')
}
const catchRows = computed(() => {
  const c = theCatch.value
  if (!c) return []
  const out = []
  const add = (k, v) => { if (v != null && v !== '') out.push({ l: t(`giornate.catch.${k}`), v }) }
  add('bait', [c.baitUsed, c.baitType].filter(Boolean).join(', '))
  add('presentation', c.baitPresentation)
  const m = c.distance != null && c.distance !== '' ? num(c.distance) : ''
  add('cast', m && c.direction ? t('giornate.catch.castTo', { m, dir: c.direction }) : m ? t('giornate.catch.castM', { m }) : c.direction ? t('giornate.catch.castDir', { dir: c.direction }) : '')
  add('fight', c.fightMinutes != null && c.fightMinutes !== '' ? (Number(c.fightMinutes) === 1 ? t('giornate.catch.fightOne') : t('giornate.catch.fightMin', { n: num(c.fightMinutes) })) : '')
  add('rig', c.rigUsed)
  add('hook', [c.hookSize, c.hookType].filter(Boolean).join(', '))
  add('sinker', c.sinkerWeight != null && c.sinkerWeight !== '' ? [`${num(c.sinkerWeight)} g`, c.sinkerType].filter(Boolean).join(', ') : c.sinkerType)
  const a = c.lineMainLb != null && c.lineMainLb !== '' ? num(c.lineMainLb) : '', b = c.leaderLb != null && c.leaderLb !== '' ? num(c.leaderLb) : ''
  add('line', a && b ? t('giornate.catch.lbs', { a, b }) : a ? t('giornate.catch.lb', { a }) : b ? t('giornate.catch.lb', { a: b }) : '')
  add('swivel', c.swivel)
  return out
})

// Che posto è nella mia classifica di questo pesce
const rank = ref(0)
const rankLink = computed(() => ({ path: `/utenti/${auth.user?._id || auth.user?.id}/catture`, query: { fila: '1', specie: theCatch.value?.species } }))
watch(() => [view.value, theCatch.value?._id], async () => {
  rank.value = 0
  const c = theCatch.value
  if (view.value !== 'pesce' || !c?._id || !isOwner.value || session.value?._pending) return
  const me = auth.user?._id || auth.user?.id
  if (!me) return
  try {
    const res = await users.fetchUserCatches(me, { sort: c.weightKg ? 'weight' : 'length', period: 'all', species: c.species, page: 1 })
    const i = (res?.data || []).findIndex(x => x.catchId === c._id)
    rank.value = i >= 0 ? i + 1 : 0
  } catch { rank.value = 0 }
}, { immediate: true })

const askDelCatch = ref(false)
async function deleteCatch() {
  busy.value = true
  const s = store.current
  const previous = { catches: JSON.parse(JSON.stringify(s?.catches || [])), startTime: s?.startTime, endTime: s?.endTime }
  const list = (s?.catches || []).filter((_, i) => i !== catchIndex.value)
  const result = await store.updateSession(route.params.id, { catches: list })
  busy.value = false
  askDelCatch.value = false
  if (!result) { toast(t('sessionMenu.saveError'), { type: 'error' }); return }
  setLastCatchChange({ sessionId: route.params.id, catchId: null, previous, kind: 'removed' })
  closeSub()
}
async function removeCatchMedia(c, m) {
  if (!(await confirmDialog(t('catchGallery.deleteConfirm'), { title: t('catchGallery.deleteTitle'), confirmLabel: t('common.delete') }))) return
  try { await api.delete(`/media/${session.value._id}/catch/${c._id}/${m._id}`) } catch { toast(t('catchGallery.deleteFailed'), { type: 'error' }); return }
  c.media = (c.media || []).filter(x => x._id !== m._id)
}

// ── Il mare e il tempo (D2) e tutti i numeri (D11) ──
const isSea = computed(() => !session.value?.waterType || session.value?.waterType === 'mare')
const isRiver = computed(() => session.value?.waterType === 'fiume')
const has = v => v != null && v !== ''
const SEA_KEYS = ['piatto', 'poco_mosso', 'mosso', 'molto_mosso', 'agitato']
const seaState = v => { const k = String(v || '').replace(/ /g, '_'); return SEA_KEYS.includes(k) ? t(`sea.state.${k}`) : (v || '') }
const waveText = v => { const m = metres(v); return m == null ? '' : waveDistance(m) }
const LEVEL = { piena: 'In piena', normale: 'Normale', magra: 'In magra' }
const TIDE = { crescente: 'Crescente', calante: 'Calante', alta: 'Alta', bassa: 'Bassa' }
const sky = c => (c ? cap(String(c)) : '')
const deg = n => t('giornate.numbers.deg', { n: num(n) })

const seaWeather = computed(() => {
  const s = session.value, w = s?.weather || {}, sea = s?.sea || {}, out = []
  const tempAir = has(w.tempAir) ? t('giornate.day.tempOnly', { t: num(w.tempAir) }) : ''
  const skyWord = sky(w.condition)
  const top = skyWord && tempAir ? t('giornate.day.sky', { sky: skyWord, t: num(w.tempAir) }) : skyWord || tempAir
  const wind = has(w.windSpeed) ? t(`sea.wind.${windState(w.windSpeed)}`) : ''
  const dir = windName(w.windDirection)
  const windLine = wind && dir ? t('giornate.day.windFrom', { word: wind, dir }) : wind || (dir ? t('giornate.day.windFrom', { word: t('giornate.numbers.wind'), dir }) : '')
  if (top || windLine) out.push({ k: 'w', icon: Sun, cls: 'sx-o-sun', t: top || windLine, s: top ? windLine : '' })
  const waves = waveText(sea.waveHeight), water = has(sea.waterTemp) ? t('giornate.day.seaWater', { t: num(sea.waterTemp) }) : ''
  if (isSea.value && (sea.seaState || waves || water)) {
    const head = sea.seaState ? t('giornate.day.sea', { state: seaState(sea.seaState).toLowerCase() }) : waves ? t('giornate.day.seaWaves', { wave: waves }) : cap(water)
    const subs = []
    if (sea.seaState && waves) subs.push(t('giornate.day.seaWaves', { wave: waves }))
    if (water && (sea.seaState || waves)) subs.push(water)
    out.push({ k: 's', icon: Waves, cls: 'sx-o-sea', t: head, s: subs.join(', ') })
  } else if (isRiver.value && (sea.waterLevel || water)) {
    out.push({ k: 'r', icon: Droplets, cls: 'sx-o-sea', t: sea.waterLevel ? t('giornate.day.river', { state: (LEVEL[sea.waterLevel] || sea.waterLevel).toLowerCase() }) : cap(water), s: sea.waterLevel ? water : '' })
  } else if (water) out.push({ k: 'x', icon: Droplets, cls: 'sx-o-sea', t: cap(water), s: '' })
  return out
})

const numberGroups = computed(() => {
  const s = session.value, w = s?.weather || {}, sea = s?.sea || {}, l = s?.location || {}, groups = []
  const grp = (id, ttl, rows) => { const r = rows.filter(x => has(x.v)); if (r.length) groups.push({ id, title: ttl, rows: r }) }
  const L = k => t(`giornate.numbers.${k}`)
  if (isRiver.value) grp('sea', L('sea'), [
    { l: L('level'), v: LEVEL[sea.waterLevel] || sea.waterLevel }, { l: L('current'), v: sea.current },
    { l: L('color'), v: sea.waterColor }, { l: L('waterTemp'), v: has(sea.waterTemp) ? deg(sea.waterTemp) : '' }])
  else grp('sea', L('sea'), [
    { l: L('state'), v: seaState(sea.seaState) },
    { l: L('waves'), v: waveText(sea.waveHeight) ? (has(sea.wavePeriod) && seconds(sea.wavePeriod) ? t('giornate.numbers.wavesEvery', { wave: waveText(sea.waveHeight), s: num(seconds(sea.wavePeriod)) }) : waveText(sea.waveHeight)) : '' },
    { l: L('tide'), v: TIDE[sea.tide?.state] || sea.tide?.state }, { l: L('tideNotes'), v: sea.tide?.notes },
    { l: L('current'), v: sea.current }, { l: L('color'), v: sea.waterColor }, { l: L('waterTemp'), v: has(sea.waterTemp) ? deg(sea.waterTemp) : '' }])
  grp('weather', L('weather'), [
    { l: L('sky'), v: sky(w.condition) },
    { l: L('wind'), v: [w.windDirection, has(w.windSpeed) ? `${num(w.windSpeed)} km/h` : ''].filter(Boolean).join(', ') },
    { l: L('air'), v: has(w.tempAir) ? deg(w.tempAir) : '' }, { l: L('pressure'), v: has(w.pressure) ? `${num(w.pressure)} hPa` : '' }, { l: L('notes'), v: w.notes }])
  const c = l.coords
  grp('place', L('place'), [
    { l: L('spot'), v: l.spot }, { l: L('region'), v: l.region },
    { l: L('coords'), v: c?.lat && c?.lng ? `${num(Number(c.lat).toFixed(2))} N, ${num(Number(c.lng).toFixed(2))} E` : '' }, { l: L('how'), v: l.notes }])
  return groups
})

function reload() { store.fetchSession(route.params.id) }
onMounted(async () => {
  await store.fetchSession(route.params.id)
  // «Manda» dal riquadro della giornata sul computer (P2) apre subito il foglio per mandarla
  if (route.query.manda && session.value && !session.value._pending) showShare.value = true
})
</script>
