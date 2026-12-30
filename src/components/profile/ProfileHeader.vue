<template>
  <section class="am">
    <div class="am-me">
      <RouterLink :to="own ? `/stories/${meId}` : '/story/new?from=board'" class="am-me-ring" :class="{ solid: !!own }" :aria-label="own ? t('stories.yours') : t('stories.new')">
        <UserAvatar :user="user" :size="80" plain />
      </RouterLink>
      <div class="am-me-t">
        <b>{{ user?.displayName || user?.username || user?.email }}</b>
        <span v-if="sub">{{ sub }}</span>
        <p v-if="user?.bio">{{ user.bio }}</p>
      </div>
    </div>
    <nav class="am-stat3" :aria-label="t('profileStats.label')">
      <RouterLink to="/sessions"><b>{{ stats.sessionsCount }}</b><span>{{ t('amici.profile.days', { n: stats.sessionsCount }, stats.sessionsCount) }}</span></RouterLink>
      <RouterLink :to="`/utenti/${meId}/catture`"><b>{{ stats.catchesCount }}</b><span>{{ t('amici.profile.fish', { n: stats.catchesCount }, stats.catchesCount) }}</span></RouterLink>
      <RouterLink to="/friends"><b>{{ stats.friendsCount }}</b><span>{{ t('amici.me.friends') }}</span></RouterLink>
    </nav>
    <div class="am-two">
      <RouterLink to="/profile/edit" class="sx-btn"><Pencil :size="20" aria-hidden="true" /> {{ t('amici.me.change') }}</RouterLink>
      <button type="button" class="sx-btn" @click="share"><Share :size="20" aria-hidden="true" /> {{ t('amici.post.send') }}</button>
    </div>
    <RouterLink to="/story/new?from=board" class="sx-btn"><Plus :size="20" aria-hidden="true" /> {{ t('amici.me.newStory') }}</RouterLink>
  </section>
</template>

<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Pencil, Share, Plus } from 'lucide-vue-next'
import UserAvatar from '../UserAvatar.vue'
import '../../assets/weather-simple.css'
import '../../assets/amici-simple.css'
import { useToast } from '../../composables/useToast.js'

const props = defineProps({
  user: { type: Object, default: null },
  own: { type: Object, default: null },        // gruppo storie proprio, se esiste
  stats: { type: Object, default: () => ({ sessionsCount: 0, catchesCount: 0, friendsCount: 0 }) }
})
const { t } = useI18n()
const { toast } = useToast()
const meId = computed(() => props.user?._id || props.user?.id)
const sub = computed(() => [user_username(), props.user?.location?.name].filter(Boolean).join(', '))
function user_username() { return props.user?.username ? `@${props.user.username}` : '' }

async function share() {
  const url = `${location.origin}/users/${meId.value}`
  try {
    if (navigator.share) await navigator.share({ title: props.user?.displayName || 'FishLog', url })
    else { await navigator.clipboard.writeText(url); toast(t('profile.board.linkCopied'), { type: 'success' }) }
  } catch { /* annullato */ }
}
</script>
