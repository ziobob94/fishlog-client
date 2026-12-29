<template>
  <div>
    <!-- Quota Google Weather: sempre visibile da 70% in su (o se bloccata), con i dettagli nella scheda Configurazione. -->
    <div v-if="quotaAlert" class="card mb-3 quota-alert" :class="{ 'quota-blocked': quota.blocked }" role="alert">
      <b>{{ quota.blocked ? t('admin.quota.blocked') : t('admin.quota.warning') }}</b>
      {{ t('admin.quota.line', { count: quota.count, quota: quota.quota, percent: quota.percent }) }}
    </div>
    <div class="admin-tabs">
      <button class="btn" :class="tab === 'users' ? 'btn-primary' : 'btn-ghost'" @click="tab = 'users'">{{ t('admin.tabs.users') }}</button>
      <button class="btn" :class="tab === 'sessions' ? 'btn-primary' : 'btn-ghost'" @click="tab = 'sessions'">{{ t('admin.tabs.sessions') }}</button>
      <button class="btn" :class="tab === 'shops' ? 'btn-primary' : 'btn-ghost'" @click="tab = 'shops'">
        {{ t('admin.tabs.shops') }}
        <span v-if="pendingShops.length" class="badge badge-sand ml-1">{{ pendingShops.length }}</span>
      </button>
      <button class="btn" :class="tab === 'config' ? 'btn-primary' : 'btn-ghost'" @click="tab = 'config'">{{ t('admin.tabs.config') }}</button>
      <button class="btn" :class="tab === 'regulations' ? 'btn-primary' : 'btn-ghost'" @click="tab = 'regulations'">{{ t('admin.tabs.regulations') }}</button>
    </div>

    <!-- UTENTI -->
    <div v-if="tab === 'users'">
      <div class="toolbar">
        <input v-model="userSearch" type="search" :placeholder="t('admin.users.searchPlaceholder')" style="max-width:280px" @input="debouncedSearchUsers" />
      </div>

      <div v-if="pagination.loading.value" class="state-center"><div class="m-spinner"></div></div>
      <div v-else class="table-scroll">
        <table class="admin-table">
          <thead>
            <tr><th>{{ t('admin.users.table.user') }}</th><th>{{ t('admin.users.table.email') }}</th><th>{{ t('admin.users.table.role') }}</th><th>{{ t('admin.users.table.registered') }}</th><th>{{ t('admin.users.table.actions') }}</th></tr>
          </thead>
          <tbody>
            <tr v-for="u in users" :key="u._id">
              <td>
                <div class="user-cell">
                  <img alt="" v-if="u.avatar" :src="u.avatar" class="mini-avatar" />
                  <span>{{ u.displayName }}</span>
                </div>
              </td>
              <td class="text-muted text-mono" style="font-size:0.9rem">{{ u.email }}</td>
              <td>
                <select
                  :value="u.role"
                  class="role-select"
                  :disabled="u._id === authStore.user._id"
                  @change="changeRole(u, $event.target.value)"
                >
                  <option value="user">user</option>
                  <option value="moderator">moderator</option>
                  <option value="admin">admin</option>
                </select>
              </td>
              <td class="text-muted text-mono" style="font-size:0.9rem">{{ fmtDate(u.createdAt) }}</td>
              <td>
                <button
                  class="btn btn-danger btn-sm"
                  :disabled="u._id === authStore.user._id"
                  @click="confirmDeleteUser(u)"
                >{{ t('common.delete') }}</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="pagination mt-2">
        <button class="btn btn-ghost btn-sm" :disabled="pagination.page.value <= 1" @click="pagination.goTo(pagination.page.value - 1)">{{ t('common.prevPage') }}</button>
        <span class="text-muted text-mono" style="font-size:0.9rem">{{ pagination.page.value }} / {{ pagination.pages.value }}</span>
        <button class="btn btn-ghost btn-sm" :disabled="pagination.page.value >= pagination.pages.value" @click="pagination.goTo(pagination.page.value + 1)">{{ t('common.nextPage') }}</button>
      </div>
    </div>

    <!-- SESSIONI -->
    <div v-if="tab === 'sessions'">
      <div class="toolbar">
        <label style="flex-direction:row;align-items:center;gap:.5rem;text-transform:none;letter-spacing:0;font-size:0.9rem">
          <input type="checkbox" v-model="showHidden" @change="fetchSessions" />
          {{ t('admin.sessions.showHiddenOnly') }}
        </label>
      </div>

      <div v-if="loadingSessions" class="state-center"><div class="m-spinner"></div></div>
      <div v-else class="table-scroll">
        <table class="admin-table">
          <thead>
            <tr><th>{{ t('admin.sessions.table.title') }}</th><th>{{ t('admin.sessions.table.author') }}</th><th>{{ t('admin.sessions.table.date') }}</th><th>{{ t('admin.sessions.table.visibility') }}</th><th>{{ t('admin.sessions.table.hidden') }}</th><th>{{ t('admin.sessions.table.actions') }}</th></tr>
          </thead>
          <tbody>
            <tr v-for="s in adminSessions" :key="s._id" :class="{ 'row-hidden': s.hidden }">
              <td>{{ s.title || s.location?.name }}</td>
              <td class="text-muted" style="font-size:0.9rem">{{ s.userId?.displayName || s.userId?.email }}</td>
              <td class="text-mono text-muted" style="font-size:0.9rem">{{ fmtDate(s.date) }}</td>
              <td><span class="badge badge-ocean">{{ s.visibility }}</span></td>
              <td>
                <span v-if="s.hidden" class="badge badge-sand">{{ t('admin.sessions.hiddenBadge') }}</span>
                <span v-else class="text-muted" style="font-size:0.9rem">{{ t('common.none') }}</span>
              </td>
              <td>
                <button class="btn btn-ghost btn-sm" @click="toggleHide(s)">
                  {{ s.hidden ? t('admin.sessions.show') : t('admin.sessions.hide') }}
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- NEGOZI -->
    <div v-if="tab === 'shops'">
      <div v-if="loadingShops" class="state-center"><div class="m-spinner"></div></div>

      <div v-else-if="!pendingShops.length" class="state-center">
        <p class="text-muted">{{ t('admin.shops.empty') }}</p>
      </div>

      <div v-else class="table-scroll">
        <table class="admin-table">
          <thead>
            <tr><th>{{ t('admin.shops.table.name') }}</th><th>{{ t('admin.shops.table.owner') }}</th><th>{{ t('admin.shops.table.description') }}</th><th>{{ t('admin.shops.table.requestedAt') }}</th><th>{{ t('admin.shops.table.actions') }}</th></tr>
          </thead>
          <tbody>
            <tr v-for="u in pendingShops" :key="u._id">
              <td>{{ u.shop.name || t('common.none') }}</td>
              <td class="text-muted" style="font-size:0.9rem">{{ u.displayName || u.email }}</td>
              <td class="text-muted" style="font-size:0.9rem;max-width:280px">
                <div>{{ u.shop.description }}</div>
                <div v-if="u.shop.legalName">{{ u.shop.sellerType }} · {{ u.shop.legalName }}<template v-if="u.shop.vatNumber"> · P.IVA {{ u.shop.vatNumber }}</template></div>
                <div v-if="u.shop.city || u.shop.phone">{{ [u.shop.city, u.shop.phone].filter(Boolean).join(' · ') }}</div>
                <button v-if="u.shop.document?.filename" type="button" class="btn btn-ghost btn-sm mt-1" @click="openShopDocument(u)">{{ t('admin.shops.document') }}</button>
                <span v-else>{{ t('admin.shops.noDocument') }}</span>
              </td>
              <td class="text-mono text-muted" style="font-size:0.9rem">{{ fmtDate(u.shop.verificationRequestedAt) }}</td>
              <td>
                <div class="flex gap-1.5">
                  <button class="btn btn-primary btn-sm" @click="approveShop(u)">{{ t('admin.shops.approve') }}</button>
                  <button class="btn btn-danger btn-sm" @click="rejectShop(u)">{{ t('admin.shops.reject') }}</button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- CONFIGURAZIONI -->
    <div v-if="tab === 'config'">
      <section v-if="quota" class="card mb-3">
        <h3>{{ t('admin.quota.title') }}</h3>
        <p class="text-sm" style="margin:6px 0">{{ t('admin.quota.line', { count: quota.count, quota: quota.quota, percent: quota.percent }) }}</p>
        <div class="quota-bar" role="progressbar" :aria-valuenow="Math.min(100, quota.percent)" aria-valuemin="0" aria-valuemax="100" :aria-label="t('admin.quota.title')"><span :style="{ width: Math.min(100, quota.percent) + '%' }" :class="{ 'quota-blocked': quota.blocked }"></span></div>
        <p class="text-muted text-xs" style="margin:8px 0 0">{{ t('admin.quota.rules', { warn: quota.warnAt.join('% e '), stop: quota.stopPct, remaining: quota.remaining }) }}</p>
      </section>
      <p class="text-muted text-sm mb-3">{{ t('admin.config.intro') }}</p>

      <div v-if="loadingConfig" class="state-center"><div class="m-spinner"></div></div>
      <template v-else>
        <section v-for="group in configGroups" :key="group.name" class="card mb-3">
          <h3>{{ group.name }}</h3>
          <div v-for="field in group.fields" :key="field.key" class="form-group">
            <label>{{ field.label }}</label>

            <input
              v-if="field.type === 'boolean'"
              type="checkbox"
              v-model="configForm[field.key]"
              class="config-checkbox"
            />
            <input
              v-else
              :type="field.secret ? 'password' : (field.type === 'number' ? 'number' : 'text')"
              v-model="configForm[field.key]"
              :placeholder="field.secret ? (field.hasValue ? t('admin.config.secretSetHint') : t('admin.config.secretPlaceholder')) : ''"
              autocomplete="off"
            />
          </div>
        </section>

        <button class="btn btn-primary" :disabled="savingConfig" @click="saveConfig">{{ t('admin.config.save') }}</button>
      </template>
    </div>

    <!-- NORMATIVA -->
    <div v-if="tab === 'regulations'">
      <p class="text-muted text-sm mb-3">{{ t('admin.regulations.intro') }}</p>

      <section class="card mb-3">
        <h3>{{ regulationForm._id ? t('admin.regulations.editTitle') : t('admin.regulations.newTitle') }}</h3>
        <div class="form-grid">
          <div class="form-group">
            <label>{{ t('admin.regulations.fields.scope') }}</label>
            <select v-model="regulationForm.scope">
              <option value="species">{{ t('admin.regulations.scope.species') }}</option>
              <option value="general">{{ t('admin.regulations.scope.general') }}</option>
            </select>
          </div>
          <div v-if="regulationForm.scope === 'species'" class="form-group">
            <label>{{ t('admin.regulations.fields.speciesName') }}</label>
            <input v-model="regulationForm.speciesName" type="text" :placeholder="t('admin.regulations.fields.speciesNamePlaceholder')" />
          </div>
          <div class="form-group">
            <label>{{ t('admin.regulations.fields.region') }}</label>
            <PlaceInput v-model="regulationForm.region" mode="region" :placeholder="t('admin.regulations.fields.regionPlaceholder')" />
          </div>
          <div class="form-group full">
            <label>{{ t('admin.regulations.fields.title') }}</label>
            <input v-model="regulationForm.title" type="text" :placeholder="t('admin.regulations.fields.titlePlaceholder')" />
          </div>
          <div class="form-group">
            <label>{{ t('admin.regulations.fields.minSizeCm') }}</label>
            <input v-model.number="regulationForm.minSizeCm" type="number" min="0" />
          </div>
          <div class="form-group">
            <label>{{ t('admin.regulations.fields.maxCatchPerDay') }}</label>
            <input v-model.number="regulationForm.maxCatchPerDay" type="number" min="0" />
          </div>
          <div class="form-group">
            <label>{{ t('admin.regulations.fields.closedSeason') }}</label>
            <input v-model="regulationForm.closedSeason" type="text" :placeholder="t('admin.regulations.fields.closedSeasonPlaceholder')" />
          </div>
          <div class="form-group">
            <label style="flex-direction:row;align-items:center;gap:.5rem;text-transform:none;letter-spacing:0">
              <input type="checkbox" v-model="regulationForm.protected" />
              {{ t('admin.regulations.fields.protected') }}
            </label>
          </div>
          <div class="form-group full">
            <label>{{ t('admin.regulations.fields.notes') }}</label>
            <textarea v-model="regulationForm.notes" rows="2"></textarea>
          </div>
          <div class="form-group">
            <label>{{ t('admin.regulations.fields.sourceTitle') }}</label>
            <input v-model="regulationForm.sourceTitle" type="text" :placeholder="t('admin.regulations.fields.sourceTitlePlaceholder')" />
          </div>
          <div class="form-group">
            <label>{{ t('admin.regulations.fields.sourceUrl') }}</label>
            <input v-model="regulationForm.sourceUrl" type="url" placeholder="https://..." />
          </div>
        </div>
        <div class="flex gap-2 mt-2">
          <button class="btn btn-primary" :disabled="savingRegulation" @click="saveRegulation">
            {{ regulationForm._id ? t('common.save') : t('admin.regulations.add') }}
          </button>
          <button v-if="regulationForm._id" class="btn btn-ghost" @click="resetRegulationForm">{{ t('common.cancel') }}</button>
        </div>
      </section>

      <input
        v-model="regulationSearch" type="search" :placeholder="t('admin.regulations.searchPlaceholder')"
        style="max-width:280px" class="mb-3" @input="debouncedSearchRegulations"
      />

      <div v-if="loadingRegulations" class="state-center"><div class="m-spinner"></div></div>
      <div v-else-if="!regulations.length" class="state-center"><p class="text-muted">{{ t('admin.regulations.empty') }}</p></div>
      <div v-else class="table-scroll">
        <table class="admin-table">
          <thead>
            <tr>
              <th>{{ t('admin.regulations.table.scope') }}</th>
              <th>{{ t('admin.regulations.table.target') }}</th>
              <th>{{ t('admin.regulations.table.region') }}</th>
              <th>{{ t('admin.regulations.table.title') }}</th>
              <th>{{ t('admin.regulations.table.source') }}</th>
              <th>{{ t('admin.regulations.table.actions') }}</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="r in regulations" :key="r._id">
              <td><span class="badge" :class="r.scope === 'species' ? 'badge-ocean' : 'badge-sand'">{{ t(`admin.regulations.scope.${r.scope}`) }}</span></td>
              <td class="text-muted" style="font-size:0.9rem">{{ r.scope === 'species' ? r.speciesName : '—' }}</td>
              <td class="text-muted" style="font-size:0.9rem">{{ r.region }}</td>
              <td style="font-size:0.9rem">{{ r.title }}</td>
              <td class="text-muted" style="font-size:0.9rem;max-width:200px">
                <a v-if="r.sourceUrl" :href="r.sourceUrl" target="_blank" rel="noopener">{{ r.sourceTitle }}</a>
                <span v-else>{{ r.sourceTitle }}</span>
              </td>
              <td>
                <div class="flex gap-1.5">
                  <button class="btn btn-ghost btn-sm" @click="editRegulation(r)">{{ t('common.edit') }}</button>
                  <button class="btn btn-danger btn-sm" @click="deleteRegulation(r)">{{ t('common.delete') }}</button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Confirm delete dialog -->
    <Teleport to="body">
      <div v-if="deleteTarget" class="dialog-overlay" @click.self="deleteTarget = null">
        <div class="dialog card">
          <h3>{{ t('admin.deleteUser.title') }}</h3>
          <p class="text-muted mt-1">{{ t('admin.deleteUser.warning', { name: deleteTarget.displayName }) }}</p>
          <div style="display:flex;gap:.75rem;justify-content:flex-end;margin-top:1.25rem">
            <button class="btn btn-ghost btn-sm" @click="deleteTarget = null">{{ t('common.cancel') }}</button>
            <button class="btn btn-danger btn-sm" @click="doDeleteUser">{{ t('common.delete') }}</button>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import PlaceInput from '../components/form/PlaceInput.vue'
