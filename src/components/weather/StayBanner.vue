<template>
  <!-- «Meglio restare a terra»: vento da 29 km/h, raffiche da 50 km/h, mare molto mosso o agitato -->
  <p v-if="text" class="stay" role="status"><TriangleAlert :size="22" aria-hidden="true" /> <span>{{ text }}</span></p>
</template>

<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { TriangleAlert } from 'lucide-vue-next'
import { stayText } from '../../utils/sea.js'

// view: dati del meteo; oppure i valori già pronti (windSpeed, windGust, waveHeight)
const props = defineProps({ view: { type: Object, default: null }, values: { type: Object, default: null } })
const { t } = useI18n()
const text = computed(() => {
  const v = props.values || (props.view ? {
    windSpeed: props.view.current?.windSpeed, windGust: props.view.current?.windGust,
    waveHeight: props.view.marine?.available ? props.view.marine.waveHeight : null,
  } : null)
  return v ? stayText(t, v) : ''
})
</script>

<style scoped>
.stay { display: flex; align-items: flex-start; gap: 10px; margin: 0; padding: 14px 16px; border-radius: 20px; background: var(--dgb); color: var(--dg); font-weight: 800; line-height: 1.3; }
.stay svg { flex: none; margin-top: 1px; }
</style>
