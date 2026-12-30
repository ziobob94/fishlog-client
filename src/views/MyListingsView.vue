<template>
  <!-- G8 · Quello che vendo: ogni cosa con il suo stato; «Vendi qualcosa» in alto; «Hai un negozio?» in fondo. -->
  <div class="mk">
    <PageHeader :title="t('market.mine.title')" :subtitle="loaded ? t('market.hub.mineSub', { n: store.mine.length }, store.mine.length) : ''" back />

    <RouterLink to="/market/new" class="sx-btn sx-btn-main m-press"><Camera :size="26" aria-hidden="true" /> {{ t('market.mine.sellSomething') }}</RouterLink>

    <div v-if="!loaded && !failed" class="mk-state" role="status"><div class="m-spinner"></div></div>
    <div v-else-if="failed" class="mk-state"><p>{{ t('market.loadError') }}</p><button type="button" class="sx-btn m-press" @click="load"><RefreshCw :size="22" aria-hidden="true" /> {{ t('common.retry') }}</button></div>
    <div v-else-if="!store.mine.length" class="mk-state"><Tag :size="40" aria-hidden="true" /><p>{{ t('market.mine.empty') }}</p></div>
    <ul v-else class="sx-list" role="list">
      <li v-for="l in store.mine" :key="l._id">
        <RouterLink :to="`/market/${l._id}`" class="mk-item m-press">
          <span class="mk-thumb"><img v-if="cover(l)" :src="cover(l)" alt="" loading="lazy" /><MarketArt v-else :category="l.category" /></span>
          <span class="mk-item-t">
            <b>{{ l.title }}</b>
            <span class="mk-item-p">{{ formatEuro(l.price, l.currency) }}</span>
            <span :class="stateClass(l)">{{ stateLine(l) }}</span>
          </span>
          <ChevronRight :size="24" class="sx-chev" aria-hidden="true" />
        </RouterLink>
      </li>
    </ul>

    <ul class="sx-list" role="list">
      <li><RouterLink to="/market/sell" class="sx-row m-press">
        <span class="sx-o sx-o-sun" aria-hidden="true"><Store :size="26" /></span>
        <span class="sx-rt"><b>{{ t('market.mine.shopQ') }}</b><span>{{ t('market.mine.shopSub') }}</span></span>
        <ChevronRight :size="24" class="sx-chev" aria-hidden="true" />
      </RouterLink></li>
    </ul>
  </div>
</template>

<script setup>
import PageHeader from '../components/PageHeader.vue'
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Camera, Store, Tag, ChevronRight, RefreshCw } from 'lucide-vue-next'
import { useMarketStore } from '../stores/market.js'
import MarketArt from '../components/market/MarketArt.vue'
import { formatEuro } from '../utils/marketFlow.js'
import '../assets/weather-simple.css'
import '../assets/market-simple.css'

const { t } = useI18n()
const store = useMarketStore()
const loaded = ref(false)
const failed = ref(false)

const cover = l => l.media?.[0]?.thumbUrl || l.media?.[0]?.url || ''
// «Disponibile, visto 14 volte» · «Prenotato» · «Venduto»
function stateLine(l) {
  if (l.status === 'sold') return t('market.status.sold')
  if (l.status === 'reserved') return t('market.status.reserved')
  return t('market.mine.availableViews', { n: l.views || 0 }, l.views || 0)
}
const stateClass = l => l.status === 'sold' ? 'mk-gone' : l.status === 'reserved' ? 'mk-wait' : 'mk-ok'

async function load() {
  failed.value = false
  try { await store.fetchMine(); loaded.value = true } catch { failed.value = true }
}
onMounted(load)
</script>
