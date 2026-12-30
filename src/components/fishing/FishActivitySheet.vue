<template>
  <!-- page: lo stesso contenuto, in una pagina (I pesci oggi) invece che in un foglio -->
  <component :is="page ? 'div' : BottomSheet" v-bind="page ? { class: 'fs-pagewrap' } : { modelValue, label: t('fishAct.sheetTitle'), 'onUpdate:modelValue': v => $emit('update:modelValue', v) }">
    <div class="fs">
      <div v-if="!page" class="fs-top">
        <h2 class="fs-title">{{ t('fishAct.sheetTitle') }}</h2>
        <span class="wx-tag">{{ t('fishAct.tag') }}</span>
      </div>
      <h2 v-else class="fs-simple">{{ t('fishAct.question') }} {{ t(`fishAct.simple.${key}`) }} <FishMeter :level="rec.level" fish /></h2>
      <p v-if="!page" class="fs-level"><span class="fs-word">{{ word }}</span> <span class="wx-num fs-n" aria-hidden="true">{{ rec.level }}/5</span></p>
      <FishMeter v-if="!page" :level="rec.level" />
      <p class="fs-advice" :class="{ 'fs-card': page }">{{ t(`fishAct.advice.${key}`) }}</p>
      <p v-if="staleTime" class="fs-stale" role="status">{{ t('fishAct.offlineStale', { time: staleTime }) }}</p>

      <h3 class="fs-h">{{ page ? t('fishAct.pageHours') : t('fishAct.hoursTitle') }}</h3>
      <p v-if="detail.loading" class="fs-muted" role="status">{{ t('fishAct.loading') }}</p>
      <FishHoursChart v-else-if="act" :hours="act.hours" :hour="rec.hour" :level="rec.level" :sunrise="sun.sunrise" :sunset="sun.sunset" :windows="act.windows" />
      <p v-else class="fs-muted">{{ t('fishAct.chartMissing') }}</p>

      <h3 v-if="!page" class="fs-h">{{ t('fishAct.windowsTitle') }}</h3>
      <p v-if="act || !page" class="fs-p wx-num" :class="{ 'fs-bold': page }">{{ windowsText(act?.windows || [], t('fishAct.windowNone')) }}</p>

      <h3 class="fs-h">{{ page ? t('fishAct.pageFactors') : t('fishAct.factorsTitle') }}</h3>
      <ul class="fs-factors">
        <li v-for="f in factors" :key="f.key">
          <span class="fs-fname">{{ t(`fishAct.factors.${f.key}`) }} <template v-if="!page"><span aria-hidden="true">{{ ARROW[f.effect] }}</span><span class="fs-sr">{{ t(`fishAct.effect.${f.effect}`) }}</span></template></span>
          <span v-if="page" class="fs-eff" :class="`fs-eff-${f.effect}`">{{ t(`fishAct.effect.${f.effect}`) }}</span>
          <span v-if="f.text" class="fs-ftext">{{ f.text }}</span>
        </li>
      </ul>

      <p v-if="page" class="fs-note">{{ t('fishAct.pageNote') }}</p>
      <button ref="howBtn" type="button" class="fs-how m-press" aria-haspopup="dialog" @click="howOpen = true"><Info :size="16" aria-hidden="true" /> {{ t('fishAct.how') }}</button>
      <button v-if="!page" type="button" class="fs-close m-press" @click="$emit('update:modelValue', false)">{{ t('fishAct.close') }}</button>
    </div>
  </component>

  <BottomSheet v-model="howOpen" :label="t('fishAct.howTitle')">
    <div class="fs">
      <h2 class="fs-title">{{ t('fishAct.howTitle') }}</h2>
      <p class="fs-p">{{ t('fishAct.howP1') }}</p>
      <ul class="fs-how-list"><li v-for="(x, i) in howList" :key="i">{{ x }}</li></ul>
      <p class="fs-p">{{ t('fishAct.howP2') }}</p>
      <button type="button" class="fs-close m-press" @click="howOpen = false">{{ t('fishAct.close') }}</button>
    </div>
  </BottomSheet>
</template>

