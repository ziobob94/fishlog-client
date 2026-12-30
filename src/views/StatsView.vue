<template>
  <div class="gs-page">
    <PageHeader :title="t('pesci.stats.title')" :subtitle="t('pesci.stats.sub', { y: year })" back tone="pesci" />

    <div v-if="loading" class="state-center"><div class="m-spinner"></div></div>

    <div v-else-if="failed" class="gs-empty">
      <Fishy expr="offline" :size="120" />
      <p>{{ t('pesci.stats.error') }}</p>
      <button type="button" class="sx-btn sx-btn-main m-press" @click="load">{{ t('giornate.list.retry') }}</button>
    </div>

    <div v-else-if="!(stats.totalSessions || stats.totalCatches)" class="gs-empty">
      <Fishy expr="riposo" :size="120" />
      <h2 class="sx-h">{{ t('pesci.stats.emptyTitle') }}</h2>
      <p>{{ t('pesci.stats.emptyText') }}</p>
    </div>

    <template v-else>
      <div class="gs-stat2">
        <div class="gs-stat-a"><b>{{ stats.totalSessions || 0 }}</b><span>{{ t('pesci.stats.days', {}, stats.totalSessions || 0) }}</span></div>
        <div class="gs-stat-b"><b>{{ stats.totalCatches || 0 }}</b><span>{{ t('pesci.stats.fish', {}, stats.totalCatches || 0) }}</span></div>
      </div>

      <section v-if="months.length" class="sx-card">
        <h2 class="sx-t">{{ t('pesci.stats.byMonth') }}</h2>
        <p v-if="best" class="sx-p">{{ t('pesci.stats.bestMonth') }} <b>{{ monthName(best.month) }}</b>, {{ t('pesci.stats.with', { n: best.catches }) }}</p>
        <div class="gs-bars" role="img" :aria-label="chartLabel">
          <div v-for="(m, i) in months" :key="i" class="gs-bar-col">
            <b>{{ m.catches }}</b>
            <span class="gs-bar" :class="{ max: best && m === best }" :style="{ height: barHeight(m.catches) }"></span>
            <span class="gs-bar-l" aria-hidden="true">{{ monthLetter(m.month) }}</span>
          </div>
        </div>
        <ul class="sr-only"><li v-for="(m, i) in months" :key="i">{{ monthName(m.month) }}: {{ m.catches }}</li></ul>
      </section>

      <section v-if="stats.avgRating" class="sx-card">
        <h2 class="sx-t">{{ t('pesci.stats.avg', { n: avgRating }) }}</h2>
        <div class="gs-stars" role="img" :aria-label="t('pesci.stats.avgStars', { n: avgRating })">
          <Star v-for="n in 5" :key="n" :class="{ on: n <= Math.round(stats.avgRating) }" aria-hidden="true" />
        </div>
      </section>

      <ul v-if="topFish || topPlace" class="sx-list" role="list">
        <li v-if="topFish">
          <RouterLink :to="`/species/${encodeURIComponent(topFish.species)}`" class="sx-row m-press">
            <FishThumb :species="topFish.species" large />
            <span class="sx-rt"><b>{{ t('pesci.stats.mostly', { name: lower(topFish.species) }) }}</b><span>{{ t('pesci.stats.ofTotal', { n: topFish.count, total: stats.totalCatches }) }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </RouterLink>
        </li>
        <li v-if="topPlace">
          <RouterLink to="/dove-ho-pescato" class="sx-row m-press">
            <span class="sx-o" aria-hidden="true"><MapPin :size="24" /></span>
            <span class="sx-rt"><b>{{ t('pesci.stats.often', { name: topPlace.name }) }}</b><span>{{ t('pesci.stats.daysOf', { n: topPlace.n, total: stats.totalSessions }) }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </RouterLink>
        </li>
      </ul>

      <RouterLink v-if="myId" :to="`/utenti/${myId}/catture`" class="sx-btn m-press"><Fish :size="22" aria-hidden="true" /> {{ t('pesci.stats.allFish') }}</RouterLink>
    </template>
  </div>
</template>

<script setup>
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/giornate-simple.css'
import { ref, computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Star, MapPin, ChevronRight, Fish } from 'lucide-vue-next'
import api from '../utils/api.js'
import { useAuthStore } from '../stores/auth.js'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import FishThumb from '../components/fishing/FishThumb.vue'
import { monthParts, topPlaceOf } from '../utils/giornate.js'

const { t } = useI18n()
const myId = computed(() => useAuthStore().user?._id)
const loading = ref(true)
const failed = ref(false)
const stats = ref({})
const places = ref(null)
const year = new Date().getFullYear()

const avgRating = computed(() => stats.value.avgRating ? stats.value.avgRating.toFixed(1).replace('.', ',') : '')
const months = computed(() => (stats.value.catchesByMonth || []).map(m => ({ ...m, month: monthParts(m).month })))
const maxCatches = computed(() => Math.max(0, ...months.value.map(m => m.catches)))
const best = computed(() => maxCatches.value > 0 ? months.value.find(m => m.catches === maxCatches.value) : null)
const topFish = computed(() => (stats.value.topSpecies || [])[0] || null)
const topPlace = computed(() => places.value)
const barHeight = n => maxCatches.value ? `${Math.max(8, Math.round(n / maxCatches.value * 100))}%` : '8%'
const monthName = m => new Date(2000, m - 1, 1).toLocaleDateString('it-IT', { month: 'long' })
const monthLetter = m => monthName(m).charAt(0).toUpperCase()
const lower = s => String(s || '').toLowerCase()
const chartLabel = computed(() => `${t('pesci.stats.byMonth')}: ` + months.value.map(m => `${monthName(m.month)} ${m.catches}`).join(', '))

async function load() {
  loading.value = true; failed.value = false
  try {
    const { data } = await api.get('/sessions/stats')
    stats.value = data || {}
  } catch { failed.value = true } finally { loading.value = false }
  // «Vai spesso al…»: contato dalle giornate, se non arrivano non si mostra
  try {
    const { data } = await api.get('/sessions', { params: { limit: 200 } })
    places.value = topPlaceOf(data?.data || data?.sessions || [])
  } catch { places.value = null }
}
onMounted(load)
</script>
