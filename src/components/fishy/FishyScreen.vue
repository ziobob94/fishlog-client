<template>
  <!-- Fishy a schermo intero (C1–C11): fascia colorata con Fishy e lo stato, sotto cosa è successo, in fondo i bottoni sempre visibili. -->
  <div class="fz" :class="`ph-${phase}`">
    <p class="sr-only" aria-live="polite" role="status">{{ announcement }}</p>

    <header class="fz-band">
      <button ref="closeBtn" type="button" class="fs-back m-press" @click="$emit('close')"><X :size="22" aria-hidden="true" /> {{ t('fishyScreen.close') }}</button>
      <div class="fz-face">
        <FishyAnimated v-if="anim" :state="anim" :size="170" />
        <Fishy v-else :expr="PHASE_FACE[phase]" :size="170" />
      </div>
      <h1 class="fz-title">{{ title }}</h1>
      <p class="fz-sub">{{ sub }}</p>
      <svg class="fz-wave" viewBox="0 0 390 22" preserveAspectRatio="none" aria-hidden="true"><path d="M0 10C30 1 60 1 100 9s80 12 120 4 70-12 110-4 40 4 60 1v12H0Z" fill="var(--bg)" /></svg>
    </header>

    <main class="fz-body">
      <!-- C1: ti ascolto -->
      <template v-if="phase === 'ascolto'">
        <div class="fz-wavebars" :class="{ on: listening }" aria-hidden="true"><i v-for="n in 17" :key="n" :style="{ '--h': BARS[n - 1] + 'px', '--d': (n % 5) * 0.12 + 's' }"></i></div>
        <p v-if="listening && interim" class="fz-bubble fz-bubble-me">{{ interim }}</p>
        <p v-if="listening" class="fl-mono fz-time">{{ elapsedLabel }}</p>
        <h2 class="fs-lab">{{ t('fishyScreen.ascolto.examples') }}</h2>
        <ul class="sx-list" role="list">
          <li v-for="e in EXAMPLES" :key="e.k">
            <button type="button" class="sx-row fz-ex m-press" @click="useExample(t(`fishyScreen.ascolto.${e.k}`))">
              <component :is="e.icon" :size="24" class="fz-exi" aria-hidden="true" />
              <span class="sx-rt"><b>«{{ t(`fishyScreen.ascolto.${e.k}`) }}»</b></span>
            </button>
          </li>
        </ul>
        <p v-if="supported && !listening && !hideHold" class="fs-hint">{{ t('fishyScreen.ascolto.hold') }}</p>
      </template>

      <!-- C2: ci penso -->
      <template v-else-if="phase === 'pensa'">
        <p v-if="exchange?.text" class="fz-bubble fz-bubble-me">{{ exchange.text }}</p>
      </template>

      <!-- C3: fatto (e C11: annullato) -->
      <template v-else-if="phase === 'fatto' || phase === 'annullato'">
        <p v-if="phase === 'fatto' && exchange?.text" class="fz-bubble fz-bubble-me">{{ exchange.text }}</p>
        <div v-if="degraded && phase === 'fatto'" class="fs-banner"><AlertCircle :size="22" aria-hidden="true" /><span>{{ t('fishyScreen.fatto.degraded') }}</span></div>
        <template v-if="phase === 'fatto'">
          <section v-for="it in shownRows" :key="it.r.id" class="fz-card">
            <div class="fz-card-top">
              <FishThumb v-if="it.r.kind === 'catch'" :species="it.species" />
              <span v-else class="sx-o" :class="it.r.kind === 'bait' ? 'sx-o-sun' : 'sx-o-sea'" aria-hidden="true"><component :is="ICON[it.r.kind]" :size="26" /></span>
              <span class="sx-rt">
                <b>{{ it.head }}</b>
                <b v-if="it.measure" class="fz-measure">{{ it.measure }}</b>
                <span v-if="it.r.kind === 'catch'">{{ stillToComplete(it.r) ? t('fishyScreen.fatto.atMissing', { time: it.r.time }) : t('fishyScreen.fatto.at', { time: it.r.time }) }}</span>
                <span v-if="it.r.alias">{{ t('voice.alias', { alias: it.r.alias }) }}</span>
              </span>
            </div>
            <div class="fz-card-btns">
              <template v-if="it.r.state === 'done' || it.r.state === 'failed'">
                <RouterLink v-if="stillToComplete(it.r) && (it.r.completeTo || it.r.sessionId)" :to="it.r.completeTo || `/session/${it.r.sessionId}/edit`" class="sx-btn m-press" @click="$emit('close')"><Pencil :size="22" aria-hidden="true" /> {{ t('fishyScreen.fatto.complete') }}</RouterLink>
                <button v-else-if="it.r.kind === 'bait'" type="button" class="sx-btn m-press" @click="changeBait"><Pencil :size="22" aria-hidden="true" /> {{ t('fishyScreen.fatto.change') }}</button>
                <button type="button" class="sx-btn m-press" @click="conversation.undoRow(it.r)"><Undo2 :size="22" aria-hidden="true" /> {{ t('fishyScreen.fatto.undo') }}</button>
              </template>
              <template v-else-if="it.r.state === 'undoing'">
                <p class="sx-note fz-undoing">{{ t('fishyScreen.annullato.left', { n: it.r.left }) }}</p>
                <button type="button" class="sx-btn m-press" @click="conversation.restoreRow(it.r)"><RotateCcw :size="22" aria-hidden="true" /> {{ restoreWord(it.r) }}</button>
              </template>
            </div>
            <p v-if="it.r.state === 'failed'" class="fs-err"><AlertTriangle :size="18" aria-hidden="true" /> {{ t('fishyScreen.annullato.failed') }}</p>
          </section>
        </template>
        <template v-else>
          <button v-for="row in undoingRows" :key="row.id" type="button" class="sx-btn m-press" @click="conversation.restoreRow(row)"><RotateCcw :size="22" aria-hidden="true" /> {{ restoreWord(row) }}</button>
          <p v-if="undoingRows.length" class="sx-note fz-center">{{ t('fishyScreen.annullato.left', { n: undoingRows[0].left }) }}</p>
          <p v-else class="sx-note fz-center">{{ t('fishyScreen.annullato.gone') }}</p>
        </template>
        <p v-for="(n, i) in exchange?.notes || []" :key="`n${i}`" class="fs-banner"><Info :size="22" aria-hidden="true" /><span>{{ n }}</span></p>
      </template>

      <!-- C4: non ho capito -->
      <template v-else-if="phase === 'non_capito'">
        <template v-if="notice?.text || (exchange?.text && issue === 'error')">
          <h2 class="fs-lab">{{ t('fishyScreen.non_capito.heard') }}</h2>
          <p class="fz-bubble fz-bubble-me">{{ notice?.text || exchange?.text }}</p>
        </template>
        <p v-if="issue === 'error' && issueText" class="fs-banner fs-banner-dg" role="alert"><AlertTriangle :size="22" aria-hidden="true" /><span>{{ issueText }}</span></p>
        <p v-else class="fs-banner"><Wind :size="22" aria-hidden="true" /><span>{{ t('fishyScreen.non_capito.tip') }}</span></p>
      </template>

      <!-- C5: scrivimi qui -->
      <template v-else-if="phase === 'scrivo'">
        <p v-if="noMic" class="fs-banner"><MicOff :size="22" aria-hidden="true" /><span>{{ issue === 'mic_denied' && issueText ? issueText : t('fishyScreen.scrivo.noMic') }}</span></p>
        <label class="sr-only" for="fz-typed">{{ t('fishyScreen.scrivo.title') }}</label>
        <textarea id="fz-typed" ref="inp" v-model="typed" class="fs-inp fz-typed" rows="3" maxlength="600" :placeholder="t('fishyScreen.scrivo.placeholder')"></textarea>
        <h2 class="fs-lab">{{ t('fishyScreen.scrivo.orTap') }}</h2>
        <ul class="sx-list" role="list">
          <li><button type="button" class="sx-row m-press" @click="shortcut('catch')"><span class="sx-o sx-o-sea" aria-hidden="true"><Fish :size="24" /></span><span class="sx-rt"><b>{{ t('fishyScreen.scrivo.catch') }}</b></span><ChevronRight :size="22" class="sx-chev" aria-hidden="true" /></button></li>
          <li><button type="button" class="sx-row m-press" @click="shortcut('bait')"><span class="sx-o sx-o-sun" aria-hidden="true"><Anchor :size="24" /></span><span class="sx-rt"><b>{{ t('fishyScreen.scrivo.bait') }}</b></span><ChevronRight :size="22" class="sx-chev" aria-hidden="true" /></button></li>
          <li><button type="button" class="sx-row m-press" @click="shortcut('end')"><span class="sx-o fz-o-end" aria-hidden="true"><Flag :size="24" /></span><span class="sx-rt"><b>{{ t('fishyScreen.scrivo.end') }}</b></span><ChevronRight :size="22" class="sx-chev" aria-hidden="true" /></button></li>
        </ul>
      </template>

      <!-- C6 e C10: senza internet, sono stanco -->
      <template v-else-if="phase === 'senza_internet' || phase === 'stanco'">
        <h2 v-if="phase === 'stanco'" class="fs-lab" style="margin:0">{{ t('fishyScreen.stanco.waiting') }}</h2>
        <p v-if="phase === 'stanco'" class="fs-banner fs-banner-ok"><Check :size="22" aria-hidden="true" /><span>{{ t('fishyScreen.stanco.safe') }}</span></p>
        <p v-for="q in waitingTexts" :key="q.id" class="fz-bubble fz-bubble-me">{{ q.text }}</p>
        <p v-if="phase === 'senza_internet'" class="fs-banner fs-banner-ok"><Check :size="22" aria-hidden="true" /><span>{{ t('fishyScreen.senza_internet.saved') }}</span></p>
        <ul v-if="queuedItems.length > 1" class="sx-list" role="list"><li v-for="i in queuedItems" :key="i.localId" class="fz-q"><span>«{{ i.data?.text }}»</span><span class="fl-mono">{{ i.data?.time }}</span></li></ul>
      </template>

      <!-- C7: quale dici? -->
      <template v-else-if="phase === 'quale'">
        <ul v-if="notice?.candidates?.length" class="sx-list" role="list">
          <li v-for="c in notice.candidates" :key="c">
            <button type="button" class="sx-row m-press" :disabled="busy" @click="answer(notice, { species: c })">
              <FishThumb :species="c" />
              <span class="sx-rt"><b>{{ c }}</b></span>
              <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
            </button>
          </li>
        </ul>
        <button v-if="notice?.reason === 'species_unknown' && notice?.asked" type="button" class="sx-btn m-press" :disabled="busy" @click="answer(notice, { species: notice.asked, force: true })"><Check :size="22" aria-hidden="true" /> {{ t('fishyScreen.quale.useAnyway', { name: notice.asked }) }}</button>
      </template>

      <!-- C8: dove peschi? -->
      <template v-else-if="phase === 'dove'">
        <button type="button" class="sx-btn m-press" :disabled="busy || locating" @click="usePosition(notice)"><MapPin :size="22" aria-hidden="true" /> {{ locating ? t('fishyScreen.dove.locating') : t('fishyScreen.dove.here') }}</button>
        <ul v-if="recentPlaces.length" class="sx-list" role="list">
          <li v-for="p in recentPlaces" :key="p">
            <button type="button" class="sx-row m-press" :disabled="busy" @click="answerPlace(notice, p)">
              <span class="sx-o sx-o-sun" aria-hidden="true"><Star :size="24" /></span>
              <span class="sx-rt"><b>{{ p }}</b><span>{{ t('fishyScreen.dove.yours') }}</span></span>
              <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
            </button>
          </li>
        </ul>
        <p v-if="locMsg" class="fs-err" role="status">{{ locMsg }}</p>
        <p class="fs-banner fz-tip"><Mic :size="22" aria-hidden="true" /><span>{{ t('fishyScreen.dove.tip') }}</span></p>
      </template>

      <!-- C9: annuncio pronto -->
      <template v-else-if="phase === 'annuncio'">
        <p v-if="exchange?.text" class="fz-bubble fz-bubble-me">{{ exchange.text }}</p>
        <template v-for="l in listings" :key="l.id">
          <section class="fz-card">
            <b class="fz-price">{{ priceOf(l.draft) }}</b>
            <b>{{ l.draft.title }}</b>
            <span>{{ parts(l.draft).filter(p => p && p !== l.draft.title && !/[€$]/.test(p)).join(', ') }}</span>
            <b v-if="l.state !== 'published'">{{ t('fishyScreen.annuncio.everyone') }}</b>
            <p v-if="l.state === 'error'" class="fs-err" role="alert">{{ l.error || t('fishyScreen.annuncio.failed') }}</p>
          </section>
          <div v-if="l.state !== 'published'" class="fz-card-btns">
            <button type="button" class="sx-btn m-press" :disabled="l.state === 'publishing'" @click="editListing(l)"><Pencil :size="22" aria-hidden="true" /> {{ t('fishyScreen.annuncio.change') }}</button>
            <button type="button" class="sx-btn m-press" :disabled="l.state === 'publishing'" @click="store.dismissVoiceListing(l.id)"><X :size="22" aria-hidden="true" /> {{ t('fishyScreen.annuncio.skip') }}</button>
          </div>
        </template>
      </template>
    </main>

    <div class="fs-bar fz-bar">
      <div class="fs-bar-in">
        <!-- C1 -->
        <template v-if="phase === 'ascolto'">
          <button v-if="supported" type="button" class="sx-btn sx-btn-main m-press" :disabled="busy"
            @pointerdown="onDown" @pointermove="onMove" @pointerup="onUp" @pointercancel="onCancel" @click="onClick" @contextmenu.prevent>
            <template v-if="listening"><Check :size="26" :stroke-width="3" aria-hidden="true" /> {{ t('fishyScreen.ascolto.done') }}</template>
            <template v-else><Mic :size="26" aria-hidden="true" /> {{ t('fishyScreen.ascolto.talk') }}</template>
          </button>
          <button type="button" class="sx-btn m-press" @click="writeMode"><Keyboard :size="22" aria-hidden="true" /> {{ t('fishyScreen.ascolto.write') }}</button>
        </template>
        <!-- C2 -->
        <button v-else-if="phase === 'pensa'" type="button" class="sx-btn m-press" @click="$emit('close')"><X :size="22" aria-hidden="true" /> {{ t('fishyScreen.pensa.cancel') }}</button>
        <!-- C3 -->
        <template v-else-if="phase === 'fatto'">
          <button type="button" class="sx-btn sx-btn-main m-press" @click="startListening"><Mic :size="26" aria-hidden="true" /> {{ t('fishyScreen.fatto.more') }}</button>
          <button type="button" class="fs-link" @click="$emit('close')">{{ t('fishyScreen.fatto.ok') }}</button>
        </template>
        <!-- C11 -->
        <template v-else-if="phase === 'annullato'">
          <button type="button" class="sx-btn sx-btn-main m-press" @click="startListening"><Mic :size="26" aria-hidden="true" /> {{ t('fishyScreen.annullato.more') }}</button>
          <button type="button" class="fs-link" @click="$emit('close')">{{ t('fishyScreen.closeLink') }}</button>
        </template>
        <!-- C4 -->
        <template v-else-if="phase === 'non_capito'">
          <button v-if="supported && issue !== 'mic_denied'" type="button" class="sx-btn sx-btn-main m-press" :disabled="busy" @click="retryVoice"><Mic :size="26" aria-hidden="true" /> {{ t('fishyScreen.non_capito.retry') }}</button>
          <button type="button" class="sx-btn m-press" :disabled="busy" @click="writeFromNotice"><Keyboard :size="22" aria-hidden="true" /> {{ t('fishyScreen.non_capito.write') }}</button>
        </template>
        <!-- C5 -->
        <template v-else-if="phase === 'scrivo'">
          <button type="button" class="sx-btn sx-btn-main m-press" :disabled="busy || !typed.trim()" @click="sendTyped"><Send :size="24" aria-hidden="true" /> {{ t('fishyScreen.scrivo.send') }}</button>
          <button v-if="supported && !noMic" type="button" class="sx-btn m-press" @click="voiceMode"><Mic :size="22" aria-hidden="true" /> {{ t('fishyScreen.scrivo.voice') }}</button>
        </template>
        <!-- C6 -->
        <template v-else-if="phase === 'senza_internet'">
          <button type="button" class="sx-btn sx-btn-main m-press" @click="$emit('close')"><Check :size="26" :stroke-width="3" aria-hidden="true" /> {{ t('fishyScreen.senza_internet.ok') }}</button>
          <button type="button" class="sx-btn m-press" @click="manualEntry"><Pencil :size="22" aria-hidden="true" /> {{ t('fishyScreen.senza_internet.hand') }}</button>
        </template>
        <!-- C10 -->
        <template v-else-if="phase === 'stanco'">
          <button type="button" class="sx-btn sx-btn-main m-press" :disabled="offline.syncing" @click="offline.sync()"><RefreshCw :size="26" aria-hidden="true" /> {{ t('fishyScreen.stanco.retry') }}</button>
          <button type="button" class="sx-btn m-press" @click="manualEntry"><Pencil :size="22" aria-hidden="true" /> {{ t('fishyScreen.stanco.hand') }}</button>
        </template>
        <!-- C7 -->
        <template v-else-if="phase === 'quale'">
          <button v-if="supported && issue !== 'mic_denied'" type="button" class="sx-btn sx-btn-main m-press" :disabled="busy" @click="repeatByVoice(notice)"><Mic :size="26" aria-hidden="true" /> {{ t('fishyScreen.quale.again') }}</button>
          <button type="button" class="fs-link" @click="store.dismissVoiceNeedsInfo(notice.id)">{{ t('fishyScreen.quale.skip') }}</button>
        </template>
        <!-- C8 -->
        <template v-else-if="phase === 'dove'">
          <button v-if="supported && issue !== 'mic_denied'" type="button" class="sx-btn sx-btn-main m-press" :disabled="busy" @click="repeatByVoice(notice)"><Mic :size="26" aria-hidden="true" /> {{ t('fishyScreen.dove.say') }}</button>
          <button type="button" class="sx-btn m-press" :disabled="busy" @click="writeInstead(notice)"><Keyboard :size="22" aria-hidden="true" /> {{ t('fishyScreen.dove.write') }}</button>
        </template>
        <!-- C9 -->
        <template v-else-if="phase === 'annuncio'">
          <RouterLink v-if="listings[0]?.state === 'published'" :to="`/market/${listings[0].listingId}`" class="sx-btn sx-btn-main m-press" @click="$emit('close')"><Tag :size="26" aria-hidden="true" /> {{ t('fishyScreen.annuncio.view') }}</RouterLink>
          <button v-else type="button" class="sx-btn sx-btn-main m-press" :disabled="listings[0]?.state === 'publishing'" @click="store.publishVoiceListing(listings[0])"><Check :size="26" :stroke-width="3" aria-hidden="true" /> {{ listings[0]?.state === 'publishing' ? t('fishyScreen.annuncio.publishing') : t('fishyScreen.annuncio.publish') }}</button>
        </template>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, nextTick, watch, onMounted } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { X, Mic, MicOff, Keyboard, Fish, Flag, Undo2, RotateCcw, AlertCircle, AlertTriangle, Info, Pencil, MapPin, Star, Check, Send, Tag, ChevronRight, Anchor, RefreshCw, Wind, Play } from 'lucide-vue-next'
