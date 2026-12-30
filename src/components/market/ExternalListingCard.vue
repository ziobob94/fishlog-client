<template>
  <!-- Un annuncio di eBay (G13): disegno a sinistra, prezzo grande, «Si apre su eBay» e il segno del collegamento esterno. -->
  <a :href="listing.url" target="_blank" rel="noopener noreferrer" class="mk-item m-press">
    <span class="mk-thumb">
      <img v-if="listing.image" :src="listing.image" alt="" loading="lazy" />
      <MarketArt v-else :category="listing.category || ''" />
    </span>
    <span class="mk-item-t">
      <b>{{ listing.title }}</b>
      <span v-if="listing.price != null" class="mk-item-p">{{ formatEuro(listing.price, listing.currency) }}</span>
      <span>{{ t('market.external.opensOn', { site: sourceLabel }) }}</span>
    </span>
    <span class="mk-ext"><ExternalLink :size="24" aria-hidden="true" /><span class="sr-only">{{ t('market.external.link') }}</span></span>
  </a>
</template>

<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { ExternalLink } from 'lucide-vue-next'
import MarketArt from './MarketArt.vue'
import { formatEuro } from '../../utils/marketFlow.js'
import '../../assets/weather-simple.css'
import '../../assets/market-simple.css'

// Ogni fonte esterna (searchEbay, e in futuro altre) valorizza già listing.source: basta mappare qui il nome da mostrare.
const SOURCE_LABELS = { ebay: 'eBay', subito: 'Subito', vinted: 'Vinted' }
const { t } = useI18n()
const props = defineProps({ listing: { type: Object, required: true }, view: { type: String, default: 'grid' } })
const sourceLabel = computed(() => SOURCE_LABELS[props.listing.source] || props.listing.source || t('market.external.other'))
</script>

<style scoped>
.mk-ext { margin-left: auto; flex: none; color: var(--ac); display: flex; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
</style>
