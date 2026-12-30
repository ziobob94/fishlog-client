<template>
  <!-- Un numero con «meno» e «più» grandi (H5, H8). Si può anche scrivere. -->
  <section class="fs-meas">
    <b :id="id">{{ label }}</b>
    <div class="fs-mrow">
      <button type="button" class="fs-pm m-press" :aria-label="t('gare.meno')" :disabled="disabled || modelValue <= min" @click="vai(-1)"><Minus :size="34" :stroke-width="3" aria-hidden="true" /></button>
      <span class="fs-val"><input type="number" inputmode="numeric" :min="min" :max="max" :value="modelValue" :disabled="disabled" :aria-labelledby="id" @input="scrivi" /><span v-if="unit">{{ unit }}</span></span>
      <button type="button" class="fs-pm m-press" :aria-label="t('gare.piu')" :disabled="disabled || modelValue >= max" @click="vai(1)"><Plus :size="34" :stroke-width="3" aria-hidden="true" /></button>
    </div>
    <p v-if="hint" class="fs-hint">{{ hint }}</p>
  </section>
</template>

<script setup>
import { useI18n } from 'vue-i18n'
import { Minus, Plus } from 'lucide-vue-next'
const props = defineProps({
  modelValue: { type: Number, default: 0 }, label: { type: String, required: true }, id: { type: String, required: true },
  min: { type: Number, default: 0 }, max: { type: Number, default: 999 }, unit: { type: String, default: '' }, hint: { type: String, default: '' }, disabled: Boolean,
})
const emit = defineEmits(['update:modelValue'])
const { t } = useI18n()
const fissa = (n) => Math.min(props.max, Math.max(props.min, Math.floor(Number.isFinite(n) ? n : props.min)))
const vai = (d) => emit('update:modelValue', fissa((props.modelValue || 0) + d))
const scrivi = (e) => { const v = e.target.value; if (v === '') return; emit('update:modelValue', fissa(Number(v))) }
</script>

<style scoped>
.fs-val input { text-align: right; }
@supports (field-sizing: content) { .fs-val input { width: auto; min-width: 1.4ch; } }
</style>
