<template>
  <!-- Una cosa in vendita (G1): disegno o foto, prezzo grande, nome, com'è e dove. Quattro modi di vederla: a due, in fila, grandi, a tre. -->
  <RouterLink :to="`/market/${listing._id}`" class="mk-card m-press">
    <div class="mk-card-art" :class="{ 'mk-card-noimg': !cover }">
      <img v-if="cover" :src="cover" alt="" loading="lazy" />
      <MarketArt v-else :category="listing.category" />
      <span v-if="listing.sellerType === 'negozio'" class="mk-tag">{{ isVerifiedShop ? t('market.sellerType.negozio') : t('market.sellerType.unverified') }}</span>
      <span v-if="listing.status && listing.status !== 'active'" class="mk-tag mk-tag-st">{{ t(`market.status.${listing.status}`) }}</span>
    </div>
    <div class="mk-card-body">
      <p class="mk-card-price">{{ formatEuro(listing.price, listing.currency) }}</p>
      <h3 class="mk-card-title">{{ listing.title }}</h3>
      <p v-if="sub" class="mk-card-sub">{{ sub }}</p>
    </div>
  </RouterLink>
</template>

<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import MarketArt from './MarketArt.vue'
import { formatEuro, listingSub } from '../../utils/marketFlow.js'
import '../../assets/weather-simple.css'
import '../../assets/market-simple.css'

const { t } = useI18n()
// `view` resta come prima (grid, list, large, grid3): lo usa l'elenco, che mette la sua classe sulla griglia.
const props = defineProps({ listing: { type: Object, required: true }, view: { type: String, default: 'grid' } })

const cover = computed(() => props.listing.media?.[0]?.thumbUrl || props.listing.media?.[0]?.url || '')
const isVerifiedShop = computed(() => props.listing.seller?.shop?.verificationStatus === 'verified')
const sub = computed(() => listingSub(props.listing, c => t(`market.condition.${c}`)))
</script>
