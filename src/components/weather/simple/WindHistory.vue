<template>
  <!-- La storia dei venti (A14): perché si chiamano così, poi i venti di casa nostra. Un tocco apre quel vento nella pagina del vento. -->
  <div class="sx">
    <ul class="sx-list wh-hist">
      <li v-for="h in ROSE_HISTORY" :key="h.title" class="wh-i"><b>{{ h.title }}</b><span>{{ h.text }}</span></li>
    </ul>
    <h2 class="sx-h">{{ t('weather.sx.ourWinds') }}</h2>
    <ul class="sx-list">
      <li v-for="k in MAIN" :key="k">
        <RouterLink :to="{ path: '/meteo/vento', query: { vento: k } }" class="sx-row m-press">
          <span class="wh-k" aria-hidden="true">{{ k }}</span>
          <span class="sx-rt"><b>{{ WINDS[k].name }}</b><span class="wx-sr">{{ t('weather.wind.from') }} {{ WINDS[k].from }}</span></span>
          <ChevronRight :size="22" aria-hidden="true" class="sx-chev" />
        </RouterLink>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { ChevronRight } from 'lucide-vue-next'
import { WINDS, ROSE_HISTORY } from '../../../utils/windLore.js'
import '../../../assets/weather-simple.css'
const { t } = useI18n()
const MAIN = ['N', 'NE', 'E', 'SE', 'S', 'SO', 'O', 'NO']
</script>

<style scoped>
.wh-hist { padding: 0; }
.wh-i { display: grid; gap: 2px; padding: 12px 16px; line-height: 1.4; }
.wh-i b { font-weight: 800; font-size: 1.06rem; }
.wh-k { width: 48px; height: 48px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex: none; background: var(--b-casa); color: var(--fg); font-weight: 900; }
</style>
