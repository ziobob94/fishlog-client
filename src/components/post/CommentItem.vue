<template>
  <div class="cm" :class="{ 'is-reply': isReply }">
    <RouterLink v-if="c.user?._id" :to="`/users/${c.user._id}`" class="cm-av" :aria-label="c.user?.displayName || c.user?.email"><UserAvatar :user="c.user" :size="isReply ? 48 : 56" plain /></RouterLink>
    <UserAvatar v-else :user="c.user" :size="isReply ? 48 : 56" plain class="cm-av" />
    <div class="cm-main">
      <div class="cm-bubble">
        <b class="cm-name">{{ c.user?.displayName || c.user?.email }}</b>
        <span>
          <RouterLink v-if="c.replyTo?._id && isReply" :to="`/users/${c.replyTo._id}`" class="comment-mention">@{{ c.replyTo.displayName }}</RouterLink>
          <LinkifiedText :text="c.message" />
        </span>
      </div>
      <div class="cm-meta">
        <span class="am-time">{{ formatDate(c.createdAt) }}</span>
      </div>
      <div class="cm-acts">
        <button type="button" class="cm-act" :aria-pressed="isLiked" @click="$emit('like', c)">{{ isLiked ? t('amici.comment.liked') : t('amici.comment.like') }}<template v-if="c.likes?.length"> · {{ c.likes.length }}</template></button>
        <button type="button" class="cm-act" :aria-expanded="pickerOpen" @click="pickerOpen = !pickerOpen">{{ t('amici.comment.react') }}</button>
        <button type="button" class="cm-act" @click="$emit('reply', c)">{{ t('posts.comments.reply') }}</button>
        <button v-if="canDelete" type="button" class="cm-act cm-del" @click="$emit('delete', c)">{{ t('amici.comment.delete') }}</button>
      </div>
      <div v-if="reactionSummary.length" class="cm-chips">
        <button v-for="r in reactionSummary" :key="r.emoji" type="button" class="cm-chip" :class="{ mine: r.mine }" :aria-pressed="r.mine" :aria-label="t('posts.comments.reactWith', { emoji: r.emoji })" @click="$emit('react', c, r.emoji)">{{ r.emoji }} {{ r.count }}</button>
      </div>
      <div v-if="pickerOpen" class="cm-picker" role="group" :aria-label="t('posts.comments.react')">
        <button v-for="r in REACTS" :key="r.e" type="button" @click="pick(r.e)"><span aria-hidden="true">{{ r.e }}</span><b>{{ t(`amici.comment.${r.k}`) }}</b></button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { RouterLink } from 'vue-router'
import LinkifiedText from './LinkifiedText.vue'
import { useAuthStore } from '../../stores/auth.js'
import UserAvatar from '../UserAvatar.vue'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'
import '../../assets/amici-simple.css'

const REACTS = [{ e: '👍', k: 'bravo' }, { e: '❤️', k: 'nice' }, { e: '😂', k: 'laugh' }, { e: '😮', k: 'oh' }, { e: '🎣', k: 'bite' }]
const props = defineProps({
  c: { type: Object, required: true },
  isReply: Boolean,
  canDelete: Boolean,
  formatDate: { type: Function, required: true }
})
const emit = defineEmits(['reply', 'like', 'react', 'delete'])
const { t } = useI18n()
const auth = useAuthStore()
const pickerOpen = ref(false)

const me = computed(() => String(auth.user?._id || auth.user?.id || ''))
const isLiked = computed(() => (props.c.likes || []).some(id => String(id) === me.value))
const reactionSummary = computed(() => {
  const map = new Map()
  for (const r of props.c.reactions || []) {
    const e = map.get(r.emoji) || { emoji: r.emoji, count: 0, mine: false }
    e.count++
    if (String(r.user) === me.value) e.mine = true
    map.set(r.emoji, e)
  }
  return [...map.values()]
})
function pick(e) { pickerOpen.value = false; emit('react', props.c, e) }
</script>
<style scoped>
.cm { display: flex; align-items: flex-start; gap: 10px; min-width: 0; }
.cm.is-reply { margin-left: 40px; }
.cm-av { margin-top: 2px; flex: none; display: block; }
.cm-main { flex: 1; min-width: 0; display: grid; gap: 2px; }
.cm-bubble { display: grid; gap: 2px; padding: 12px 16px; border-radius: 22px; background: var(--sf); border: 2px solid var(--bd); font-size: 1.06rem; line-height: 1.35; overflow-wrap: break-word; }
.cm-name { font-weight: 800; color: var(--fg); text-decoration: none; }
.comment-mention { font-weight: 800; color: var(--ac); text-decoration: none; margin-right: 4px; }
.cm-meta { padding-left: 6px; }
.cm-acts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 4px 8px; }
:root[data-text='xlarge'] .cm-acts { grid-template-columns: 1fr; }
.cm-act { min-height: 48px; padding: 0 10px; text-align: left; border: 0; background: none; color: var(--fg2); font: inherit; font-weight: 800; cursor: pointer; }
.cm-act[aria-pressed='true'] { color: var(--pb); }
.cm-del { color: var(--dg); }
.cm-act:focus-visible, .cm-chip:focus-visible, .cm-picker button:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 2px; border-radius: 10px; }
.cm-chips { display: flex; flex-wrap: wrap; gap: 8px; }
.cm-chip { min-height: 48px; padding: 0 14px; border-radius: 999px; border: 2px solid var(--bd2); background: var(--sf); color: var(--fg); font: inherit; font-weight: 800; cursor: pointer; }
.cm-chip.mine { border-color: var(--pb); }
.cm-picker { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 6px; padding: 10px; border-radius: 22px; background: var(--sf); border: 2px solid var(--bd); }
.cm-picker button { display: flex; flex-direction: column; align-items: center; gap: 4px; min-height: 72px; padding: 6px 0; border: 0; background: none; color: var(--fg); font: inherit; cursor: pointer; }
.cm-picker button span { font-size: 1.7rem; line-height: 1; width: 52px; height: 52px; border-radius: 50%; background: var(--b-casa); display: flex; align-items: center; justify-content: center; }
.cm-picker button b { font-size: max(15px, .95rem); font-weight: 800; overflow-wrap: break-word; max-width: 100%; }
:root[data-text='large'] .cm-picker, :root[data-text='xlarge'] .cm-picker { grid-template-columns: repeat(2, minmax(0, 1fr)); }
</style>
