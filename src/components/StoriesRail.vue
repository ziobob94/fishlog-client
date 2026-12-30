<template>
  <div class="am-rail" role="list" :aria-label="t('stories.rail')">
    <!-- Tu: se hai una storia la guardi, altrimenti il + ne fa una nuova -->
    <RouterLink :to="own ? `/stories/${meId}` : '/story/new'" class="am-story" role="listitem" :aria-label="own ? t('stories.yours') : t('stories.new')">
      <span v-if="own" class="am-ring" :class="{ new: !own.seen }"><UserAvatar :user="auth.user" :size="56" plain /></span>
      <span v-else class="am-ring dashed"><span class="am-ring-plus"><Plus :size="30" :stroke-width="2.6" aria-hidden="true" /></span></span>
      <span class="am-sn">{{ t('amici.rail.you') }}</span>
    </RouterLink>
    <RouterLink v-for="g in others" :key="g.author._id" :to="`/stories/${g.author._id}`" class="am-story" role="listitem">
      <span class="am-ring" :class="{ new: !g.seen }"><UserAvatar :user="g.author" :size="56" plain /></span>
      <span class="am-sn">{{ (g.author.displayName || '').split(' ')[0] }}</span>
    </RouterLink>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Plus } from 'lucide-vue-next'
import { useAuthStore } from '../stores/auth.js'
import { useStoryStore } from '../stores/stories.js'
import UserAvatar from './UserAvatar.vue'
import '../assets/amici-simple.css'

const { t } = useI18n()
const auth = useAuthStore()
const stories = useStoryStore()

const meId = computed(() => auth.user?._id || auth.user?.id)
const own = computed(() => stories.groups.find(g => g.own) || null)
const others = computed(() => stories.groups.filter(g => !g.own))

onMounted(() => stories.fetchRail())
</script>