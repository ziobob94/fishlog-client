<template>
  <!-- Gestisci la chat (F21) -->
  <div v-if="manageOpen && group" class="chat-page">
    <PageHeader :title="group.name" :subtitle="t('amici.chatManage.sub', { n: group.members?.length || 0 }, group.members?.length || 0)" back tone="amici" />
    <div class="am am-bar-sm am-manage">
    <button type="button" class="sx-btn sx-btn-main" @click="manageOpen = false"><MessageSquare :size="24" aria-hidden="true" /> {{ t('amici.chatManage.open') }}</button>

    <div v-if="group.isOwner">
      <label for="group-rename" class="fs-lab">{{ t('amici.chatManage.name') }}</label>
      <input id="group-rename" v-model="renameValue" type="text" class="fs-inp" :placeholder="t('chat.group.renamePlaceholder')" maxlength="60" autocomplete="off" />
      <button type="button" class="sx-btn" style="margin-top:12px" :disabled="!renameValue.trim() || renaming" @click="rename"><Check :size="20" aria-hidden="true" /> {{ t('amici.chatManage.saveName') }}</button>
    </div>

    <h2 class="am-h">{{ t('amici.chatManage.who') }}</h2>
    <ul class="am-people">
      <AmPerson v-for="m in group.members" :key="m._id" :user="m" :sub="m._id === auth.user?._id ? (group.isOwner ? t('amici.chatManage.youManage') : t('amici.chatManage.you')) : (m._id === group.owner ? t('amici.chatManage.manages') : (m.location?.name || ''))" :to="m._id === auth.user?._id ? null : `/users/${m._id}`">
        <button v-if="group.isOwner && m._id !== auth.user?._id" type="button" class="am-pill am-pill-dg" :aria-label="`${t('amici.chatManage.remove')}: ${m.displayName || m.email}`" @click="removeMember(m)">{{ t('amici.chatManage.remove') }}</button>
      </AmPerson>
    </ul>

    <template v-if="group.isOwner && addableFriends.length">
      <button type="button" class="sx-btn" :aria-expanded="addOpen" @click="addOpen = !addOpen"><Plus :size="20" aria-hidden="true" /> {{ t('amici.chatManage.addFriend') }}</button>
      <ul v-if="addOpen" class="am-people" :aria-label="t('chat.group.addMembers')">
        <AmPerson v-for="f in addableFriends" :key="f._id" :user="f" :sub="f.location?.name || ''">
          <button type="button" class="am-pill" @click="addMember(f)">{{ t('chat.group.add') }}</button>
        </AmPerson>
      </ul>
    </template>

    <button type="button" class="sx-btn am-btn-dg" @click="leave"><LogOut :size="20" aria-hidden="true" /> {{ t('amici.chatManage.leave') }}</button>
    </div>
  </div>

  <!-- La chat di gruppo -->
  <div v-else class="chat-page">
    <PageHeader :title="group?.name || '…'" :subtitle="group ? t('amici.chatManage.sub', { n: group.members?.length || 0 }, group.members?.length || 0) : ''" back="/chat" tone="amici" />
    <div v-if="loadError" class="error-banner"><AlertTriangle :size="16" /> {{ loadError }}</div>
    <div v-else-if="group" class="chat-body">
      <button type="button" class="sx-btn" @click="manageOpen = true"><Settings :size="20" aria-hidden="true" /> {{ t('amici.chatManage.manage') }}</button>
      <ChatThread :conversation-id="conversationId" show-sender-names :partner="group.name" />
    </div>
    <div v-else class="state-center"><div class="m-spinner"></div></div>
  </div>
</template>

<script setup>
import { confirmDialog } from '../composables/useConfirm.js'
import { toInitials } from '../utils/initials.js'
  import { ref, computed, onMounted } from 'vue'
  import { useRoute, useRouter } from 'vue-router'
  import { useI18n } from 'vue-i18n'
  import { AlertTriangle, Settings, Check, Plus, LogOut, MessageSquare } from 'lucide-vue-next'
  import PageHeader from '../components/PageHeader.vue'
  import AmPerson from '../components/amici/AmPerson.vue'
  import '../assets/weather-simple.css'
  import '../assets/fishing-simple.css'
  import '../assets/amici-simple.css'
  import { useChatStore } from '../stores/chat.js'
  import { useFriendStore } from '../stores/friends.js'
  import { useAuthStore } from '../stores/auth.js'
  import { useToast } from '../composables/useToast.js'
  import ChatThread from '../components/chat/ChatThread.vue'

  const { t } = useI18n()
  const route = useRoute()
  const router = useRouter()
  const chatStore = useChatStore()
  const friendStore = useFriendStore()
  const auth = useAuthStore()
  const { toast } = useToast()

  const conversationId = computed(() => route.params.conversationId)
  const group = ref(null)
  const loadError = ref('')
  const manageOpen = ref(false)
  const addOpen = ref(false)
  const renameValue = ref('')
  const renaming = ref(false)

  const addableFriends = computed(() => {
    if (!group.value) return []
    const memberIds = new Set(group.value.members.map(m => m._id))
    return friendStore.friends.filter(f => !memberIds.has(f._id))
  })

  function initials(u) {
    const n = u?.displayName || u?.email || '?'
return toInitials(n)
  }

  async function loadGroup() {
    loadError.value = ''
    group.value = null
    try {
      const data = await chatStore.fetchConversation(conversationId.value)
      if (data.type !== 'group') { loadError.value = t('chat.group.notFound'); return }
      group.value = data
      renameValue.value = data.name
    } catch (e) {
      loadError.value = e.response?.data?.error || t('chat.group.notFound')
    }
  }

  async function rename() {
    if (!renameValue.value.trim()) return
    renaming.value = true
    try {
      group.value.name = await chatStore.renameGroup(conversationId.value, renameValue.value.trim())
    } catch (e) {
      toast(e.response?.data?.error || t('common.error'), { type: 'danger' })
    } finally {
      renaming.value = false
    }
  }

  async function addMember(f) {
    try {
      await chatStore.addGroupMembers(conversationId.value, [f._id])
      await loadGroup()
    } catch (e) {
      toast(e.response?.data?.error || t('common.error'), { type: 'danger' })
    }
  }

  async function removeMember(m) {
    if (!(await confirmDialog(t('chat.group.confirmRemoveMember')))) return
    try {
      await chatStore.removeGroupMember(conversationId.value, m._id)
      await loadGroup()
    } catch (e) {
      toast(e.response?.data?.error || t('common.error'), { type: 'danger' })
    }
  }

  async function leave() {
    if (!(await confirmDialog(t('chat.group.confirmLeave')))) return
    try {
      await chatStore.removeGroupMember(conversationId.value, auth.user._id)
      router.push('/chat')
    } catch (e) {
      toast(e.response?.data?.error || t('common.error'), { type: 'danger' })
    }
  }

  onMounted(() => {
    loadGroup()
    friendStore.fetchFriends()
  })
</script>
<style scoped>
  .am-manage { flex: 1; min-height: 0; overflow-y: auto; width: 100%; }
  .chat-page { display: flex; flex-direction: column; flex: 1; min-height: 0; }
  .chat-body { display: flex; flex-direction: column; gap: 12px; flex: 1; min-height: 0; max-width: 640px; margin-top: 4px; }
  .error-banner { @apply bg-danger/10 border border-danger rounded-sm text-danger-text px-4 py-3 mb-4 inline-flex items-center gap-2; }
</style>