import Fishy from '../Fishy.vue'
import FishyAnimated from '../FishyAnimated.vue'
import FishThumb from '../fishing/FishThumb.vue'
import { useSessionStore } from '../../stores/sessions.js'
import { useOfflineStore } from '../../stores/offline.js'
import { useMarketStore } from '../../stores/market.js'
import { reverseGeocode } from '../../utils/places.js'
import { listingParts } from '../../utils/fishyListing.js'
import { useFishyVoice } from '../../composables/useFishyVoice.js'
import { isIOS } from '../../composables/useSpeech.js'
import { isCancelZone } from '../../utils/fishyFab.js'
import { fishyPhase, doneCount, PHASE_FACE, canListen } from '../../utils/fishyScreen.js'
import { definiteName } from '../../utils/catchFlow.js'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'

const emit = defineEmits(['close'])

const { t } = useI18n()
const router = useRouter()
const store = useSessionStore()
const market = useMarketStore()
const offline = useOfflineStore()
const voice = useFishyVoice()
const { conversation, noMic, busy, issue, issueText, announcement, queued, listening, supported, interim, elapsedLabel, startListening, finish, cancelListening, submit } = voice

const ICON = { start: Play, catch: Fish, bait: Anchor, update: RefreshCw, end: Flag }
const EXAMPLES = [{ k: 'ex1', icon: Fish }, { k: 'ex2', icon: MapPin }, { k: 'ex3', icon: Anchor }, { k: 'ex4', icon: Flag }]
const BARS = [22, 36, 54, 40, 66, 48, 84, 58, 100, 62, 80, 44, 60, 34, 50, 26, 18]
const hideHold = computed(() => isIOS())

