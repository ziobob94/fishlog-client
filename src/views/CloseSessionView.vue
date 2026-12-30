<template>
  <div class="fs-flow">
    <div v-if="!session" class="state-center"><div class="m-spinner"></div></div>

    <!-- B10: giornata chiusa -->
    <main v-else-if="finished" class="fs-page">
      <div class="fs-bye">
        <FishyAnimated state="ok" :size="190" />
        <h1 class="fs-title">{{ rating >= 4 || (!rating && catchesN) ? t('fishing.bye.title1') : t('fishing.bye.title') }}</h1>
        <p>{{ [session.location?.name || session.title, dateLabel].filter(Boolean).join(', ') }}</p>
        <div class="fs-three">
          <div><b>{{ catchesN }}</b><span>{{ t('fishing.bye.pesci') }}</span></div>
          <div><b>{{ totalKg }}</b><span>{{ t('fishing.bye.kg') }}</span></div>
          <div><b>{{ hoursN }}</b><span>{{ hw.key === 'minutes' ? t('fishing.close.minutesShort') : t('fishing.bye.ore') }}</span></div>
        </div>
        <div v-if="biggest" class="fs-big">
          <FishThumb :species="biggest.species" :media="biggest.media" />
          <div><small>{{ t('fishing.bye.biggest') }}</small><b>{{ biggest.species }}<template v-if="biggest.lengthCm">, {{ String(biggest.lengthCm).replace('.', ',') }} cm</template><template v-else-if="biggest.weightKg">, {{ String(biggest.weightKg).replace('.', ',') }} kg</template></b></div>
        </div>
        <p v-else class="sx-note">{{ t('fishing.bye.noFish') }}</p>
        <RouterLink to="/post/new" class="sx-btn m-press"><Share2 :size="22" aria-hidden="true" /> {{ t('fishing.bye.tell') }}</RouterLink>
        <button type="button" class="sx-btn m-press" :disabled="!!session._pending" @click="showShare = true"><Send :size="22" aria-hidden="true" /> {{ t('fishing.bye.send') }}</button>
      </div>
      <div class="fs-bar"><div class="fs-bar-in"><RouterLink to="/" class="sx-btn sx-btn-main m-press"><Home :size="26" aria-hidden="true" /> {{ t('fishing.bye.home') }}</RouterLink></div></div>
      <ShareSessionSheet v-if="showShare" :session="session" @close="showShare = false" />
    </main>

    <!-- B9: com'è andata? -->
    <template v-else>
      <PageHeader :title="t('fishing.close.title')" :subtitle="sub" :back="`/session/${route.params.id}/edit`" :fishy="false" tone="pesca" />
      <main class="fs-page">
        <div v-if="!online" class="fs-banner" role="status"><WifiOff :size="22" aria-hidden="true" /><span>{{ t('sessionMenu.offline') }}</span></div>
        <div v-if="error" class="fs-banner fs-banner-dg" role="alert"><AlertTriangle :size="22" aria-hidden="true" /><span>{{ t('sessionMenu.saveError') }}</span><button type="button" :disabled="closing" @click="closeSession">{{ t('sessionMenu.retry') }}</button></div>

        <section class="sx-card">
          <div class="fs-fishycard">
            <Fishy :expr="rating >= 3 ? 'contento' : 'riposo'" :size="104" />
            <h2>{{ t(`fishing.close.h${rating}`) }}</h2>
          </div>
          <p class="sx-mu">{{ t('fishing.close.vote') }}</p>
          <div class="fs-stars" role="group" :aria-label="t('fishing.close.title')">
            <button v-for="n in 5" :key="n" type="button" class="fs-star" :class="{ on: n <= rating }" :aria-label="t('fishing.close.star', { n })" :aria-pressed="n <= rating" @click="rating = rating === n ? 0 : n">
              <svg viewBox="0 0 24 24" stroke-width="1.8" stroke-linejoin="round"><path d="M12 3l2.7 5.8 6.3.7-4.7 4.3 1.3 6.2L12 16.9 6.4 20l1.3-6.2L3 9.5l6.3-.7z" /></svg>
            </button>
          </div>
        </section>

        <ul class="sx-list" role="list"><li>
          <RouterLink :to="`/session/${route.params.id}/catch/new`" class="sx-row m-press">
            <span class="sx-o sx-o-sea" aria-hidden="true"><Fish :size="24" /></span>
            <span class="sx-rt"><b>{{ fishRow }}</b><span>{{ t('fishing.close.missingOne') }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </RouterLink>
        </li></ul>

        <label class="fs-field">
          <span class="fs-lab">{{ t('fishing.close.write') }}</span>
          <textarea v-model="notes" class="fs-inp" rows="3" :placeholder="t('fishing.close.writePh')"></textarea>
        </label>

        <ul class="sx-list" role="list"><li>
          <button type="button" class="sx-row m-press" @click="visSheet = true">
            <span class="sx-o sx-o-sun" aria-hidden="true"><Lock :size="24" /></span>
            <span class="sx-rt"><b>{{ visLabel }}</b><span>{{ t('fishing.close.change') }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </button>
        </li></ul>

        <BottomSheet v-model="visSheet" :label="t('fishing.close.visTitle')">
          <div class="fs-sheet">
            <h2>{{ t('fishing.close.visTitle') }}</h2>
            <ul class="sx-list" role="radiogroup" :aria-label="t('fishing.close.visTitle')">
              <li v-for="v in ['private', 'users', 'group']" :key="v">
                <button type="button" class="sx-row m-press" role="radio" :aria-checked="visibility === v" @click="visibility = v">
                  <span class="sx-rt"><b>{{ t(`sessionForm.visibility.${v}`) }}</b><span>{{ t(`session.ongoing.${HINT[v]}`) }}</span></span>
                  <span class="fs-radio" :class="{ on: visibility === v }" aria-hidden="true"><Check v-if="visibility === v" :size="22" :stroke-width="3.2" /></span>
                </button>
              </li>
            </ul>
            <div v-if="visibility === 'group'" class="fs-chips">
              <button v-for="g in groups" :key="g._id" type="button" :aria-pressed="allowedGroups.includes(g._id)" @click="toggleGroup(g._id)">{{ g.name }}</button>
              <span v-if="!groups.length" class="sx-note">{{ t('sessionForm.fields.noGroups') }}</span>
            </div>
            <button type="button" class="sx-btn sx-btn-main m-press" @click="visSheet = false">{{ t('fishing.close.visDone') }}</button>
          </div>
        </BottomSheet>
      </main>

      <div class="fs-bar">
        <div class="fs-bar-in">
          <button type="button" class="sx-btn sx-btn-main m-press" :disabled="closing" @click="closeSession">
            <span v-if="closing" class="m-spinner" style="width:20px;height:20px"></span><Flag v-else :size="26" aria-hidden="true" /> {{ t('fishing.close.finish') }}
          </button>
          <button type="button" class="fs-link" @click="router.replace(`/session/${route.params.id}/edit`)">{{ t('fishing.close.keep') }}</button>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { AlertTriangle, WifiOff, ChevronRight, Fish, Flag, Lock, Check, Share2, Send, Home } from 'lucide-vue-next'
import BottomSheet from '../components/motion/BottomSheet.vue'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import FishyAnimated from '../components/FishyAnimated.vue'
import FishThumb from '../components/fishing/FishThumb.vue'
import ShareSessionSheet from '../components/ShareSessionSheet.vue'
import { useOnline } from '../composables/useOnline.js'
import { elapsedLabel, totalKgLabel, sessionMinutes } from '../utils/sessionTime.js'
import { hoursWords } from '../utils/catchFlow.js'
import api from '../utils/api.js'
import { useSessionStore } from '../stores/sessions.js'
import { useToast } from '../composables/useToast.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const store = useSessionStore()
const { toast } = useToast()
const HINT = { private: 'visPrivateHint', users: 'visUsersHint', group: 'visGroupHint' }

const session = computed(() => store.current)
const online = useOnline()
const visSheet = ref(false)
const showShare = ref(false)
const error = ref(null)
const closing = ref(false)
const finished = ref(false)
const rating = ref(0)
const notes = ref('')
const visibility = ref('private')
const allowedGroups = ref([])
const groups = ref([])

// La bozza di chiusura (voto, parole, chi la vede) resta sul telefono finché non si chiude davvero
const DKEY = () => `fl-close-draft:${route.params.id}`
const catchesN = computed(() => session.value?.catches?.length || 0)
const totalKg = computed(() => totalKgLabel(session.value?.catches))
const mins = computed(() => {
  const m = sessionMinutes(session.value)
  if (m != null) return m
  const [a, b] = elapsedLabel(session.value).split(':').map(Number)
  return a * 60 + b
})
const hw = computed(() => hoursWords(mins.value))
const hoursN = computed(() => hw.value.n)
const biggest = computed(() => {
  const l = (session.value?.catches || []).filter(c => c.species)
  return [...l].sort((a, b) => (Number(b.lengthCm) || 0) - (Number(a.lengthCm) || 0) || (Number(b.weightKg) || 0) - (Number(a.weightKg) || 0))[0] || null
})
const dateLabel = computed(() => session.value?.date ? new Date(session.value.date).toLocaleDateString('it-IT', { weekday: 'long', day: 'numeric', month: 'long' }) : '')
const timeWords = computed(() => t(`fishing.close.${hw.value.key}`, { n: hw.value.n }))
const sub = computed(() => {
  const place = session.value?.location?.name
  return place ? t('fishing.close.sub', { time: timeWords.value, place }) : t('fishing.close.subNoPlace', { time: timeWords.value })
})
const fishRow = computed(() => {
  const n = catchesN.value
  if (!n) return t('fishing.close.fishRowNone')
  return n === 1 ? t('fishing.close.fishRowOne', { kg: totalKg.value }) : t('fishing.close.fishRow', { n, kg: totalKg.value })
})
const visLabel = computed(() => ({ private: t('fishing.close.onlyMe'), users: t('fishing.close.friends'), group: t('fishing.close.group') })[visibility.value])
const toggleGroup = id => { allowedGroups.value = allowedGroups.value.includes(id) ? allowedGroups.value.filter(g => g !== id) : [...allowedGroups.value, id] }

onMounted(async () => {
  if (store.current?._id !== route.params.id) await store.fetchSession(route.params.id)
  const s = store.current
  if (!s) { router.replace('/sessions'); return }
  rating.value = s.rating || 0
  notes.value = s.notes || ''
  visibility.value = s.visibility || 'private'
  allowedGroups.value = (s.allowedGroups || []).map(g => g._id || g)
  if (route.query.fatto) { finished.value = true; return }
  try { const d = JSON.parse(localStorage.getItem(DKEY()) || 'null'); if (d) { rating.value = d.r ?? rating.value; notes.value = d.n ?? notes.value; visibility.value = d.v || visibility.value; allowedGroups.value = d.g || allowedGroups.value } } catch { /* niente bozza */ }
  try { const { data } = await api.get('/groups'); groups.value = Array.isArray(data) ? data : (data?.data ?? []) } catch { groups.value = [] }
  watchDraft()
})
function watchDraft() {
  watch([rating, notes, visibility, allowedGroups], () => {
    try { localStorage.setItem(DKEY(), JSON.stringify({ r: rating.value, n: notes.value, v: visibility.value, g: allowedGroups.value })) } catch { /* niente spazio */ }
  }, { deep: true })
}

async function closeSession() {
  closing.value = true
  error.value = null
  const result = await store.updateSession(route.params.id, {
    status: 'closed', rating: rating.value, notes: notes.value, visibility: visibility.value,
    allowedGroups: visibility.value === 'group' ? allowedGroups.value : []
  })
  closing.value = false
  if (!result) { error.value = store.error; return }
  try { localStorage.removeItem(DKEY()) } catch { /* niente */ }
  if (result._pending) toast(t('fishing.day.offlineSaved'), { type: 'info' })
  finished.value = true
  window.scrollTo({ top: 0 })
}
</script>

<style scoped>
.fs-flow { min-width: 0; }
.state-center { display: flex; justify-content: center; padding: 4rem; }
.fs-field { display: block; }
.fs-radio { margin-left: auto; flex: none; width: 40px; height: 40px; border-radius: 50%; border: 3px solid var(--bd2); display: flex; align-items: center; justify-content: center; }
.fs-radio.on { background: var(--pb); border-color: var(--pb); color: var(--onp); }
</style>
