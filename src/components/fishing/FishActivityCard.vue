<template>
  <!-- «Attività dei pesci»: sotto il meteo, sopra «Le mie località». Stima indicativa (livello 1-5 per l'ora corrente del luogo). -->
  <section v-if="place && state !== 'hidden'" class="fa" :class="{ 'fa-embedded': embedded, 'fa-compact': compact, 'fa-summary': summary }" aria-labelledby="fa-title" :aria-busy="state === 'loading' ? 'true' : undefined">
    <div v-if="!compact && !summary" class="fa-head">
      <h2 id="fa-title" class="fa-title">{{ t('fishAct.title') }}</h2>
      <p v-if="!embedded" class="fa-note">{{ t('fishAct.note') }}</p>
    </div>

    <div v-if="state === 'loading'" class="fa-sk">
      <p class="fa-sr" role="status">{{ t('fishAct.loading') }}</p>
      <div class="m-skeleton" style="height:28px;width:55%"></div>
      <div class="m-skeleton" style="height:10px;width:70%"></div>
      <div class="m-skeleton" style="height:16px"></div>
    </div>

    <div v-else-if="state === 'missing'" class="fa-missing">
      <p class="fa-missing-t">{{ t('fishAct.missingTitle') }}</p>
      <p class="fa-missing-p">{{ offlineNow ? t('fishAct.offlineMissing') : t('fishAct.missingText') }}</p>
      <button type="button" class="fa-retry m-press" :disabled="offlineNow || busy" @click="retry"><RefreshCw :size="16" aria-hidden="true" /> {{ t('fishAct.retry') }}</button>
    </div>

    <template v-else>
      <div v-if="summary" class="fa-sum">
        <h2 class="fa-sum-h">{{ t('fishAct.question') }} {{ simpleWord }}</h2>
        <FishMeter :level="rec.level" fish />
        <p class="fa-sum-p">{{ bestText }}</p>
        <RouterLink to="/meteo/pesci" class="fa-why m-press">{{ t('fishAct.why') }} <ChevronRight :size="20" aria-hidden="true" /></RouterLink>
      </div>
      <button v-else-if="compact" type="button" class="fa-line m-press" aria-haspopup="dialog" :aria-label="`${t('fishAct.question')} ${simpleWord}. ${t('fishAct.title')}`" @click="open = true">
        <span class="fa-q">{{ t('fishAct.question') }} {{ simpleWord }}</span>
        <FishMeter :level="rec.level" fish />
      </button>
      <button v-else type="button" class="fa-main m-press" aria-haspopup="dialog" @click="open = true">
        <span class="fa-level">
          <span class="fa-word">{{ word }}</span>
          <FishMeter :level="rec.level" />
        </span>
        <span class="fa-advice">{{ t(`fishAct.advice.${key}`) }}</span>
        <span class="fa-next"><Clock :size="14" aria-hidden="true" /><span><span class="fa-next-k">{{ t('fishAct.nextWindow') }}:</span> {{ nextText }}</span></span>
        <FishFactors :factors="rec.factors" :view="weather.data" />
      </button>
      <p v-if="state === 'offline'" class="fa-stale" role="status"><WifiOff :size="14" aria-hidden="true" /> {{ t('fishAct.offlineStale', { time: clock(rec.savedAt) }) }}</p>
      <FishActivitySheet v-model="open" :rec="rec" :stale-time="state === 'offline' ? clock(rec.savedAt) : ''" />
    </template>
  </section>
</template>

<script setup>
import { ref, computed, watch, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { RefreshCw, WifiOff, Clock, ChevronRight } from 'lucide-vue-next'
import FishMeter from './FishMeter.vue'
import FishFactors from './FishFactors.vue'
import FishActivitySheet from './FishActivitySheet.vue'
import { useFishActivityStore } from '../../stores/fishActivity.js'
import { useWeatherStore } from '../../stores/weather.js'
import { useOnline } from '../../composables/useOnline.js'
import { activityState, levelKey, clock } from '../../utils/fishActivity.js'
import '../../assets/weather.css'

// embedded: senza riquadro proprio (la nota «Indicativa» è nascosta). Nella Home è una scheda a sé.
defineProps({ embedded: { type: Boolean, default: false }, compact: { type: Boolean, default: false }, summary: { type: Boolean, default: false } }) // compact: una riga («I pesci? Così così» e i pesciolini) che apre il foglio
const SEL = 'sel'
const { t } = useI18n()
const fish = useFishActivityStore()
const weather = useWeatherStore()
const online = useOnline()
const open = ref(false), busy = ref(false)

const place = computed(() => weather.place)
const spot = computed(() => (place.value ? { id: SEL, lat: place.value.lat, lon: place.value.lng } : null))
const rec = computed(() => {
  const r = fish.records[SEL]
  const p = place.value
  // il record vale solo per il luogo mostrato adesso
  return r && p && Math.abs((r.lat ?? p.lat) - p.lat) < 0.001 && Math.abs((r.lon ?? p.lng) - p.lng) < 0.001 ? r : null
})
const offlineNow = computed(() => !online.value)
const state = computed(() => activityState({ rec: rec.value, loading: fish.loading || busy.value || (!rec.value && online.value && !failed.value), online: online.value }))
const failed = ref(false)
const hh = s => String(s).replace(/:00$/, '').replace(/^0(\d)/, '$1')
const key = computed(() => levelKey(rec.value?.level))
const word = computed(() => t(`fishAct.levels.${key.value}`))
const bestText = computed(() => {
  const w = rec.value?.nextWindow
  if (!w) return t('fishAct.windowNone')
  return w.now ? t('fishAct.bestNow', { to: hh(w.to) }) : t('fishAct.bestWindow', { from: hh(w.from), to: hh(w.to) })
})
const simpleWord = computed(() => t(`fishAct.simple.${key.value}`))
const nextText = computed(() => {
  const w = rec.value?.nextWindow
  if (!w) return t('fishAct.windowNone')
  return t(w.now ? 'fishAct.windowNow' : 'fishAct.windowRange', { from: w.from, to: w.to })
})

async function refresh(force = false) {
  if (!spot.value) return
  failed.value = false
  const r = await fish.load([spot.value], { force })
  if (r === 'error' || r === 'offline') failed.value = true
}
async function retry() { busy.value = true; try { await refresh(true) } finally { busy.value = false } }

onMounted(() => refresh())
watch(() => [place.value?.lat, place.value?.lng], () => refresh())
watch(online, on => { if (on) refresh() })
</script>

<style scoped>
.fa { display: grid; gap: 8px; margin: 0; padding: 12px 16px 14px; border-radius: 24px 24px 24px 8px; background: rgb(var(--color-surface)); border: 1px solid rgb(var(--color-border)); }
.fa.fa-embedded { margin: 0; padding: 12px 0 0; border: 0; border-top: 1px solid rgb(var(--color-border)); border-radius: 0; background: none; }
.fa-head { display: grid; gap: 2px; }
.fa-note { margin: 0; font-size: 0.9rem; color: rgb(var(--color-muted)); }
.fa-title { font-family: var(--font-display); font-size: 1.3rem; margin: 0; }
.fa-main { display: grid; gap: 10px; width: 100%; min-height: 48px; padding: 0; text-align: left; font: inherit; color: inherit; background: none; border: 0; border-radius: 14px; cursor: pointer; }
.fa-main:focus-visible, .fa-retry:focus-visible { outline: 2px solid rgb(var(--color-ocean-text)); outline-offset: 4px; }
.fa-level { display: flex; align-items: center; flex-wrap: wrap; gap: 6px 14px; }
.fa-word { font-family: var(--font-display); font-size: 1.9rem; font-weight: 700; line-height: 1.1; }
.fa-advice { font-size: 1rem; line-height: 1.4; font-weight: 600; color: rgb(var(--color-foam)); }
.fa-next { display: flex; align-items: flex-start; gap: 6px; margin-top: 2px; font-size: 0.9rem; line-height: 1.35; color: rgb(var(--color-muted)); font-variant-numeric: tabular-nums; }
.fa-next svg { flex: none; margin-top: 2px; }
.fa-next-k { font-weight: 700; }
.fa-stale { display: flex; align-items: center; gap: 6px; margin: 0; font-size: 0.9rem; color: rgb(var(--color-muted)); }
.fa-sk { display: grid; gap: 10px; }
.fa-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); margin: 0; }
.fa-missing { display: grid; gap: 6px; justify-items: start; }
.fa-missing-t { margin: 0; font-weight: 800; }
.fa-missing-p { margin: 0; font-size: 0.9rem; color: rgb(var(--color-muted)); }
.fa-retry { min-height: 48px; display: inline-flex; align-items: center; gap: 6px; padding: 0 14px; border: 1px solid rgb(var(--color-border-light)); border-radius: 12px; background: none; color: rgb(var(--color-ocean-text)); font: inherit; font-weight: 800; cursor: pointer; }
.fa-retry:disabled { opacity: .45; cursor: not-allowed; }
.fa-compact { padding: 0; border: 0; background: none; border-radius: 0; }
.fa-line { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; width: 100%; min-height: 56px; padding: 8px 16px; border: 0; background: none; color: rgb(var(--color-foam)); font: inherit; text-align: left; cursor: pointer; }
.fa-line:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: -3px; }
.fa-q { font-weight: 800; }
.fa-compact .fa-missing, .fa-compact .fa-sk, .fa-compact .fa-stale { padding: 8px 16px; }
.fa-summary { padding: 16px; border-radius: 24px; background: var(--sf); border: 2px solid var(--bd); }
.fa-sum { display: grid; gap: 10px; justify-items: start; }
.fa-sum-h { margin: 0; font-size: 1.5rem; line-height: 1.15; }
.fa-sum-p { margin: 0; font-size: 1.06rem; line-height: 1.35; }
.fa-why { display: inline-flex; align-items: center; gap: 4px; min-height: 48px; color: rgb(var(--color-ocean-text)); font-weight: 800; text-decoration: none; }
.fa-why:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
</style>
