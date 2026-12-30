<template>
  <div class="places">
    <PageHeader :title="t('places.title')" :subtitle="subtitle" back="/" />
    <FavoritePlaces list go-weather />
  </div>
</template>

<script setup>
import { useI18n } from 'vue-i18n'
import PageHeader from '../components/PageHeader.vue'
import FavoritePlaces from '../components/favorites/FavoritePlaces.vue'

import { computed } from 'vue'
import { useFavoritesStore } from '../stores/favorites.js'

const { t } = useI18n()
const fav = useFavoritesStore()
const subtitle = computed(() => (fav.cardsAt ? t('places.count', { n: fav.count + 1, time: new Date(fav.cardsAt).toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit', hour12: false }) }, fav.count + 1) : t('places.subtitle')))
</script>