<script setup>
// Dettaglio dell'attività: livello, 24 barre, finestre e fattori con spiegazione (stessa fonte del dettaglio giorno del Meteo).
// Il secondo foglio spiega il calcolo. Esc chiude il foglio in alto, il focus resta dentro (BottomSheet).
import { ref, computed, watch, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { Info } from 'lucide-vue-next'
import BottomSheet from '../motion/BottomSheet.vue'
import FishMeter from './FishMeter.vue'
import FishHoursChart from './FishHoursChart.vue'
import { useWeatherStore } from '../../stores/weather.js'
import { levelKey, visibleFactors, windowsText, EFFECT_ARROW as ARROW } from '../../utils/fishActivity.js'
import '../../assets/weather.css'

const props = defineProps({ page: Boolean, modelValue: Boolean, rec: { type: Object, required: true }, staleTime: { type: String, default: '' } })
defineEmits(['update:modelValue'])
const { t, tm } = useI18n()
const weather = useWeatherStore()
const howOpen = ref(false)
const detail = ref({ loading: false, data: null })

const key = computed(() => levelKey(props.rec.level))
const word = computed(() => t(`fishAct.levels.${key.value}`))
const howList = computed(() => tm('fishAct.howList'))
const act = computed(() => detail.value.data?.activity || null)
const sun = computed(() => ({ sunrise: weather.data?.daily?.[0]?.sunrise ?? null, sunset: weather.data?.daily?.[0]?.sunset ?? null }))
// Spiegazione per fattore: il server dà il testo prudente; l'ordine e l'effetto sono quelli dell'ora corrente.
const factors = computed(() => {
  const text = new Map((act.value?.factors || []).map(f => [f.key, f.text]))
  return visibleFactors(props.rec.factors, props.page ? 5 : 3).map(f => ({ ...f, text: text.get(f.key) || '' }))
})

async function loadDetail() {
  detail.value = { loading: true, data: null }
  const r = await weather.loadFishing(props.rec.date)
  detail.value = { loading: false, data: r.data }
}
watch(() => props.modelValue, open => {
  if (!open) { howOpen.value = false; return }
  loadDetail()
})
// In pagina il foglio non si apre e non si chiude: il dettaglio si carica subito
onMounted(() => { if (props.page) loadDetail() })
</script>

<style scoped>
.fs { display: grid; gap: 10px; padding-top: 4px; }
.fs-top { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
.fs-title { font-family: var(--font-display); font-size: 1.3rem; margin: 0; }
.fs-level { margin: 0; display: flex; align-items: baseline; gap: 10px; }
.fs-word { font-family: var(--font-display); font-size: 1.8rem; font-weight: 700; }
.fs-n { color: rgb(var(--color-muted)); }
.fs-advice, .fs-p { margin: 0; font-size: .95rem; line-height: 1.45; }
.fs-stale, .fs-muted { margin: 0; font-size: 0.9rem; color: rgb(var(--color-muted)); }
.fs-h { font-size: 0.9rem; font-weight: 800;   color: rgb(var(--color-muted)); margin: 10px 0 0; }
.fs-factors { list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; }
.fs-fname { display: block; font-weight: 800; }
.fs-ftext { display: block; font-size: .9rem; line-height: 1.4; color: rgb(var(--color-muted)); }
.fs-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.fs-how-list { margin: 0; padding-left: 20px; display: grid; gap: 6px; font-size: .92rem; line-height: 1.4; }
.fs-how, .fs-close { min-height: 48px; display: inline-flex; align-items: center; justify-content: center; gap: 6px; padding: 0 14px; border-radius: 12px; font: inherit; font-weight: 800; cursor: pointer; }
.fs-how { border: 1px solid rgb(var(--color-border-light)); background: none; color: rgb(var(--color-ocean-text)); margin-top: 6px; }
.fs-close { border: 0; background: rgb(var(--color-surface-2)); color: inherit; }
.fs-how:focus-visible, .fs-close:focus-visible { outline: 2px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
.fs-simple { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; margin: 0; font-size: 1.5rem; line-height: 1.15; }
.fs-pagewrap { display: block; }
.fs-h { font-family: var(--font-display); font-size: 1.4rem; font-weight: 800; margin: 18px 0 8px; }
.fs-card { padding: 0; }
.fs-bold { font-weight: 800; }
.fs-eff { margin-left: auto; font-weight: 800; }
.fs-eff-up { color: var(--ok); } .fs-eff-down { color: var(--pb); }
.fs-note { margin: 12px 0 0; padding: 14px 16px; border-radius: 20px; background: var(--sunb); font-weight: 700; line-height: 1.35; }
.fs-pagewrap .fs-factors li { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 2px 12px; }
.fs-pagewrap .fs-ftext { flex-basis: 100%; }
</style>
