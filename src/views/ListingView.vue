<template>
  <div v-if="failed" class="mk">
    <PageHeader :title="t('market.title')" back />
    <div class="mk-state"><Package :size="40" aria-hidden="true" /><p>{{ t('market.listingNotFound') }}</p>
      <button type="button" class="sx-btn m-press" @click="load"><RefreshCw :size="22" aria-hidden="true" /> {{ t('common.retry') }}</button>
      <button type="button" class="sx-btn sx-btn-main m-press" @click="router.push('/market')">{{ t('market.hub.backToMarket') }}</button></div>
  </div>
  <div v-else-if="!listing" class="mk">
    <PageHeader :title="t('market.title')" back />
    <div class="mk-state" role="status" aria-busy="true"><div class="m-spinner"></div></div>
  </div>
  <div v-else class="mk" :class="{ 'mk-bar-pad': !isOwner }">
    <PageHeader :title="listing.title" :subtitle="headSub" back />

    <!-- Foto (G2): grande, e sotto le altre da toccare. Senza foto, il disegno del tipo di cosa. -->
    <div class="mk-hero" role="img" :aria-label="listing.title">
      <img v-if="activeMedia" :src="activeMedia.url" alt="" />
      <MarketArt v-else :category="listing.category" />
    </div>
    <div v-if="listing.media?.length > 1" class="mk-thumbs" role="group" :aria-label="t('market.photos')">
      <button v-for="(m, i) in listing.media" :key="m._id" type="button" :aria-pressed="m._id === activeMedia?._id" :aria-label="t('market.photoN', { n: i + 1 })" @click="activeMedia = m">
        <img :src="m.thumbUrl || m.url" alt="" loading="lazy" />
      </button>
    </div>

    <div class="mk-priceline">
      <span class="mk-price">{{ formatEuro(listing.price, listing.currency) }}</span>
      <span v-if="!isOwner" class="mk-pill" :class="pillClass"><component :is="listing.status === 'reserved' ? Clock : Check" :size="22" aria-hidden="true" /> {{ t(`market.status.${listing.status}`) }}</span>
    </div>
    <p v-if="isOwner" class="sx-mu">{{ t('market.viewedBy', { n: listing.views || 0 }, listing.views || 0) }}</p>

    <template v-if="listing.description"><p class="mk-desc">{{ listing.description }}</p></template>
    <p v-if="!isOwner" class="sx-mu">{{ t('market.categoryViewed', { cat: t(`market.categories.${listing.category}`), n: listing.views || 0 }, listing.views || 0) }}</p>

    <!-- G11 · il tuo annuncio: a che punto è, cambia, manda, togli -->
    <template v-if="isOwner">
      <h2 class="sx-h" id="st-h">{{ t('market.pointTitle') }}</h2>
      <div class="mk-opts" role="radiogroup" aria-labelledby="st-h">
        <button v-for="s in STATUSES" :key="s.v" type="button" role="radio" class="mk-opt m-press" :aria-checked="statusModel === s.v" :disabled="statusBusy" @click="setStatus(s.v)">
          <span class="sx-o" :class="s.cls" aria-hidden="true"><component :is="s.icon" :size="26" /></span>
          <span class="mk-opt-t"><b>{{ t(`market.status.${s.v}`) }}</b><span>{{ t(`market.statusHint.${s.v}`) }}</span></span>
          <span class="mk-radio" aria-hidden="true"><Check v-if="statusModel === s.v" :size="24" :stroke-width="3" /></span>
        </button>
      </div>
      <p v-if="statusErr" class="fs-err" role="alert">{{ statusErr }}</p>
      <div class="mk-two">
        <RouterLink :to="`/market/${listing._id}/edit`" class="sx-btn m-press"><Pencil :size="22" aria-hidden="true" /> {{ t('market.change') }}</RouterLink>
        <button type="button" class="sx-btn m-press" @click="share"><Share2 :size="22" aria-hidden="true" /> {{ t('market.sendShort') }}</button>
      </div>
      <button type="button" class="sx-btn mk-btn-danger m-press" @click="onDelete"><Trash2 :size="22" aria-hidden="true" /> {{ t('market.remove') }}</button>
    </template>

    <template v-else>
      <RouterLink v-if="listing.seller" :to="sellerLink" class="mk-seller m-press">
        <span class="mk-av"><img v-if="sellerImage" :src="sellerImage" alt="" /><template v-else>{{ initials }}</template></span>
        <span class="sx-rt"><b>{{ t('market.soldBy', { name: sellerName }) }}</b><span>{{ sellerSub }}</span></span>
        <ChevronRight :size="24" class="sx-chev" aria-hidden="true" />
      </RouterLink>

      <p class="sx-tip"><HelpCircle :size="26" aria-hidden="true" /><span>{{ t('market.safety') }}</span></p>

      <template v-if="otherListings.length">
        <h2 class="sx-h">{{ t('market.moreFromSeller', { name: sellerName }) }}</h2>
        <div class="mk-grid">
          <ListingCard v-for="l in otherListings" :key="l._id" :listing="l" />
        </div>
        <RouterLink :to="`/market/shop/${listing.seller._id}`" class="sx-btn m-press"><ShoppingBag :size="22" aria-hidden="true" /> {{ t('market.seeAllFromSeller', { n: othersTotal + 1 }) }}</RouterLink>
      </template>

      <button type="button" class="sx-btn m-press" @click="share"><Share2 :size="22" aria-hidden="true" /> {{ t('market.share') }}</button>

      <div v-if="listing.seller" class="fs-bar mk-bar-up"><div class="fs-bar-in">
        <RouterLink :to="`/chat/${listing.seller._id}`" class="sx-btn sx-btn-main m-press"><MessageSquare :size="26" aria-hidden="true" /> {{ t('market.contactSeller', { name: sellerName }) }}</RouterLink>
      </div></div>
    </template>
  </div>
