<template>
  <!-- «Adesso»: scheda meteo del luogo mostrato e, subito sotto, la scheda separata «Attività dei pesci». -->
  <div class="now-wrap">
    <section class="now" :aria-label="t('home.now.label')">
      <HomeWeatherCard embedded />
    </section>
    <FishActivityCard />
  </div>
</template>

<script setup>
import { useI18n } from 'vue-i18n'
import HomeWeatherCard from './weather/HomeWeatherCard.vue'
import FishActivityCard from './fishing/FishActivityCard.vue'

const { t } = useI18n()
</script>

<style scoped>
.now-wrap { display: grid; gap: 12px; min-width: 0; }
.now { display: grid; gap: 12px; min-width: 0; padding: 12px 16px 14px; border-radius: 24px 24px 24px 8px; background: rgb(var(--color-surface)); border: 1px solid rgb(var(--color-border)); }
</style>
