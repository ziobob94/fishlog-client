<template>
  <!-- «Cambia posto» apre la pagina «Quale posto?»; «Aggiorna» ricarica il tempo di questo posto. -->
  <div class="pb-btns">
    <RouterLink to="/meteo/posto" class="pb-b m-press"><Search :size="22" aria-hidden="true" /> <span>{{ t('weather.change') }}</span></RouterLink>
    <button v-if="place" type="button" class="pb-b m-press" :aria-disabled="offline || refreshing || undefined" @click="!offline && !refreshing && $emit('refresh')">
      <span v-if="refreshing" class="m-spinner" style="width:20px;height:20px" aria-hidden="true"></span><RefreshCw v-else :size="22" aria-hidden="true" />
      <span>{{ refreshing ? t('weather.refreshingShort') : t('weather.refreshShort') }}</span>
    </button>
  </div>
</template>

<script setup>
import { useI18n } from 'vue-i18n'
import { Search, RefreshCw } from 'lucide-vue-next'
defineProps({ mode: { type: String, default: 'here' }, place: { type: Object, default: null }, updated: { type: String, default: '' }, offline: Boolean, refreshing: Boolean })
defineEmits(['refresh'])
const { t } = useI18n()
</script>

<style scoped>
.pb-btns { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.pb-b { display: flex; align-items: center; justify-content: center; gap: 8px; min-height: 58px; padding: 8px 8px; border-radius: 20px; border: 2px solid var(--bd2); background: var(--sf); color: var(--fg); font: inherit; font-size: 1.06rem; font-weight: 800; line-height: 1.15; text-align: center; text-decoration: none; cursor: pointer; }
.pb-b[aria-disabled='true'] { opacity: .55; cursor: not-allowed; }
.pb-b:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
</style>