const typing = ref(false)
const typed = ref('')
const inp = ref(null)
const closeBtn = ref(null)
const locating = ref(false)
const locMsg = ref('')

const exchange = computed(() => conversation.last.value)
const notices = computed(() => store.voiceNeedsInfo)
const notice = computed(() => notices.value[0] || null)
const listings = computed(() => store.voiceListings)
const rows = computed(() => exchange.value?.rows || [])
const degraded = computed(() => issue.value === 'degraded')
const queuedItems = computed(() => offline.outbox.filter(i => i.meta?.kind === 'assistant' || i.meta?.kind === 'voice-catch'))

const phase = computed(() => fishyPhase({
  busy: busy.value, listening: listening.value, typing: typing.value, noMic: noMic.value, issue: issue.value, queued: queued.value,
  rows: rows.value, notices: notices.value, listings: listings.value
}))
const anim = computed(() => ({ ascolto: 'listen', pensa: 'think', fatto: 'ok' })[phase.value] || '')

// Titolo e riga sotto il titolo di ogni stato
const title = computed(() => {
  if (phase.value === 'ascolto' && !listening.value) return t('fishyScreen.ascolto.titleIdle')
  if (phase.value === 'annuncio' && listings.value[0]?.state === 'published') return t('fishyScreen.annuncio.published')
  return t(`fishyScreen.${phase.value}.title`)
})
const sub = computed(() => {
  const p = phase.value
  if (p === 'ascolto') return listening.value ? t('fishyScreen.ascolto.sub') : t('fishyScreen.ascolto.subIdle')
  if (p === 'fatto') return t('fishyScreen.fatto.sub', { n: doneCount(rows.value) }, doneCount(rows.value))
  if (p === 'quale') return notice.value?.asked ? t('fishyScreen.quale.sub', { name: notice.value.asked }) : (notice.value?.question || t('fishyScreen.quale.subAsk'))
  if (p === 'non_capito') return notice.value?.question || t('fishyScreen.non_capito.sub')
  if (p === 'stanco') return issue.value === 'ai_down' ? t('fishyScreen.stanco.subDown') : t('fishyScreen.stanco.sub')
  if (p === 'annullato') return undoingRows.value[0] ? undoText(undoingRows.value[0]) : undoText(rows.value[0])
  if (p === 'annuncio' && listings.value[0]?.state === 'published') return t('fishyScreen.annuncio.publishedSub')
  return t(`fishyScreen.${p}.sub`)
})

