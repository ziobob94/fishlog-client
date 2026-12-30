<template>
  <!-- Un negozio (G12): cerchio con il logo, nome e quante cose ha in vendita. -->
  <RouterLink :to="`/market/shop/${shop._id}`" class="mk-item m-press">
    <span class="mk-shop-o"><img v-if="logo" :src="logo" alt="" loading="lazy" /><Store v-else :size="30" aria-hidden="true" /></span>
    <span class="mk-item-t">
      <b>{{ shop.shop?.name || shop.displayName }}</b>
      <span>{{ t('market.shops.listingsCount', { n: shop.activeListings || 0 }, shop.activeListings || 0) }}</span>
    </span>
    <ChevronRight :size="24" class="sx-chev" aria-hidden="true" />
  </RouterLink>
</template>

<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Store, ChevronRight } from 'lucide-vue-next'
import '../../assets/weather-simple.css'
import '../../assets/market-simple.css'

const { t } = useI18n()
const props = defineProps({ shop: { type: Object, required: true } })
const logo = computed(() => props.shop.shop?.logo || props.shop.avatar || '')
</script>
