<template>
  <!-- G4 · La vetrina di un negozio: chi è, «Scrivi» e «Chiama», indirizzo, sito, consegna e le cose in vendita. -->
  <div class="mk">
    <PageHeader :title="shop ? (shop.name || shop.displayName) : t('market.shops.title')" :subtitle="shop ? sub : ''" back />

    <div v-if="loading" class="mk-state" role="status"><div class="m-spinner"></div></div>
    <div v-else-if="!shop" class="mk-state"><Store :size="40" aria-hidden="true" /><p>{{ t('market.shops.notFound') }}</p>
      <button type="button" class="sx-btn m-press" @click="load"><RefreshCw :size="22" aria-hidden="true" /> {{ t('common.retry') }}</button></div>

    <template v-else>
      <div class="mk-logo">
        <span class="mk-shop-o mk-shop-lg"><img v-if="shop.logo || shop.avatar" :src="shop.logo || shop.avatar" alt="" /><Store v-else :size="40" aria-hidden="true" /></span>
        <p v-if="shop.description" class="sx-p" style="flex: 1 1 10rem; min-width: 0">{{ shop.description }}</p>
      </div>

      <div class="mk-two">
        <RouterLink :to="`/chat/${shop._id}`" class="sx-btn mk-btn-main m-press"><MessageSquare :size="24" aria-hidden="true" /> {{ t('market.shopPage.write') }}</RouterLink>
        <a v-if="shop.showPhone && shop.phone" :href="telHref(shop.phone)" class="sx-btn m-press"><Phone :size="24" aria-hidden="true" /> {{ t('nearby.call') }}</a>
      </div>

      <ul v-if="rows.length" class="sx-kv">
        <li v-for="r in rows" :key="r.k"><span>{{ t(`market.shopPage.${r.k}`) }}</span><b><a v-if="r.href" :href="r.href" target="_blank" rel="noopener" class="mk-lnk">{{ r.v }}</a><template v-else>{{ r.v }}</template></b></li>
      </ul>

      <h2 class="sx-h">{{ t('market.shops.listingsCount', { n: listings.length }, listings.length) }}</h2>
      <div v-if="!listings.length" class="mk-state"><Package :size="40" aria-hidden="true" /><p>{{ t('market.shops.emptyListings') }}</p></div>
      <template v-else>
        <div class="mk-grid">
          <ListingCard v-for="l in shown" :key="l._id" :listing="l" />
        </div>
        <button v-if="!all && listings.length > FIRST" type="button" class="sx-btn m-press" @click="all = true"><ChevronDown :size="22" aria-hidden="true" /> {{ t('market.shopPage.more') }}</button>
      </template>
    </template>
  </div>
</template>

<script setup>
import PageHeader from '../components/PageHeader.vue'
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Package, Store, Phone, MessageSquare, ChevronDown, RefreshCw } from 'lucide-vue-next'
import { useMarketStore } from '../stores/market.js'
import ListingCard from '../components/market/ListingCard.vue'
import { telHref } from '../utils/fishingShops.js'
import '../assets/weather-simple.css'
import '../assets/market-simple.css'

const { t } = useI18n()
const route = useRoute()
const store = useMarketStore()

const FIRST = 4
const shop     = ref(null)
const listings = ref([])
const loading  = ref(true)
const all      = ref(false)
const shown = computed(() => all.value ? listings.value : listings.value.slice(0, FIRST))

// «Negozio controllato, Senigallia»
const sub = computed(() => [t('market.sellerType.shopChecked'), shop.value?.city].filter(Boolean).join(', '))
const web = computed(() => { const w = shop.value?.website; return w ? (/^https?:\/\//i.test(w) ? w : `https://${w}`) : '' })
const rows = computed(() => {
  const s = shop.value || {}
  const out = []
  if (s.address) out.push({ k: 'address', v: s.address })
  if (s.website) out.push({ k: 'site', v: s.website.replace(/^https?:\/\//i, ''), href: web.value })
  if (s.delivery?.length) out.push({ k: 'delivery', v: s.delivery.map(x => t(`seller.shop.deliveryOptions.${x}`)).join(` ${t('market.shopPage.and')} `) })
  if (s.contact) out.push({ k: 'contact', v: s.contact })
  return out
})

async function load() {
  loading.value = true
  shop.value = null
  try {
    const data = await store.fetchShop(route.params.userId)
    shop.value = data.shop
    listings.value = data.listings
  } catch {
    shop.value = null
  } finally {
    loading.value = false
  }
}

watch(() => route.params.userId, load)
onMounted(load)
</script>

<style scoped>
.mk-lnk { color: var(--ac); overflow-wrap: anywhere; }
</style>
