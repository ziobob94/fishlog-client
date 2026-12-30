<template>
  <!-- Menu (versione semplice, P1): sul telefono si apre da «Menu»; sul computer (da 1024 px) sta sempre a sinistra.
       Ogni voce ha la sua icona e la sua parola. Dentro ci sono tutte le parti dell'app; le altre cose stanno in «Io». -->
  <aside
    class="sb" :class="{ 'sb-open': open, 'sb-locked': locked }"
    :aria-label="t('nav.mainNavigation')"
    :inert="(!open && !locked) || undefined"
  >
    <div class="sb-head">
      <RouterLink to="/" class="sb-logo" aria-label="FishLog" @click="$emit('close')"><FishLogo :size="34" /></RouterLink>
      <button type="button" class="sb-x" @click="$emit('close')"><X :size="22" aria-hidden="true" /> {{ t('nav.side.close') }}</button>
    </div>

    <FishyButton v-if="auth.isLoggedIn" always wide class="sb-fishy" />

    <nav class="sb-nav" :aria-label="t('nav.mainNavigation')">
      <RouterLink to="/" class="sb-i" :class="{ 'router-link-active': isHome }" exact-active-class="router-link-active" @click="$emit('close')"><Home :size="22" aria-hidden="true" /> <span>{{ t('nav.home') }}</span></RouterLink>
      <RouterLink :to="newSessionTarget" class="sb-i" :class="{ 'router-link-active': route.path === '/new' }" @click="$emit('close')"><AppIcon name="uscite" :size="22" :stroke="2.2" /> <span>{{ t('nav.side.fish') }}</span></RouterLink>

      <p class="sb-sec">{{ t('nav.side.sectionFish') }}</p>
      <RouterLink to="/sessions" class="sb-i" @click="$emit('close')"><CalendarDays :size="22" aria-hidden="true" /> <span>{{ t('nav.side.myDays') }}</span></RouterLink>
      <RouterLink to="/meteo" class="sb-i" @click="$emit('close')"><Sun :size="22" aria-hidden="true" /> <span>{{ t('nav.weather') }}</span></RouterLink>
      <RouterLink to="/posti" class="sb-i" @click="$emit('close')"><MapPin :size="22" aria-hidden="true" /> <span>{{ t('nav.side.places') }}</span></RouterLink>
      <RouterLink to="/stats" class="sb-i" @click="$emit('close')"><AppIcon name="uscite" :size="22" :stroke="2.2" /> <span>{{ t('nav.side.myFish') }}</span></RouterLink>
      <RouterLink to="/species" class="sb-i" @click="$emit('close')"><BookOpen :size="22" aria-hidden="true" /> <span>{{ t('nav.side.species') }}</span></RouterLink>
      <RouterLink to="/classifica" class="sb-i" @click="$emit('close')"><Trophy :size="22" aria-hidden="true" /> <span>{{ t('nav.side.leaderboard') }}</span></RouterLink>
      <RouterLink to="/gare" class="sb-i" @click="$emit('close')"><Flag :size="22" aria-hidden="true" /> <span>{{ t('nav.side.gare') }}</span></RouterLink>

      <p class="sb-sec">{{ t('nav.side.sectionFriends') }}</p>
      <RouterLink to="/feed" class="sb-i" @click="$emit('close')"><Users :size="22" aria-hidden="true" /> <span>{{ t('nav.side.stories') }}</span><b v-if="posts.unread.feed" class="sb-n" :aria-label="String(posts.unread.feed)">{{ posts.unread.feed }}</b></RouterLink>
      <RouterLink to="/chat" class="sb-i" @click="$emit('close')"><MessageSquare :size="22" aria-hidden="true" /> <span>{{ t('nav.side.messages') }}</span><b v-if="chat.unreadCount" class="sb-n">{{ chat.unreadCount }}</b></RouterLink>
      <RouterLink to="/groups" class="sb-i" @click="$emit('close')"><Users :size="22" aria-hidden="true" /> <span>{{ t('nav.side.groups') }}</span></RouterLink>
      <RouterLink to="/friends" class="sb-i" @click="$emit('close')"><UserPlus :size="22" aria-hidden="true" /> <span>{{ t('nav.side.friends') }}</span><b v-if="friends.pendingCount" class="sb-n">{{ friends.pendingCount }}</b></RouterLink>

      <p class="sb-sec">{{ t('nav.side.sectionOther') }}</p>
      <RouterLink to="/market" class="sb-i" @click="$emit('close')"><ShoppingBag :size="22" aria-hidden="true" /> <span>{{ t('nav.side.market') }}</span></RouterLink>
      <RouterLink to="/profile" class="sb-i" :class="{ 'router-link-active': isMe }" @click="$emit('close')"><Settings :size="22" aria-hidden="true" /> <span>{{ t('nav.side.me') }}</span></RouterLink>
    </nav>

    <div class="sb-foot">
      <RouterLink v-if="!auth.isLoggedIn" to="/login" class="btn btn-primary w-full text-center" @click="$emit('close')">{{ t('common.login') }}</RouterLink>
      <button type="button" class="sb-lock" :aria-pressed="locked" @click="$emit('toggle-lock')">
        <component :is="locked ? Lock : LockOpen" :size="20" aria-hidden="true" /> {{ t('nav.side.keepOpen') }}
      </button>
    </div>
  </aside>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Home, CalendarDays, Sun, MapPin, BookOpen, Trophy, Flag, Users, MessageSquare, UserPlus, ShoppingBag, Settings, Lock, LockOpen, X } from 'lucide-vue-next'
