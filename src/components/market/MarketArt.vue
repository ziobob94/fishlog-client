<template>
  <!-- Disegno di esempio per le cose senza foto (G1, G2, G8…): uno per tipo di cosa. Con una foto vera si vede la foto. -->
  <svg class="mart" viewBox="0 0 280 180" preserveAspectRatio="xMidYMid meet" aria-hidden="true" stroke-linecap="round" stroke-linejoin="round" fill="none">
    <template v-if="art === 'canna'">
      <path d="M30 150 250 34" stroke="currentColor" stroke-width="9" /><path d="M30 150 250 34" stroke="#c8431b" stroke-width="4" />
      <path d="M34 148l44-23" stroke="currentColor" stroke-width="15" />
      <g stroke="currentColor" stroke-width="4"><circle cx="118" cy="112" r="6" /><circle cx="166" cy="87" r="5" /><circle cx="212" cy="62" r="4" /></g>
    </template>
    <template v-else-if="art === 'mulinello'">
      <path d="M100 44h90" stroke="currentColor" stroke-width="12" /><path d="M146 48v36" stroke="currentColor" stroke-width="13" />
      <circle cx="150" cy="112" r="40" fill="#0f6b72" stroke="currentColor" stroke-width="6" /><circle cx="150" cy="112" r="20" fill="#cdeff0" stroke="currentColor" stroke-width="5" />
      <path d="M190 112h34v28" stroke="currentColor" stroke-width="8" /><circle cx="224" cy="146" r="10" fill="#c8431b" stroke="currentColor" stroke-width="4" />
    </template>
    <template v-else-if="art === 'esche'">
      <g stroke="currentColor" stroke-width="5"><ellipse cx="104" cy="74" rx="44" ry="18" fill="#c8431b" /><ellipse cx="182" cy="122" rx="44" ry="18" fill="#f2a900" /><path d="M104 92v16a8 8 0 0 0 16 0M182 140v14a8 8 0 0 0 16 0" /></g>
      <circle cx="78" cy="70" r="5" fill="#fff" stroke="currentColor" stroke-width="3" /><circle cx="156" cy="118" r="5" fill="#fff" stroke="currentColor" stroke-width="3" />
    </template>
    <template v-else-if="art === 'stivali'">
      <path d="M96 30h46v78c22 6 44 10 44 34H96Z" fill="#2a7135" stroke="currentColor" stroke-width="6" /><path d="M96 126h90" stroke="currentColor" stroke-width="5" /><path d="M96 46h46" stroke="#fff8ef" stroke-width="6" />
    </template>
    <template v-else-if="art === 'ami'">
      <path d="M140 24v70a30 30 0 1 1-60 8" stroke="currentColor" stroke-width="8" /><path d="M80 102l-12-14M80 102l16-12" stroke="currentColor" stroke-width="7" />
      <circle cx="140" cy="24" r="9" fill="#f2a900" stroke="currentColor" stroke-width="5" />
      <path d="M200 60c-20 10-30 30-10 50s46 8 50-14" stroke="#c8431b" stroke-width="5" /><path d="M200 60c10-14 30-16 38-4" stroke="#c8431b" stroke-width="5" />
    </template>
    <template v-else-if="art === 'secchio'">
      <path d="M84 62h112l-12 92H96Z" fill="#f2a900" stroke="currentColor" stroke-width="6" /><ellipse cx="140" cy="62" rx="56" ry="12" fill="#fff1c9" stroke="currentColor" stroke-width="6" />
      <path d="M92 52c10-34 86-34 96 0" stroke="currentColor" stroke-width="5" /><path d="M110 100h60" stroke="currentColor" stroke-width="5" />
    </template>
    <template v-else-if="art === 'barca'">
      <path d="M40 104h200l-26 40H70Z" fill="#c8431b" stroke="currentColor" stroke-width="6" /><path d="M140 104V30l52 62Z" fill="#fff8ef" stroke="currentColor" stroke-width="6" /><path d="M140 104V40l-40 52Z" fill="#cdeff0" stroke="currentColor" stroke-width="6" />
      <path d="M30 160c20-10 40 10 60 0s40 10 60 0 40 10 60 0 20 6 30 0" stroke="#0f6b72" stroke-width="5" />
    </template>
    <template v-else>
      <path d="M70 70 140 44l70 26v70l-70 26-70-26Z" fill="#f2a900" stroke="currentColor" stroke-width="6" /><path d="M70 70l70 26 70-26M140 96v70" stroke="currentColor" stroke-width="6" />
    </template>
  </svg>
</template>

<script setup>
import { computed } from 'vue'
import { artOf } from '../../utils/marketFlow.js'

const props = defineProps({ category: { type: String, default: '' } })
const art = computed(() => artOf(props.category))
</script>

<style scoped>
.mart { display: block; width: 100%; height: 100%; color: var(--fg); }
</style>
