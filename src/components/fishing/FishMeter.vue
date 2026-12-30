<template>
  <!-- 5 segmenti: i primi «level» sono pieni. Il significato è nel testo (aria-label e parola), non nel colore. -->
  <span class="fm" :class="{ 'fm-sm': small }" role="img" :aria-label="label">
    <template v-if="fish">
      <svg v-for="n in 5" :key="n" class="fm-fish" :class="{ on: n <= level }" viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path d="M2 12c3-6 9-7 13-3l6-3.5v13L15 15c-4 4-10 3-13-3z" /></svg>
    </template>
    <template v-else>
      <span v-for="n in 5" :key="n" class="fm-seg" :class="{ on: n <= level }" aria-hidden="true"></span>
    </template>
  </span>
</template>

<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { levelKey } from '../../utils/fishActivity.js'

const props = defineProps({ level: { type: Number, required: true }, small: Boolean, fish: Boolean }) // fish: cinque pesciolini al posto dei segmenti
const { t } = useI18n()
const label = computed(() => t('fishAct.aria', { level: t(`fishAct.levels.${levelKey(props.level)}`).toLowerCase(), n: props.level }))
</script>

<style scoped>
.fm { display: inline-flex; gap: 4px; }
.fm-seg { width: 28px; height: 10px; border-radius: 4px; background: rgb(var(--color-surface-2)); border: 1px solid rgb(var(--color-border-light)); box-sizing: border-box; }
.fm-seg.on { background: var(--oct, rgb(var(--color-ocean-text))); border-color: var(--oct, rgb(var(--color-ocean-text))); }
.fm-sm { gap: 3px; }
.fm-sm .fm-seg { width: 14px; height: 6px; border-radius: 3px; }
.fm-fish { fill: none; stroke: rgb(var(--color-border-light)); stroke-width: 1.8; stroke-linejoin: round; }
.fm-fish.on { fill: #0ea5e9; stroke: #0b1623; }
</style>
