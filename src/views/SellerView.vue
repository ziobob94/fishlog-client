<template>
  <div class="mk">
    <!-- G15 · La tua richiesta: in revisione, oppure non accettata -->
    <template v-if="screen === 'status'">
      <PageHeader :title="t('seller.status.title')" back="/market" />
      <div class="mk-status">
        <Fishy :size="170" :expression="status === 'rejected' ? 'confused' : 'think'" />
        <h2>{{ status === 'rejected' ? t('seller.status.rejectedH') : t('seller.status.pendingH') }}</h2>
        <p v-if="status === 'pending'">{{ t('seller.status.pendingSub') }}</p>
      </div>
      <p v-if="status === 'pending'" class="sx-note">{{ t('seller.pending.noPublish') }}</p>
      <button v-if="status === 'pending'" type="button" class="sx-btn sx-btn-main m-press" :disabled="saving" @click="switchToPrivate"><Tag :size="26" aria-hidden="true" /> {{ t('seller.status.meanwhile') }}</button>
      <p v-if="error" class="fs-err" role="alert">{{ error }}</p>
      <h2 class="sx-h">{{ t('seller.status.ifWrong') }}</h2>
      <div v-if="status === 'rejected'" class="mk-warn" role="alert">
        <b>{{ t('seller.rejected.title') }}</b>
        <p v-if="auth.user?.shop?.rejectionReason">{{ t('seller.rejected.reason') }} {{ auth.user.shop.rejectionReason }}</p>
        <p>{{ t('seller.rejected.hint') }}</p>
        <button type="button" class="sx-btn m-press" @click="fixRequest"><Pencil :size="22" aria-hidden="true" /> {{ t('seller.status.fix') }}</button>
      </div>
      <p v-else class="sx-card sx-p">{{ t('seller.status.ifWrongText') }}</p>
      <h2 class="sx-h">{{ t('seller.status.ifOk') }}</h2>
      <p class="sx-card sx-p">{{ t('seller.status.ifOkText') }}</p>
      <RouterLink to="/market" class="sx-btn m-press"><ShoppingBag :size="22" aria-hidden="true" /> {{ t('seller.backToMarket') }}</RouterLink>
    </template>

    <!-- G14 · Come vuoi vendere? -->
    <template v-else-if="screen === 'who'">
      <PageHeader :title="t('seller.how.title')" back="/market" />
      <div class="mk-opts" role="radiogroup" :aria-label="t('seller.who')">
        <button v-for="o in WHO" :key="o.v" type="button" role="radio" class="mk-opt m-press" :aria-checked="reg.form.sellerType === o.v" @click="reg.form.sellerType = o.v">
          <span class="sx-o sx-o-sun" aria-hidden="true"><component :is="o.icon" :size="26" /></span>
          <span class="mk-opt-t"><b>{{ t(`seller.how.${o.v}`) }}</b><span>{{ t(`seller.how.${o.v}Sub`) }}</span></span>
          <span class="mk-radio" aria-hidden="true"><Check v-if="reg.form.sellerType === o.v" :size="24" :stroke-width="3" /></span>
        </button>
      </div>
      <p class="sx-tip" style="background: var(--b-casa)"><ShieldCheck :size="26" aria-hidden="true" style="color: var(--ac)" /><span>{{ t('seller.how.safe') }}</span></p>
      <p v-if="error" class="fs-err" role="alert">{{ error }}</p>
      <p v-if="reg.form.sellerType === 'privato'" class="sx-note">{{ t('seller.private.text') }}</p>
      <div class="fs-bar mk-bar-up"><div class="fs-bar-in">
        <button type="button" class="sx-btn sx-btn-main m-press" :disabled="saving" @click="startWho"><Check :size="26" :stroke-width="3" aria-hidden="true" /> {{ t('seller.how.start') }}</button>
      </div></div>
    </template>

    <!-- G9 · Registra il negozio -->
    <form v-else-if="screen === 'form'" class="mk" novalidate @submit.prevent="submitRequest">
      <PageHeader :title="t('seller.reg.title')" back />
      <ol class="mk-steps">
        <li v-for="n in 3" :key="n"><i>{{ n }}</i> {{ t(`seller.intro.step${n}`) }}</li>
      </ol>
      <div>
        <label class="fs-lab" for="s-legal">{{ t('seller.reg.legal') }}</label>
        <input id="s-legal" v-model="reg.form.legalName" type="text" class="fs-inp" autocomplete="organization" :placeholder="t('seller.reg.legalPh')" :aria-invalid="bad.has('legalName') || undefined" />
        <p v-if="bad.has('legalName')" class="fs-err" role="alert">{{ t('seller.reg.need.legalName') }}</p>
      </div>
      <div>
        <label class="fs-lab" for="s-vat">{{ t('seller.vat') }}</label>
        <span class="fs-inp-ic"><Keyboard :size="22" aria-hidden="true" /><input id="s-vat" v-model="reg.form.vatNumber" type="text" class="fs-inp" inputmode="numeric" maxlength="11" :placeholder="t('seller.vatPlaceholder')" :aria-invalid="bad.has('vatNumber') || undefined" /></span>
        <p v-if="bad.has('vatNumber')" class="fs-err" role="alert">{{ t('seller.reg.need.vatNumber') }}</p>
      </div>
      <div class="fs-two">
        <div>
          <label class="fs-lab" for="s-city">{{ t('seller.city') }}</label>
          <PlaceInput id="s-city" mode="city" plain v-model="reg.form.city" :invalid="bad.has('city')" :placeholder="t('seller.city')" />
          <p v-if="bad.has('city')" class="fs-err" role="alert">{{ t('seller.reg.need.city') }}</p>
        </div>
        <div>
          <label class="fs-lab" for="s-phone">{{ t('seller.phone') }}</label>
          <span class="fs-inp-ic"><Phone :size="22" aria-hidden="true" /><input id="s-phone" v-model="reg.form.phone" type="tel" class="fs-inp" placeholder="+39 ..." autocomplete="tel" :aria-invalid="bad.has('phone') || undefined" /></span>
          <p v-if="bad.has('phone')" class="fs-err" role="alert">{{ t('seller.reg.need.phone') }}</p>
        </div>
      </div>
      <div>
        <span class="fs-lab" id="s-doc-l">{{ t('seller.reg.doc') }}</span>
        <input ref="docInput" type="file" accept="application/pdf,image/jpeg,image/png,image/webp" class="mk-file" tabindex="-1" aria-hidden="true" @change="onFile" />
        <button type="button" class="sx-btn m-press" aria-labelledby="s-doc-l" @click="docInput.click()"><Camera :size="24" aria-hidden="true" /> {{ reg.docFile ? reg.docFile.name : t('seller.reg.docBtn') }}</button>
        <p class="fs-hint" :class="{ 'fs-hint-ok': hasDocument && !reg.docFile }">{{ hasDocument && !reg.docFile ? t('seller.document.already') : t('seller.reg.docHint') }}</p>
        <p v-if="bad.has('document')" class="fs-err" role="alert">{{ t('seller.reg.need.document') }}</p>
      </div>
      <div class="mk-yn" role="group" aria-labelledby="s-ok-l">
        <span id="s-ok-l">{{ t('seller.confirm') }}</span>
        <span class="fs-seg2"><button type="button" :aria-pressed="reg.confirmed" @click="reg.confirmed = true">{{ t('seller.yes') }}</button><button type="button" :aria-pressed="!reg.confirmed" @click="reg.confirmed = false">{{ t('seller.no') }}</button></span>
      </div>
      <p v-if="bad.has('confirmed')" class="fs-err" role="alert">{{ t('seller.reg.need.confirmed') }}</p>
      <p v-if="error" class="fs-err" role="alert">{{ error }}</p>
      <div class="fs-bar mk-bar-up"><div class="fs-bar-in">
        <button type="submit" class="sx-btn sx-btn-main m-press" :disabled="saving"><Send :size="26" aria-hidden="true" /> {{ saving ? t('market.form.saving') : (status === 'rejected' ? t('seller.resubmit') : t('seller.reg.send')) }}</button>
      </div></div>
    </form>

    <!-- G16 · La mia vetrina (dopo l'approvazione) -->
    <form v-else class="mk" novalidate @submit.prevent="saveShop()">
      <PageHeader :title="t('seller.shop.title')" :subtitle="t('seller.shop.sub')" back="/market" :fishy="false" />
      <div class="mk-logo">
        <span class="mk-shop-o mk-shop-lg"><img v-if="logoPreview || auth.user.shop.logo" :src="logoPreview || auth.user.shop.logo" alt="" /><Store v-else :size="40" aria-hidden="true" /></span>
        <input id="sh-logo" ref="logoInput" type="file" accept="image/jpeg,image/png,image/webp" class="mk-file" tabindex="-1" aria-hidden="true" @change="onLogo" />
        <button type="button" class="sx-btn m-press" @click="logoInput.click()"><ImageIcon :size="22" aria-hidden="true" /> {{ t('seller.shop.uploadLogo') }}</button>
      </div>
      <p class="fs-hint" style="margin-top: -8px">{{ t('seller.shop.logoHint') }}</p>

      <div>
        <label class="fs-lab" for="sh-name">{{ t('seller.shop.name') }}</label>
        <input id="sh-name" v-model="shop.name" type="text" class="fs-inp" :aria-invalid="!!nameErr || undefined" />
        <p class="fs-hint">{{ t('seller.shop.nameHint') }}</p>
        <p v-if="nameErr" class="fs-err" role="alert">{{ t('seller.shop.nameNeeded') }}</p>
      </div>
      <div>
        <label class="fs-lab" for="sh-desc">{{ t('seller.shop.description') }}</label>
        <textarea id="sh-desc" v-model="shop.description" rows="3" class="fs-inp" :placeholder="t('seller.shop.descPh')"></textarea>
      </div>
      <div>
        <label class="fs-lab" for="sh-address">{{ t('seller.shop.address') }}</label>
        <span class="fs-inp-ic"><MapPin :size="22" aria-hidden="true" /><input id="sh-address" v-model="shop.address" type="text" class="fs-inp" autocomplete="street-address" :placeholder="t('seller.shop.addressPlaceholder')" /></span>
      </div>
      <div>
        <label class="fs-lab" for="sh-city">{{ t('seller.city') }}</label>
        <PlaceInput id="sh-city" mode="city" plain v-model="shop.city" :placeholder="t('seller.city')" />
      </div>
      <div>
        <label class="fs-lab" for="sh-web">{{ t('seller.shop.website') }}</label>
        <span class="fs-inp-ic"><Globe :size="22" aria-hidden="true" /><input id="sh-web" v-model="shop.website" type="url" class="fs-inp" placeholder="www.tuonegozio.it" /></span>
      </div>

      <div>
        <span class="fs-lab" id="sh-del">{{ t('seller.shop.delivery') }}</span>
        <ul class="mk-checks" role="group" aria-labelledby="sh-del">
          <li v-for="dl in ['ritiro', 'spedizione']" :key="dl"><button type="button" role="checkbox" :aria-checked="shop.delivery.includes(dl)" @click="toggleDelivery(dl)">{{ t(`seller.shop.deliveryOptions.${dl}`) }}<span class="mk-radio" aria-hidden="true"><Check v-if="shop.delivery.includes(dl)" :size="22" :stroke-width="3" /></span></button></li>
        </ul>
      </div>

      <div class="mk-card-yn">
        <div class="mk-yn" role="group" aria-labelledby="sh-chat-l"><span id="sh-chat-l">{{ t('seller.shop.chatOn') }}</span>
          <span class="fs-seg2"><button type="button" :aria-pressed="chatOn" @click="chatOn = true">{{ t('seller.yes') }}</button><button type="button" :aria-pressed="!chatOn" @click="chatOn = false">{{ t('seller.no') }}</button></span></div>
        <div class="mk-yn" role="group" aria-labelledby="sh-ph-l"><span id="sh-ph-l">{{ t('seller.shop.showPhone') }}</span>
          <span class="fs-seg2"><button type="button" :aria-pressed="shop.showPhone" @click="shop.showPhone = true">{{ t('seller.yes') }}</button><button type="button" :aria-pressed="!shop.showPhone" @click="shop.showPhone = false">{{ t('seller.no') }}</button></span></div>
      </div>
      <div>
        <label class="fs-lab" for="sh-contact">{{ t('seller.shop.contact') }}</label>
        <input id="sh-contact" v-model="shop.contact" type="text" class="fs-inp" />
      </div>

      <ul class="sx-kv">
        <li><span>{{ t('seller.shop.legalName') }}</span><b>{{ auth.user.shop.legalName }} <span class="mk-ok">{{ t('seller.shop.checked') }}</span></b></li>
        <li v-if="auth.user.shop.vatNumber"><span>{{ t('seller.vat') }}</span><b>{{ auth.user.shop.vatNumber }} <span class="mk-ok">{{ t('seller.shop.checked') }}</span></b></li>
      </ul>
      <p class="fs-hint" style="margin-top: -8px">{{ t('seller.shop.legalHint') }}</p>

      <section class="sx-card">
        <h2 class="sx-t">{{ t('seller.site.title') }}</h2>
        <p class="sx-p">{{ t('seller.site.text') }}</p>
        <p v-if="siteDone === true" class="fs-ok"><Check :size="22" aria-hidden="true" /> {{ t('seller.site.thanks') }}</p>
        <div v-else class="mk-two">
          <button type="button" class="sx-btn m-press" :disabled="siteBusy" @click="siteRequest(true)">{{ t('seller.site.yes') }}</button>
          <button type="button" class="sx-btn m-press" :disabled="siteBusy" @click="siteRequest(false)">{{ t('seller.site.no') }}</button>
        </div>
      </section>

      <p v-if="error" class="fs-err" role="alert">{{ error }}</p>
      <div class="fs-bar mk-bar-up"><div class="fs-bar-in">
        <button type="submit" class="sx-btn sx-btn-main m-press" :disabled="saving"><Check :size="26" :stroke-width="3" aria-hidden="true" /> {{ t('seller.shop.saveAndPublish') }}</button>
        <button type="button" class="fs-link" :disabled="saving" @click="saveShop(false)">{{ t('seller.shop.saveAndBack') }}</button>
      </div></div>
    </form>
  </div>
</template>

<script setup>
import PlaceInput from '../components/form/PlaceInput.vue'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import { ref, computed } from 'vue'
import { RouterLink, useRouter, useRoute, onBeforeRouteLeave } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Tag, Store, Check, ShieldCheck, Camera, Send, Keyboard, Phone, MapPin, Globe, Pencil, ShoppingBag, Image as ImageIcon } from 'lucide-vue-next'
import { useAuthStore } from '../stores/auth.js'
import { useSellerReg, dropSellerReg } from '../composables/useSellerReg.js'
import { shopRequestErrors } from '../utils/marketFlow.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/market-simple.css'

