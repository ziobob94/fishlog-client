<template>
  <!-- Mettere in vendita (e cambiare un annuncio) in tre passi: G5 Che cosa vendi · G6 Quanto costa · G7 Va bene così.
       Il passo è nell'indirizzo (?passo=): Indietro torna al passo prima. Quello che scrivi resta anche se esci. -->
  <form class="mk mk-bar-pad mk-flow" novalidate @submit.prevent="next">
    <div class="fs-top">
      <button type="button" class="fs-back m-press" @click="back"><ChevronLeft :size="22" aria-hidden="true" /> {{ t('common.backShort') }}</button>
      <span class="fs-steps" aria-hidden="true"><i v-for="n in 3" :key="n" :class="{ on: n <= stepN }"></i></span>
      <b class="fs-stepn">{{ t('market.flow.of', { n: stepN }) }}</b>
    </div>

    <!-- 1 · Che cosa vendi? -->
    <template v-if="step === 'cosa'">
      <h1 class="fs-title">{{ t('market.flow.what') }}</h1>

      <input ref="fileInput" type="file" accept="image/jpeg,image/png,image/webp" multiple class="mk-file" tabindex="-1" aria-hidden="true" @change="onFiles" />
      <div class="mk-photos" :class="{ 'mk-photos-one': !photoCount }">
        <div v-for="(m, i) in existingMedia" :key="m._id" class="mk-photo">
          <div class="mk-photo-img"><img :src="m.thumbUrl || m.url" alt="" /><span v-if="i === 0" class="mk-photo-cover">{{ t('market.flow.cover') }}</span></div>
          <button type="button" class="mk-photo-x" @click="$emit('remove-media', m._id)"><X :size="20" aria-hidden="true" /> {{ t('market.flow.removePhoto') }}</button>
        </div>
        <div v-for="(u, i) in d.previews.value" :key="'p' + i" class="mk-photo">
          <div class="mk-photo-img"><img :src="u" alt="" /><span v-if="!existingMedia.length && i === 0" class="mk-photo-cover">{{ t('market.flow.cover') }}</span></div>
          <button type="button" class="mk-photo-x" @click="removeFile(d, i)"><X :size="20" aria-hidden="true" /> {{ t('market.flow.removePhoto') }}</button>
        </div>
        <button type="button" class="mk-photo-add m-press" @click="fileInput.click()"><Camera :size="32" aria-hidden="true" />{{ photoCount ? t('market.flow.morePhoto') : t('market.flow.addPhoto') }}</button>
      </div>

      <div>
        <label class="fs-lab" for="lf-title">{{ t('market.flow.nameLab') }}</label>
        <input id="lf-title" v-model="form.title" type="text" class="fs-inp" :aria-invalid="!!err.title || undefined" :aria-describedby="err.title ? 'lf-title-err' : undefined" autocomplete="off" :placeholder="t('market.form.titlePlaceholder')" />
        <p v-if="err.title" id="lf-title-err" class="fs-err" role="alert">{{ t('market.flow.nameRequired') }}</p>
      </div>
      <div>
        <label class="fs-lab" for="lf-desc">{{ t('market.flow.descLab') }}</label>
        <textarea id="lf-desc" v-model="form.description" rows="3" class="fs-inp" :placeholder="t('market.form.descriptionPlaceholder')"></textarea>
      </div>
      <div>
        <span class="fs-lab" id="lf-cond">{{ t('market.flow.condLab') }}</span>
        <div class="mk-chips" role="radiogroup" aria-labelledby="lf-cond">
          <button v-for="c in ['usato', 'nuovo']" :key="c" type="button" role="radio" :aria-checked="form.condition === c" :aria-pressed="form.condition === c" @click="form.condition = c">{{ t(`market.condition.${c}`) }}</button>
        </div>
      </div>
      <button v-if="!edit" type="button" class="mk-fishy m-press" @click="talk()">
        <Fishy :size="52" expression="happy" /> <span>{{ t('market.flow.fishyTip') }}</span>
      </button>
    </template>

    <!-- 2 · Quanto costa? -->
    <template v-else-if="step === 'prezzo'">
      <h1 class="fs-title">{{ t('market.flow.howMuch') }}</h1>
      <div class="mk-prices">
        <b id="lf-price-l">{{ t('market.flow.priceLab') }}</b>
        <div class="fs-mrow">
          <button type="button" class="fs-pm m-press" :aria-label="t('market.flow.less')" @click="form.price = stepPrice(form.price, -1)"><Minus :size="34" :stroke-width="3" aria-hidden="true" /></button>
          <span class="fs-val"><input v-model.number="form.price" type="number" inputmode="decimal" min="0" step="0.01" aria-labelledby="lf-price-l" placeholder="0" /><span>€</span></span>
          <button type="button" class="fs-pm m-press" :aria-label="t('market.flow.more')" @click="form.price = stepPrice(form.price, 1)"><Plus :size="34" :stroke-width="3" aria-hidden="true" /></button>
        </div>
        <p v-if="err.price" class="fs-err" role="alert">{{ t('market.flow.priceRequired') }}</p>
      </div>
      <div>
        <span class="fs-lab" id="lf-cat">{{ t('market.flow.catLab') }}</span>
        <div class="mk-chips" role="radiogroup" aria-labelledby="lf-cat">
          <button v-for="c in categories" :key="c" type="button" role="radio" :aria-checked="form.category === c" :aria-pressed="form.category === c" @click="form.category = c">{{ t(`market.categories.${c}`) }}</button>
        </div>
      </div>
      <div>
        <label class="fs-lab" for="lf-zone">{{ t('market.flow.whereLab') }}</label>
        <PlaceInput id="lf-zone" ref="zoneInput" v-model="form.location.name" v-model:lat="form.location.coords.lat" v-model:lng="form.location.coords.lng" plain :placeholder="t('market.form.locationPlaceholder')" />
        <div class="mk-two" style="margin-top: 10px">
          <button type="button" class="sx-btn m-press" :disabled="locating" @click="useHere"><LocateFixed :size="22" aria-hidden="true" /> {{ locating ? t('market.flow.locating') : t('market.flow.useHere') }}</button>
          <button type="button" class="sx-btn m-press" @click="zoneInput?.openMap()"><Globe :size="22" aria-hidden="true" /> {{ t('market.flow.pickMap') }}</button>
        </div>
        <p v-if="hereMsg" class="fs-hint" role="status">{{ hereMsg }}</p>
      </div>
    </template>

    <!-- 3 · Va bene così? -->
    <template v-else>
      <h1 class="fs-title">{{ t('market.flow.ok') }}</h1>
      <div class="mk-sum">
        <div class="mk-sum-art"><img v-if="firstPhoto" :src="firstPhoto" alt="" /><MarketArt v-else :category="form.category" /></div>
        <div class="mk-sum-body">
          <span class="mk-card-price">{{ formatEuro(form.price) }}</span>
          <b class="mk-card-title">{{ form.title }}</b>
          <span class="mk-card-sub">{{ sumSub }}</span>
        </div>
      </div>

      <div>
        <span class="fs-lab" id="lf-vis">{{ t('market.flow.whoSees') }}</span>
        <div class="mk-opts" role="radiogroup" aria-labelledby="lf-vis">
          <button v-for="o in VIS" :key="o.v" type="button" role="radio" class="mk-opt m-press" :aria-checked="form.visibility === o.v" @click="setVisibility(o.v)">
            <span class="sx-o" :class="o.cls" aria-hidden="true"><component :is="o.icon" :size="26" /></span>
            <span class="mk-opt-t"><b>{{ t(`market.visibility.${o.v}`) }}</b><span>{{ t(`market.flow.vis.${o.v}`) }}</span></span>
            <span class="mk-radio" aria-hidden="true"><Check v-if="form.visibility === o.v" :size="24" :stroke-width="3" /></span>
          </button>
        </div>
        <p class="fs-hint">{{ t(`market.visibility.${form.visibility}Hint`) }}</p>
      </div>

      <div v-if="form.visibility === 'groups'">
        <span class="fs-lab" id="lf-groups">{{ t('market.form.chooseGroups') }}</span>
        <ul v-if="groups.length" class="mk-checks" role="group" aria-labelledby="lf-groups">
          <li v-for="g in groups" :key="g._id"><button type="button" role="checkbox" :aria-checked="form.allowedGroups.includes(g._id)" @click="toggleGroup(g._id)">{{ g.name }}<span class="mk-radio" aria-hidden="true"><Check v-if="form.allowedGroups.includes(g._id)" :size="22" :stroke-width="3" /></span></button></li>
        </ul>
        <p v-else class="sx-note">{{ t('market.form.noGroups') }}</p>
        <p v-if="err.groups" class="fs-err" role="alert">{{ t('market.form.groupRequired') }}</p>
      </div>

      <p v-if="error" class="fs-banner fs-banner-dg" role="alert"><AlertTriangle :size="22" aria-hidden="true" /> <span>{{ error }}</span></p>
    </template>

    <div class="fs-bar"><div class="fs-bar-in">
      <button v-if="step !== 'riepilogo'" type="submit" class="sx-btn sx-btn-main m-press">{{ t('market.flow.next') }}</button>
      <button v-else type="submit" class="sx-btn sx-btn-main m-press" :disabled="saving"><Check :size="26" :stroke-width="3" aria-hidden="true" /> {{ saving ? t('market.form.saving') : submitLabel }}</button>
      <button v-if="step === 'riepilogo'" type="button" class="fs-link" :disabled="saving" @click="go('cosa')">{{ t('market.flow.fix') }}</button>
    </div></div>
  </form>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { storeToRefs } from 'pinia'
