<template>
  <!-- Cosa vuoi raccontare? (F2) -->
  <div v-if="!kind" class="am">
    <PageHeader :title="t('amici.compose.chooseTitle')" back="/feed" tone="amici" />
    <ul class="sx-list">
      <li v-for="(o, i) in options" :key="o.to">
        <RouterLink :to="o.to" class="sx-row">
          <span class="sx-o" :class="['', 'sx-o-sun', 'sx-o-sea'][i]" aria-hidden="true"><component :is="o.icon" :size="24" /></span>
          <span class="sx-rt"><b>{{ o.title }}</b><span>{{ o.sub }}</span></span>
          <ChevronRight class="sx-chev" :size="24" aria-hidden="true" />
        </RouterLink>
      </li>
    </ul>
    <button type="button" class="am-fishy" @click="fishySheet.show()">
      <Fishy :size="72" aria-hidden="true" />
      <b>{{ t('amici.compose.fishy') }}</b>
    </button>
  </div>

  <!-- Il tuo racconto (F3) / A pesca insieme (F11) -->
  <div v-else class="am am-bar-sm">
    <PageHeader :title="kind === 'event' ? t('amici.compose.eventPageTitle') : t('amici.compose.postTitle')" back="/post/new" tone="amici" />
    <PostForm form-id="post-compose-form" hide-submit :create-fn="store.createPost" :initial-type="kind" @created="onCreated" @state="s => st = s" />
    <div class="fs-bar"><div class="fs-bar-in">
      <button type="submit" form="post-compose-form" class="sx-btn sx-btn-main" :disabled="st.saving">
        <SendHorizontal :size="24" aria-hidden="true" />
        {{ st.saving ? (st.progress ? t('posts.form.savingPct', { n: st.progress }) : t('amici.compose.publishing')) : (kind === 'event' ? t('amici.compose.invite') : t('amici.compose.publish')) }}
      </button>
    </div></div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute, useRouter, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Camera, Clock, CalendarDays, ChevronRight, SendHorizontal } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import PostForm from '../components/post/PostForm.vue'
import Fishy from '../components/Fishy.vue'
import { usePostStore } from '../stores/posts.js'
import { useFishySheet } from '../composables/useFishySheet.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/amici-simple.css'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const store = usePostStore()
const fishySheet = useFishySheet()
const st = ref({ saving: false, progress: 0 })

// Senza «type» si sceglie cosa raccontare; con «type» si apre il modulo giusto.
const kind = computed(() => route.query.type === 'event' ? 'event' : route.query.type === 'post' ? 'post' : '')
const from = computed(() => route.query.from === 'board' ? '&from=board' : '')
const options = computed(() => [
  { to: `/post/new?type=post${from.value}`, icon: Camera, title: t('amici.compose.photoTitle'), sub: t('amici.compose.photoSub') },
  { to: `/story/new${route.query.from === 'board' ? '?from=board' : ''}`, icon: Clock, title: t('amici.compose.storyTitle'), sub: t('amici.compose.storySub') },
  { to: `/post/new?type=event${from.value}`, icon: CalendarDays, title: t('amici.compose.eventTitle'), sub: t('amici.compose.eventSub') }
])

// Dopo la pubblicazione si torna da dove si è partiti (Amici o Il mio profilo).
function onCreated() { router.replace(route.query.from === 'board' ? '/board' : '/feed') }
</script>