const { t } = useI18n()
const auth = useAuthStore()
const router = useRouter()
const route = useRoute()

const status = computed(() => auth.user?.shop?.verificationStatus || 'none')
const s0 = auth.user?.shop || {}
const reg = useSellerReg(s0)
const WHO = [{ v: 'privato', icon: Tag }, { v: 'negozio', icon: Store }]

// Che schermata: richiesta in revisione o non accettata (G15) · scelta (G14) · dati del negozio (G9) · vetrina (G16)
const fixing = ref(false)
const screen = computed(() => {
  if (status.value === 'verified') return 'shop'
  if (status.value === 'pending') return 'status'
  if (status.value === 'rejected' && !fixing.value && route.query.passo !== 'negozio') return 'status'
  if (status.value === 'rejected' || route.query.passo === 'negozio') return 'form'
  return 'who'
})
// Il negozio non si apre da solo: se arrivi sul passo dei dati con «privato» scelto, si torna alla scelta.
if (route.query.passo === 'negozio' && status.value === 'none' && reg.form.sellerType !== 'negozio') router.replace({ query: {} })
onBeforeRouteLeave((to) => { if (to.path !== route.path) dropSellerReg() })

const docInput = ref(null)
const hasDocument = computed(() => !!auth.user?.shop?.documentUploaded)
const saving = ref(false)
const error = ref('')
const bad = ref(new Set())
function onFile(e) { reg.docFile = e.target.files?.[0] || null }