import FishLogo from '../components/FishLogo.vue'
import AppIcon from '../components/AppIcon.vue'
import FishyButton from '../components/FishyButton.vue'
import { useAuthStore } from '../stores/auth.js'
import { useSessionStore } from '../stores/sessions.js'
import { usePostStore } from '../stores/posts.js'
import { useChatStore } from '../stores/chat.js'
import { useFriendStore } from '../stores/friends.js'

const { t } = useI18n()
defineProps({ open: { type: Boolean, default: false }, locked: { type: Boolean, default: false } })
defineEmits(['close', 'toggle-lock'])

const auth = useAuthStore()
const route = useRoute()
const sessions = useSessionStore()
const posts = usePostStore()
const chat = useChatStore()
const friends = useFriendStore()

onMounted(() => { if (auth.isLoggedIn) sessions.fetchOngoing() })

// «A pesca» apre «Dove peschi?», oppure la giornata in corso
const newSessionTarget = computed(() =>
  sessions.ongoing ? { path: `/session/${sessions.ongoing._id}/edit`, hash: '#section-catches' } : { path: '/new' }
)
// Casa resta accesa anche in «Che tempo fa» no: ognuna ha la sua voce. Qui solo la pagina di Casa.
const isHome = computed(() => route.path === '/')
// «Io»: impostazioni, profilo, avvisi e gestione
const isMe = computed(() => /^\/(profile|board|notifications|admin)/.test(route.path))
</script>

<style scoped>
.sb { position: fixed; top: 0; bottom: 0; left: 0; z-index: 200; width: 16.25rem; display: flex; flex-direction: column; gap: 10px; padding: calc(14px + env(safe-area-inset-top)) 12px calc(12px + env(safe-area-inset-bottom)); background: var(--sf); border-right: 2px solid var(--bd); transform: translateX(-100%); transition: transform var(--motion-slow) var(--ease-enter); overflow-y: auto; }
.sb-open { transform: none; box-shadow: 4px 0 32px rgba(0, 0, 0, .35); }
.sb-locked { transform: none; box-shadow: none; }
.sb-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 0 6px; min-height: 48px; }
.sb-logo { display: inline-flex; align-items: center; min-height: 48px; }
.sb-x { display: inline-flex; align-items: center; gap: 6px; min-height: 48px; padding: 0 12px; border-radius: 24px; background: var(--sf); border: 2px solid var(--bd2); color: var(--fg); font-weight: 800; cursor: pointer; }
.sb-locked .sb-x { display: none; }
.sb-fishy :deep(.fb) { width: 100%; justify-content: flex-start; border-color: rgb(var(--color-ocean)); border-radius: 18px; }
.sb-fishy { display: block; }
.sb-nav { display: flex; flex-direction: column; gap: 2px; flex: 1; }
.sb-sec { margin: 12px 8px 2px; font-size: 0.95rem; font-weight: 800; color: var(--fg2); }
.sb-i { display: flex; align-items: center; gap: 12px; min-height: 48px; padding: 0 12px; border-radius: 16px; color: var(--fg); font-weight: 800; font-size: 1.05rem; text-decoration: none; overflow-wrap: anywhere; }
.sb-i:hover { background: var(--hi); }
.sb-i.router-link-active, .sb-i.router-link-exact-active { background: var(--hi); }
.sb-i svg { flex: none; }
.sb-n { margin-left: auto; min-width: 24px; padding: 2px 7px; border-radius: 12px; background: rgb(var(--color-danger)); color: #fff; font-size: 0.9rem; text-align: center; }
.sb-foot { display: grid; gap: 8px; padding-top: 6px; }
.sb-lock { display: flex; align-items: center; justify-content: center; gap: 8px; min-height: 48px; padding: 0 12px; border-radius: 24px; background: var(--sf); border: 2px solid var(--bd2); color: var(--fg); font-weight: 800; font-size: 1rem; cursor: pointer; }
</style>
