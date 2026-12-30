<template>
  <article class="am-post">
    <div class="am-post-head">
      <UserAvatar :user="post.author" :size="52" :label="post.author?.displayName" />
      <div class="am-post-who">
        <component :is="post.author?._id ? RouterLink : 'span'" :to="post.author?._id ? authorTo : undefined" class="am-name">{{ post.author?.displayName || post.author?.email }}</component>
        <small>{{ subtitle }}</small>
      </div>
      <button type="button" class="am-more" :aria-label="`${t('amici.post.more')}: ${post.author?.displayName || ''}`" @click="sheetOpen = true">{{ t('amici.post.more') }}</button>
    </div>
    <div v-if="post.type === 'event' || post.visibility !== 'public'" class="am-post-tags">
      <span v-if="post.type === 'event'" class="am-badge am-badge-sea">{{ t('amici.post.togetherBadge') }}</span>
      <span v-if="post.visibility === 'group'" class="am-badge">{{ groupNames || t('posts.visibility.group') }}</span>
      <span v-else-if="post.visibility === 'private'" class="am-badge">{{ t('amici.post.onlyMe') }}</span>
    </div>

    <div v-if="post.media?.length" class="am-post-media">
      <div ref="mediaEl" class="am-media-scroll" @scroll.passive="onMediaScroll">
        <div v-for="(m, i) in post.media" :key="m._id">
          <video v-if="isVideo(m)" :src="m.url" controls playsinline preload="metadata"></video>
          <img v-else :src="m.url" :alt="t('amici.post.photo', { n: i + 1 })" loading="lazy" decoding="async" @click="lightboxItem = m" />
          <span v-if="i === 0 && featuredCatch" class="am-catch">{{ featuredCatch.species }}{{ featuredCatch.lengthCm ? `, ${featuredCatch.lengthCm} cm` : '' }}</span>
        </div>
      </div>
      <span v-if="post.media.length > 1" class="am-media-count">{{ mediaIndex + 1 }} / {{ post.media.length }}</span>
    </div>

    <div class="am-post-text">
      <h3 v-if="post.title"><LinkifiedText :text="post.title" /></h3>
      <p><LinkifiedText :text="post.body" /></p>
    </div>
    <div v-if="post.type === 'event'" class="am-post-info">
      <span v-if="post.event?.date"><Calendar :size="18" aria-hidden="true" /> {{ eventWhen }}</span>
      <span v-if="post.event?.location?.name"><MapPin :size="18" aria-hidden="true" /> {{ post.event.location.name }}</span>
      <span><b>{{ post.event?.status === 'open' ? t('amici.event.open') : t('amici.event.closed') }}</b></span>
    </div>

    <!-- Giornata collegata -->
    <RouterLink v-if="post.session" :to="`/session/${post.session._id}`" class="am-linked">
      <span class="sx-o sx-o-sea" aria-hidden="true"><Calendar :size="22" /></span>
      <span class="sx-rt">
        <b>{{ t('amici.post.openDay') }}</b>
        <span>{{ post.session.title || post.session.location?.name || t('session.untitled') }}, {{ formatShort(post.session.date) }}</span>
      </span>
      <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
    </RouterLink>

    <div class="am-acts">
      <button type="button" class="am-act" :aria-pressed="!!isLiked" @click="$emit('like', post)"><Heart :size="22" aria-hidden="true" /> {{ t('amici.post.hearts', { n: likeCount }, likeCount) }}</button>
      <RouterLink :to="`/post/${post._id}`" class="am-act"><MessageCircle :size="22" aria-hidden="true" /> {{ post.type === 'event' ? t('amici.post.whoComes') : t('amici.post.replies', { n: replyCount }, replyCount) }}</RouterLink>
      <button type="button" class="am-act am-keep" :aria-pressed="!!post.saved" @click="$emit('save', post)"><Bookmark :size="22" aria-hidden="true" /> {{ post.saved ? t('amici.post.kept') : t('amici.post.keep') }}</button>
      <button type="button" class="am-act" @click="share"><Share2 :size="22" aria-hidden="true" /> {{ t('amici.post.send') }}</button>
    </div>

    <!-- Che cosa vuoi fare? (F14) -->
    <BottomSheet v-model="sheetOpen" :label="t('amici.post.whatToDo')">
      <div class="am-sheet">
        <h2>{{ t('amici.post.whatToDo') }}</h2>
        <button type="button" class="sx-btn" @click="keepIt"><Bookmark :size="20" aria-hidden="true" /> {{ post.saved ? t('amici.post.keepNot') : t('amici.post.keepLater') }}</button>
        <button type="button" class="sx-btn" @click="shareIt"><Share2 :size="20" aria-hidden="true" /> {{ t('amici.post.sendToSomeone') }}</button>
        <button v-if="isAuthor && post.type === 'event' && post.event?.status === 'open'" type="button" class="sx-btn" @click="closeIt"><Lock :size="20" aria-hidden="true" /> {{ t('amici.post.closeEvent') }}</button>
        <button v-if="isAuthor" type="button" class="sx-btn am-btn-dg" @click="deleteIt"><Trash2 :size="20" aria-hidden="true" /> {{ t('amici.post.deleteIt') }}</button>
        <button type="button" class="sx-btn sx-btn-main" @click="sheetOpen = false"><ChevronLeft :size="22" aria-hidden="true" /> {{ t('amici.chat.goBack') }}</button>
      </div>
    </BottomSheet>

    <Teleport to="body">
      <div v-if="lightboxItem" class="am-lb" role="dialog" aria-modal="true" :aria-label="t('amici.post.photo', { n: 1 })" @click.self="lightboxItem = null" @keydown.esc="lightboxItem = null">
        <button type="button" class="am-pill" @click="lightboxItem = null"><X :size="20" aria-hidden="true" /> {{ t('common.close') }}</button>
        <img alt="" :src="lightboxItem.url" />
      </div>
    </Teleport>
  </article>
