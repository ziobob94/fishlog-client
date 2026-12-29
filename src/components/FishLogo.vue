<template>
  <!-- Logo: Fishy robot e scritta FishLog (Fish nel colore del testo, Log nel corallo). Colori dei due temi, Sole e Sera. -->
  <span class="fishlogo" :style="{ gap: Math.round(size * 0.2) + 'px' }">
    <Fishy expression="rest" :size="size" />
    <span v-if="!markOnly" class="fishlogo-word" :class="{ 'fishlogo-serif': size * 0.75 >= 22 }" :style="{ fontSize: size * 0.75 + 'px' }">
      <span class="fl-a">Fish</span><span class="fl-b">Log</span>
    </span>
  </span>
</template>

<script setup>
import Fishy from './Fishy.vue'

defineProps({
  size:     { type: Number, default: 40 },
  variant:  { type: String, default: '' },   // non serve più: i colori seguono il tema
  markOnly: { type: Boolean, default: false },
})
</script>

<style scoped>
.fishlogo { display: inline-flex; align-items: center; }
.fishlogo-word { font-family: var(--font-sans); font-weight: 800; letter-spacing: -0.02em; line-height: 1; }
.fishlogo-serif { font-family: var(--font-display); }
.fl-a { color: var(--fg); }
.fl-b { color: var(--pb); }
</style>
