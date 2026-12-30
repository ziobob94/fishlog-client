<template>
  <!-- Giornata in corso (B2, B3): «Ho preso un pesce» subito sotto il titolo, poi «Cambia i dati» e «Com'è andata»;
       in fondo, sempre visibili, «Dillo a Fishy» e «Ho finito». -->
  <div class="fs-ongoing">
    <PageHeader :title="session.location?.name || session.title || t('session.untitled')" :subtitle="sub" :back="'/sessions'" :fishy="false" tone="pesca">
      <template #below>
        <div v-if="catches.length" class="fs-stats">
          <span class="fs-stat"><b>{{ catches.length }}</b><span>{{ catches.length === 1 ? t('fishing.day.fishOne') : t('fishing.day.fishCount') }}</span></span>
          <span v-if="hasKg" class="fs-stat"><b>{{ totalKg }}</b><span>{{ t('fishing.day.kgAll') }}</span></span>
        </div>
      </template>
    </PageHeader>

    <main class="fs-page fs-tall">
      <RouterLink :to="`/session/${session._id}/catch/new`" class="sx-btn sx-btn-main m-press"><Plus :size="28" :stroke-width="3" aria-hidden="true" /> {{ t('fishing.day.add') }}</RouterLink>
      <div class="fs-two">
        <button type="button" class="sx-btn m-press" @click="$emit('edit-full')"><Pencil :size="22" aria-hidden="true" /> {{ t('fishing.day.edit') }}</button>
        <RouterLink :to="`/session/${session._id}/close`" class="sx-btn m-press"><FileText :size="22" aria-hidden="true" /> {{ t('fishing.day.howWent') }}</RouterLink>
      </div>

      <div v-if="!catches.length" class="fs-empty">
        <Fishy expression="rest" :size="150" />
        <h2 class="sx-t">{{ t('fishing.day.emptyTitle') }}</h2>
        <p>{{ t('fishing.day.emptyText') }}</p>
      </div>

      <template v-else>
        <div class="fs-fl">
          <h2 class="sx-h">{{ t('fishing.day.today') }}</h2>
          <span class="fs-ok"><Check :size="20" aria-hidden="true" /> {{ pending ? t('fishing.day.offlineSavedShort') : t('fishing.day.saved') }}</span>
        </div>
        <ul class="sx-list" role="list">
          <li v-for="(c, i) in catches" :key="c._id || i">
            <RouterLink :to="`/session/${session._id}/catch/${i}`" class="sx-row m-press">
              <FishThumb :species="c.species" :media="c.media" />
              <span class="sx-rt">
                <b>{{ c.species }}</b>
                <span class="fs-meas-line">{{ measuresLine(c) || t('fishing.day.noSize') }}</span>
                <span>{{ [atTime(c.time), c.released ? t('fishing.day.released') : ''].filter(Boolean).join(' · ') }}</span>
              </span>
              <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
            </RouterLink>
          </li>
        </ul>
      </template>
    </main>

    <div class="fs-bar">
      <div class="fs-bar-in fs-bar-two fs-bar-fishy">
        <button type="button" class="fs-fishy" @click="voice.talk()">
          <span class="fs-fishy-av"><Fishy expression="rest" :size="40" avatar /></span>
          <span><b>{{ t('fishing.day.fishy') }}</b><small>{{ t('fishing.day.fishyEx') }}</small></span>
        </button>
        <RouterLink :to="`/session/${session._id}/close`" class="fs-end m-press"><Flag :size="24" aria-hidden="true" /> {{ t('fishing.day.done') }}</RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Plus, ChevronRight, FileText, Pencil, Flag, Check } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import Fishy from '../Fishy.vue'
import FishThumb from '../fishing/FishThumb.vue'
import { useFishyVoice } from '../../composables/useFishyVoice.js'
import { sessionStart, fmtClock, totalKgLabel } from '../../utils/sessionTime.js'
import { measuresLine, atTime, sinceParts } from '../../utils/catchFlow.js'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'

const { t } = useI18n()
const voice = useFishyVoice()
const props = defineProps({ session: { type: Object, required: true } })
defineEmits(['cancel', 'closed', 'edit-full'])

const catches = computed(() => props.session.catches || [])
const hasKg = computed(() => catches.value.some(c => Number(c.weightKg) > 0))
const totalKg = computed(() => totalKgLabel(catches.value))
const pending = computed(() => !!props.session._pending)

const now = ref(Date.now())
let timer = null
onMounted(() => { timer = setInterval(() => { now.value = Date.now() }, 30000) })
onBeforeUnmount(() => clearInterval(timer))

const sub = computed(() => {
  const start = sessionStart(props.session)
  const since = sinceParts((now.value - start.getTime()) / 60000)
  const sinceTxt = since.key === 'hour' || since.key === 'justStarted' ? t(`fishing.day.${since.key}`) : t(`fishing.day.${since.key}`, { n: since.n })
  const from = t('fishing.day.since', { time: fmtClock(start).replace(/^0/, '') })
  return `${from} · ${sinceTxt}`
})
</script>

<style scoped>
.fs-ongoing { min-width: 0; }
.fs-meas-line { font-weight: 800; color: var(--fg) !important; }
.fs-bar-fishy { grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); }
@media (max-width: 400px) { .fs-bar-fishy { grid-template-columns: minmax(0, 1fr) auto; } }
:root[data-text='xlarge'] .fs-bar-fishy { grid-template-columns: 1fr; }
</style>
