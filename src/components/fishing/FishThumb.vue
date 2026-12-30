<template>
  <!-- Il pesce nell'elenco: la foto se c'è (con il numero di foto), altrimenti il disegno della specie, altrimenti il pesce generico. -->
  <span class="fs-thumb" :class="{ 'fs-thumb-lg': large }" aria-hidden="true">
    <img v-if="cover && cover.type !== 'video'" :src="cover.url" alt="" loading="lazy" draggable="false" />
    <Clapperboard v-else-if="cover" :size="32" />
    <img v-else-if="art" :src="art" alt="" class="fs-art" draggable="false" />
    <Fish v-else :size="34" />
    <span v-if="count > 0" class="fs-cam"><Camera :size="16" /> {{ count }}</span>
  </span>
</template>

<script setup>
import { computed } from 'vue'
import { Camera, Clapperboard, Fish } from 'lucide-vue-next'
import { coverOf, visibleMedia } from '../../utils/catchMedia.js'
import { fishArtUrl } from '../../utils/fishArt.js'
const props = defineProps({ species: { type: String, default: '' }, media: { type: Array, default: () => [] }, large: Boolean })
const cover = computed(() => coverOf(props.media))
const count = computed(() => visibleMedia(props.media).length)
const art = computed(() => fishArtUrl(props.species))
</script>