import { confirmDialog } from '../composables/useConfirm.js'
import { ref, reactive, computed, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { useAuthStore } from '../stores/auth.js'
import { usePagination } from '../composables/usePagination.js'
import { useDebouncedFn } from '../composables/useDebouncedFn.js'
import { useToast } from '../composables/useToast.js'
import api from '../utils/api.js'

const { t } = useI18n()
const { toast } = useToast()
const authStore = useAuthStore()
const tab = ref('users')

// Users
const users        = ref([])
const userSearch   = ref('')
const deleteTarget = ref(null)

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

function confirmDeleteUser(u) { deleteTarget.value = u }
async function doDeleteUser() {
  await api.delete(`/admin/users/${deleteTarget.value._id}`)
  users.value = users.value.filter(u => u._id !== deleteTarget.value._id)
  deleteTarget.value = null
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

async function rejectShop(u) {
  const reason = window.prompt(t('admin.shops.rejectReason'))
  if (reason === null) return
  await api.post(`/admin/shops/${u._id}/reject`, { reason })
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
  } finally { loadingRegulations.value = false }
}
const debouncedSearchRegulations = useDebouncedFn(() => fetchRegulations(), 320)

function resetRegulationForm() { Object.assign(regulationForm, emptyRegulationForm()) }
function editRegulation(r) { Object.assign(regulationForm, r) }

async function saveRegulation() {
  savingRegulation.value = true
  try {
    const { _id, createdAt, updatedAt, __v, ...payload } = regulationForm
    if (_id) await api.patch(`/regulations/admin/${_id}`, payload)
    else await api.post('/regulations/admin', payload)
    resetRegulationForm()
    await fetchRegulations()
    toast(t('admin.regulations.saved'), { type: 'success' })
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

<style scoped>
.quota-alert { border-color: rgb(var(--color-sand-text)); }
.quota-alert.quota-blocked { border-color: rgb(var(--color-danger-text)); }
.quota-bar { height: 8px; border-radius: 999px; background: rgb(var(--color-surface-2)); overflow: hidden; }
.quota-bar span { display: block; height: 100%; background: rgb(var(--color-ocean)); }
.quota-bar span.quota-blocked { background: rgb(var(--color-danger)); }
.admin-tabs { @apply flex flex-wrap gap-2 my-5; }
.toolbar    { @apply flex flex-wrap items-center gap-4 mb-4; }

.table-scroll { @apply w-full overflow-x-auto; -webkit-overflow-scrolling: touch; }
.admin-table { @apply w-full border-collapse; min-width: 640px; }
.admin-table th,
.admin-table td { @apply border-b border-border px-3 py-2.5 text-left text-sm; }
.admin-table th { @apply text-muted text-xs uppercase tracking-wide font-bold; }
.admin-table tbody tr:hover { @apply bg-surface-2; }
.row-hidden { @apply opacity-50; }

.user-cell   { @apply flex items-center gap-2; }
.mini-avatar { @apply w-6 h-6 rounded-full object-cover; }

.role-select {
  @apply bg-surface-2 border border-border rounded text-foam text-xs px-1.5 py-1;
}
.role-select:disabled { @apply opacity-40; }

.dialog-overlay { @apply fixed inset-0 z-[1000] bg-black/60 flex items-center justify-center; }
.dialog         { @apply max-w-sm w-[90%]; }

.config-checkbox { @apply w-auto accent-ocean; }
</style>