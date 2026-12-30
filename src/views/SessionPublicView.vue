<template>
  <div class="gs-pub">
    <div v-if="loading" class="state-center"><div class="m-spinner"></div></div>
    <div v-else-if="invalid" class="gs-empty">
      <Fishy expr="perplesso" :size="120" />
      <h1 class="sx-t">{{ t('giornate.pub.invalidTitle') }}</h1>
      <p class="sx-note">{{ t('session.share.invalidNote') }}</p>
    </div>
    <template v-else-if="data">
      <header class="gs-pubh">
        <FishLogo />
        <h1 class="fs-title">{{ data.title || data.place || t('session.untitled') }}</h1>
        <p class="fs-sub">{{ [data.author ? t('giornate.day.by', { name: data.author }) : '', dayLong(data.date)].filter(Boolean).join(', ') }}</p>
      </header>
      <main class="gs-pubm">
        <div v-if="data.photos.length" class="gs-hero gs-pubphoto">
          <div class="gs-slides"><img v-for="(p, i) in data.photos" :key="i" :src="p.url" :alt="p.caption || ''" loading="lazy" /></div>
          <span class="cg-count">{{ t('giornate.photo.count', { n: 1, total: data.photos.length }) }}</span>
        </div>
        <p v-if="data.place && data.title" class="sx-mu"><MapPin :size="16" aria-hidden="true" /> {{ data.place }}</p>
        <div class="gs-tiles">
          <div><b>{{ data.totalCatches }}</b><span>{{ t('giornate.day.fish') }}</span></div>
          <div v-if="dur"><b>{{ dur.value }}</b><span>{{ t(`giornate.day.${dur.unit}`) }}</span></div>
        </div>
        <p v-if="!data.catches.length" class="sx-note">{{ t('session.share.noCatches') }}</p>
        <ul v-else class="sx-list" role="list">
          <li v-for="(c, i) in data.catches" :key="i">
            <div class="sx-row">
              <FishThumb :species="c.species" />
              <span class="sx-rt"><b>{{ c.species }}</b><span>{{ [c.lengthCm && `${num(c.lengthCm)} cm`, c.weightKg && `${num(c.weightKg)} kg`, c.released && t('session.view.released').toLowerCase()].filter(Boolean).join(', ') }}</span></span>
            </div>
          </li>
        </ul>
        <RouterLink to="/" class="sx-btn sx-btn-main m-press">{{ t('giornate.pub.cta') }}</RouterLink>
        <p class="sx-note gs-c">{{ t('giornate.pub.off') }}</p>
      </main>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { MapPin } from 'lucide-vue-next'
import Fishy from '../components/Fishy.vue'
import FishLogo from '../components/FishLogo.vue'
import FishThumb from '../components/fishing/FishThumb.vue'
import { sessionShareApi } from '../utils/sessionShare.js'
import { num, dayLong, durationTile } from '../utils/giornate.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/giornate-simple.css'

const { t } = useI18n()
const route = useRoute()
const data = ref(null), loading = ref(true), invalid = ref(false)
const dur = computed(() => data.value?.duration ? durationTile(data.value.duration.hours * 60 + (data.value.duration.minutes || 0)) : null)

onMounted(async () => {
  try { data.value = await sessionShareApi.publicView(route.params.token) }
  catch { invalid.value = true }
  finally { loading.value = false }
})
</script>

<style scoped>
.gs-pub { max-width: 640px; margin: 0 auto; }
.gs-pubh { background: var(--b-casa); margin: -1rem -1rem 0; padding: 18px 16px 34px; display: grid; gap: 6px; position: relative; }
.gs-pubh .fs-title { margin: 8px 0 0; }
.gs-pubh .fs-sub { margin: 0; }
.gs-pubm { display: grid; gap: 16px; padding-top: 12px; padding-bottom: 32px; }
.gs-slides { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; }
.gs-slides img { flex: 0 0 100%; scroll-snap-align: center; width: 100%; height: min(60vw, 280px); object-fit: cover; }
.gs-pubphoto { position: relative; }
.gs-pubphoto .cg-count { position: absolute; right: 12px; top: 12px; padding: 5px 12px; border-radius: 14px; background: var(--fg); color: var(--bg); font-weight: 800; }
</style>