// Righe di «Fatto»: pesce, esca, inizio, fine…
function stillToComplete(row) {
  if (!row.toComplete) return false
  const id = row.result?.catch?._id
  if (!id) return true
  for (const s of [store.current, store.ongoing]) {
    if (s?._id !== row.sessionId) continue
    const c = (s.catches || []).find(x => x._id === id)
    if (c) return !(Number(c.weightKg) > 0 || Number(c.lengthCm) > 0)
  }
  return true
}
const shownRows = computed(() => rows.value.map(r => {
  const c = r.result?.catch
  const it = { r, head: '', measure: '', species: '' }
  if (r.kind === 'catch') {
    it.species = c?.species || r.parts?.[0]?.text || ''
    it.head = it.species
    it.measure = r.parts.slice(1).map(p => p.text).join(', ')
  } else if (r.kind === 'bait') it.head = t('fishyScreen.fatto.bait', { bait: r.parts?.[0]?.text || '' })
  else if (r.kind === 'start') it.head = [t('fishyScreen.fatto.started'), r.parts?.[0]?.text].filter(Boolean).join(': ')
  else if (r.kind === 'end') it.head = t('fishyScreen.fatto.ended')
  else it.head = [t('fishyScreen.fatto.updated'), ...r.parts.map(p => p.text)].join(' · ')
  return it
}))
const undoingRows = computed(() => rows.value.filter(r => r.state === 'undoing'))
function undoText(row) {
  if (!row) return t('fishyScreen.annullato.gone')
  if (row.kind === 'catch') { const d = definiteName(row.result?.catch?.species || row.parts?.[0]?.text); return t('fishyScreen.annullato.sub', { what: d?.text || '' }) }
  return t(`fishyScreen.annullato.sub${({ start: 'Start', bait: 'Bait', end: 'End', update: 'Update' })[row.kind] || 'Update'}`)
}
function restoreWord(row) {
  if (row.kind !== 'catch') return t('fishyScreen.annullato.restoreF')
  const d = definiteName(row.result?.catch?.species || row.parts?.[0]?.text)
  return d && !d.feminine ? t('fishyScreen.annullato.restoreM') : t('fishyScreen.annullato.restoreF')
}
// In attesa: le frasi che aspettano la rete
const waitingTexts = computed(() => {
  const list = queuedItems.value.map(i => ({ id: i.localId, text: i.data?.text })).filter(x => x.text)
  if (list.length === 1 || !list.length) return list.length ? list : (exchange.value?.text ? [{ id: 'x', text: exchange.value.text }] : [])
  return []
})

