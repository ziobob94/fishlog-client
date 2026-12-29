<template>
  <div class="where">
    <PageHeader :title="t('whereFished.title')" :subtitle="t('whereFished.subtitle')" back="/" />
    <GlobeCard />
  </div>
</template>

<script setup>
import { useI18n } from 'vue-i18n'
import PageHeader from '../components/PageHeader.vue'
import GlobeCard from '../components/GlobeCard.vue'

const { t } = useI18n()
</script>
