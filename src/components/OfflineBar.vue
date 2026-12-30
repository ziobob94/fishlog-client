<template>
  <div v-if="kind" class="ob" :class="`ob-${kind}`" :role="kind === 'fix' ? 'alert' : 'status'">
    <component :is="icon" :size="24" aria-hidden="true" class="ob-i" />
    <span class="ob-t">
      <b>{{ title }}</b>
      <span v-if="text"> {{ text }}</span>
    </span>
    <RouterLink v-if="kind === 'fix'" to="/da-sistemare" class="ob-a">{{ t('toFix.fix') }}</RouterLink>
  </div>
</template>
<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { WifiOff, AlertCircle, RefreshCw } from 'lucide-vue-next'
import { useOfflineStore } from '../stores/offline.js'
import { useOnline } from '../composables/useOnline.js'

const { t } = useI18n()
const off = useOfflineStore()
const online = useOnline()
const errors = computed(() => off.outbox.filter(i => i.status === 'error').length)
const waiting = computed(() => off.pendingCount)
const kind = computed(() => {
  if (!online.value) return 'off'
  if (errors.value) return 'fix'
  if (off.syncing && off.pendingCount) return 'sync'
  return ''
})
const icon = computed(() => ({ off: WifiOff, fix: AlertCircle, sync: RefreshCw })[kind.value])
const title = computed(() => kind.value === 'off' ? t('offbar.offTitle') : kind.value === 'fix' ? t('offbar.fixTitle', { n: errors.value }, errors.value) : t('offbar.sending'))
const text = computed(() => kind.value === 'off' ? t('offbar.offQueue', { n: waiting.value }, waiting.value) : kind.value === 'fix' ? t('offbar.fixText', errors.value > 1 ? 1 : 0) : '')
</script>
<style scoped>
.ob { display: flex; align-items: center; gap: 12px; padding: calc(10px + env(safe-area-inset-top)) 16px 10px; font-weight: 600; line-height: 1.3; color: var(--fg); }
.ob-off { background: var(--sunb); }
.ob-fix { background: var(--dgb); }
.ob-sync { background: var(--sky); }
.ob-i { flex: none; }
.ob-t { flex: 1; min-width: 0; }
.ob-t b { font-weight: 800; }
.ob-a { flex: none; min-height: 48px; display: inline-flex; align-items: center; padding: 0 16px; border-radius: 999px; border: 2px solid currentColor; font-weight: 800; color: var(--fg); text-decoration: none; background: #fff8; }
@media (min-width: 1024px) { .ob { padding-top: 10px; } }
</style>
