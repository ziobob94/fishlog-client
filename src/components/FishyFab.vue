<template>
  <!-- Fishy, l'assistente vocale: sempre a portata di mano, anche senza uscita in corso. -->
  <div v-if="visible" class="fab-wrap" :class="{ compact, tucked: tucked && state === 'idle' }">
    <Transition name="fishy-pop">
      <span v-if="state === 'first' && bubbleOn" class="bubble" aria-hidden="true">{{ t('fishy.bubble') }}</span>
    </Transition>

    <!-- Ascolto: pillola con timer in mono e tasto Ferma (il bottone alterna «Inizia» e «Ferma»: niente pressioni lunghe) -->
    <div v-if="state === 'listening'" class="pill" role="group" :aria-label="t('fishy.fabAria')">
      <span class="rec" aria-hidden="true"></span>
      <span class="fl-mono timer">{{ elapsedLabel }}</span>
      <button type="button" class="stop" @click="finish"><Square :size="14" fill="currentColor" /> {{ t('fishy.stop') }}</button>
    </div>

    <button
      type="button" class="fab" :class="[`st-${state}`, { 'fishy-shake': state === 'error' }]"
      :aria-label="state === 'listening' ? t('fishy.stopAria') : t('fishy.fabAria')" :title="t('fishy.fabAria')"
      @click="onClick"
    >
      <span v-if="state === 'busy'" class="ring fishy-spin" aria-hidden="true"></span>
      <FishyAnimated v-if="anim" :state="anim" :size="compact ? 32 : 44" />
      <Fishy v-else :expression="EXPRESSION[state]" :size="compact ? 32 : 44" avatar />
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
const { state, queued, elapsedLabel, finish } = useFishyVoice()

// Nascosto dove lo spazio è già di Fishy o dei comandi: pagine senza tab bar (scheda uscita: lì c'è la riga comandi
// larga), chat a tutta altezza, pagine pubbliche, e mentre il foglio è aperto.
const visible = computed(() => auth.isLoggedIn && !route.meta.public && !route.meta.hideBottomNav && !route.meta.fullHeight && route.name !== 'new-session' && !sheet.open.value)
const badge = computed(() => queued.value > 0 && (state.value === 'offline' || state.value === 'limit') ? badgeLabel(queued.value) : '')
// Il fumetto resta solo qualche secondo e sparisce allo scroll: non deve coprire il testo sotto.
const bubbleOn = ref(true)
const hideBubble = () => { bubbleOn.value = false }
let bubbleTimer = null
const compact = ref(false) // 40 px dove lo spazio è stretto: schermo sotto i 360 px o altezza ridotta (tastiera aperta)
const mq = typeof window !== 'undefined' && window.matchMedia ? window.matchMedia('(max-width: 359px), (max-height: 480px)') : null
const syncCompact = () => { compact.value = !!mq?.matches }

// Scorrendo verso il basso il pulsante si ritira di lato (resta un lembo da toccare) e non copre più
// card, tag e pulsanti; risale appena si scorre verso l'alto o si è in cima.
const tucked = ref(false)
let lastY = 0
function onScrollTuck(e) {
  const el = e.target === document ? document.scrollingElement : e.target
  const y = el?.scrollTop ?? window.scrollY
  if (Math.abs(y - lastY) < 12) return
  tucked.value = y > lastY && y > 80
  lastY = y
}
function onClick() { if (state.value === 'listening') finish(); else sheet.show() }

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
onMounted(() => { bubbleTimer = setTimeout(hideBubble, 6000); window.addEventListener('scroll', hideBubble, { once: true, passive: true, capture: true }); window.addEventListener('scroll', onScrollTuck, { passive: true, capture: true }); syncCompact(); mq?.addEventListener?.('change', syncCompact) })
onBeforeUnmount(() => { clearTimeout(okTimer); clearTimeout(helloTimer); clearTimeout(bubbleTimer); window.removeEventListener('scroll', hideBubble, { capture: true }); window.removeEventListener('scroll', onScrollTuck, { capture: true }); mq?.removeEventListener?.('change', syncCompact) })
</script>

