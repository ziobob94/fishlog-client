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
  position: fixed; left: 0; right: 0; bottom: 0; z-index: 300; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px 14px;
  background: var(--sf); color: var(--fg); border-top: 2px solid var(--bd); padding: 12px 16px calc(12px + env(safe-area-inset-bottom)); font-size: 1rem; box-shadow: 0 -4px 24px rgba(43, 29, 20, .18);
}
.storage-notice p { margin: 0; line-height: 1.4; flex: 1 1 14rem; min-width: 0; font-weight: 700; }
.dismiss { flex: none; min-height: 52px; padding: 0 22px; border-radius: 20px; border: 0; background: var(--pb); color: var(--onp); font: inherit; font-weight: 900; cursor: pointer; }
.dismiss:focus-visible, .storage-notice a:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
.storage-notice a { color: var(--ac); font-weight: 800; text-decoration: underline; text-underline-offset: 3px; }

/* Sotto i 768px c'è anche la barra mobile fissa in fondo allo schermo: l'avviso va sopra di lei, non sovrapposto. */
@media (max-width: 767px) {
  .storage-notice { bottom: calc(var(--bottom-nav-h) + env(safe-area-inset-bottom)); padding-bottom: 12px; }
}
</style>
