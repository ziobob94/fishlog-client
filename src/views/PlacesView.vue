<template>
  <div class="places">
    <PageHeader :title="t('places.title')" :subtitle="t('places.subtitle')" back="/" />
    <FavoritePlaces list go-weather />
  </div>
</template>

<script setup>
import { useI18n } from 'vue-i18n'
import PageHeader from '../components/PageHeader.vue'
import FavoritePlaces from '../components/favorites/FavoritePlaces.vue'

const { t } = useI18n()
</script>
