<template>
  <!-- «Adesso»: com'è il mare (un tocco apre «Che tempo fa») e, sotto, «I pesci?» con il foglio dell'attività. -->
  <section class="now" :aria-label="t('home.now.label')">
    <HomeWeatherCard embedded :quiet-stay="quietStay" />
    <FishActivityCard compact embedded />
  </section>
</template>

<script setup>
import { useI18n } from 'vue-i18n'
import HomeWeatherCard from './weather/HomeWeatherCard.vue'
import FishActivityCard from './fishing/FishActivityCard.vue'

defineProps({ quietStay: { type: Boolean, default: false } })
const { t } = useI18n()
</script>

<style scoped>
.now { display: block; min-width: 0; border-radius: 24px; background: rgb(var(--color-surface)); border: 2px solid rgb(var(--color-border)); overflow: hidden; }
.now > * + * { border-top: 2px solid rgb(var(--color-border)); }
</style>
