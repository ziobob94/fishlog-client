<template>
  <!-- Fishy, l'assistente vocale: in alto a destra di ogni pagina (versione semplice). Un tocco apre Fishy e l'ascolto parte subito.
       Conserva gli stati del vecchio bottone tondo: ascolto, invio, riuscito, errore, senza rete / al limite con il numero di richieste in attesa. -->
  <div v-if="visible" class="fb-wrap" :class="{ float: floating }">
    <Transition name="fishy-pop">
      <span v-if="state === 'first' && bubbleOn" class="bubble" aria-hidden="true">{{ t('fishy.bubble') }}</span>
    </Transition>

    <!-- Ascolto (se il foglio è chiuso): timer e tasto Ferma -->
    <div v-if="state === 'listening'" class="pill" role="group" :aria-label="t('fishy.fabAria')">
      <span class="rec" aria-hidden="true"></span>
      <span class="fl-mono timer">{{ elapsedLabel }}</span>
      <button type="button" class="stop" @click="finish"><Square :size="16" fill="currentColor" /> {{ t('fishy.stop') }}</button>
    </div>

    <button
      v-else
      type="button" class="fb" :class="[`st-${state}`, { 'fishy-shake': state === 'error' }]"
      :aria-label="t('fishy.fabAria') + (badge ? ', ' + t('fishy.state.pendingTitle', queued) : '')"
      @click="onClick"
    >
      <span v-if="state === 'busy'" class="ring fishy-spin" aria-hidden="true"></span>
      <span class="face">
        <FishyAnimated v-if="anim" :state="anim" :size="34" />
        <Fishy v-else :expression="EXPRESSION[state]" :size="34" />
      </span>
      <span class="word">{{ word }}</span>
      <span v-if="badge" class="badge fl-mono" aria-hidden="true">{{ badge }}</span>
      <span v-if="state === 'success'" class="mark ok" aria-hidden="true"><Check :size="14" :stroke-width="3" /></span>
      <span v-else-if="state === 'error'" class="mark err" aria-hidden="true"><AlertTriangle :size="14" :stroke-width="2.6" /></span>
    </button>
  </div>
</template>

<script>
// Una sola volta per apertura dell'app, anche se il pulsante viene smontato e rimontato.
let helloShown = false
</script>

<script setup>
import { computed, ref, watch, onMounted, onBeforeUnmount } from 'vue'
import { useRoute } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Square, Check, AlertTriangle } from 'lucide-vue-next'
import Fishy from './Fishy.vue'
import FishyAnimated from './FishyAnimated.vue'
import { useAuthStore } from '../stores/auth.js'
import { useFishySheet } from '../composables/useFishySheet.js'
import { useFishyVoice } from '../composables/useFishyVoice.js'
import { EXPRESSION, animState, OK_MS, HELLO_MS, badgeLabel } from '../utils/fishyFab.js'

const { t } = useI18n()
const route = useRoute()
const auth = useAuthStore()
const sheet = useFishySheet()
const props = defineProps({ floating: { type: Boolean, default: false } }) // sulle pagine senza intestazione propria: fisso in alto a destra
const { state, queued, elapsedLabel, finish, talk } = useFishyVoice()

// Nascosto dove Fishy non serve: moduli e conferme (pagine senza barra in basso: lì c'è la riga comandi
// larga), pagine pubbliche, e mentre il foglio è aperto. Come oggi, ma ora anche nelle pagine a tutta altezza (Amici).
const visible = computed(() => auth.isLoggedIn && !route.meta.public && !route.meta.hideBottomNav && !sheet.open.value)
// La parola accanto al pesce: ogni stato ha la sua
const word = computed(() => t(`fishy.btn.${state.value}`))
const badge = computed(() => queued.value > 0 && (state.value === 'offline' || state.value === 'limit') ? badgeLabel(queued.value) : '')
// Il fumetto resta solo qualche secondo e sparisce allo scroll: non deve coprire il testo sotto.
const bubbleOn = ref(true)
const hideBubble = () => { bubbleOn.value = false }
let bubbleTimer = null
const compact = ref(false) // 40 px dove lo spazio è stretto: schermo sotto i 360 px o altezza ridotta (tastiera aperta)
const mq = typeof window !== 'undefined' && window.matchMedia ? window.matchMedia('(max-width: 359px), (max-height: 480px)') : null
const syncCompact = () => { compact.value = !!mq?.matches }

// Un tocco: apre Fishy e l'ascolto parte subito (con la tastiera se il microfono non c'è).
function onClick() { if (state.value === 'listening') finish(); else talk() }

