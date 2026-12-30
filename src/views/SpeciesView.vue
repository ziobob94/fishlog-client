<template>
  <div class="gs-page">
    <PageHeader :title="species ? displayName : t('species.notFound.title')" :subtitle="species && species.scientificName ? t('pesci.sp.latin', { n: species.scientificName }) : ''" back="/species" tone="pesci" />

    <div v-if="loading && !species" class="state-center"><div class="m-spinner"></div></div>

    <div v-else-if="!species" class="gs-empty">
      <Fishy expr="perplesso" :size="120" />
      <p>{{ t('species.notFound.text') }}</p>
      <p v-if="reported" class="sx-tip" role="status">{{ t('species.reported') }}</p>
      <button v-else type="button" class="sx-btn m-press" :disabled="reporting" @click="report"><Send :size="22" aria-hidden="true" /> {{ t('species.notFound.report') }}</button>
    </div>

    <template v-else>
      <!-- E9: pesce protetto -->
      <template v-if="isProtected">
        <section class="gs-law gs-law-dg" role="alert">
          <ShieldAlert :size="40" aria-hidden="true" />
          <h2>{{ t('pesci.sp.noFishing') }}</h2>
          <p>{{ t('pesci.sp.protectedText') }}</p>
        </section>
        <ul role="list" v-if="protectedRule" class="sx-kv gs-kvp">
          <li><span>{{ t('pesci.sp.says') }}</span><b><a v-if="protectedRule.sourceUrl" :href="protectedRule.sourceUrl" target="_blank" rel="noopener">{{ protectedRule.sourceTitle || protectedRule.title }}</a><template v-else>{{ protectedRule.sourceTitle || protectedRule.title }}</template></b></li>
        </ul>
        <p v-if="protectedRule?.notes" class="sx-note">{{ protectedRule.notes }}</p>
        <p class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /><span>{{ t('pesci.sp.noAdvice') }}</span></p>
      </template>

      <template v-else>
        <figure class="gs-sp-hero">
          <span class="gs-sp-hero-art">
            <img v-if="heroImg" :src="heroImg" :alt="displayName" referrerpolicy="no-referrer" @error="imageBroken = true" />
            <img v-else-if="art" :src="art" alt="" class="gs-sp-draw" draggable="false" />
            <Fish v-else :size="64" aria-hidden="true" />
          </span>
          <figcaption v-if="photoCredit && heroImg">
            <a :href="species.imageCredit?.sourceUrl || undefined" target="_blank" rel="noopener noreferrer">{{ photoCredit }}</a>
          </figcaption>
        </figure>

        <section v-if="species.description" class="sx-card"><h2 class="sx-t">{{ t('pesci.sp.what') }}</h2><p class="sx-p gs-pre">{{ species.description }}</p></section>

        <!-- La legge -->
        <template v-if="legalLoaded && regulations.length">
          <section v-if="sizeRule" class="gs-law">
            <p>{{ t('pesci.sp.keepIf') }}</p>
            <b>{{ sizeRule.minSizeCm }}<small>cm</small></b>
            <p>{{ t('pesci.sp.tooShortBack') }}</p>
          </section>
          <ul role="list" v-for="r in regulations" :key="r._id" class="sx-kv gs-kvp">
            <li v-if="regulations.length > 1"><span>{{ t('pesci.sp.rule') }}</span><b>{{ r.title }}</b></li>
            <li v-if="r.maxCatchPerDay"><span>{{ t('pesci.sp.perDay') }}</span><b>{{ r.maxCatchPerDay }}</b></li>
            <li v-if="r.closedSeason"><span>{{ t('pesci.sp.banned') }}</span><b>{{ r.closedSeason }}</b></li>
            <li v-if="r.sourceTitle"><span>{{ t('pesci.sp.from') }}</span><b><a v-if="r.sourceUrl" :href="r.sourceUrl" target="_blank" rel="noopener">{{ r.sourceTitle }}</a><template v-else>{{ r.sourceTitle }}</template></b></li>
            <li v-if="r.notes"><span>{{ t('pesci.sp.note') }}</span><b>{{ r.notes }}</b></li>
          </ul>
          <p class="fs-hint">{{ t('pesci.sp.lawFirst') }}</p>
        </template>

        <div v-if="loading" class="state-center"><div class="m-spinner"></div></div>

        <template v-else>
          <!-- Quando si prende -->
          <section class="sx-card">
            <h2 class="sx-t">{{ t('pesci.sp.when') }}</h2>
            <template v-if="species.catchCount">
              <div class="gs-cal" role="img" :aria-label="t('pesci.sp.calAlt', { m: bestMonths.join(', ') })">
                <div v-for="(count, i) in mc" :key="i" class="gs-cal-c">
                  <span class="gs-cal-b" :class="`l${level(count)}`" :style="{ height: barHeight(count) + '%' }"></span>
                  <span class="gs-cal-l" :class="{ now: i === currentMonth }">{{ monthLetter(i) }}</span>
                </div>
              </div>
              <p v-if="bestMonths.length" class="sx-p">{{ t('pesci.sp.best') }} <b>{{ bestMonths.join(` ${t('pesci.sp.and')} `) }}</b>, {{ t('pesci.sp.byAll') }}<template v-if="seasonNow"> {{ t('pesci.sp.nowGood') }}</template></p>
            </template>
            <p v-else class="sx-p">{{ t('species.calendar.empty') }}</p>
          </section>

          <!-- Come si prende -->
          <h2 class="sx-h">{{ t('pesci.sp.how') }}</h2>
          <div class="gs-filters">
            <div class="gs-f">
              <span id="sp-tech" class="fs-lab">{{ t('pesci.sp.whichFishing') }}</span>
              <div class="fs-chips" role="group" aria-labelledby="sp-tech">
                <button type="button" :aria-pressed="!technique" @click="technique = ''">{{ t('pesci.sp.allF') }}</button>
                <button v-for="o in TECHNIQUES" :key="o.v" type="button" :aria-pressed="technique === o.v" @click="technique = o.v">{{ o.l }}</button>
              </div>
            </div>
            <div class="gs-f">
              <span id="sp-water" class="fs-lab">{{ t('pesci.sp.whichWater') }}</span>
              <div class="fs-chips" role="group" aria-labelledby="sp-water">
                <button type="button" :aria-pressed="!waterType" @click="waterType = ''">{{ t('pesci.sp.allF') }}</button>
                <button v-for="o in WATER_TYPES" :key="o.v" type="button" :aria-pressed="waterType === o.v" @click="waterType = o.v">{{ o.l }}</button>
              </div>
            </div>
          </div>
          <ul role="list" v-if="gearRows.length" class="sx-kv gs-kvp">
            <li v-for="r in gearRows" :key="r[0]"><span>{{ r[0] }}</span><b>{{ r[1] }}</b></li>
          </ul>
          <p v-else class="sx-note">{{ t('species.gear.empty') }}</p>

          <ul v-if="mine" class="sx-list" role="list">
            <li>
              <RouterLink :to="{ path: `/utenti/${auth.user._id}/catture`, query: { fila: 1, specie: species.commonNameIt || displayName } }" class="sx-row m-press">
                <span class="sx-o" aria-hidden="true"><Fish :size="24" /></span>
                <span class="sx-rt"><b>{{ t('pesci.sp.youTook', { n: mine.count }, mine.count) }}</b><span v-if="mine.recordLengthCm">{{ t('pesci.rank.longest', { n: mine.recordLengthCm }) }}</span></span>
                <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
              </RouterLink>
            </li>
          </ul>
        </template>
      </template>
    </template>
  </div>