const recentPlaces = computed(() => {
  const seen = []
  for (const s of store.sessions || []) {
    const name = s.location?.name
    if (name && !seen.includes(name)) seen.push(name)
    if (seen.length === 3) break
  }
  return seen
})

// Tieni premuto: scorciatoia come prima (su iPhone solo tocco)
const HOLD_MS = 450
const holding = ref(false)
const inCancel = ref(false)
let downAt = 0, startX = 0, suppressClick = false
function onDown(e) {
  suppressClick = false
  if (busy.value || listening.value) return
  if (e.pointerType !== 'mouse' && isIOS()) return
  e.currentTarget.setPointerCapture?.(e.pointerId)
  downAt = Date.now(); startX = e.clientX; suppressClick = true
  startListening()
  holding.value = listening.value
}
function onMove(e) { if (holding.value) inCancel.value = isCancelZone(startX, e.clientX) }
function onUp(e) {
  if (!holding.value) return
  const wasCancel = inCancel.value
  holding.value = false; inCancel.value = false
  if (Date.now() - downAt < HOLD_MS) return
  if (wasCancel || isCancelZone(startX, e.clientX)) cancelListening(); else finish()
}
function onCancel() { holding.value = false; inCancel.value = false }
function onClick() {
  if (suppressClick) { suppressClick = false; return }
  if (busy.value) return
  if (listening.value) finish(); else startListening()
}