<style scoped>
.fab-wrap { position: fixed; right: 16px; z-index: 150; display: flex; align-items: center; gap: 8px; flex-direction: row-reverse;
  bottom: calc(var(--bottom-nav-h) + 16px + env(safe-area-inset-bottom)); }
@media (min-width: 768px) { .fab-wrap { bottom: 24px; } }
.fab-wrap { transition: transform var(--motion-base) var(--ease-standard); }
.fab-wrap.tucked { transform: translateX(calc(100% - 14px)); }
.fab-wrap.tucked .fab { opacity: .85; }
.fab { position: relative; width: 56px; height: 56px; padding: 0; border-radius: 50%; cursor: pointer; flex: none;
  display: flex; align-items: center; justify-content: center;
  background: rgb(var(--color-sea-deep)); border: 2px solid rgb(var(--color-ocean));
  box-shadow: 0 8px 22px rgba(0, 0, 0, .3);
  transition: border-color var(--motion-base) var(--ease-enter), background-color var(--motion-base) var(--ease-enter), transform var(--motion-fast) var(--ease-standard); }
.fab:active { transform: scale(var(--scale-press)); }
.compact .fab { width: 40px; height: 40px; }
/* Il contorno e un po' di margine mantengono 44 px di area utile anche a 40 px */
.compact .fab::before { content: ''; position: absolute; inset: -2px; }
.st-listening { border-color: rgb(var(--color-sand-text)); }
.st-success { border-color: rgb(var(--color-success)); }
.st-error { border-color: rgb(var(--color-danger)); border-style: dashed; }
.st-offline { border-color: rgb(var(--color-muted)); }
.st-limit { border-color: rgb(var(--color-sand-text)); border-style: dotted; }
.ring { position: absolute; inset: -5px; border-radius: 50%; border: 3px solid transparent; border-top-color: rgb(var(--color-ocean)); border-right-color: rgb(var(--color-ocean) / .4); }
.badge { position: absolute; top: -4px; right: -4px; min-width: 22px; height: 22px; padding: 0 5px; border-radius: 11px; font-size: 12px; font-weight: 700; display: flex; align-items: center; justify-content: center;
  background: rgb(var(--color-sand-text)); color: rgb(var(--color-ink)); border: 2px solid rgb(var(--color-ink)); }
.mark { position: absolute; top: -4px; right: -4px; width: 22px; height: 22px; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: #fff; border: 2px solid rgb(var(--color-ink)); }
.mark.ok { background: rgb(var(--color-success)); } .mark.err { background: rgb(var(--color-danger)); }
.bubble { background: rgb(var(--color-surface)); color: var(--foam); border: 1px solid var(--border); border-radius: 24px 24px 8px 24px; padding: 8px 12px; font-size: 14px; font-weight: 700; white-space: nowrap; box-shadow: 0 6px 16px rgba(0, 0, 0, .25); }
.pill { display: flex; align-items: center; gap: 8px; height: 48px; padding: 0 6px 0 14px; border-radius: 24px; background: rgb(var(--color-surface)); border: 2px solid rgb(var(--color-sand-text)); color: var(--foam); box-shadow: 0 6px 16px rgba(0, 0, 0, .25); }
.rec { width: 10px; height: 10px; border-radius: 3px; background: rgb(var(--color-danger)); }
.timer { font-size: 16px; font-weight: 700; min-width: 3ch; }
.stop { min-height: 44px; padding: 0 14px; border-radius: 22px; border: 0; background: rgb(var(--color-sand-text)); color: rgb(var(--color-ink)); font-weight: 800; font-size: 14px; display: flex; align-items: center; gap: 6px; cursor: pointer; }
</style>