</template>

<script setup>
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/giornate-simple.css'
import { ref, computed, watch } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Fish, ShieldAlert, ChevronRight, HelpCircle, Send } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import { fishArtUrl } from '../utils/fishArt.js'
import { useUserStore } from '../stores/users.js'
import { useAuthStore } from '../stores/auth.js'
import { useSpecies } from '../composables/useSpecies.js'
import { useRegulations } from '../composables/useRegulations.js'

const { t } = useI18n()
const route = useRoute()
const { fetchSpeciesByName, reportMissingSpecies } = useSpecies()
const { fetchRegulations } = useRegulations()
const userStore = useUserStore()
const auth = useAuthStore()

const TECHNIQUES = [
  { v: 'surfcasting', l: 'Surfcasting' }, { v: 'feeder', l: 'Feeder' },
  { v: 'spinning', l: 'Spinning' }, { v: 'bolentino', l: 'Bolentino' },
  { v: 'mosca', l: 'Mosca' }, { v: 'altro', l: 'Altre' }
]
const WATER_TYPES = [
  { v: 'mare', l: 'Mare' },
  { v: 'fiume', l: 'Fiume' },
  { v: 'lago', l: 'Lago' },
  { v: 'altro', l: 'Altro' }
]

const species = ref(null)
const imageBroken = ref(false)  // URL esterno rotto → placeholder
const photoCredit = computed(() => {
  const c = species.value?.imageCredit
  if (!c?.author) return ''
  return c.license ? t('species.photoCreditLicense', { author: c.author, license: c.license }) : t('species.photoCredit', { author: c.author })
})
const loading = ref(true)
const reporting = ref(false)
const reported = ref(false)
const technique = ref('')
const waterType = ref('')

