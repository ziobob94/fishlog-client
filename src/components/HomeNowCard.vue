<template>
  <!-- «Adesso»: meteo e attività dei pesci del luogo mostrato, in un'unica scheda. La nota «Indicativa» compare una sola volta, in fondo. -->
  <section class="now" :aria-label="t('home.now.label')">
    <HomeWeatherCard embedded />
    <FishActivityCard embedded />

    <p v-if="weather.place" class="now-note"><Info :size="14" aria-hidden="true" /> {{ t('fishAct.note') }}</p>
  </section>
</template>

<script setup>
import { useI18n } from 'vue-i18n'
import { Info } from 'lucide-vue-next'
import HomeWeatherCard from './weather/HomeWeatherCard.vue'
import FishActivityCard from './fishing/FishActivityCard.vue'
import { useWeatherStore } from '../stores/weather.js'

const { t } = useI18n()
const weather = useWeatherStore()
</script>

<style scoped>
.now { display: grid; gap: 12px; min-width: 0; padding: 12px 16px 14px; border-radius: 24px 24px 24px 8px; background: rgb(var(--color-surface)); border: 1px solid rgb(var(--color-border)); }
.now-note { display: flex; align-items: center; gap: 6px; margin: 0; font-size: .8rem; color: rgb(var(--color-muted)); }
.now-note svg { flex: none; }
</style>
