<template>
  <div class="am am-bar">
    <PageHeader :title="isEvent ? (post?.title || t('amici.event.title')) : t('amici.detail.title')" :subtitle="headSub" back tone="amici" />
    <div v-if="store.loading && !post" class="state-center"><div class="m-spinner"></div></div>
    <div v-else-if="!post" class="state-center" role="alert"><h3>{{ t('posts.detail.notFound') }}</h3></div>

    <!-- Chi viene (F15) -->
    <template v-else-if="isEvent">
      <div class="am-org">
        <UserAvatar :user="post.author" :size="56" />
        <span class="am-pt"><b>{{ t('amici.event.organizer', { name: post.author?.displayName || post.author?.email }) }}</b><small>{{ open ? t('amici.event.open') : t('amici.event.closed') }}</small></span>
      </div>
      <p v-if="post.event?.location?.name" class="am-lead"><b><MapPin :size="20" aria-hidden="true" style="vertical-align:-4px" /> {{ post.event.location.name }}</b></p>
      <MapDisplay v-if="hasMap && post.event?.location?.lat != null" class="am-map" :lat="Number(post.event.location.lat)" :lng="Number(post.event.location.lng)" />
      <p class="am-lead" style="white-space:pre-wrap"><LinkifiedText :text="post.body" /></p>

      <template v-if="open">
        <h2 class="am-h">{{ t('amici.event.youComing') }}</h2>
        <div class="am-seg3" role="group" :aria-label="t('amici.event.youComing')">
          <button type="button" :aria-pressed="myAtt?.status === 'going'" @click="attend('going')">{{ t('amici.event.going') }}</button>
          <button type="button" :aria-pressed="myAtt?.status === 'maybe'" @click="attend('maybe')">{{ t('amici.event.maybe') }}</button>
          <button type="button" :aria-pressed="myAtt?.status === 'not_going'" @click="attend('not_going')">{{ t('amici.event.no') }}</button>
        </div>
        <div v-if="myAtt && myAtt.status !== 'not_going'" class="am-stepper" role="group" :aria-label="t('amici.event.howMany')">
          <b>{{ t('amici.event.howMany') }}</b>
          <div class="fs-mrow">
            <button type="button" class="fs-pm" :aria-label="t('amici.search.less')" :disabled="guests <= 0" @click="setGuests(-1)"><Minus :size="30" aria-hidden="true" /></button>
            <span class="fs-val"><b class="num-big" style="font-size:46px;line-height:1">{{ guests }}</b><span>{{ t('amici.event.guestWord', { n: guests }, guests) }}</span></span>
            <button type="button" class="fs-pm" :aria-label="t('amici.search.more')" @click="setGuests(1)"><Plus :size="30" aria-hidden="true" /></button>
          </div>
        </div>
      </template>

      <div class="am-headrow"><h2 class="am-h" style="margin:0">{{ t('amici.event.whoComes') }}</h2><b>{{ totalsText }}</b></div>
      <p v-if="!attendees.length" class="sx-card sx-p">{{ t('amici.event.nobody') }}</p>
      <ul v-else class="am-people">
        <AmPerson v-for="a in attendees" :key="a._id" :user="a.user" :sub="attSub(a)" :to="a.user?._id ? `/users/${a.user._id}` : null" chevron />
      </ul>

      <h2 class="am-h">{{ t('amici.event.answers') }}</h2>
      <p v-if="!post.responses?.length" class="sx-note">{{ t('amici.event.noAnswers') }}</p>
      <div v-for="r in post.responses" :key="r._id" class="am-resp"><b>{{ r.user?.displayName || r.user?.email }}</b><p>{{ r.message }}</p></div>

      <template v-if="isAuthor">
        <button v-if="open" type="button" class="sx-btn" @click="store.setEventStatus(post._id, 'closed')"><Lock :size="20" aria-hidden="true" /> {{ t('amici.post.closeEvent') }}</button>
        <button type="button" class="sx-btn am-btn-dg" @click="onDelete(post)"><Trash2 :size="20" aria-hidden="true" /> {{ t('amici.post.deleteIt') }}</button>
      </template>

      <div v-if="open" class="fs-bar"><div class="fs-bar-in">
        <form class="am-compose-row" @submit.prevent="sendResponse">
          <input v-model="responseText" type="text" class="fs-inp" :aria-label="t('amici.event.writeHere')" :placeholder="t('amici.event.writeHere')" />
          <button type="submit" class="sx-btn" :disabled="!responseText.trim()"><SendHorizontal :size="20" aria-hidden="true" /> {{ t('amici.chat.send') }}</button>
        </form>
      </div></div>
    </template>

    <!-- Le risposte (F4) -->
    <template v-else>
      <div class="am-mini">
        <button v-if="post.media?.[0] && !isVideo(post.media[0])" type="button" class="am-mini-pic" :aria-label="t('amici.detail.bigPhoto')" @click="photo = post.media[0]">
          <img :src="post.media[0].url" alt="" />
        </button>
        <span v-else class="am-mini-pic" aria-hidden="true"></span>
        <p><LinkifiedText :text="post.body" /></p>
      </div>
      <div class="am-mini-acts">
        <button type="button" class="am-pill" :aria-pressed="!!liked" @click="store.toggleLike(post._id, auth.user?._id)"><Heart :size="20" aria-hidden="true" :fill="liked ? 'currentColor' : 'none'" /> {{ t('amici.post.hearts', { n: post.likes?.length || 0 }, post.likes?.length || 0) }}</button>
        <button type="button" class="am-pill" :aria-pressed="!!post.saved" @click="store.toggleSave(post._id)"><Bookmark :size="20" aria-hidden="true" :fill="post.saved ? 'currentColor' : 'none'" /> {{ post.saved ? t('amici.post.kept') : t('amici.post.keep') }}</button>
        <button v-if="isAuthor" type="button" class="am-pill am-pill-dg" @click="onDelete(post)"><Trash2 :size="20" aria-hidden="true" /> {{ t('amici.post.deleteIt') }}</button>
      </div>

      <p v-if="!threads.length" class="sx-note">{{ t('amici.detail.noReplies') }}</p>
      <div class="am-thread">
        <template v-for="th in threads" :key="th.root._id">
          <CommentItem :c="th.root" :can-delete="canDelete(th.root)" :format-date="ago" @reply="startReply" @like="likeComment" @react="reactComment" @delete="c => store.deleteComment(post._id, c._id)" />
          <CommentItem v-for="r in th.replies" :key="r._id" :c="r" is-reply :can-delete="canDelete(r)" :format-date="ago" @reply="startReply" @like="likeComment" @react="reactComment" @delete="c => store.deleteComment(post._id, c._id)" />
        </template>
      </div>

      <div class="fs-bar"><div class="fs-bar-in">
        <div v-if="replyTarget" class="am-reply-to">{{ t('posts.comments.replyingTo', { name: replyTarget.user?.displayName || '' }) }} <button type="button" @click="replyTarget = null">{{ t('amici.chat.leave') }}</button></div>
        <form class="am-compose-row" @submit.prevent="sendComment">
          <input ref="commentInput" v-model="commentText" type="text" class="fs-inp" :aria-label="t('amici.detail.write')" :placeholder="t('amici.detail.write')" />
          <button type="submit" class="sx-btn" :disabled="!commentText.trim()"><SendHorizontal :size="20" aria-hidden="true" /> {{ t('amici.chat.send') }}</button>
        </form>
      </div></div>
    </template>

    <Teleport to="body">
      <div v-if="photo" class="am-lb" role="dialog" aria-modal="true" :aria-label="t('amici.detail.bigPhoto')" @click.self="photo = null" @keydown.esc="photo = null">
        <button type="button" class="am-pill" @click="photo = null"><X :size="20" aria-hidden="true" /> {{ t('common.close') }}</button>
        <img alt="" :src="photo.url" />
      </div>
    </Teleport>
  </div>