const parts = d => listingParts(d, { category: t(`market.categories.${d.category || 'altro'}`), condition: t(`market.condition.${d.condition}`) })
const priceOf = d => (d.price != null && d.price !== '' ? `${String(d.price).replace('.', ',')} ${d.currency === 'USD' ? '$' : '€'}` : '')
function editListing(l) { market.draft = l.draft; store.dismissVoiceListing(l.id); emit('close'); router.push('/market/new') }

async function focusInput() { await nextTick(); inp.value?.focus() }
function writeMode() { cancelListening(); typing.value = true; focusInput() }
function voiceMode() { typing.value = false; startListening() }
async function useExample(text) { cancelListening(); typing.value = true; typed.value = text; focusInput() }
function sendTyped() { const text = typed.value; typed.value = ''; typing.value = false; submit({ text }) }
function answer(n, extra) { store.dismissVoiceNeedsInfo(n.id); submit({ text: n.text, ...extra }) }
function answerPlace(n, place) { store.dismissVoiceNeedsInfo(n.id); submit({ text: `${n.text}, a ${place}` }) }
function usePosition(n) {
  if (!navigator.geolocation) { locMsg.value = t('placeInput.noGps'); return }
  locating.value = true; locMsg.value = ''
  navigator.geolocation.getCurrentPosition(async pos => {
    const p = await reverseGeocode(pos.coords.latitude, pos.coords.longitude)
    locating.value = false
    if (p?.name) answerPlace(n, p.name); else locMsg.value = t('placeInput.noResults')
  }, () => { locating.value = false; locMsg.value = t('placeInput.gpsDenied') }, { timeout: 10000, enableHighAccuracy: true })
}
function repeatByVoice(n) { if (n) store.dismissVoiceNeedsInfo(n.id); startListening() }
function retryVoice() { if (notice.value) store.dismissVoiceNeedsInfo(notice.value.id); issue.value = null; startListening() }
async function writeInstead(n) { if (n) store.dismissVoiceNeedsInfo(n.id); typing.value = true; focusInput() }
function writeFromNotice() { if (notice.value) store.dismissVoiceNeedsInfo(notice.value.id); issue.value = null; typing.value = true; focusInput() }
function manualEntry() { const id = store.ongoing?._id; emit('close'); router.push(id ? `/session/${id}/catch/new` : '/new') }
function changeBait() { typing.value = true; typed.value = t('fishyScreen.scrivo.baitText'); focusInput() }
// Scorciatoie di «Scrivimi qui»
function shortcut(kind) {
  const id = store.ongoing?._id
  if (kind === 'bait') { typed.value = t('fishyScreen.scrivo.baitText'); focusInput(); return }
  emit('close')
  if (kind === 'catch') router.push(id ? `/session/${id}/catch/new` : '/new')
  else router.push(id ? `/session/${id}/close` : '/new')
}

