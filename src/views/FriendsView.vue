<template>
  <div class="am">
    <PageHeader :title="t('amici.friends.title')" back tone="amici" />

    <!-- Cerca una persona (F9) -->
    <label class="am-search">
      <Search :size="22" aria-hidden="true" />
      <input v-model="query" type="text" class="fs-inp" :aria-label="t('friends.search.label')" :placeholder="t('amici.friends.searchPlaceholder')" autocomplete="off" @input="onSearch" />
    </label>
    <ul v-if="query.trim().length >= 2" class="am-people" :aria-label="t('friends.search.label')">
      <AmPerson v-for="u in userStore.results" :key="u._id" :user="u" :sub="u.displayName && u.email ? u.email : ''" :to="`/users/${u._id}`">
        <button v-if="!statusFor(u._id)" type="button" class="am-pill" :disabled="requestStatus[u._id] === 'sending'" @click="sendRequest(u)">{{ t('amici.friends.addThem') }}</button>
        <span v-else class="am-badge am-badge-sea">{{ t(`friends.status.${statusFor(u._id)}`) }}</span>
      </AmPerson>
      <li v-if="!userStore.loading && !userStore.results.length" class="sx-p" style="padding:16px">{{ t('friends.search.noResults') }}</li>
    </ul>

    <!-- Richieste ricevute -->
    <section v-for="r in friendStore.received" :key="r._id" class="am-ask" :aria-label="t('friends.received.title')">
      <RouterLink :to="`/users/${r.requester._id}`" class="am-ask-top am-person-main">
        <UserAvatar :user="r.requester" :size="56" plain />
        <span class="am-pt"><b>{{ r.requester.displayName || r.requester.email }}</b><small>{{ t('amici.friends.wantsToBe') }}</small></span>
      </RouterLink>
      <div class="am-ask-btns">
        <button type="button" class="sx-btn am-btn-yes" @click="accept(r)"><Check :size="22" aria-hidden="true" /> {{ t('friends.actions.accept') }}</button>
        <button type="button" class="sx-btn" @click="decline(r)">{{ t('amici.friends.noThanks') }}</button>
      </div>
    </section>

    <!-- Richieste inviate -->
    <template v-if="friendStore.sent.length">
      <h2 class="am-h">{{ t('amici.friends.sentTitle') }}</h2>
      <ul class="am-people">
        <AmPerson v-for="r in friendStore.sent" :key="r._id" :user="r.recipient" :sub="t('amici.friends.waiting')" :to="`/users/${r.recipient._id}`">
          <button type="button" class="am-pill" @click="cancel(r)">{{ t('amici.friends.cancelAsk') }}</button>
        </AmPerson>
      </ul>
    </template>

    <!-- Lista amici -->
    <h2 class="am-h">{{ t('amici.friends.count', { n: friendStore.friends.length }, friendStore.friends.length) }}</h2>
    <div v-if="friendStore.loading" class="state-center"><div class="m-spinner"></div></div>
    <p v-else-if="!friendStore.friends.length" class="sx-card sx-p"><Users :size="32" aria-hidden="true" /> {{ t('friends.list.empty') }}</p>
    <ul v-else class="am-people">
      <AmPerson v-for="f in friendStore.friends" :key="f._id" :user="f" :sub="f.location?.name || (f.displayName && f.email ? f.email : '')" :to="`/users/${f._id}`">
        <RouterLink :to="`/chat/${f._id}`" class="am-pill am-pill-sea" :aria-label="`${t('friends.actions.message')}: ${f.displayName || f.email}`"><MessageSquare :size="20" aria-hidden="true" /> {{ t('amici.friends.write') }}</RouterLink>
      </AmPerson>
    </ul>
  </div>
</template>

<script setup>
import { confirmDialog } from '../composables/useConfirm.js'
import { toInitials } from '../utils/initials.js'
import PageHeader from '../components/PageHeader.vue'
import AmPerson from '../components/amici/AmPerson.vue'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/amici-simple.css'
import { ref, reactive, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import UserAvatar from '../components/UserAvatar.vue'
import { useI18n } from 'vue-i18n'
import { Users, Search, MessageSquare, Check } from 'lucide-vue-next'
import { useFriendStore } from '../stores/friends.js'
import { useUserStore } from '../stores/users.js'
import { useDebouncedFn } from '../composables/useDebouncedFn.js'
import { useToast } from '../composables/useToast.js'

const { t } = useI18n()
const friendStore = useFriendStore()
const userStore   = useUserStore()
const { toast }   = useToast()

const query = ref('')
// stato locale per riga di ricerca: 'sending' mentre parte la richiesta,
// altrimenti lo stato effettivo (sent/received/friends) una volta noto
const requestStatus = reactive({})

onMounted(() => {
  friendStore.fetchFriends()
  friendStore.fetchRequests()
})

function initials(u) {
  const name = u.displayName || u.email || '?'
return toInitials(name)
}

function statusFor(userId) {
  if (requestStatus[userId] && requestStatus[userId] !== 'sending') return requestStatus[userId]
  if (friendStore.friends.some(f => f._id === userId)) return 'friends'
  if (friendStore.sent.some(r => r.recipient._id === userId)) return 'sent'
  if (friendStore.received.some(r => r.requester._id === userId)) return 'received'
  return requestStatus[userId] === 'sending' ? 'sending' : null
}

const runSearch = useDebouncedFn(async (q) => { await userStore.searchUsers(q) }, 350)

function onSearch() {
  const q = query.value.trim()
  if (q.length < 2) { userStore.results = []; return }
  runSearch(q)
}

async function sendRequest(u) {
  requestStatus[u._id] = 'sending'
  const ok = await friendStore.sendRequest(u._id)
  if (ok) {
    requestStatus[u._id] = 'sent'
    await friendStore.fetchRequests()
  } else {
    delete requestStatus[u._id]
    toast(friendStore.error, { type: 'danger' })
  }
}

async function accept(r) {
  await friendStore.acceptRequest(r._id)
  toast(t('friends.toasts.accepted'), { type: 'success' })
}

async function decline(r) {
  await friendStore.declineRequest(r._id)
}

async function cancel(r) {
  await friendStore.declineRequest(r._id)
}

async function removeFriend(f) {
  if (!(await confirmDialog(t('friends.actions.confirmRemove', { name: f.displayName || f.email })))) return
  await friendStore.removeFriend(f._id)
}
</script>

<style scoped>
.am-btn-yes { background: var(--pb); border-color: transparent; color: var(--onp); box-shadow: 0 4px 0 rgb(0 0 0 / .18); }
</style>