// Il saltello del successo dura OK_MS e si fa una volta sola: poi il pesce torna a riposo (il bordo resta verde).
const okDone = ref(false)
let okTimer = null
watch(state, v => {
  clearTimeout(okTimer)
  okDone.value = false
  if (v === 'success') okTimer = setTimeout(() => { okDone.value = true }, OK_MS)
}, { immediate: true })
// Saluto: alla prima apparizione del pulsante (una volta per apertura dell'app) Fishy saluta per HELLO_MS, poi torna a riposo.
// Con «movimento ridotto» il saluto salta del tutto: resta il pesce fermo.
const helloOn = ref(false)
let helloTimer = null
const reducedMotion = () => {
  const root = document.documentElement.dataset.motion
  if (root === 'reduce') return true
  return root !== 'full' && !!window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
}
watch(visible, v => {
  if (!v || helloShown || reducedMotion()) return
  helloShown = true
  helloOn.value = true
  helloTimer = setTimeout(() => { helloOn.value = false }, HELLO_MS)
}, { immediate: true })
const anim = computed(() => helloOn.value && (state.value === 'idle' || state.value === 'first') ? 'hello' : animState(state.value, okDone.value))
onMounted(() => { bubbleTimer = setTimeout(hideBubble, 6000); window.addEventListener('scroll', hideBubble, { once: true, passive: true, capture: true }); syncCompact(); mq?.addEventListener?.('change', syncCompact) })
onBeforeUnmount(() => { clearTimeout(okTimer); clearTimeout(helloTimer); clearTimeout(bubbleTimer); window.removeEventListener('scroll', hideBubble, { capture: true }); mq?.removeEventListener?.('change', syncCompact) })
</script>

<style scoped>
.fb-wrap { position: relative; display: flex; align-items: center; flex: none; }
.fb-wrap.float { position: fixed; top: calc(env(safe-area-inset-top) + 8px); right: 12px; z-index: 120; }
.fb { position: relative; display: inline-flex; align-items: center; gap: 6px; min-height: 48px; padding: 0 14px 0 8px; border-radius: 24px; cursor: pointer; flex: none;
  background: var(--sf); color: var(--fg); border: 2px solid var(--bd2); font-weight: 800; font-size: min(1.02rem, 20px); line-height: 1;
  transition: border-color var(--motion-base) var(--ease-enter), background-color var(--motion-base) var(--ease-enter), transform var(--motion-fast) var(--ease-standard); }
.fb:active { transform: scale(var(--scale-press)); }
.face { display: flex; width: 34px; height: 34px; flex: none; }
.word { white-space: nowrap; }
.st-listening { border-color: rgb(var(--color-sand-text)); }
.st-success { border-color: rgb(var(--color-success)); }
.st-error { border-color: rgb(var(--color-danger)); border-style: dashed; }
.st-offline { border-color: rgb(var(--color-muted)); }
.st-limit { border-color: rgb(var(--color-sand-text)); border-style: dotted; }
.ring { position: absolute; inset: -5px; border-radius: 29px; border: 3px solid transparent; border-top-color: rgb(var(--color-ocean)); border-right-color: rgb(var(--color-ocean) / .4); }
.badge { position: absolute; top: -8px; right: -6px; min-width: 24px; height: 24px; padding: 0 6px; border-radius: 12px; font-size: 15px; font-weight: 800; display: flex; align-items: center; justify-content: center;
  background: rgb(var(--color-sand)); color: #2b1d14; border: 2px solid rgb(var(--color-ink)); }
.mark { position: absolute; top: -6px; right: -4px; width: 24px; height: 24px; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: #fff; border: 2px solid rgb(var(--color-ink)); }
.mark.ok { background: rgb(var(--color-success)); } .mark.err { background: rgb(var(--color-danger)); }
.bubble { position: absolute; top: calc(100% + 8px); right: 0; z-index: 5; background: rgb(var(--color-surface)); color: var(--foam); border: 2px solid var(--border); border-radius: 24px 8px 24px 24px; padding: 8px 14px; font-size: 15px; font-weight: 800; white-space: nowrap; box-shadow: 0 6px 16px rgba(0, 0, 0, .18); }
.pill { display: flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 6px 0 14px; border-radius: 24px; background: rgb(var(--color-surface)); border: 2px solid rgb(var(--color-sand-text)); color: var(--foam); }
.rec { width: 10px; height: 10px; border-radius: 3px; background: rgb(var(--color-danger)); }
.timer { font-size: 1rem; min-width: 3ch; }
.stop { min-height: 40px; padding: 0 14px; border-radius: 20px; border: 0; background: rgb(var(--color-sand-text)); color: rgb(var(--color-ink)); font-weight: 800; font-size: 15px; display: flex; align-items: center; gap: 6px; cursor: pointer; }
</style>