// Senza microfono si scrive, da subito
watch(noMic, n => { if (n) { typing.value = true; focusInput() } }, { immediate: true })
// Dopo una risposta, chi scriveva torna al riepilogo; chi parla riparte dall'ascolto quando serve
watch(phase, p => { if (p !== 'scrivo' && p !== 'ascolto') typing.value = false; if (p === 'scrivo') focusInput() })
onMounted(() => closeBtn.value?.focus({ preventScroll: true }))
</script>

<style scoped>
.fz { position: absolute; inset: 0; display: flex; flex-direction: column; overflow-y: auto; background: var(--bg); color: var(--fg); }
.fz-band { position: relative; flex: none; display: grid; justify-items: center; gap: 4px; padding: calc(16px + env(safe-area-inset-top)) 16px 46px; background: var(--b-pesca); text-align: center; }
.fz-band .fs-back { justify-self: start; }
.fz-face { margin-top: 2px; }
.ph-ascolto .fz-face { border-radius: 50%; background: rgb(255 255 255 / .45); padding: 6px; }
.fz-title { font-family: var(--font-display); font-weight: 800; font-size: 34px; line-height: 1.1; margin: 16px 0 0; overflow-wrap: break-word; max-width: 100%; }
.fz-sub { margin: 0; font-weight: 700; color: var(--fg2); max-width: 30ch; overflow-wrap: break-word; }
.fz-wave { position: absolute; left: 0; right: 0; bottom: -1px; width: 100%; height: 22px; pointer-events: none; }
.fz-body { flex: 1; display: grid; align-content: start; grid-template-columns: minmax(0, 1fr); gap: 14px; width: 100%; max-width: 640px; margin: 0 auto; padding: 8px 16px calc(210px + env(safe-area-inset-bottom)); box-sizing: border-box; }
.fz-bubble { margin: 0; padding: 14px 16px; max-width: 92%; border-radius: 24px 24px 8px 24px; font-weight: 800; line-height: 1.35; overflow-wrap: break-word; }
.fz-bubble-me { justify-self: end; background: var(--ac); color: #fff; }
[data-theme='dark'] .fz-bubble-me { color: #06202c; }
.fz-time { margin: 0; text-align: center; font-weight: 800; }
.fz-wavebars { display: flex; align-items: center; justify-content: center; gap: 8px; height: 110px; }
.fz-wavebars i { width: 10px; height: var(--h); border-radius: 6px; background: var(--pb); }
@media (prefers-reduced-motion: no-preference) { :root:not([data-motion='reduce']) .fz-wavebars.on i { animation: fz-bar 1s ease-in-out infinite; animation-delay: var(--d); } }
@keyframes fz-bar { 0%, 100% { transform: scaleY(1); } 50% { transform: scaleY(.55); } }
.fz-exi { flex: none; color: var(--ac); }
.fz-ex .sx-rt { min-width: 0; }
.fz-card { display: grid; gap: 10px; padding: 14px; border-radius: 24px; background: var(--sf); border: 2px solid var(--bd); }
.fz-card-top { display: flex; align-items: center; gap: 14px; }
.fz-measure { font-size: 1.06rem; }
.fz-card-btns { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.fz-card-btns > * { min-width: 0; padding: 8px 8px; }
:root[data-text='xlarge'] .fz-card-btns { grid-template-columns: 1fr; }
.fz-undoing { grid-column: 1 / -1; margin: 0; }
.fz-price { font-family: var(--font-display); font-weight: 800; font-size: 2.2rem; line-height: 1; }
.fz-typed { min-height: 120px; border-color: var(--ac); }
.fz-center { text-align: center; }
.fz-q { display: flex; justify-content: space-between; gap: 10px; padding: 12px 16px; font-weight: 700; }
.fz-o-end { background: var(--b-pesca); color: var(--pb); }
.fz-tip { background: var(--b-casa); }
.fz-tip svg { color: var(--ac); }
.fs-banner-ok { background: var(--okb); }
.fs-banner-ok svg { color: var(--ok); }
.fz .fs-bar.fz-bar { position: fixed; left: 0; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
@media (max-width: 400px) { .fz-title { font-size: 30px; } :root[data-text='xlarge'] .fz-title { font-size: 26px; } }
</style>
