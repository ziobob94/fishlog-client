<template>
  <!-- Fishy a schermo intero: si apre da qualsiasi pagina con un tocco su Fishy, l'ascolto parte subito (C1–C11).
       Esc o «Chiudi» lo chiudono; il focus resta dentro finché è aperto. -->
  <Teleport to="body">
    <Transition name="fz-fade">
      <div v-if="open" ref="root" class="fz-root" role="dialog" aria-modal="true" :aria-label="t('fishy.title')" @keydown="onKey">
        <FishyScreen @close="hide" />
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, watch, nextTick, onBeforeUnmount } from 'vue'
import { useI18n } from 'vue-i18n'
import FishyScreen from './fishy/FishyScreen.vue'
import { useFishySheet } from '../composables/useFishySheet.js'

const { t } = useI18n()
const { open, hide } = useFishySheet()
const root = ref(null)
let opener = null

function focusables() {
  return [...(root.value?.querySelectorAll('a[href], button:not([disabled]), textarea, input, select, [tabindex]:not([tabindex="-1"])') || [])].filter(el => el.offsetParent !== null)
}
function onKey(e) {
  if (e.key === 'Escape') { e.stopPropagation(); hide(); return }
  if (e.key !== 'Tab') return
  const f = focusables()
  if (!f.length) return
  const first = f[0], last = f[f.length - 1]
  if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus() }
  else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus() }
}
watch(open, async o => {
  document.documentElement.classList.toggle('fz-lock', o)
  const app = document.getElementById('app'); if (app) app.inert = o   // sotto Fishy la pagina non si tocca né si legge
  if (o) { opener = document.activeElement; await nextTick() }
  else if (opener?.focus) { opener.focus({ preventScroll: true }); opener = null }
}, { flush: 'post' })
onBeforeUnmount(() => document.documentElement.classList.remove('fz-lock'))
</script>

<style>
.fz-root { position: fixed; inset: 0; z-index: 300; background: var(--bg); }
.fz-lock, .fz-lock body { overflow: hidden; }
.fz-fade-enter-active, .fz-fade-leave-active { transition: opacity .18s ease, transform .18s ease; }
.fz-fade-enter-from, .fz-fade-leave-to { opacity: 0; transform: translateY(12px); }
@media (prefers-reduced-motion: reduce) { .fz-fade-enter-active, .fz-fade-leave-active { transition: none; } }
</style>
