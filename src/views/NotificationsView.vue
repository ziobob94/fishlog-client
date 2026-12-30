<template>
  <div class="notifs">
    <PageHeader :title="t('notifications.io.title')" :subtitle="store.unreadCount ? t('notifications.io.unread', store.unreadCount) : ''" back />

    <div class="io io-notifs">
      <div v-if="store.loading && !store.items.length" class="io-state"><div class="m-spinner"></div></div>

      <div v-else-if="!store.items.length" class="io-state">
        <Fishy expression="rest" :size="96" />
        <p>{{ t('notifications.empty') }}</p>
      </div>

      <template v-else>
        <template v-for="g in groups" :key="g.key">
          <h2 class="io-h">{{ t(`notifications.io.${g.key}`) }}</h2>
          <ul class="io-nlist" :class="{ new: g.key === 'new' }">
            <li v-for="n in g.items" :key="n._id">
              <div class="io-nrow">
                <component :is="n.actor?._id ? RouterLink : 'span'" :to="n.actor?._id ? `/users/${n.actor._id}` : undefined" class="io-avw" :aria-label="n.actor?._id ? t('notifications.openProfile', { name: name(n) }) : undefined" @click="onOpen(n)">
                  <span class="io-av" :style="n.actor?.avatar ? undefined : { background: toneFor(n.actor) }" aria-hidden="true"><img v-if="n.actor?.avatar" :src="n.actor.avatar" alt="" /><template v-else>{{ initials(n.actor) }}</template></span>
                  <span v-if="!n.read" class="io-dot" :aria-label="t('notifications.unread')" role="img"></span>
                </component>
                <component :is="isLinked(n) ? RouterLink : 'div'" :to="isLinked(n) ? linkFor(n) : undefined" class="io-nmain" @click="onOpen(n)">
                  <span class="io-ntx">
                    <b><template v-if="['post_comment', 'comment_reply'].includes(n.type) && n.data?.preview">{{ name(n) }} {{ t(`notifications.messages.${n.type}`) }}: «{{ n.data.preview }}»</template><template v-else>{{ name(n) }} {{ t(`notifications.messages.${n.type}`) }}</template></b>
                    <span>{{ timeAgo(n.createdAt) }}</span>
                  </span>
                  <ChevronRight v-if="isLinked(n)" class="io-chev" :size="22" aria-hidden="true" />
                </component>
              </div>
              <div v-if="n.type === 'friend_request' && n.data?.requestId && !done[n._id]" class="io-nact io-two keep">
                <button type="button" class="io-btn sm pri" @click="respond(n, true)">{{ t('friends.actions.accept') }}</button>
                <button type="button" class="io-btn sm" @click="respond(n, false)">{{ t('notifications.io.noThanks') }}</button>
              </div>
              <p v-else-if="done[n._id]" class="io-nact io-mu">{{ t(`notifications.${done[n._id]}`) }}</p>
            </li>
          </ul>
        </template>

        <div class="io-two keep">
          <button type="button" class="io-btn" :disabled="!store.unreadCount" @click="store.markAllRead()"><Check :size="22" aria-hidden="true" /> {{ t('notifications.io.allRead') }}</button>
          <button type="button" class="io-btn dg" @click="deleteAll"><Trash2 :size="22" aria-hidden="true" /> {{ t('notifications.io.deleteAll') }}</button>
        </div>
        <p class="io-mu" style="text-align:center">{{ t('notifications.io.deleteOne') }}</p>
      </template>

      <RouterLink :to="{ path: '/profile', query: { section: 'notifications' } }" class="io-link">{{ t('notifications.io.choose') }}</RouterLink>
    </div>
  </div>
</template>

<script setup>
import { firstLetter } from '../utils/initials.js'
import { confirmDialog } from '../composables/useConfirm.js'
import { Check, Trash2 } from 'lucide-vue-next'
import '../assets/io-simple.css'
import PageHeader from '../components/PageHeader.vue'
import { computed, onMounted, reactive } from 'vue'
import { RouterLink } from 'vue-router'
import { ChevronRight } from 'lucide-vue-next'
import { useI18n } from 'vue-i18n'
import Fishy from '../components/Fishy.vue'
import { useNotificationStore } from '../stores/notifications.js'
import { useFriendStore } from '../stores/friends.js'

const { t, locale } = useI18n()
const store = useNotificationStore()
const friends = useFriendStore()
const done = reactive({})

onMounted(() => store.fetchNotifications())

const AVATAR_TONES = ['#c8431b', '#0f6b72', '#7a4a2a', '#2a7135', '#8a5a00', '#6b3f8a']
const toneFor = a => AVATAR_TONES[[...(a?._id || a?.displayName || '?')].reduce((h, c) => h + c.charCodeAt(0), 0) % AVATAR_TONES.length]

async function deleteAll() {
  if (!(await confirmDialog(t('notifications.io.deleteAllAsk'), { confirmLabel: t('notifications.io.deleteAll') }))) return
  await store.removeAll()
}

const groups = computed(() => {
  const fresh = store.items.filter(n => !n.read)
  const old = store.items.filter(n => n.read)
  return [{ key: 'new', items: fresh }, { key: 'earlier', items: old }].filter(g => g.items.length)
})

const name = n => n.actor?.displayName || n.actor?.email || ''
const initials = a => firstLetter(a?.displayName || a?.email)

function linkFor(n) {
  if (n.type === 'chat_message') {
    return n.data?.conversationType === 'group' ? `/chat/group/${n.data.conversationId}` : `/chat/${n.actor?._id || ''}`
  }
  if (['post_like', 'post_comment', 'comment_like', 'comment_reply', 'comment_reaction'].includes(n.type)) {
    // Dettaglio del post (con i commenti); le notifiche senza postId ricadono sulla bacheca.
    // Se il post è stato eliminato la pagina di dettaglio mostra "non disponibile".
    return n.data?.postId ? `/post/${n.data.postId}` : '/feed'
  }
  return n.actor?._id ? `/users/${n.actor._id}` : '/friends'
}
// Richiesta di amicizia: i pulsanti decidono, la riga non è un link
const isLinked = n => n.type !== 'friend_request'

function onOpen(n) { if (!n.read) store.markRead(n._id) }

async function respond(n, accept) {
  try {
    if (accept) await friends.acceptRequest(n.data.requestId)
    else await friends.declineRequest(n.data.requestId)
    done[n._id] = accept ? 'accepted' : 'declined'
    // Il server elimina la notifica gestita: riallinea solo il badge.
    n.read = true
    store.fetchUnreadCount()
  } catch { /* resta con i pulsanti: l'utente può riprovare */ }
}

function timeAgo(date) {
  const diff = (Date.now() - new Date(date).getTime()) / 1000
  const rtf = new Intl.RelativeTimeFormat(locale.value, { numeric: 'auto' })
  if (diff < 3600) return rtf.format(-Math.max(1, Math.round(diff / 60)), 'minute')
  if (diff < 86400) return rtf.format(-Math.round(diff / 3600), 'hour')
  return rtf.format(-Math.round(diff / 86400), 'day')
}
</script>
