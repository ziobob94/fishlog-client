<template>
  <!-- «Tutti i numeri»: quello che nel disegno non c'è resta qui, in fondo. Niente si toglie. -->
  <section class="an">
    <button type="button" class="sx-btn m-press" :aria-expanded="open ? 'true' : 'false'" :aria-controls="id" @click="open = !open">
      <ChevronUp v-if="open" :size="22" aria-hidden="true" /><ChevronDown v-else :size="22" aria-hidden="true" /> {{ open ? t('weather.sx.hideAll') : t('weather.sx.showAll') }}
    </button>
    <div v-if="open" :id="id" class="an-body"><slot /></div>
  </section>
</template>

<script setup>
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { ChevronDown, ChevronUp } from 'lucide-vue-next'
import '../../../assets/weather-simple.css'
const { t } = useI18n()
const open = ref(false)
const id = `an-${Math.random().toString(36).slice(2, 7)}`
</script>

<style scoped>
.an { display: grid; gap: 16px; }
.an-body { display: grid; gap: 16px; }
</style>
