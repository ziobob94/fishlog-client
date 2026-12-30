<template>
  <div>
    <!-- ───────── N1 Per chi gestisce ───────── -->
    <template v-if="!parte">
      <PageHeader :title="t('admin.io.title')" :subtitle="t('admin.io.subtitle')" back />
      <div class="io">
        <p v-if="quota" class="io-tip" :class="{ dg: quota.blocked }" role="alert"><Gauge :size="22" aria-hidden="true" />{{ t('admin.io.quota', { count: quota.count, quota: quota.quota }) }}</p>
        <ul class="io-list">
          <li><RouterLink :to="to('persone')" class="io-row"><span class="io-o t-sea"><Users :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('admin.io.people') }}</b><span>{{ t('admin.io.peopleSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink :to="to('giornate')" class="io-row"><span class="io-o t-gior"><Calendar :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('admin.io.days') }}</b><span>{{ t('admin.io.daysSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink :to="to('negozi')" class="io-row"><span class="io-o t-merc"><Store :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('admin.io.shops') }}</b><span>{{ pendingShops.length ? t('admin.io.shopsWaiting', pendingShops.length) : t('admin.io.shopsNone') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink :to="to('server')" class="io-row"><span class="io-o t-sun"><Sun :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('admin.io.server') }}</b><span>{{ t('admin.io.serverSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink :to="to('leggi')" class="io-row"><span class="io-o t-gare"><Shield :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('admin.io.laws') }}</b><span>{{ t('admin.io.lawsSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
        </ul>
      </div>
    </template>

    <!-- ───────── N2 Persone ───────── -->
    <template v-else-if="parte === 'persone'">
      <PageHeader :title="t('admin.io.people')" back="/admin" />
      <div class="io">
        <p v-if="quotaAlert" class="io-tip" :class="{ dg: quota.blocked }" role="alert"><Gauge :size="22" aria-hidden="true" />{{ quota.blocked ? t('admin.quota.blocked') : t('admin.quota.warning') }}</p>
        <label class="io-search"><span class="sr-only">{{ t('admin.io.searchPeople') }}</span><Search :size="22" aria-hidden="true" /><input v-model="userSearch" class="io-inp" type="search" :placeholder="t('admin.io.searchPeople')" @input="debouncedSearchUsers" /></label>

        <div v-if="pagination.loading.value" class="io-state"><div class="m-spinner"></div></div>
        <p v-else-if="!users.length" class="io-state">{{ t('admin.io.nobody') }}</p>
        <ul v-else class="io-list">
          <li v-for="u in users" :key="u._id" class="io-person">
            <div class="io-person-top">
              <span class="io-av" :style="u.avatar ? undefined : { background: toneFor(u) }" aria-hidden="true"><img v-if="u.avatar" :src="u.avatar" alt="" /><template v-else>{{ initialsOf(u) }}</template></span>
              <span class="io-rt"><b>{{ u.displayName || u.email }}</b><span class="io-em">{{ u.email }}</span><span>{{ t('admin.io.since') }} {{ fmtMonth(u.createdAt) }}</span></span>
            </div>
            <div class="io-two keep">
              <label class="io-select">
                <span class="sr-only">{{ t('admin.users.table.role') }}: {{ u.displayName }}</span>
                <select :value="u.role" :disabled="u._id === authStore.user._id" @change="changeRole(u, $event.target.value)">
                  <option value="user">{{ t('admin.io.roleUser') }}</option>
                  <option value="moderator">{{ t('admin.io.roleMod') }}</option>
                  <option value="admin">{{ t('admin.io.roleAdmin') }}</option>
                </select>
                <ChevronDown :size="22" aria-hidden="true" />
              </label>
              <button type="button" class="io-btn sm dg" :disabled="u._id === authStore.user._id" @click="confirmDeleteUser(u)"><Trash2 :size="22" aria-hidden="true" /> {{ t('admin.io.remove') }}</button>
            </div>
          </li>
        </ul>

        <div class="io-pager">
          <button type="button" class="io-btn sm" :disabled="pagination.page.value <= 1" @click="pagination.goTo(pagination.page.value - 1)"><ChevronLeft :size="22" aria-hidden="true" /> {{ t('admin.io.prev') }}</button>
          <b>{{ t('admin.io.pageOf', { n: pagination.page.value, total: pagination.pages.value }) }}</b>
          <button type="button" class="io-btn sm" :disabled="pagination.page.value >= pagination.pages.value" @click="pagination.goTo(pagination.page.value + 1)"><ChevronRight :size="22" aria-hidden="true" /> {{ t('admin.io.next') }}</button>
        </div>
      </div>
    </template>

    <!-- ───────── N3 Giornate ───────── -->
    <template v-else-if="parte === 'giornate'">
      <PageHeader :title="t('admin.io.days')" back="/admin" />
      <div class="io">
        <div class="io-card io-yrow">
          <span class="io-rt"><b>{{ t('admin.io.onlyHidden') }}</b></span>
          <IoYesNo v-model="showHidden" :label="t('admin.io.onlyHidden')" @update:model-value="fetchSessions" />
        </div>
        <div v-if="loadingSessions" class="io-state"><div class="m-spinner"></div></div>
        <p v-else-if="!adminSessions.length" class="io-state">{{ t('admin.io.noDays') }}</p>
        <ul v-else class="io-list">
          <li v-for="s in adminSessions" :key="s._id" class="io-person">
            <div class="io-person-top">
              <span class="io-rt"><b>{{ s.title || s.location?.name }}</b><span>{{ s.userId?.displayName || s.userId?.email }}, {{ fmtDay(s.date) }}, {{ visLabel(s.visibility) }}</span></span>
              <span v-if="s.hidden" class="io-hid">{{ t('admin.sessions.hiddenBadge') }}</span>
            </div>
            <button type="button" class="io-btn sm" @click="toggleHide(s)"><component :is="s.hidden ? Eye : EyeOff" :size="22" aria-hidden="true" /> {{ s.hidden ? t('admin.io.unhide') : t('admin.sessions.hide') }}</button>
          </li>
        </ul>
      </div>
    </template>

    <!-- ───────── N4 Negozi da controllare ───────── -->
    <template v-else-if="parte === 'negozi'">
      <PageHeader :title="t('admin.io.shops')" :subtitle="pendingShops.length ? t('admin.io.shopsWaiting', pendingShops.length) : ''" back="/admin" />
      <div class="io">
        <div v-if="loadingShops" class="io-state"><div class="m-spinner"></div></div>
        <p v-else-if="!pendingShops.length" class="io-state">{{ t('admin.shops.empty') }}</p>
        <template v-else>
          <article v-for="u in pendingShops" :key="u._id" class="io-card">
            <h2>{{ u.shop.name || t('common.none') }}</h2>
            <p class="io-p">{{ u.displayName || u.email }}, {{ t('admin.io.asked') }} {{ fmtDay(u.shop.verificationRequestedAt) }}.</p>
            <p v-if="u.shop.description" class="io-p">{{ u.shop.description }}</p>
            <p v-if="u.shop.legalName" class="io-mu">{{ u.shop.sellerType }} · {{ u.shop.legalName }}<template v-if="u.shop.vatNumber"> · P.IVA {{ u.shop.vatNumber }}</template></p>
            <p v-if="u.shop.city || u.shop.phone" class="io-mu">{{ [u.shop.city, u.shop.phone].filter(Boolean).join(' · ') }}</p>
            <button v-if="u.shop.document?.filename" type="button" class="io-btn" @click="openShopDocument(u)"><File :size="22" aria-hidden="true" /> {{ t('admin.io.seeDoc') }}</button>
            <p v-else class="io-mu">{{ t('admin.shops.noDocument') }}</p>
            <div class="io-two keep">
              <button type="button" class="io-btn sm pri" @click="approveShop(u)"><Check :size="22" aria-hidden="true" /> {{ t('admin.io.accept') }}</button>
              <button type="button" class="io-btn sm" @click="rejectShop(u)"><X :size="22" aria-hidden="true" /> {{ t('admin.io.refuse') }}</button>
            </div>
          </article>
          <div class="io-field">
            <label class="io-lab" for="rej">{{ t('admin.io.ifRefuse') }}</label>
            <textarea id="rej" v-model="rejectReason" class="io-inp" :placeholder="t('admin.io.refuseHint')"></textarea>
            <p class="io-hint">{{ t('admin.shops.rejectReason') }}</p>
          </div>
        </template>
      </div>
    </template>

    <!-- ───────── N5 Impostazioni del server ───────── -->
    <template v-else-if="parte === 'server'">
      <PageHeader :title="t('admin.io.server')" :subtitle="t('admin.io.serverNow')" back="/admin" :fishy="false" />
      <form class="io io-bar-pad" @submit.prevent="saveConfig">
        <div v-if="quota" class="io-card">
          <h2>{{ t('admin.quota.title') }}</h2>
          <p class="io-p">{{ t('admin.quota.line', { count: quota.count, quota: quota.quota, percent: quota.percent }) }}</p>
          <div class="io-quota" role="progressbar" :aria-valuenow="Math.min(100, quota.percent)" aria-valuemin="0" aria-valuemax="100" :aria-label="t('admin.quota.title')"><span :style="{ width: Math.min(100, quota.percent) + '%' }" :class="{ blocked: quota.blocked }"></span></div>
          <p class="io-mu">{{ t('admin.quota.rules', { warn: (quota.warnAt || []).join('% e '), stop: quota.stopPct, remaining: quota.remaining }) }}</p>
        </div>
        <p class="io-mu">{{ t('admin.config.intro') }}</p>
        <div v-if="loadingConfig" class="io-state"><div class="m-spinner"></div></div>
        <template v-else>
          <section v-for="group in configGroups" :key="group.name" class="io">
            <h2 class="io-h">{{ group.name }}</h2>
            <div v-for="field in group.fields" :key="field.key" class="io-field">
              <template v-if="field.type === 'boolean'">
                <div class="io-card io-yrow"><span class="io-rt"><b>{{ field.label }}</b></span><IoYesNo v-model="configForm[field.key]" :label="field.label" /></div>
              </template>
              <template v-else>
                <label class="io-lab" :for="`cf-${field.key}`">{{ field.label }}</label>
                <span v-if="field.secret" class="io-pw"><KeyRound :size="22" aria-hidden="true" /><input :id="`cf-${field.key}`" v-model="configForm[field.key]" class="io-inp" type="password" :placeholder="field.hasValue ? t('admin.io.secretSet') : t('admin.config.secretPlaceholder')" autocomplete="off" /></span>
                <input v-else :id="`cf-${field.key}`" v-model="configForm[field.key]" class="io-inp" :type="field.type === 'number' ? 'number' : 'text'" autocomplete="off" />
                <p v-if="field.secret && field.hasValue" class="io-hint">{{ t('admin.io.secretHint') }}</p>
              </template>
            </div>
          </section>
        </template>
        <div class="io-bar"><div class="io-bar-in">
          <button type="submit" class="io-main" :disabled="savingConfig || loadingConfig"><Check :size="26" aria-hidden="true" /> {{ t('common.save') }}</button>
        </div></div>
      </form>
    </template>

    <!-- ───────── N6 Leggi sulla pesca ───────── -->
    <template v-else-if="parte === 'leggi'">
      <PageHeader :title="t('admin.io.laws')" :subtitle="t('admin.io.lawsOfficial')" back="/admin" />
      <div class="io">
        <p class="io-mu">{{ t('admin.regulations.intro') }}</p>
        <button type="button" class="io-main" @click="newRegulation"><Plus :size="26" aria-hidden="true" /> {{ t('admin.io.addLaw') }}</button>
        <label class="io-search"><span class="sr-only">{{ t('admin.io.searchLaws') }}</span><Search :size="22" aria-hidden="true" /><input v-model="regulationSearch" class="io-inp" type="search" :placeholder="t('admin.io.searchLaws')" @input="debouncedSearchRegulations" /></label>
        <div v-if="loadingRegulations" class="io-state"><div class="m-spinner"></div></div>
        <p v-else-if="!regulations.length" class="io-state">{{ t('admin.regulations.empty') }}</p>
        <ul v-else class="io-list">
          <li v-for="r in regulations" :key="r._id" class="io-person">
            <span class="io-rt"><b>{{ r.scope === 'species' ? r.speciesName : t('admin.io.allFish') }}</b>
              <span>{{ [r.title, r.region].filter(Boolean).join(', ') }}</span>
              <span v-if="r.sourceTitle"><a v-if="r.sourceUrl" :href="r.sourceUrl" target="_blank" rel="noopener" class="io-src">{{ r.sourceTitle }}</a><template v-else>{{ r.sourceTitle }}</template></span>
            </span>
            <div class="io-two keep">
              <button type="button" class="io-btn sm" @click="editRegulation(r)"><Pencil :size="22" aria-hidden="true" /> {{ t('admin.io.change') }}</button>
              <button type="button" class="io-btn sm dg" @click="deleteRegulation(r)"><Trash2 :size="22" aria-hidden="true" /> {{ t('admin.io.takeOff') }}</button>
            </div>
          </li>
        </ul>
      </div>
    </template>

    <!-- ───────── N7 Una legge ───────── -->
    <template v-else-if="parte === 'legge'">
      <PageHeader :title="t('admin.io.oneLaw')" back="/admin?parte=leggi" :fishy="false" />
      <form class="io io-bar-pad" @submit.prevent="saveRegulation">
        <div class="io-field">
          <span class="io-lab" id="rg-scope">{{ t('admin.io.forWho') }}</span>
          <div class="io-seg" role="radiogroup" aria-labelledby="rg-scope">
            <button type="button" role="radio" :aria-checked="regulationForm.scope === 'species'" @click="regulationForm.scope = 'species'">{{ t('admin.io.oneFish') }}</button>
            <button type="button" role="radio" :aria-checked="regulationForm.scope === 'general'" @click="regulationForm.scope = 'general'">{{ t('admin.io.everyone') }}</button>
          </div>
        </div>
        <div v-if="regulationForm.scope === 'species'" class="io-field">
          <label class="io-lab" for="rg-sp">{{ t('admin.io.whichFish') }}</label>
          <span class="io-ic"><Fish :size="22" aria-hidden="true" /><input id="rg-sp" v-model="regulationForm.speciesName" class="io-inp" type="text" :placeholder="t('admin.regulations.fields.speciesNamePlaceholder')" /></span>
        </div>
        <div class="io-field">
          <label class="io-lab" for="rg-reg">{{ t('admin.io.whereValid') }}</label>
          <PlaceInput id="rg-reg" v-model="regulationForm.region" mode="region" :placeholder="t('admin.regulations.fields.regionPlaceholder')" />
        </div>
        <div class="io-field">
          <label class="io-lab" for="rg-title">{{ t('admin.regulations.fields.title') }}</label>
          <input id="rg-title" v-model="regulationForm.title" class="io-inp" type="text" :placeholder="t('admin.io.titleHint')" />
        </div>
        <div class="io-two">
          <div class="io-field">
            <label class="io-lab" for="rg-min">{{ t('admin.io.sizeCm') }}</label>
            <input id="rg-min" v-model.number="regulationForm.minSizeCm" class="io-inp" type="number" min="0" inputmode="decimal" />
          </div>
          <div class="io-field">
            <label class="io-lab" for="rg-max">{{ t('admin.io.perDay') }}</label>
            <input id="rg-max" v-model.number="regulationForm.maxCatchPerDay" class="io-inp" type="number" min="0" inputmode="numeric" :placeholder="t('admin.io.howMany')" />
          </div>
        </div>
        <div class="io-field">
          <label class="io-lab" for="rg-closed">{{ t('admin.io.whenBanned') }}</label>
          <span class="io-ic"><Calendar :size="22" aria-hidden="true" /><input id="rg-closed" v-model="regulationForm.closedSeason" class="io-inp" type="text" :placeholder="t('admin.regulations.fields.closedSeasonPlaceholder')" /></span>
        </div>
        <div class="io-card io-yrow">
          <span class="io-rt"><b>{{ t('admin.io.isProtected') }}</b><span>{{ t('admin.io.protectedSub') }}</span></span>
          <IoYesNo v-model="regulationForm.protected" :label="t('admin.io.isProtected')" />
        </div>
        <div class="io-field">
          <label class="io-lab" for="rg-notes">{{ t('admin.regulations.fields.notes') }}</label>
          <textarea id="rg-notes" v-model="regulationForm.notes" class="io-inp" rows="2" :placeholder="t('admin.io.notesHint')"></textarea>
        </div>
        <div class="io-field">
          <label class="io-lab" for="rg-src">{{ t('admin.io.lawName') }}</label>
          <input id="rg-src" v-model="regulationForm.sourceTitle" class="io-inp" type="text" :placeholder="t('admin.regulations.fields.sourceTitlePlaceholder')" />
        </div>
        <div class="io-field">
          <label class="io-lab" for="rg-url">{{ t('admin.io.officialLink') }}</label>
          <span class="io-ic"><Link2 :size="22" aria-hidden="true" /><input id="rg-url" v-model="regulationForm.sourceUrl" class="io-inp" type="url" placeholder="https://" /></span>
        </div>
        <div class="io-bar"><div class="io-bar-in">
          <button type="submit" class="io-main" :disabled="savingRegulation"><Check :size="26" aria-hidden="true" /> {{ t('common.save') }}</button>
        </div></div>
      </form>
    </template>
  </div>
</template>

<script setup>
import PlaceInput from '../components/form/PlaceInput.vue'
import PageHeader from '../components/PageHeader.vue'
import IoYesNo from '../components/io/IoYesNo.vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import {
  Users, Calendar, Store, Sun, Shield, Gauge, ChevronRight, ChevronLeft, ChevronDown, Search, Trash2, Eye, EyeOff, File, Check, X, KeyRound, Plus, Pencil, Fish, Link2
} from 'lucide-vue-next'
import { firstLetter } from '../utils/initials.js'
import '../assets/io-simple.css'
import { confirmDialog } from '../composables/useConfirm.js'
import { ref, reactive, computed, watch, onMounted, onBeforeUnmount } from 'vue'
import { useI18n } from 'vue-i18n'
import { useAuthStore } from '../stores/auth.js'
import { usePagination } from '../composables/usePagination.js'
import { useDebouncedFn } from '../composables/useDebouncedFn.js'
import { useToast } from '../composables/useToast.js'
import api from '../utils/api.js'

const { t } = useI18n()
const { toast } = useToast()
const authStore = useAuthStore()
const route = useRoute()
const router = useRouter()
// Le parti della gestione stanno tutte su /admin e si distinguono dal «?parte=» (la rotta non cambia)
const parte = computed(() => String(route.query.parte || ''))
const to = p => ({ path: '/admin', query: { parte: p } })
// La rotta di gestione non ha l'intestazione propria: sul telefono nascondo quella di prima per non averne due
onMounted(() => document.documentElement.classList.add('io-own-header'))
onBeforeUnmount(() => { document.documentElement.classList.remove('io-own-header'); document.documentElement.classList.remove('no-bottom-nav') })
// Con il bottone «Salva» fisso in basso la barra di navigazione si nasconde
watch(parte, p => document.documentElement.classList.toggle('no-bottom-nav', p === 'server' || p === 'legge'), { immediate: true })
const initialsOf = u => firstLetter(u.displayName || u.email)
const TONES = ['#c8431b', '#0f6b72', '#7a4a2a', '#2a7135', '#8a5a00', '#6b3f8a']
const toneFor = u => TONES[[...(u._id || u.email || '?')].reduce((h, c) => h + c.charCodeAt(0), 0) % TONES.length]
const fmtMonth = d => new Date(d).toLocaleDateString('it-IT', { month: 'long', year: 'numeric' })
const fmtDay = d => (d ? new Date(d).toLocaleDateString('it-IT', { day: 'numeric', month: 'long' }) : '')
const visLabel = v => (v === 'public' ? t('posts.visibility.public') : t(`session.view.visibility.${v}`, v))

// Users
const users        = ref([])
const userSearch   = ref('')

async function fetchUsers(page) {
  const { data } = await api.get('/admin/users', { params: { page, search: userSearch.value || undefined } })
  users.value = data.data
  return data.pagination.pages
}

const pagination = usePagination(fetchUsers)
const debouncedSearchUsers = useDebouncedFn(() => pagination.reset(), 320)

async function changeRole(user, role) {
  await api.patch(`/admin/users/${user._id}/role`, { role })
  user.role = role
}

async function confirmDeleteUser(u) {
  if (!(await confirmDialog(t('admin.deleteUser.warning', { name: u.displayName }), { title: t('admin.deleteUser.title'), confirmLabel: t('admin.io.remove') }))) return
  await api.delete(`/admin/users/${u._id}`)
  users.value = users.value.filter(x => x._id !== u._id)
}

// Sessions
const adminSessions  = ref([])
const showHidden     = ref(false)
const loadingSessions = ref(false)

async function fetchSessions() {
  loadingSessions.value = true
  try {
    const { data } = await api.get('/admin/sessions', { params: { hidden: showHidden.value || undefined } })
    adminSessions.value = data.data
  } finally { loadingSessions.value = false }
}

async function toggleHide(s) {
  await api.patch(`/sessions/${s._id}/hide`, { hidden: !s.hidden })
  s.hidden = !s.hidden
}

const fmtDate = d => new Date(d).toLocaleDateString('it-IT', { day: '2-digit', month: 'short', year: 'numeric' })

// Negozi in attesa di verifica
const pendingShops  = ref([])
const loadingShops  = ref(false)

async function fetchPendingShops() {
  loadingShops.value = true
  try {
    const { data } = await api.get('/admin/shops/pending')
    pendingShops.value = data.data
  } finally { loadingShops.value = false }
}

async function approveShop(u) {
  await api.post(`/admin/shops/${u._id}/approve`)
  pendingShops.value = pendingShops.value.filter(x => x._id !== u._id)
}

async function openShopDocument(u) {
  const res = await api.get(`/admin/shops/${u._id}/document`, { responseType: 'blob' })
  window.open(URL.createObjectURL(res.data), '_blank', 'noopener')
}

const rejectReason = ref('')
async function rejectShop(u) {
  await api.post(`/admin/shops/${u._id}/reject`, { reason: rejectReason.value })
  rejectReason.value = ''
  pendingShops.value = pendingShops.value.filter(x => x._id !== u._id)
}

// Configurazioni (eBay, OAuth, SMTP, feature flag...): niente più editing
// di file + riavvio, si salva da qui e vale subito.
const configFields  = ref([])
const configForm    = reactive({})
const loadingConfig = ref(false)
const savingConfig  = ref(false)

const configGroups = computed(() => {
  const byGroup = new Map()
  for (const field of configFields.value) {
    if (!byGroup.has(field.group)) byGroup.set(field.group, [])
    byGroup.get(field.group).push(field)
  }
  return Array.from(byGroup, ([name, fields]) => ({ name, fields }))
})

async function fetchConfig() {
  loadingConfig.value = true
  try {
    const { data } = await api.get('/admin/config')
    configFields.value = data
    data.forEach(field => { configForm[field.key] = field.value ?? (field.type === 'boolean' ? false : '') })
  } catch {
    toast(t('admin.config.loadError'), { type: 'danger' })
  } finally {
    loadingConfig.value = false
  }
}

async function saveConfig() {
  savingConfig.value = true
  try {
    const payload = configFields.value.map(field => ({ key: field.key, value: configForm[field.key] }))
    await api.put('/admin/config', payload)
    toast(t('admin.config.saved'), { type: 'success' })
    await fetchConfig()
  } catch {
    toast(t('admin.config.saveError'), { type: 'danger' })
  } finally {
    savingConfig.value = false
  }
}

// Normativa (taglie minime, fermi biologici, specie protette) — curata a
// mano da un admin, mai generata: un dato legale sbagliato ha conseguenze
// reali, quindi ogni voce porta sempre la fonte ufficiale.
const regulations         = ref([])
const regulationSearch    = ref('')
const loadingRegulations  = ref(false)
const savingRegulation    = ref(false)

function emptyRegulationForm() {
  return { scope: 'species', speciesName: '', region: '', title: '', minSizeCm: null, maxCatchPerDay: null, closedSeason: '', protected: false, notes: '', sourceTitle: '', sourceUrl: '' }
}
const regulationForm = reactive(emptyRegulationForm())

async function fetchRegulations() {
  loadingRegulations.value = true
  try {
    const { data } = await api.get('/regulations/admin', { params: { search: regulationSearch.value || undefined } })
    regulations.value = data.data
    applyEditing()
  } finally { loadingRegulations.value = false }
}
const debouncedSearchRegulations = useDebouncedFn(() => fetchRegulations(), 320)

function resetRegulationForm() { Object.assign(regulationForm, emptyRegulationForm()) }
function newRegulation() { resetRegulationForm(); router.push(to('legge')) }
// La pagina si ricrea a ogni cambio di «?parte=»: la norma da cambiare viaggia nell'indirizzo («&legge=») e si ricarica dall'elenco
function editRegulation(r) { router.push({ path: '/admin', query: { parte: 'legge', legge: r._id } }) }
function applyEditing() {
  const id = route.query.legge
  if (parte.value !== 'legge' || !id) return
  const r = regulations.value.find(x => x._id === id)
  if (r) Object.assign(regulationForm, r)
}

async function saveRegulation() {
  savingRegulation.value = true
  try {
    const { _id, createdAt, updatedAt, __v, ...payload } = regulationForm
    if (_id) await api.patch(`/regulations/admin/${_id}`, payload)
    else await api.post('/regulations/admin', payload)
    resetRegulationForm()
    await fetchRegulations()
    toast(t('admin.regulations.saved'), { type: 'success' })
    router.push(to('leggi'))
  } catch {
    toast(t('admin.regulations.saveError'), { type: 'danger' })
  } finally {
    savingRegulation.value = false
  }
}

async function deleteRegulation(r) {
  if (!(await confirmDialog(t('admin.regulations.confirmDelete')))) return
  await api.delete(`/regulations/admin/${r._id}`)
  regulations.value = regulations.value.filter(x => x._id !== r._id)
}

const quota = ref(null)
const quotaAlert = computed(() => quota.value && (quota.value.blocked || quota.value.percent >= (quota.value.warnAt?.[0] ?? 70)))
async function loadQuota() { try { quota.value = (await api.get('/admin/weather-usage')).data } catch { quota.value = null } }
onMounted(loadQuota)
onMounted(() => { pagination.load(); fetchSessions(); fetchPendingShops(); fetchConfig(); fetchRegulations() })
</script>