</template>

<script setup>
import { useNoBottomNav } from '../composables/useNoBottomNav.js'
import { computed, ref, onMounted, nextTick } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { MapPin, Minus, Plus, Lock, Trash2, SendHorizontal, Heart, Bookmark, X } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import UserAvatar from '../components/UserAvatar.vue'
import AmPerson from '../components/amici/AmPerson.vue'
import CommentItem from '../components/post/CommentItem.vue'
import LinkifiedText from '../components/post/LinkifiedText.vue'
import MapDisplay from '../components/MapDisplay.vue'
import { usePostStore } from '../stores/posts.js'
import { useAuthStore } from '../stores/auth.js'
import { confirmDialog } from '../composables/useConfirm.js'
import { agoParts, longDayOf, clockOf, goingTotals } from '../utils/amici.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/amici-simple.css'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const store = usePostStore()
const auth = useAuthStore()
const post = computed(() => (store.current?._id === route.params.id ? store.current : null))
const isEvent = computed(() => post.value?.type === 'event')
const open = computed(() => post.value?.event?.status === 'open')
const me = computed(() => String(auth.user?._id || auth.user?.id || ''))
const isAuthor = computed(() => String(post.value?.author?._id) === me.value || auth.user?.role === 'admin')
const liked = computed(() => post.value?.likes?.some(id => String(id) === me.value))
const hasMap = !!import.meta.env.VITE_GOOGLE_MAPS_KEY
const photo = ref(null)
const isVideo = m => (m.mimetype || '').startsWith('video/')
const headSub = computed(() => {
  if (!post.value) return ''
  if (isEvent.value) return post.value.event?.date ? `${longDayOf(post.value.event.date)}, ${t('amici.event.at', { time: clockOf(post.value.event.date) })}` : ''
  return t('amici.detail.toStory', { name: post.value.author?.displayName || post.value.author?.email || '' })
})

