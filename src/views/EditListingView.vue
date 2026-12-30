<template>
  <div v-if="failed" class="mk">
    <PageHeader :title="t('market.change')" back />
    <div class="mk-state"><p>{{ t('market.listingNotFound') }}</p><button type="button" class="sx-btn m-press" @click="load"><RefreshCw :size="22" aria-hidden="true" /> {{ t('common.retry') }}</button></div>
  </div>
  <ListingForm
    v-else-if="store.current?._id === route.params.id && store.categories.length"
    :draft-key="route.params.id"
    :initial="store.current"
    :categories="store.categories"
    :submit-label="t('common.save')"
    :saving="saving"
    :error="error"
    @submit="onSubmit"
    @remove-media="onRemoveMedia"
  />
  <div v-else class="mk"><div class="mk-state" role="status"><div class="m-spinner"></div></div></div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter, onBeforeRouteLeave } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { RefreshCw } from 'lucide-vue-next'
import { useMarketStore } from '../stores/market.js'
import { useToast } from '../composables/useToast.js'
import { dropListingDraft } from '../composables/useListingDraft.js'
import PageHeader from '../components/PageHeader.vue'
import ListingForm from '../components/market/ListingForm.vue'
import '../assets/weather-simple.css'
import '../assets/market-simple.css'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const store = useMarketStore()
const { toast } = useToast()

const saving = ref(false)
const error  = ref('')
const failed = ref(false)

async function onSubmit(payload, files) {
  error.value = ''
  saving.value = true
  try {
    await store.updateListing(route.params.id, payload)
  } catch (e) {
    error.value = e.response ? (e.response.data?.error || t('common.error')) : t('market.flow.offline')
    saving.value = false
    return
  }
  if (files.length) {
    try { await store.uploadMedia(route.params.id, files) }
    catch { toast(t('market.flow.photosFailed'), { type: 'warning' }) }
  }
  dropListingDraft(route.params.id)
  saving.value = false
  router.push(`/market/${route.params.id}`)
}

async function onRemoveMedia(mediaId) {
  try {
    await store.deleteMedia(route.params.id, mediaId)
    await store.fetchListing(route.params.id)
  } catch { toast(t('common.error'), { type: 'error' }) }
}

// Uscendo dalla modifica senza salvare, quello che avevi cambiato non resta per la prossima volta.
onBeforeRouteLeave((to) => { if (to.path !== route.path) dropListingDraft(route.params.id) })

async function load() {
  failed.value = false
  try { await Promise.all([store.fetchListing(route.params.id), store.categories.length ? null : store.fetchCategories()]) }
  catch { failed.value = true }
}
onMounted(load)
</script>