import { useRoute, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { ChevronLeft, Camera, X, Plus, Minus, Check, Eye, Users, Heart, LocateFixed, Globe, AlertTriangle } from 'lucide-vue-next'
import PlaceInput from '../form/PlaceInput.vue'
import Fishy from '../Fishy.vue'
import MarketArt from './MarketArt.vue'
import { useGroupStore } from '../../stores/groups.js'
import { useMarketStore } from '../../stores/market.js'
import { useFishyVoice } from '../../composables/useFishyVoice.js'
import { useUnsavedGuard } from '../../composables/useUnsavedGuard.js'
import { useListingDraft, addFiles, removeFile, isDirty, applyToForm } from '../../composables/useListingDraft.js'
import { reverseGeocode } from '../../utils/places.js'
import { listingStepNumber, canAdvanceListing, guardListingStep, isListingStep, stepPrice, formatEuro, listingSub } from '../../utils/marketFlow.js'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'
import '../../assets/market-simple.css'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const props = defineProps({
  initial: { type: Object, default: () => ({}) },
  categories: { type: Array, default: () => [] },
  submitLabel: { type: String, required: true },
  saving: { type: Boolean, default: false },
  error: { type: String, default: '' },
  draftKey: { type: String, default: 'new' }      // 'new' oppure l'id dell'annuncio che si cambia
})
const emit = defineEmits(['submit', 'remove-media'])

const edit = computed(() => props.draftKey !== 'new')
const d = useListingDraft(props.draftKey, { initial: edit.value ? props.initial : {}, categories: props.categories, persist: !edit.value })
const form = d.form
// Una bozza di Fishy che arriva aprendo la pagina vince su quella scritta prima.
if (!edit.value && Object.keys(props.initial).length) applyToForm(d, props.initial)
const market = useMarketStore()
const { talk } = useFishyVoice()
const groupStore = useGroupStore()
const { groups } = storeToRefs(groupStore)

const fileInput = ref(null)
const zoneInput = ref(null)
const existingMedia = computed(() => props.initial.media || [])
const photoCount = computed(() => existingMedia.value.length + d.files.value.length)
const firstPhoto = computed(() => existingMedia.value[0]?.thumbUrl || existingMedia.value[0]?.url || d.previews.value[0] || '')
const sumSub = computed(() => listingSub(form, c => t(`market.condition.${c}`)))

const VIS = [
  { v: 'all', icon: Eye, cls: 'sx-o-sun' },
  { v: 'friends', icon: Users, cls: 'sx-o-sea' },
  { v: 'groups', icon: Heart, cls: 'sx-o-sun' }
]

// ── il passo ──
const step = computed(() => (isListingStep(route.query.passo) ? route.query.passo : 'cosa'))
const stepN = computed(() => listingStepNumber(step.value))
const err = ref({ title: false, price: false, groups: false })
function go(s) { router.push({ query: { ...route.query, passo: s } }) }
function next() {
  const s = step.value
  err.value = { title: false, price: false, groups: false }
  if (!canAdvanceListing(s, form)) {
    if (s === 'cosa') err.value.title = true
    if (s === 'prezzo') err.value.price = true
    if (s === 'riepilogo') err.value.groups = true
    return
  }
  if (s === 'riepilogo') { if (props.saving) return; submit(); return }
  go(s === 'cosa' ? 'prezzo' : 'riepilogo')
}
function back() {
  if (step.value === 'cosa') { if (window.history.state?.back) router.back(); else router.push(edit.value ? `/market/${props.draftKey}` : '/market') }
  else router.back()
}
function submit() {
  guard.allowLeave()
  emit('submit', { ...form, price: Number(form.price) }, d.files.value)
}
const guard = useUnsavedGuard(() => edit.value && isDirty(d))

function onFiles(e) { addFiles(d, Array.from(e.target.files || [])); e.target.value = '' }
function setVisibility(v) { form.visibility = v; err.value.groups = false }
function toggleGroup(id) {
  const i = form.allowedGroups.indexOf(id)
  if (i >= 0) form.allowedGroups.splice(i, 1); else form.allowedGroups.push(id)
  err.value.groups = false
}

// «Usa la mia posizione»: il telefono trova il posto da solo.
const locating = ref(false)
const hereMsg = ref('')
function useHere() {
  hereMsg.value = ''
  if (!navigator.geolocation) { hereMsg.value = t('placeInput.noGps'); return }
  locating.value = true
  navigator.geolocation.getCurrentPosition(async (pos) => {
    try {
      const p = await reverseGeocode(pos.coords.latitude, pos.coords.longitude)
      if (p) { form.location.name = p.city || p.name || ''; form.location.coords.lat = parseFloat(Number(p.lat ?? pos.coords.latitude).toFixed(6)); form.location.coords.lng = parseFloat(Number(p.lng ?? pos.coords.longitude).toFixed(6)) }
      else hereMsg.value = t('placeInput.noResults')
    } catch { hereMsg.value = t('placeInput.noResults') }
    locating.value = false
  }, () => { locating.value = false; hereMsg.value = t('placeInput.gpsDenied') }, { timeout: 10000, enableHighAccuracy: true })
}

// Una bozza di Fishy che arriva mentre sei già qui («Cambia» nella finestra di Fishy): si mette sul modulo.
watch(() => market.draft, dr => { if (dr && !edit.value) { applyToForm(d, market.takeDraft()); err.value = { title: false, price: false, groups: false }; if (step.value !== 'cosa') go('cosa') } })

onMounted(() => {
  if (!groups.value.length) groupStore.fetchGroups()
  // Link o ricarica su un passo avanzato senza i dati dei passi prima: si riparte da quello che manca.
  const want = guardListingStep(route.query.passo, form)
  if (route.query.passo && want !== route.query.passo) router.replace({ query: { ...route.query, passo: want } })
  else if (!route.query.passo) router.replace({ query: { ...route.query, passo: 'cosa' } })
})
</script>

<style scoped>
.mk-flow { max-width: 640px; }
.mk-flow textarea.fs-inp { min-height: 112px; }
</style>