</template>

<script setup>
import { ref, computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { MapPin, Calendar, Heart, MessageCircle, Bookmark, Share2, ChevronRight, ChevronLeft, Lock, Trash2, X } from 'lucide-vue-next'
import UserAvatar from '../UserAvatar.vue'
import BottomSheet from '../motion/BottomSheet.vue'
import LinkifiedText from './LinkifiedText.vue'
import { useAuthStore } from '../../stores/auth.js'
import { useToast } from '../../composables/useToast.js'
import { confirmDialog } from '../../composables/useConfirm.js'
import { agoParts, clockOf } from '../../utils/amici.js'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'
import '../../assets/amici-simple.css'

const props = defineProps({ post: { type: Object, required: true } })
const emit = defineEmits(['delete', 'close-event', 'like', 'save'])

const { t } = useI18n()
const auth = useAuthStore()
const { toast } = useToast()
const sheetOpen = ref(false)
const lightboxItem = ref(null)
const mediaEl = ref(null)
const mediaIndex = ref(0)

const authorTo = computed(() => String(props.post.author?._id) === String(auth.user?._id || auth.user?.id) ? '/board' : `/users/${props.post.author._id}`)
const isVideo = m => (m.mimetype || '').startsWith('video/')
function onMediaScroll() {
  const el = mediaEl.value
  if (el && el.clientWidth) mediaIndex.value = Math.round(el.scrollLeft / el.clientWidth)
}

const place = computed(() => props.post.session?.location?.name || props.post.event?.location?.name || '')
function ago(d) {
  const a = agoParts(d)
  if (!a) return ''
  if (a.key === 'date') return new Date(d).toLocaleDateString('it-IT', { day: 'numeric', month: 'long' })
  return t(`amici.ago.${a.key}`, { n: a.n }, a.n)
}
const subtitle = computed(() => [ago(props.post.createdAt), place.value].filter(Boolean).join(', '))
const eventWhen = computed(() => {
  const d = props.post.event?.date
  if (!d) return ''
  return `${new Date(d).toLocaleDateString('it-IT', { weekday: 'short', day: 'numeric', month: 'short' })}, ${clockOf(d)}`
})
function formatShort(d) { return d ? new Date(d).toLocaleDateString('it-IT', { day: 'numeric', month: 'long' }) : '' }

const isAuthor = computed(() => props.post.author?._id === auth.user?._id || auth.user?.role === 'admin')
const isLiked = computed(() => props.post.likes?.some(id => id === auth.user?._id))
const likeCount = computed(() => props.post.likes?.length || 0)
const replyCount = computed(() => props.post.comments?.length || 0)
const groupNames = computed(() => props.post.allowedGroups?.map(g => g.name).join(', '))
const featuredCatch = computed(() => {
  const id = props.post.featuredCatch
  return id ? props.post.session?.catches?.find(c => c._id === id) || null : null
})

async function share() {
  const text = props.post.body || ''
  try {
    if (navigator.share) await navigator.share({ text, url: `${window.location.origin}/post/${props.post._id}` })
    else { await navigator.clipboard.writeText(text); toast(t('amici.post.copied'), { type: 'success' }) }
  } catch { /* annullato da chi condivide */ }
}
function keepIt() { sheetOpen.value = false; emit('save', props.post) }
function shareIt() { sheetOpen.value = false; share() }
function closeIt() { sheetOpen.value = false; emit('close-event', props.post) }
async function deleteIt() {
  sheetOpen.value = false
  if (await confirmDialog(t('amici.post.deleteConfirm'))) emit('delete', props.post)
}
</script>