function fixRequest() { fixing.value = true; reg.form.sellerType = 'negozio'; router.push({ query: { passo: 'negozio' } }) }
async function startWho() {
  error.value = ''
  if (reg.form.sellerType === 'privato') return switchToPrivate()
  router.push({ query: { passo: 'negozio' } })
}

async function switchToPrivate() {
  saving.value = true; error.value = ''
  try {
    await auth.updateShop({ sellerType: 'privato' })
    dropSellerReg()
    router.push('/market/new')
  } catch (e) {
    error.value = e.response ? (e.response.data?.error || t('common.error')) : t('market.flow.offline')
  } finally { saving.value = false }
}

async function submitRequest() {
  error.value = ''
  bad.value = new Set(shopRequestErrors(reg.form, { hasDocument: hasDocument.value, docFile: reg.docFile, confirmed: reg.confirmed }))
  if (bad.value.size) return
  saving.value = true
  try {
    const payload = { enabled: true, ...reg.form }
    if (reg.docFile) await auth.uploadShopDocument(reg.docFile)
    await auth.updateShop(payload)
    dropSellerReg()
    fixing.value = false
    router.replace({ query: {} })
  } catch (e) {
    error.value = e.response ? (e.response.data?.error || t('common.error')) : t('market.flow.offline')
  } finally { saving.value = false }
}

