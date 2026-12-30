<template>
  <div class="gs-page">
    <PageHeader :title="t('leaderboard.title')" :subtitle="t(`pesci.board.sub.${period}`)" back tone="pesca" />

    <div class="fs-chips" role="group" :aria-label="t('pesci.board.period')">
      <button v-for="p in PERIODS" :key="p" type="button" :aria-pressed="period === p" @click="period = p">{{ t(`leaderboard.periods.${p}`) }}</button>
    </div>

    <div v-if="loading" class="state-center"><div class="m-spinner"></div></div>

    <div v-else-if="loadError" class="gs-empty" role="alert">
      <Fishy expr="offline" :size="120" />
      <p>{{ t('common.loadError') }}</p>
      <button type="button" class="sx-btn sx-btn-main m-press" @click="load">{{ t('common.retry') }}</button>
    </div>

    <div v-else-if="!rows.length" class="gs-empty">
      <Fishy expr="riposo" :size="120" />
      <p>{{ t('leaderboard.empty') }}</p>
    </div>

    <template v-else>
      <!-- Podio: 2° · 1° · 3° -->
      <ol v-if="podium.length" class="gs-podium" :aria-label="t('leaderboard.title')">
        <li v-for="p in podium" :key="p.r.userId" :class="`gs-pod-${p.pos}`">
          <RouterLink :to="`/users/${p.r.userId}`" class="gs-pod-in m-press" :aria-label="`${p.r.displayName}: ${t('pesci.board.points', { n: p.r.score }, p.r.score)}`">
            <span class="gs-av" :style="avatarStyle(p.r)"><img v-if="p.r.avatar" :src="p.r.avatar" alt="" /><template v-else>{{ initial(p.r.displayName) }}</template></span>
            <b class="gs-pod-n">{{ nameOf(p.r) }}</b>
            <span class="gs-step"><b>{{ p.pos }}°</b><span>{{ t('pesci.board.points', { n: p.r.score }, p.r.score) }}</span></span>
          </RouterLink>
        </li>
      </ol>

      <ul v-if="rest.length" class="sx-list gs-podium-list" role="list">
        <li v-for="(r, i) in rest" :key="r.userId">
          <RouterLink :to="`/users/${r.userId}`" class="sx-row m-press" :class="{ 'gs-me': r.userId === auth.user?._id }">
            <span class="gs-pos" aria-hidden="true">{{ i + (rows.length < 3 ? 1 : 4) }}</span>
            <span class="gs-av gs-av-s" :style="avatarStyle(r)"><img v-if="r.avatar" :src="r.avatar" alt="" /><template v-else>{{ initial(r.displayName) }}</template></span>
            <span class="sx-rt"><b>{{ nameOf(r) }}</b><span>{{ t('pesci.board.days', { n: r.sessionsCount }, r.sessionsCount) }}, {{ t('pesci.board.fish', { n: r.catchesCount }, r.catchesCount) }}</span></span>
            <span class="gs-score" :aria-label="t('pesci.board.points', { n: r.score }, r.score)">{{ r.score }}</span>
          </RouterLink>
        </li>
      </ul>

      <p class="sx-tip"><Trophy :size="22" aria-hidden="true" /><span>{{ t('pesci.board.formula') }}</span></p>
    </template>
  </div>
</template>

<script setup>
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/giornate-simple.css'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import { ref, computed, watch } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Trophy } from 'lucide-vue-next'
import { useSessionStore } from '../stores/sessions.js'
import { useAuthStore } from '../stores/auth.js'

const { t } = useI18n()
const sessions = useSessionStore()
const auth = useAuthStore()

const PERIODS = ['week', 'month', 'all']
const period = ref('month')
const rows = ref([])
const loading = ref(true)
const loadError = ref(false)
const podium = computed(() => {
  const r = rows.value
  if (r.length < 3) return []
  return [{ r: r[1], pos: 2 }, { r: r[0], pos: 1 }, { r: r[2], pos: 3 }]
})
const rest = computed(() => (rows.value.length < 3 ? rows.value : rows.value.slice(3)))

const initial = name => String(name || '?').trim().charAt(0).toUpperCase()
const first = name => String(name || '').trim().split(/\s+/)[0]
const nameOf = r => r.userId === auth.user?._id ? `${first(r.displayName)} (${t('pesci.board.you')})` : (podiumFirst(r))
const podiumFirst = r => first(r.displayName) || r.username || '?'
// Un colore fisso per persona, scelto dall'identificativo
const COLORS = [['#0d6b72', '#fff'], ['#f9c93a', '#2b1d12'], ['#2f7a3c', '#fff'], ['#8a4b2c', '#fff'], ['#c9421b', '#fff'], ['#f2a48a', '#2b1d12']]
const avatarStyle = r => {
  const h = [...String(r.userId)].reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7)
  const [bg, fg] = COLORS[h % COLORS.length]
  return r.avatar ? {} : { background: bg, color: fg }
}

async function load() {
  loading.value = true
  loadError.value = false
  try {
    rows.value = await sessions.fetchLeaderboard(period.value)
  } catch {
    loadError.value = true
  } finally {
    loading.value = false
  }
}

watch(period, load, { immediate: true })
</script>
