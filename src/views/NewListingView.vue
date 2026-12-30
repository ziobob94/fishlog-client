<template>
  <div v-if="!verified" class="mk">
    <PageHeader :title="t('market.sell')" back tone="merc" />
    <div class="mk-state">
      <Store :size="40" aria-hidden="true" />
      <p><b>{{ t('seller.gate.title') }}</b></p>
      <p>{{ t('seller.gate.text') }}</p>
      <RouterLink to="/market/sell" class="sx-btn sx-btn-main m-press">{{ t('seller.becomeSeller') }}</RouterLink>
    </div>
  </div>
  <div v-else-if="loadFailed" class="mk">
    <PageHeader :title="t('market.sell')" back tone="merc" />
    <div class="mk-state"><p>{{ t('market.loadError') }}</p><button type="button" class="sx-btn m-press" @click="loadCategories"><RefreshCw :size="22" aria-hidden="true" /> {{ t('common.retry') }}</button></div>
  </div>
  <div v-else-if="!store.categories.length" class="mk"><div class="mk-state" role="status"><div class="m-spinner"></div></div></div>
  <ListingForm
    v-else
    draft-key="new"
    :initial="initial"
    :categories="store.categories"
    :submit-label="t('market.flow.publish')"
    :saving="saving"
    :error="error"
    @submit="onSubmit"
  />
</template>

<script setup>
import PageHeader from '../components/PageHeader.vue'
import { ref, computed, onMounted } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Store, RefreshCw } from 'lucide-vue-next'
import { useMarketStore } from '../stores/market.js'
import { useAuthStore } from '../stores/auth.js'
import { useToast } from '../composables/useToast.js'
import { dropListingDraft } from '../composables/useListingDraft.js'
import ListingForm from '../components/market/ListingForm.vue'
import '../assets/weather-simple.css'
import '../assets/market-simple.css'

const { t } = useI18n()
const router = useRouter()
const store = useMarketStore()
const auth = useAuthStore()
const { toast } = useToast()
// Un privato pubblica sempre; un negozio solo dopo la verifica
const verified = computed(() => auth.user?.shop?.canPublish ?? auth.user?.shop?.verificationStatus === 'verified')

const initial = store.takeDraft() || {} // bozza di Fishy, se arrivi da lì
const saving = ref(false)
const error  = ref('')
const loadFailed = ref(false)

async function onSubmit(payload, files) {
  error.value = ''
  saving.value = true
  let listing
  try {
    listing = await store.createListing(payload)
  } catch (e) {
    // Senza rete quello che hai scritto resta qui: si riprova quando torna.
    error.value = e.response ? (e.response.data?.error || t('common.error')) : t('market.flow.offline')
    saving.value = false
    return
  }
  // L'annuncio c'è: se le foto non salgono non se ne fa un altro, si va a vederlo.
  if (files.length) {
    try { await store.uploadMedia(listing._id, files) }
    catch { toast(t('market.flow.photosFailed'), { type: 'warning' }) }
  }
  dropListingDraft('new')
  saving.value = false
  router.push(`/market/${listing._id}`)
}

async function loadCategories() { loadFailed.value = false; try { await store.fetchCategories() } catch { loadFailed.value = true } }
onMounted(loadCategories)
</script>