const regulations = ref([])
const legalLoaded = ref(false)
const isProtected = computed(() => regulations.value.some(r => r.protected))

const displayName = computed(() => species.value?.commonNameIt || species.value?.commonNameEn || species.value?.scientificName)
const hasGearData = computed(() => !!(species.value?.topBaits?.length || species.value?.topRigs?.length || species.value?.lineMainLb || species.value?.topTechniques?.length))
const maxMonthCount = computed(() => Math.max(...(species.value?.monthlyCatches || [0])))

const currentMonth = new Date().getMonth()
// "Stagione ora": il mese corrente è tra quelli con più catture registrate.
const seasonNow = computed(() => {
  const m = species.value?.monthlyCatches
  const max = Math.max(...(m || [0]))
  return !!m && max > 0 && m[currentMonth] >= max * 0.5
})
const minSizeCm = computed(() => regulations.value.find(r => r.minSizeCm)?.minSizeCm || null)


const art = computed(() => fishArtUrl(displayName.value))
const heroImg = computed(() => species.value?.imageUrl && !imageBroken.value ? species.value.imageUrl : '')
const nameLower = computed(() => String(displayName.value || '').toLowerCase())
const monthName = i => new Date(2000, i, 1).toLocaleDateString('it-IT', { month: 'long' })
const monthLetter = i => monthName(i).charAt(0).toUpperCase()
const mc = computed(() => species.value?.monthlyCatches || [])
// «Meglio in ottobre e novembre»: i mesi con più pescate (fino a due)
const bestMonths = computed(() => {
  const max = maxMonthCount.value
  if (!max) return []
  return mc.value.map((n, i) => ({ n, i })).filter(m => m.n >= max * 0.8).sort((a, b) => b.n - a.n).slice(0, 2).sort((a, b) => a.i - b.i).map(m => monthName(m.i))
})
const level = n => !n ? 0 : (n >= maxMonthCount.value * 0.8 ? 3 : (n >= maxMonthCount.value * 0.4 ? 2 : 1))
const sizeRule = computed(() => regulations.value.find(r => r.minSizeCm) || null)
const protectedRule = computed(() => regulations.value.find(r => r.protected) || regulations.value[0] || null)
const gearRows = computed(() => {
  const sp = species.value || {}
  const rows = []
  if (sp.topBaits?.length) rows.push([t('pesci.sp.baits'), sp.topBaits.join(', ')])
  if (sp.topRigs?.length) rows.push([t('pesci.sp.rigs'), sp.topRigs.join(', ')])
  if (sp.lineMainLb) rows.push([t('pesci.sp.line'), t('pesci.sp.lineRange', { avg: sp.lineMainLb.avg, min: sp.lineMainLb.min, max: sp.lineMainLb.max })])
  if (sp.topTechniques?.length) rows.push([t('pesci.sp.kind'), sp.topTechniques.join(', ')])
  return rows
})
// Quanti ne hai presi tu
const mine = ref(null)
async function loadMine(name) {
  mine.value = null
  const id = auth.user?._id
  if (!id) return
  try {
    const res = await userStore.fetchUserCatches(id, { sort: 'species', period: 'all' })
    const k = String(name).trim().toLowerCase()
    const row = (res.data || []).find(r => String(r.species || '').trim().toLowerCase() === k)
    mine.value = row && (row.count ?? 0) > 0 ? row : null
  } catch { mine.value = null }
}

function barHeight(count) {
  const max = Math.max(...(species.value?.monthlyCatches || [1]), 1)
  return Math.max((count / max) * 100, count > 0 ? 8 : 0)
}

async function load(name) {
  loading.value = true
  reported.value = false
  legalLoaded.value = false
  try {
    const [sp, regs] = await Promise.all([
      fetchSpeciesByName(name, { technique: technique.value, waterType: waterType.value }),
      fetchRegulations({ species: name })
    ])
    species.value = sp; imageBroken.value = false
    regulations.value = regs
    legalLoaded.value = true
    loadMine(name)
  } finally {
    loading.value = false
  }
}

async function report() {
  reporting.value = true
  try {
    await reportMissingSpecies(route.params.name)
    reported.value = true
  } finally {
    reporting.value = false
  }
}

watch(() => route.params.name, (name) => { if (name) load(name) }, { immediate: true })
watch([technique, waterType], () => { if (route.params.name) load(route.params.name) })
</script>
