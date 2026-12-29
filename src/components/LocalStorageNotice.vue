<template>
  <div v-if="visible" class="storage-notice">
    <p>
      Salviamo solo ciò che serve a farti restare connesso. Nessuna pubblicità.
      <RouterLink to="/cookie-policy">Scopri di più</RouterLink>
    </p>
    <button type="button" class="dismiss" @click="dismiss">Ho capito</button>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { RouterLink, useRoute } from 'vue-router'

const STORAGE_KEY = 'fishlog_storage_notice_dismissed'

const visible = ref(!wasDismissed())

// Sono solo dati tecnici: se la persona prosegue nell'app senza toccare il pulsante, l'avviso
// sparisce da solo alla seconda pagina visitata, così non resta a coprire la barra.
const route = useRoute()
let navs = 0
watch(() => route.fullPath, () => { if (visible.value && ++navs >= 2) dismiss() })

function wasDismissed() {
  try {
    return localStorage.getItem(STORAGE_KEY) === '1'
  } catch {
    return false
  }
}

function dismiss() {
  visible.value = false
  try {
    localStorage.setItem(STORAGE_KEY, '1')
  } catch {}
}
</script>

<style scoped>
.storage-notice {
  @apply fixed bottom-0 inset-x-0 z-[300] flex items-center justify-between gap-3
         bg-surface border-t border-border px-4 py-2 text-sm text-muted shadow-[0_-4px_24px_rgba(0,0,0,0.25)];
}
.storage-notice p { @apply m-0 leading-snug; }
.dismiss { @apply flex-none min-h-[44px] px-4 rounded-full font-bold text-sm bg-ocean text-on-primary; }
.storage-notice a { @apply text-ocean-text hover:underline; }

/* Sotto i 768px c'è anche la bottom nav mobile fissa in fondo allo
   schermo (AppBottomNav.vue): l'avviso va sopra di lei, non sovrapposto. */
@media (max-width: 767px) {
  .storage-notice { bottom: calc(var(--bottom-nav-h) + env(safe-area-inset-bottom)); }
}
</style>
