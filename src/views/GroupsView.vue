<template>
  <!-- Nuovo gruppo di pesca (F19) / Cambia nome e descrizione -->
  <div v-if="screen === 'form'" class="am am-bar-sm">
    <PageHeader :title="editTarget ? t('amici.groups.editTitle') : t('amici.groups.newTitle')" :back="editTarget ? `/groups?gruppo=${editTarget._id}` : '/groups'" tone="amici" />
    <form id="group-form" class="am" @submit.prevent="saveGroup">
      <div>
        <label for="group-name" class="fs-lab">{{ t('amici.groups.nameLabel') }}</label>
        <input id="group-name" v-model="groupForm.name" type="text" class="fs-inp" :placeholder="t('amici.groups.namePlaceholder')" maxlength="60" autocomplete="off" />
      </div>
      <div>
        <label for="group-desc" class="fs-lab">{{ t('amici.groups.descLabel') }}</label>
        <textarea id="group-desc" v-model="groupForm.description" class="fs-inp" :placeholder="t('amici.groups.descPlaceholder')" rows="3"></textarea>
      </div>
      <p v-if="!editTarget" class="sx-tip"><Users :size="22" aria-hidden="true" /> {{ t('amici.groups.addLater') }}</p>
      <p v-if="modalError" class="fs-err" role="alert">{{ modalError }}</p>
    </form>
    <div class="fs-bar"><div class="fs-bar-in">
      <button type="submit" form="group-form" class="sx-btn sx-btn-main" :disabled="saving"><Check :size="24" aria-hidden="true" /> {{ saving ? t('groups.modal.saving') : (editTarget ? t('amici.groups.saveChanges') : t('amici.groups.create')) }}</button>
    </div></div>
  </div>

  <!-- Un gruppo di pesca (F18) -->
  <div v-else-if="screen === 'detail' && openGroup" class="am">
    <PageHeader :title="openGroup.name" :subtitle="t('amici.groups.sub', { n: openGroup.members?.length || 0 }, openGroup.members?.length || 0)" back="/groups" tone="amici" />
    <p v-if="openGroup.description" class="am-lead">{{ openGroup.description }}</p>
    <ul class="am-people">
      <AmPerson v-for="m in shownMembers" :key="m._id" :user="m" :sub="m._id === openGroup.owner?._id ? (openGroup.owner?._id === authStore.user?._id ? t('amici.groups.youMade') : t('amici.groups.madeBy')) : (m.location?.name || '')" :to="m._id === authStore.user?._id ? null : `/users/${m._id}`">
        <button v-if="canRemove(openGroup, m)" type="button" class="am-pill am-pill-dg" :aria-label="`${t('amici.chatManage.remove')}: ${m.displayName || m.email}`" @click="removeMember(openGroup, m)">{{ t('amici.chatManage.remove') }}</button>
      </AmPerson>
    </ul>
    <button v-if="hiddenCount > 0 || showAll" type="button" class="sx-btn" :aria-expanded="showAll" @click="showAll = !showAll">
      <component :is="showAll ? ChevronUp : ChevronDown" :size="20" aria-hidden="true" /> {{ showAll ? t('amici.groups.showFewer') : t('amici.groups.showOthers', { n: hiddenCount }, hiddenCount) }}
    </button>

    <template v-if="isOwnerOrAdmin(openGroup)">
      <form class="am" @submit.prevent="addMember(openGroup)">
        <div>
          <label for="group-add" class="fs-lab">{{ t('amici.groups.addPerson') }}</label>
          <span class="fs-inp-ic"><Plus :size="22" aria-hidden="true" /><input id="group-add" v-model="inviteEmail[openGroup._id]" type="email" class="fs-inp" :placeholder="t('amici.groups.theirEmail')" autocomplete="off" /></span>
        </div>
        <p v-if="errors[openGroup._id]" class="fs-err" role="alert">{{ errors[openGroup._id] }}</p>
        <button type="submit" class="sx-btn sx-btn-main"><Check :size="24" aria-hidden="true" /> {{ t('common.add') }}</button>
      </form>
      <RouterLink :to="`/groups?modifica=${openGroup._id}`" class="sx-btn"><Pencil :size="20" aria-hidden="true" /> {{ t('amici.groups.editBtn') }}</RouterLink>
      <button type="button" class="sx-btn am-btn-dg" @click="confirmDelete(openGroup)"><Trash2 :size="20" aria-hidden="true" /> {{ t('amici.groups.deleteBtn') }}</button>
    </template>
  </div>

  <!-- Gruppi (F10) -->
  <div v-else class="am">
    <PageHeader :title="t('nav.groups')" back="/feed" tone="amici" />

    <div v-if="store.loading" class="state-center"><div class="m-spinner"></div></div>
    <template v-else>
      <h2 class="am-h" style="margin-bottom:-12px">{{ t('amici.groups.fishingTitle') }}</h2>
      <p class="am-lead">{{ t('amici.groups.fishingSub') }}</p>
      <ul v-if="store.groups.length" class="sx-list">
        <li v-for="(g, i) in store.groups" :key="g._id">
          <RouterLink :to="`/groups?gruppo=${g._id}`" class="sx-row">
            <span class="sx-o" :class="['', 'sx-o-sun', 'sx-o-sea'][i % 3]" aria-hidden="true"><component :is="[Users, Heart, Waves][i % 3]" :size="24" /></span>
            <span class="sx-rt"><b>{{ g.name }}</b><span>{{ t('amici.groups.people', { n: g.members?.length || 0 }, g.members?.length || 0) }}<template v-if="g.owner?._id === authStore.user?._id">, {{ t('amici.groups.youMadeShort') }}</template></span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </RouterLink>
        </li>
      </ul>
      <p v-else class="sx-card sx-p">{{ t('groups.empty.text') }}</p>
      <RouterLink to="/groups?nuovo=1" class="sx-btn sx-btn-main"><Plus :size="24" aria-hidden="true" /> {{ t('amici.groups.createBtn') }}</RouterLink>

      <h2 class="am-h" style="margin-bottom:-12px">{{ t('amici.groups.chatsTitle') }}</h2>
      <p class="am-lead">{{ t('amici.groups.chatsSub') }}</p>
      <ul v-if="groupChats.length" class="sx-list">
        <li v-for="c in groupChats" :key="c._id">
          <RouterLink :to="`/chat/group/${c._id}`" class="sx-row">
            <span class="sx-o sx-o-sea" aria-hidden="true"><MessageSquare :size="24" /></span>
            <span class="sx-rt"><b>{{ c.name }}</b><span>{{ chatMembers(c) }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </RouterLink>
        </li>
      </ul>
      <RouterLink to="/chat/group/new" class="sx-btn"><Plus :size="20" aria-hidden="true" /> {{ t('amici.groups.newChatBtn') }}</RouterLink>
    </template>
  </div>
</template>

<script setup>
import { useNoBottomNav } from '../composables/useNoBottomNav.js'
import { toInitials } from '../utils/initials.js'
import PageHeader from '../components/PageHeader.vue'
import { ref, computed, onMounted, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRoute, useRouter } from 'vue-router'
import { Users, Pencil, Trash2, Plus, Check, Heart, Waves, ChevronRight, ChevronDown, ChevronUp, MessageSquare } from 'lucide-vue-next'
import { RouterLink } from 'vue-router'
import AmPerson from '../components/amici/AmPerson.vue'
import { useChatStore } from '../stores/chat.js'
import { confirmDialog } from '../composables/useConfirm.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/amici-simple.css'
import { useGroupStore } from '../stores/groups.js'
import { useAuthStore } from '../stores/auth.js'
import api from '../utils/api.js'

const { t }     = useI18n()
const route     = useRoute()
const router    = useRouter()
const store    = useGroupStore()
const authStore = useAuthStore()

const chatStore = useChatStore()
// Lo schermo si sceglie dall'indirizzo: /groups (elenco), ?gruppo=ID (un gruppo), ?nuovo=1 (nuovo), ?modifica=ID (cambia nome).
const openGroup = computed(() => store.groups.find(g => g._id === route.query.gruppo) || null)
const editTarget = computed(() => store.groups.find(g => g._id === route.query.modifica) || null)
const screen = computed(() => (route.query.nuovo || (route.query.modifica && editTarget.value)) ? 'form' : (route.query.gruppo ? 'detail' : 'list'))
const showAll = ref(false)
const shownMembers = computed(() => !openGroup.value ? [] : (showAll.value ? openGroup.value.members : openGroup.value.members.slice(0, 4)))
const hiddenCount = computed(() => Math.max(0, (openGroup.value?.members?.length || 0) - 4))
const groupChats = computed(() => chatStore.conversations.filter(c => c.type === 'group'))
function chatMembers(c) {
  const names = (c.members || []).map(m => String(m._id) === String(authStore.user?._id) ? t('amici.groups.you') : (m.displayName || m.email || '').split(' ')[0]).filter(Boolean)
  names.sort((a, b) => (a === t('amici.groups.you') ? -1 : b === t('amici.groups.you') ? 1 : 0))
  try { return new Intl.ListFormat('it', { style: 'long', type: 'conjunction' }).format(names) } catch { return names.join(', ') }
}
const saving      = ref(false)
const modalError  = ref('')
const inviteEmail = ref({})
const errors      = ref({})

const groupForm = ref({ name: '', description: '' })

onMounted(() => { store.fetchGroups(); chatStore.fetchConversations() })
watch(() => route.query.modifica, () => { if (editTarget.value) groupForm.value = { name: editTarget.value.name, description: editTarget.value.description || '' } })
watch(editTarget, g => { if (g) groupForm.value = { name: g.name, description: g.description || '' } }, { immediate: true })
watch(() => route.query.nuovo, v => { if (v) groupForm.value = { name: '', description: '' } })

// Il tasto + della topbar, quando si è già su questa pagina, apre il modal
// tramite un cambio di query invece che con un evento diretto.
watch(() => route.query.compose, (value) => {
  if (!value) return
  router.replace({ path: '/groups', query: { nuovo: '1' } })
}, { immediate: true })

function isOwnerOrAdmin(g) {
  return g.owner?._id === authStore.user?._id || authStore.user?.role === 'admin'
}

function canRemove(g, m) {
  const isOwner = g.owner?._id === authStore.user?._id
  const isAdmin = authStore.user?.role === 'admin'
  const isSelf  = m._id === authStore.user?._id
  const notOwner = m._id !== g.owner?._id
  return notOwner && (isOwner || isAdmin || isSelf)
}

function groupInitials(name) {
  return toInitials(name || '?')
}

function initials(u) {
  const name = u.displayName || u.email || '?'
return toInitials(name)
}

function closeModal(to) {
  groupForm.value  = { name: '', description: '' }
  modalError.value = ''
  router.push(to || '/groups')
}

async function saveGroup() {
  if (!groupForm.value.name.trim()) { modalError.value = t('groups.modal.nameRequired'); document.getElementById('group-name')?.focus(); return }
  saving.value = true; modalError.value = ''
  try {
    if (editTarget.value) {
      const id = editTarget.value._id
      await api.patch(`/groups/${id}`, groupForm.value)
      await store.fetchGroups()
      closeModal(`/groups?gruppo=${id}`)
    } else {
      const created = await store.createGroup(groupForm.value.name, groupForm.value.description)
      closeModal(created?._id ? `/groups?gruppo=${created._id}` : '/groups')
    }
  } catch (e) {
    modalError.value = e.response?.data?.error || t('common.error')
  } finally { saving.value = false }
}

async function confirmDelete(g) {
  if (!(await confirmDialog(t('groups.deleteDialog.confirm', { name: g.name })))) return
  await store.deleteGroup(g._id)
  router.push('/groups')
}

async function addMember(g) {
  const email = inviteEmail.value[g._id]?.trim()
  if (!email) return
  errors.value[g._id] = ''
  try {
    // Cerca userId per email
    const { data: users } = await api.get('/users', { params: { search: email } })
    const found = users.data?.find(u => u.email?.toLowerCase() === email.toLowerCase())
    if (!found) { errors.value[g._id] = t('groups.errors.userNotFound'); return }
    await store.addMember(g._id, found._id)
    inviteEmail.value[g._id] = ''
  } catch (e) {
    errors.value[g._id] = e.response?.data?.error || t('common.error')
  }
}

async function removeMember(g, m) {
  await store.removeMember(g._id, m._id)
}

useNoBottomNav(() => screen.value === 'form')
</script>