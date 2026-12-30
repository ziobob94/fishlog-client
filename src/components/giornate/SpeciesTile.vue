<template>
  <RouterLink :to="to" class="gs-sp m-press">
    <span class="gs-sp-art" aria-hidden="true">
      <img v-if="art" :src="art" alt="" draggable="false" />
      <img v-else-if="image" :src="image" alt="" class="gs-sp-ph" loading="lazy" draggable="false" />
      <Fish v-else :size="40" />
    </span>
    <b>{{ name }}</b>
    <span v-if="line" class="gs-sp-l">{{ line }}</span>
    <span v-if="sub" class="gs-sp-s">{{ sub }}</span>
  </RouterLink>
</template>

<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { Fish } from 'lucide-vue-next'
import { fishArtUrl } from '../../utils/fishArt.js'
const props = defineProps({ to: { type: String, required: true }, name: { type: String, required: true }, line: { type: String, default: '' }, sub: { type: String, default: '' }, image: { type: String, default: '' } })
const art = computed(() => fishArtUrl(props.name))
</script>