</template>

<script setup>
import PageHeader from '../components/PageHeader.vue'
import { confirmDialog } from '../composables/useConfirm.js'
import { useToast } from '../composables/useToast.js'
import { toInitials } from '../utils/initials.js'
import { ref, computed, onMounted, watch } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Package, Check, Clock, ChevronRight, Share2, Pencil, Trash2, MessageSquare, HelpCircle, ShoppingBag, RefreshCw, Tag } from 'lucide-vue-next'
import { useMarketStore } from '../stores/market.js'
import { useAuthStore } from '../stores/auth.js'
import api from '../utils/api.js'
import ListingCard from '../components/market/ListingCard.vue'
import MarketArt from '../components/market/MarketArt.vue'
import { formatEuro, listingSub } from '../utils/marketFlow.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/market-simple.css'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const store = useMarketStore()
const auth = useAuthStore()
const { toast } = useToast()

const listing = computed(() => store.current)
const activeMedia = ref(null)
const statusModel = ref('active')
const statusBusy = ref(false)
const statusErr = ref('')
const STATUSES = [
  { v: 'active', icon: Tag, cls: 'sx-o-sun' },
  { v: 'reserved', icon: Clock, cls: 'sx-o-sun' },
  { v: 'sold', icon: Check, cls: '' }
]

const isOwner = computed(() => listing.value && (listing.value.seller?._id === auth.user?._id || auth.user?.role === 'admin'))
const isMine = computed(() => listing.value?.seller?._id === auth.user?._id)
const isVerifiedShop = computed(() => listing.value?.seller?.shop?.verificationStatus === 'verified')
const pillClass = computed(() => listing.value?.status === 'reserved' ? 'mk-pill-wait' : listing.value?.status === 'sold' ? 'mk-pill-gone' : '')

watch(listing, (l) => {
  if (l) {
    activeMedia.value = l.media?.[0] || null
    statusModel.value = l.status
  }
})

const sellerName = computed(() => {
  const sl = listing.value?.seller
  return (isVerifiedShop.value && sl?.shop?.name) || sl?.displayName || sl?.email || ''
})
const sellerImage = computed(() => (isVerifiedShop.value && listing.value?.seller?.shop?.logo) || listing.value?.seller?.avatar || '')
const initials = computed(() => toInitials(sellerName.value))
const sellerLink = computed(() => listing.value.sellerType === 'negozio' && isVerifiedShop.value ? `/market/shop/${listing.value.seller?._id}` : `/users/${listing.value.seller?._id}`)
const sellerSub = computed(() => {
  const kind = isVerifiedShop.value ? t('market.sellerType.shopChecked') : listing.value.sellerType === 'negozio' ? t('market.sellerType.unverified') : t('market.sellerType.privato')
  return [kind, listing.value.seller?.location?.name || listing.value.location?.name].filter(Boolean).join(', ')
})
const headSub = computed(() => {
  const l = listing.value
  if (isOwner.value) return isMine.value ? t('market.yours') : t('market.ofSeller', { name: sellerName.value })
  return listingSub(l, c => t(`market.condition.${c}`))
})

async function share() {
  const url = window.location.href
  try {
    if (navigator.share) await navigator.share({ title: listing.value.title, url })
    else { await navigator.clipboard.writeText(url); toast(t('market.linkCopied'), { type: 'success' }) }
  } catch { /* condivisione annullata */ }
}

async function setStatus(v) {
  if (v === statusModel.value) return
  const prev = statusModel.value
  statusModel.value = v; statusErr.value = ''; statusBusy.value = true
  try { await store.updateListing(listing.value._id, { status: v }) }
  catch { statusModel.value = prev; statusErr.value = t('common.error') }
  finally { statusBusy.value = false }
}

async function onDelete() {
  if (!(await confirmDialog(t('market.deleteConfirm')))) return
  await store.deleteListing(listing.value._id)
  router.push('/market/mine')
}

// «Altre cose di {venditore}»: il server li espone solo per i negozi (/listings/shop/:id).
const otherListings = ref([])
const othersTotal = ref(0)
async function loadOthers() {
  otherListings.value = []; othersTotal.value = 0
  const sl = listing.value?.seller
  if (!sl?._id || !sl.shop?.enabled) return
  try {
    const { listings } = await store.fetchShop(sl._id)
    if (listing.value?.seller?._id === sl._id) {
      const rest = (listings || []).filter(l => l._id !== listing.value._id)
      othersTotal.value = rest.length
      otherListings.value = rest.slice(0, 4)
    }
  } catch { /* sezione accessoria */ }
}
watch(() => listing.value?._id, loadOthers)

const failed = ref(false)
async function load() {
  failed.value = false
  store.current = null // niente annuncio precedente mentre carica
  try { await store.fetchListing(route.params.id) } catch { failed.value = true; return }
  // Visualizzazione unica per utente: il server ignora riaperture e il venditore.
  if (!isOwner.value) {
    try { const { data } = await api.post(`/listings/${route.params.id}/view`); if (store.current) store.current.views = data.views } catch { /* accessorio */ }
  }
}
onMounted(load)
</script>
