<template>
  <!-- Una giornata nell'elenco (D1): disegno o foto, posto, giorno e quanto hai preso -->
  <RouterLink :to="session.status === 'ongoing'
      ? { path: `/session/${session._id}/edit`, hash: '#section-catches' }
      : `/session/${session._id}`"
    class="gs-sess m-press" :class="{ 'gs-sess-on': selected }" :aria-current="selected ? 'true' : undefined"
    @click="onClick"
  >
    <span class="gs-sess-th" aria-hidden="true">
      <img v-if="session.thumbnail" :src="session.thumbnail" alt="" loading="lazy" draggable="false" />
      <img v-else-if="art" :src="art" alt="" class="gs-art" draggable="false" />
      <Fish v-else :size="40" />
    </span>
    <span class="gs-sess-t">
      <b>{{ title }}</b>
      <span class="gs-sess-d">{{ dayLong(session.date) }}</span>
      <strong class="gs-sess-n">{{ line }}</strong>
      <span v-if="session._pending" class="gs-wait"><Hourglass :size="16" aria-hidden="true" /> {{ t('giornate.list.waiting') }}</span>
    </span>
    <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
  </RouterLink>
</template>

<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Fish, Hourglass, ChevronRight } from 'lucide-vue-next'
import { catchCountOf } from '../utils/catchCount.js'
import { deskSide } from '../composables/useDeskSide.js'
import { dayLong, kgLabel, totalKg, sessionArt } from '../utils/giornate.js'

const { t } = useI18n()
const props = defineProps({ session: { type: Object, required: true }, selected: { type: Boolean, default: false } })
const emit = defineEmits(['select'])
// Sul computer con il menu a sinistra (P2) un tocco sceglie la giornata e la mostra a destra; «Tutti i numeri» la apre intera
function onClick(e) {
  if (!deskSide.value || props.session.status === 'ongoing') return
  e.preventDefault(); emit('select', props.session)
}

const title = computed(() => props.session.title || props.session.location?.name || t('session.untitled'))
const art = computed(() => sessionArt(props.session))
const count = computed(() => catchCountOf(props.session))
const line = computed(() => {
  const n = count.value
  if (!n) return t('giornate.list.none')
  const kg = totalKg(props.session.catches)
  const fish = t('giornate.list.fish', { n }, n)
  return kg > 0 ? t('giornate.list.fishKg', { fish, kg: kgLabel(kg) }) : fish
})
</script>