function ago(d) {
  const a = agoParts(d)
  if (!a) return ''
  if (a.key === 'date') return new Date(d).toLocaleDateString('it-IT', { day: 'numeric', month: 'long' })
  return t(`amici.ago.${a.key}`, { n: a.n }, a.n)
}

// Risposte: radici in ordine, risposte raggruppate sotto la radice
const threads = computed(() => {
  const all = post.value?.comments || []
  return all.filter(c => !c.parent).map(root => ({ root, replies: all.filter(c => String(c.parent) === String(root._id)) }))
})
const canDelete = c => String(c.user?._id) === me.value || isAuthor.value
const replyTarget = ref(null)
const commentText = ref('')
const commentInput = ref(null)
function startReply(c) { replyTarget.value = c; nextTick(() => commentInput.value?.focus()) }
async function sendComment() {
  const text = commentText.value.trim()
  if (!text) return
  await store.addComment(post.value._id, text, replyTarget.value?._id)
  commentText.value = ''; replyTarget.value = null
}
async function likeComment(c) { try { c.likes = (await store.toggleCommentLike(post.value._id, c._id)).likes } catch { /* ritenta al prossimo tocco */ } }
async function reactComment(c, emoji) { try { c.reactions = (await store.reactToComment(post.value._id, c._id, emoji)).reactions } catch { /* ritenta */ } }

// Chi viene
const attendees = computed(() => post.value?.event?.attendees || [])
const myAtt = computed(() => attendees.value.find(a => String(a.user?._id) === me.value))
const totals = computed(() => goingTotals(attendees.value))
const totalsText = computed(() => totals.value.guests ? t('amici.event.totalsGuests', { n: totals.value.going, g: totals.value.guests }) : t('amici.event.totals', { n: totals.value.going }, totals.value.going))
const guests = computed(() => Number(myAtt.value?.guests) || 0)
function attSub(a) {
  const base = t(`amici.event.st_${a.status}`)
  return a.guests ? `${base}, ${t('amici.event.withGuests', { n: a.guests }, a.guests)}` : base
}
const attend = status => store.setAttendance(post.value._id, status, status === 'not_going' ? 0 : guests.value)
const setGuests = d => store.setAttendance(post.value._id, myAtt.value.status, Math.max(0, guests.value + d))
const responseText = ref('')
async function sendResponse() {
  const text = responseText.value.trim()
  if (!text) return
  await store.respond(post.value._id, text)
  responseText.value = ''
}

onMounted(() => { store.current = null; store.fetchPost(route.params.id) })
async function onDelete(p) {
  if (!(await confirmDialog(t('amici.post.deleteConfirm')))) return
  await store.deletePost(p._id); router.back()
}

useNoBottomNav(() => !!post.value)
</script>
