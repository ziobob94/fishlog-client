<template>
  <!-- G17 · Cosa ti interessa?: a tutto schermo. Si apre da solo la prima volta e da «Dimmi cosa ti interessa» nella pagina di eBay. -->
  <Teleport to="body">
    <div v-if="visible" class="mk-full" role="dialog" aria-modal="true" :aria-label="t('marketSurvey.title')" @keydown.esc="close">
      <div class="mk-full-in">
        <header class="mk-full-head">
          <button v-if="forced" type="button" class="fs-back m-press" @click="close"><ChevronLeft :size="22" aria-hidden="true" /> {{ t('common.backShort') }}</button>
          <h1>{{ t('marketSurvey.title') }}</h1>
          <p>{{ t('marketSurvey.hint') }}</p>
        </header>
        <svg class="mk-full-wave" viewBox="0 0 390 22" preserveAspectRatio="none" aria-hidden="true"><path d="M0 0H390V9C357 20 325 20 292 10S228 0 195 10 130 20 97 10 33 0 0 10Z" fill="var(--b-merc)" /></svg>

        <section>
          <span class="fs-lab" id="sv-tech">{{ t('marketSurvey.techniqueLabel') }}</span>
          <div class="mk-chips" role="radiogroup" aria-labelledby="sv-tech">
            <button type="button" role="radio" :aria-checked="technique === ''" :aria-pressed="technique === ''" @click="technique = ''">{{ t('marketSurvey.techniquePlaceholder') }}</button>
            <button v-for="k in TECHNIQUES" :key="k" type="button" role="radio" :aria-checked="technique === k" :aria-pressed="technique === k" @click="technique = k">{{ t(`marketSurvey.tech.${k}`) }}</button>
          </div>
        </section>

        <section>
          <span class="fs-lab" id="sv-cat">{{ t('marketSurvey.categoriesLabel') }}</span>
          <ul class="mk-checks" role="group" aria-labelledby="sv-cat">
            <li v-for="c in categories" :key="c"><button type="button" role="checkbox" :aria-checked="selectedCategories.includes(c)" @click="toggle(c)">{{ t(`market.categories.${c}`) }}<span class="mk-radio" aria-hidden="true"><Check v-if="selectedCategories.includes(c)" :size="22" :stroke-width="3" /></span></button></li>
          </ul>
        </section>

        <p v-if="error" class="fs-err" role="alert">{{ error }}</p>
      </div>
      <div class="fs-bar"><div class="fs-bar-in">
        <button type="button" class="sx-btn sx-btn-main m-press" :disabled="saving" @click="save"><Check :size="26" :stroke-width="3" aria-hidden="true" /> {{ saving ? t('profile.account.saving') : t('marketSurvey.save') }}</button>
        <button type="button" class="fs-link" :disabled="saving" @click="skip">{{ t('marketSurvey.skip') }}</button>
      </div></div>
    </div>
  </Teleport>
</template>

<script setup>
import { ref, computed, watch, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { ChevronLeft, Check } from 'lucide-vue-next'
import { useAuthStore } from '../stores/auth.js'
import { useMarketStore } from '../stores/market.js'
import { useMarketSurvey } from '../composables/useMarketSurvey.js'
import { TECHNIQUES } from '../utils/marketFlow.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/market-simple.css'

const { t }    = useI18n()
const auth     = useAuthStore()
const market   = useMarketStore()
const { forced, hide } = useMarketSurvey()

const auto = computed(() => !!auth.isLoggedIn && !!auth.user && !auth.user.marketPreferences?.surveyCompleted)
const visible = computed(() => auto.value || forced.value)
const categories = computed(() => market.categories)

const technique = ref('')
const selectedCategories = ref([])
const saving = ref(false)
const error  = ref('')

// Aperta a mano: parte da quello che hai già scelto.
watch(forced, f => {
  if (!f) return
  technique.value = auth.user?.marketPreferences?.technique || ''
  selectedCategories.value = [...(auth.user?.marketPreferences?.categories || [])]
  error.value = ''
  if (!market.categories.length) market.fetchCategories().catch(() => {})
})

onMounted(() => {
  if (!market.categories.length) market.fetchCategories().catch(() => {})
})

function toggle(c) {
  const i = selectedCategories.value.indexOf(c)
  if (i >= 0) selectedCategories.value.splice(i, 1); else selectedCategories.value.push(c)
}
function close() { hide() }

async function submit(isSkip) {
  error.value = ''
  saving.value = true
  try {
    await auth.updateMarketPreferences({
      technique:  isSkip ? '' : technique.value,
      categories: isSkip ? [] : selectedCategories.value
    })
    hide()
  } catch (e) {
    error.value = e.response ? (e.response.data?.error || t('common.error')) : t('market.flow.offline')
  } finally {
    saving.value = false
  }
}

// «Salta» aperto a mano non cambia niente: chiude e basta.
function skip() { if (forced.value && !auto.value) close(); else submit(true) }
function save() { submit(false) }
</script>
