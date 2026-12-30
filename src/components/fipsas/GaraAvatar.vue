<template>
  <!-- Cerchio con l'iniziale: il colore dipende dal nome, sempre lo stesso per la stessa persona. Decorativo: il nome è scritto accanto. -->
  <span class="gs-av" :class="[`gs-av-${tone}`, { 'gs-av-lg': large }]" aria-hidden="true">{{ ini }}</span>
</template>

<script setup>
import { computed } from 'vue'
import { tonoAvatar } from '../../utils/gareFlusso.js'
const props = defineProps({ name: { type: String, default: '' }, large: { type: Boolean, default: false } })
const ini = computed(() => (props.name.trim()[0] || '?').toUpperCase())
const tone = computed(() => tonoAvatar(props.name))
</script>
