<template>
  <component :is="to ? RouterLink : 'span'" :to="to || undefined" class="ua" :class="{ ring: hasStory, unseen: hasStory && unseen }"
    :style="{ '--ua-size': size + 'px' }" :aria-label="label">
    <span class="ua-img" :style="img ? null : { background: tone.bg, color: tone.fg }">
      <img v-if="img" :src="img" alt="" loading="lazy" />
      <template v-else>{{ avatarLetter(user) }}</template>
    </span>
  </component>
</template>

<script setup>
// Avatar unico con regola di tocco: con storia attiva apre la storia,
// altrimenti il profilo (il proprio → /board). La storia si ricava dalla fila
// storie già filtrata per il visualizzatore, quindi vale per ogni lista.
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '../stores/auth.js'
import { useStoryStore } from '../stores/stories.js'
import { avatarTone, avatarLetter } from '../utils/amici.js'

const props = defineProps({
  user: { type: Object, default: null },
  size: { type: Number, default: 36 },
  // true = tocco sempre sul profilo, senza anello (es. dentro la storia)
  profileOnly: { type: Boolean, default: false },
  // true = solo il disegno: niente collegamento e niente anello (dentro righe che sono già un collegamento)
  plain: { type: Boolean, default: false },
  label: { type: String, default: '' }
})
const auth = useAuthStore()
const stories = useStoryStore()

const id = computed(() => props.user?._id || props.user?.id)
const isMe = computed(() => !!id.value && String(id.value) === String(auth.user?._id || auth.user?.id))
const group = computed(() => (props.plain || props.profileOnly || !id.value) ? null : stories.groups.find(g => String(g.author?._id) === String(id.value)))
const tone = computed(() => avatarTone(props.user))
const img = computed(() => props.user?.avatar || '')
const hasStory = computed(() => !!group.value)
const unseen = computed(() => group.value ? !group.value.seen : false)
const to = computed(() => {
  if (props.plain || !id.value) return null
  if (hasStory.value) return `/stories/${id.value}`
  return isMe.value ? '/board' : `/users/${id.value}`
})
</script>

<style scoped>
.ua { display: inline-flex; flex: none; width: var(--ua-size); height: var(--ua-size); border-radius: 50%; padding: 0; box-sizing: border-box; text-decoration: none; position: relative; }
.ua::after { content: ''; position: absolute; inset: -6px; } /* area di tocco ≥ 44px */
.ua.ring { padding: 3px; border: 3px solid var(--bd2); }
.ua.ring.unseen { border-color: var(--pb); }
.ua-img { width: 100%; height: 100%; border-radius: 50%; font-family: var(--font-sans); font-weight: 800; font-size: calc(var(--ua-size) * .46); line-height: 1; display: flex; align-items: center; justify-content: center; overflow: hidden; box-sizing: border-box; }
.ua-img img { width: 100%; height: 100%; object-fit: cover; }
</style>
