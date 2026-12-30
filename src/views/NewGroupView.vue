<template>
  <div class="am am-bar-sm">
    <PageHeader :title="t('amici.newChat.title')" back="/chat" tone="amici" />

    <form id="new-chat-form" class="am" @submit.prevent="submit">
      <div>
        <label for="group-name" class="fs-lab">{{ t('amici.newChat.nameLabel') }}</label>
        <input id="group-name" v-model="name" type="text" class="fs-inp" :placeholder="t('chat.group.namePlaceholder')" maxlength="60" autocomplete="off" />
      </div>

      <div class="members-head">
        <span class="fs-lab">{{ t('amici.newChat.whoLabel') }}</span>
      </div>
      <p v-if="!friendStore.friends.length" class="sx-card sx-p">{{ t('chat.group.noFriends') }}</p>
      <ul v-else class="am-people" role="group" :aria-label="t('amici.newChat.whoLabel')">
        <li v-for="f in friendStore.friends" :key="f._id">
          <button type="button" class="am-pick" :aria-pressed="selectedIds.includes(f._id)" @click="toggle(f._id)">
            <UserAvatar :user="f" :size="56" plain />
            <span class="am-pt"><b>{{ f.displayName || f.email }}</b><small v-if="f.location?.name">{{ f.location.name }}</small></span>
            <span class="am-circle" aria-hidden="true"><Check v-if="selectedIds.includes(f._id)" :size="22" /></span>
            <span class="sr-only">{{ selectedIds.includes(f._id) ? t('amici.newChat.chosen') : t('amici.newChat.notChosen') }}</span>
          </button>
        </li>
      </ul>
      <p class="sx-note" role="status">{{ t('amici.newChat.chosenCount', { n: selectedIds.length }, selectedIds.length) }}</p>

      <p v-if="membersError" class="fs-err" role="alert">{{ membersError }}</p>
      <p v-if="error" class="fs-err" role="alert">{{ error }}</p>
    </form>

    <div class="fs-bar"><div class="fs-bar-in">
      <button type="submit" form="new-chat-form" class="sx-btn sx-btn-main" :disabled="creating"><Check :size="24" aria-hidden="true" /> {{ creating ? t('chat.group.creating') : t('amici.newChat.create') }}</button>
    </div></div>
  </div>
</template>

<script setup>
import { useNoBottomNav } from '../composables/useNoBottomNav.js'
import { toInitials } from '../utils/initials.js'
import PageHeader from '../components/PageHeader.vue'
  import UserAvatar from '../components/UserAvatar.vue'
  import { Check } from 'lucide-vue-next'
  import '../assets/weather-simple.css'
  import '../assets/fishing-simple.css'
  import '../assets/amici-simple.css'
  import { ref, onMounted, nextTick } from 'vue'
  import { showError, focusFirstInvalid } from '../utils/formValidation.js'
  import { useRouter } from 'vue-router'
  import { useI18n } from 'vue-i18n'
  import { useChatStore } from '../stores/chat.js'
  import { useFriendStore } from '../stores/friends.js'

  const { t } = useI18n()
  const router = useRouter()
  const chatStore = useChatStore()
  const friendStore = useFriendStore()

  const name = ref('')
  const selectedIds = ref([])
  const creating = ref(false)
  const error = ref('')
  const membersError = ref('')

  function initials(u) {
    const n = u?.displayName || u?.email || '?'
return toInitials(n)
  }

  function toggle(id) {
    selectedIds.value = selectedIds.value.includes(id) ? selectedIds.value.filter(x => x !== id) : [...selectedIds.value, id]
  }

  async function submit() {
    error.value = ''
    membersError.value = ''
    const nameEl = document.getElementById('group-name')
    if (!name.value.trim()) { showError(nameEl, t('chat.group.nameRequired')); focusFirstInvalid(nameEl.closest('form')); return }
    if (selectedIds.value.length < 2) {
      membersError.value = t('chat.group.minMembers')
      nextTick(() => document.querySelector('.members-head')?.scrollIntoView({ block: 'center', behavior: 'smooth' }))
      return
    }

    creating.value = true
    const result = await chatStore.createGroup({ name: name.value.trim(), participantIds: selectedIds.value })
    creating.value = false

    if (result?._id) router.push(`/chat/group/${result._id}`)
    else error.value = chatStore.error || t('common.error')
  }

  onMounted(() => {
    friendStore.fetchFriends()
  })

useNoBottomNav(() => true)
</script>
<style scoped>
  .sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
</style>
