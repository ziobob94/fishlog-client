<template>
  <!-- Sul computer (P2): la giornata scelta a destra dell'elenco: disegno, numeri, pesci e i tre bottoni -->
  <aside class="gsp" :aria-label="title">
    <div class="gsp-hero"><img v-if="art" :src="art" alt="" /><Fish v-else :size="72" aria-hidden="true" /></div>
    <h2 class="gsp-h">{{ title }}</h2>
    <p class="gsp-d">{{ dayLong(session.date) }}</p>
    <div class="gs-tiles">
      <div><b>{{ count }}</b><span>{{ t('giornate.day.fish') }}</span></div>
      <div v-if="kg > 0"><b>{{ kgLabel(kg) }}</b><span>{{ t('giornate.day.kg') }}</span></div>
      <div v-if="duration"><b>{{ duration.value }}</b><span>{{ t(`giornate.day.${duration.unit}`) }}</span></div>
    </div>
    <ul v-if="rows.length" class="sx-list" role="list">
      <li v-for="(c, i) in rows" :key="c._id || i">
        <RouterLink :to="`/session/${session._id}`" class="sx-row m-press">
          <FishThumb :species="c.species" :media="c.media" />
          <span class="sx-rt"><b>{{ c.species }}</b><span class="gs-sum">{{ summary(c) }}</span><span v-if="c.time">{{ t('giornate.day.at', { time: clock(c.time) }) }}</span></span>
          <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
        </RouterLink>
      </li>
    </ul>
    <p v-else class="sx-note">{{ t('giornate.day.noFish') }}</p>
    <div class="gsp-btns">
      <RouterLink :to="`/session/${session._id}`" class="sx-btn m-press"><Gauge :size="22" aria-hidden="true" /> {{ t('giornate.day.allNumbers') }}</RouterLink>
      <RouterLink :to="`/session/${session._id}/edit`" class="sx-btn m-press"><Pencil :size="22" aria-hidden="true" /> {{ t('giornate.day.change') }}</RouterLink>
      <RouterLink :to="{ path: `/session/${session._id}`, query: { manda: '1' } }" class="sx-btn m-press"><Share :size="22" aria-hidden="true" /> {{ t('giornate.day.send') }}</RouterLink>
    </div>
  </aside>
</template>

<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Fish, ChevronRight, Gauge, Pencil, Share } from 'lucide-vue-next'
import FishThumb from '../fishing/FishThumb.vue'
import { catchCountOf } from '../../utils/catchCount.js'
import { dayLong, kgLabel, totalKg, sessionArt, durationTile, clock, num } from '../../utils/giornate.js'
import { sessionMinutes } from '../../utils/sessionTime.js'

const { t } = useI18n()
const props = defineProps({ session: { type: Object, required: true } })
const title = computed(() => props.session.title || props.session.location?.name || t('session.untitled'))
const art = computed(() => sessionArt(props.session))
const count = computed(() => catchCountOf(props.session) ?? 0)
const kg = computed(() => totalKg(props.session.catches))
const duration = computed(() => durationTile(sessionMinutes(props.session)))
const rows = computed(() => (props.session.catches || []).slice(0, 4))
function summary(c) {
  const p = []
  if (c.lengthCm != null && c.lengthCm !== '') p.push(`${num(c.lengthCm)} cm`)
  if (c.weightKg != null && c.weightKg !== '') p.push(`${num(c.weightKg)} kg`)
  return p.join(', ') || t('giornate.day.noMeasure')
}
</script>

<style scoped>
.gsp { display: grid; grid-template-columns: minmax(0, 1fr); gap: 12px; align-content: start; min-width: 0; }
.gsp-hero { display: flex; align-items: center; justify-content: center; min-height: 220px; border-radius: 28px; background: var(--b-casa); overflow: hidden; }
.gsp-hero img { max-width: 80%; max-height: 200px; object-fit: contain; }
.gsp-h { font-size: 2rem; margin: 0; overflow-wrap: break-word; }
.gsp-d { margin: -8px 0 0; font-weight: 700; color: var(--fg2); }
.gsp-btns { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
.gsp-btns .sx-btn { text-align: center; padding: 0 8px; }
</style>
