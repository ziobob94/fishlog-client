<template>
  <BottomSheet :model-value="modelValue" :label="title" @update:model-value="v => $emit('update:modelValue', v)">
    <div class="wrs">
      <template v-if="mode === 'history'">
        <h2 class="wrs-title">{{ t('weather.rose.historyTitle') }}</h2>
        <ol class="wrs-hist">
          <li v-for="h in ROSE_HISTORY" :key="h.title"><b>{{ h.title }}</b><span>{{ h.text }}</span></li>
        </ol>
        <button type="button" class="wrs-link m-press" @click="$emit('select', wind || 'N')">{{ t('weather.rose.backToWinds') }}</button>
      </template>
      <template v-else-if="w">
        <div class="wrs-head">
          <h2 class="wrs-title">{{ w.name }}</h2>
          <button type="button" class="wrs-ico m-press" :aria-label="t('weather.rose.historyIcon')" :title="t('weather.rose.historyIcon')" @click="$emit('history')"><Landmark :size="20" aria-hidden="true" /></button>
        </div>
        <p class="wrs-sub">{{ t('weather.wind.from') }} {{ w.from }} · <span class="wx-num">{{ w.deg }}°</span> · {{ wind }}</p>
        <p v-if="current" class="wrs-now">{{ t('weather.rose.now') }}</p>
        <section><h3>{{ t('weather.rose.character') }}</h3><p>{{ w.character }}</p></section>
        <section><h3>{{ t('weather.rose.fishing') }}</h3><p>{{ w.fishing }}</p></section>
        <section v-if="showHistory"><h3>{{ t('weather.rose.origin') }}</h3><p>{{ w.history }}</p></section>
        <button v-else type="button" class="wrs-link m-press" @click="showHistory = true"><Landmark :size="16" aria-hidden="true" /> {{ t('weather.rose.showOrigin') }}</button>
        <nav class="wrs-nav" :aria-label="t('weather.rose.others')">
          <button v-for="k in WIND_KEYS" :key="k" type="button" class="wrs-chip m-press" :class="{ on: k === wind }" :aria-pressed="k === wind" @click="$emit('select', k)">{{ k }}</button>
        </nav>
      </template>
      <button type="button" class="wrs-close m-press" @click="$emit('update:modelValue', false)">{{ t('home.weather.detail.close') }}</button>
    </div>
  </BottomSheet>
</template>

<script setup>
// Scheda di un vento (tocco sulla rosa) o storia della rosa dei venti (icona info). L'icona del monumento nella scheda
// del vento mostra l'origine del nome e porta alla storia generale.
import { ref, computed, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { Landmark } from 'lucide-vue-next'
import BottomSheet from '../motion/BottomSheet.vue'
import { WINDS, WIND_KEYS, ROSE_HISTORY } from '../../utils/windLore.js'
import '../../assets/weather.css'
const props = defineProps({ modelValue: Boolean, mode: { type: String, default: 'wind' }, wind: { type: String, default: null }, current: { type: Boolean, default: false } })
defineEmits(['update:modelValue', 'select', 'history'])
const { t } = useI18n()
const showHistory = ref(false)
const w = computed(() => WINDS[props.wind] ?? null)
const title = computed(() => props.mode === 'history' ? t('weather.rose.historyTitle') : w.value?.name ?? '')
watch(() => [props.wind, props.modelValue], () => { showHistory.value = false })
</script>

<style scoped>
.wrs { display: grid; gap: 10px; padding-top: 4px; }
.wrs-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
.wrs-title { font-family: var(--font-display); font-size: 1.3rem; margin: 0; }
.wrs-sub, .wrs section p { margin: 0; font-size: .9rem; line-height: 1.45; }
.wrs-sub { color: rgb(var(--color-muted)); }
.wrs-now { margin: 0; font-size: 0.9rem; font-weight: 800; color: rgb(var(--color-ocean-text)); }
.wrs section h3 { margin: 6px 0 2px; font-size: 0.9rem; font-weight: 800; text-transform: uppercase; letter-spacing: .08em; color: rgb(var(--color-ocean-text)); }
.wrs-hist { list-style: none; margin: 0; padding: 0; display: grid; gap: 12px; }
.wrs-hist li { display: grid; gap: 2px; font-size: .9rem; line-height: 1.45; }
.wrs-hist span { color: rgb(var(--color-muted)); }
.wrs-ico { width: 44px; height: 44px; border: 0; border-radius: 12px; background: rgb(var(--color-surface-2)); color: rgb(var(--color-ocean-text)); display: grid; place-items: center; cursor: pointer; flex: none; }
.wrs-link { display: inline-flex; align-items: center; gap: 6px; justify-self: start; min-height: 44px; border: 0; background: none; padding: 0; font: inherit; font-weight: 700; color: rgb(var(--color-ocean-text)); cursor: pointer; }
.wrs-nav { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 4px; }
.wrs-chip { min-width: 44px; min-height: 44px; border: 0; border-radius: 12px; background: rgb(var(--color-surface-2)); color: inherit; font: inherit; font-weight: 700; cursor: pointer; }
.wrs-chip.on { background: rgb(var(--color-ocean-text)); color: rgb(var(--color-surface-2)); }
.wrs-close { min-height: 44px; margin-top: 4px; border: 0; border-radius: 12px; background: rgb(var(--color-surface-2)); color: inherit; font: inherit; font-weight: 800; cursor: pointer; }
.wrs-ico:focus-visible, .wrs-link:focus-visible, .wrs-chip:focus-visible, .wrs-close:focus-visible { outline: 2px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
</style>
