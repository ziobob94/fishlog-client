<template>
  <!-- «I pesci oggi» (A12): il dettaglio dell'attività in una pagina. Stessi dati e stessi stati della scheda (caricamento, manca, senza rete). -->
  <section v-if="!place" class="fp-state">
    <p>{{ t('fishAct.summaryMissing') }}</p>
  </section>
  <section v-else-if="state === 'loading'" class="fp-state" aria-busy="true">
    <p class="fa-sr" role="status">{{ t('fishAct.loading') }}</p>
    <div class="m-skeleton" style="height:28px;width:55%"></div>
    <div class="m-skeleton" style="height:120px"></div>
  </section>
  <section v-else-if="state === 'missing'" class="fp-state">
    <p class="fp-t">{{ t('fishAct.missingTitle') }}</p>
    <p>{{ offlineNow ? t('fishAct.offlineMissing') : t('fishAct.missingText') }}</p>
    <button type="button" class="fl-btn1 m-press" :disabled="offlineNow || busy" @click="retry"><RefreshCw :size="18" aria-hidden="true" /> {{ t('fishAct.retry') }}</button>
  </section>
  <FishActivitySheet v-else page :rec="rec" :stale-time="state === 'offline' ? clock(rec.savedAt) : ''" />
</template>

<script setup>
import { ref, computed, watch, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { RefreshCw } from 'lucide-vue-next'
import FishActivitySheet from './FishActivitySheet.vue'
import { useFishActivityStore } from '../../stores/fishActivity.js'
import { useWeatherStore } from '../../stores/weather.js'
import { useOnline } from '../../composables/useOnline.js'
import { activityState, clock } from '../../utils/fishActivity.js'

const SEL = 'sel'
const { t } = useI18n()
const fish = useFishActivityStore()
const weather = useWeatherStore()
const online = useOnline()
const busy = ref(false), failed = ref(false)
const place = computed(() => weather.place)
const rec = computed(() => {
  const r = fish.records[SEL], p = place.value
  return r && p && Math.abs((r.lat ?? p.lat) - p.lat) < 0.001 && Math.abs((r.lon ?? p.lng) - p.lng) < 0.001 ? r : null
})
const offlineNow = computed(() => !online.value)
const state = computed(() => activityState({ rec: rec.value, loading: fish.loading || busy.value || (!rec.value && online.value && !failed.value), online: online.value }))
async function refresh(force = false) {
  const p = place.value
  if (!p) return
  failed.value = false
  const r = await fish.load([{ id: SEL, lat: p.lat, lon: p.lng }], { force })
  if (r === 'error' || r === 'offline') failed.value = true
}
async function retry() { busy.value = true; try { await refresh(true) } finally { busy.value = false } }
onMounted(() => refresh())
watch(() => [place.value?.lat, place.value?.lng], () => refresh())
watch(online, on => { if (on) refresh() })
</script>

<style scoped>
.fp-state { display: grid; gap: 10px; padding: 16px; border-radius: 24px; border: 2px solid var(--bd); background: var(--sf); }
.fp-state p { margin: 0; }
.fp-t { font-weight: 800; font-size: 1.12rem; }
.fa-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
</style>