// ── vetrina ──
const shop = ref({
  name: s0.name || '', description: s0.description || '', website: s0.website || '',
  city: s0.city || '', address: s0.address || '', delivery: [...(s0.delivery || [])], contact: s0.contact || '',
  showPhone: !!s0.showPhone
})
// «Mi possono scrivere»: è la stessa impostazione di privacy del mercatino nel profilo.
const chatOn = ref(auth.user?.marketMessagesFromStrangers !== false)
const nameErr = ref(false)
const logoInput = ref(null)
const logoFile = ref(null)
const logoPreview = ref('')
function onLogo(e) {
  const f = e.target.files?.[0]
  if (!f) return
  logoFile.value = f
  logoPreview.value = URL.createObjectURL(f)
}
function toggleDelivery(dl) {
  const i = shop.value.delivery.indexOf(dl)
  if (i >= 0) shop.value.delivery.splice(i, 1); else shop.value.delivery.push(dl)
}
const siteBusy = ref(false)
const siteDone = ref(s0.siteRequested ? true : null)

async function saveShop(publish = true) {
  nameErr.value = !shop.value.name.trim()
  if (nameErr.value) return
  saving.value = true; error.value = ''
  try {
    if (logoFile.value) await auth.uploadShopLogo(logoFile.value)
    await auth.updateShop({ ...shop.value })
    if (chatOn.value !== (auth.user?.marketMessagesFromStrangers !== false)) await auth.updateProfile({ marketMessagesFromStrangers: chatOn.value })
    router.push(publish === false ? '/market' : '/market/new')
  } catch (e) {
    error.value = e.response ? (e.response.data?.error || t('common.error')) : t('market.flow.offline')
  } finally { saving.value = false }
}

async function siteRequest(requested) {
  siteBusy.value = true
  try {
    await auth.requestShopSite(requested)
    siteDone.value = requested ? true : null
  } catch (e) {
    error.value = e.response?.data?.error || t('common.error')
  } finally { siteBusy.value = false }
}
</script>
