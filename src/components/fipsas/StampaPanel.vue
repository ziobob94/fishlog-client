<template>
  <!-- H13: cosa stampare, anteprima A4 e PDF. -->
  <div>
    <PageHeader :title="t('gare.hub.stampa')" :subtitle="t('gare.stampa.sotto')" :back="`/gare/${prova._id}`" fishy="always" tone="gare" />
    <main class="fs-page gs-page">
      <h2 id="st-cosa" class="sx-h">{{ t('gare.stampa.cosaStampo') }}</h2>
      <ul class="gs-choices" role="group" aria-labelledby="st-cosa">
        <li v-for="d in docsDisponibili" :key="d.id">
          <button type="button" class="gs-choice m-press" :class="{ on: docs.includes(d.id) }" role="checkbox" :aria-checked="docs.includes(d.id)" @click="scegli(d.id)">
            <span class="gs-o" :class="d.tono" aria-hidden="true"><component :is="d.icona" :size="24" /></span>
            <span class="sx-rt"><b>{{ d.label }}</b><span>{{ d.sotto }}</span><span>{{ d.layout }}</span></span>
            <span class="gs-radio" aria-hidden="true"><Check :size="22" :stroke-width="3" /></span>
          </button>
        </li>
      </ul>

      <div class="gs-sheet">
        <div class="gs-paper" aria-hidden="true"><i class="h"></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
        <p class="sx-note">{{ t('gare.stampa.infondo') }}</p>
        <p class="sx-note">{{ t('gare.stampa.orario', { ora }) }}</p>
      </div>
      <div class="fs-two">
        <label class="gs-field"><span class="fs-lab">{{ t('gare.prova.direttore') }}</span><input v-model="direttore" class="fs-inp" maxlength="160" /></label>
        <label class="gs-field"><span class="fs-lab">{{ t('gare.prova.giudice') }}</span><input v-model="giudice" class="fs-inp" maxlength="160" /></label>
      </div>
      <p class="sx-tip" role="note"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ t('gare.stampa.senzaLogo') }}</span></p>
      <p v-if="errore" class="fs-err" role="alert">{{ errore }}</p>

      <figure v-if="anteprimaUrl" class="gs-fig">
        <iframe :src="anteprimaUrl" class="gs-a4" :title="t('gare.stampa.anteprimaTitolo')"></iframe>
        <figcaption class="sx-note">{{ t('gare.stampa.anteprimaNota') }} <a :href="anteprimaUrl" target="_blank" rel="noopener" class="gs-a">{{ t('gare.stampa.anteprimaApri') }}</a></figcaption>
      </figure>
      <button type="button" class="sx-btn m-press" :disabled="!docs.length || lavoro" @click="anteprima"><Eye :size="22" aria-hidden="true" /> {{ t('gare.stampa.apriGrande') }}</button>
    </main>
    <div class="fs-bar"><div class="fs-bar-in">
      <button type="button" class="sx-btn sx-btn-main m-press" :disabled="!docs.length || lavoro" @click="scarica"><Printer :size="26" aria-hidden="true" /> {{ t('gare.stampa.scarica') }}</button>
    </div></div>
  </div>
</template>

<script setup>
import { ref, computed, onBeforeUnmount } from 'vue'
import { useI18n } from 'vue-i18n'
import { Check, Users, Flag, Trophy, Heart, List, Eye, Printer, HelpCircle } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import { fipsasApi } from '../../composables/useFipsas.js'

const props = defineProps({ prova: { type: Object, required: true } })
const { t } = useI18n()
const o = computed(() => ({ portrait: t('gare.stampa.verticale'), landscape: t('gare.stampa.orizzontale') }))
const docsDisponibili = computed(() => [
  { id: 'giornata', label: t('gare.stampa.oggiTutti'), sotto: t('gare.stampa.cGiornata'), layout: o.value.portrait, icona: Users, tono: 'gs-o-sun' },
  { id: 'settore', label: t('gare.stampa.unSettore'), sotto: t('gare.stampa.settori'), layout: o.value.landscape, icona: Flag, tono: 'gs-o-gre' },
  { id: 'progressiva', label: t('gare.class.tutteProve'), sotto: t('gare.stampa.cProgressiva'), layout: o.value.landscape, icona: Trophy, tono: 'gs-o-sun' },
  { id: 'squadre', label: t('gare.class.squadre'), sotto: t('gare.stampa.cProgressiva'), layout: o.value.portrait, icona: Heart, tono: 'gs-o-red' },
  { id: 'settori-pieni', label: t('gare.class.pieni'), sotto: t('gare.stampa.chiEDove'), layout: o.value.landscape, icona: List, tono: 'gs-o-sea' },
])
const docs = ref(['settori-pieni', 'settore', 'giornata', 'progressiva', 'squadre'])
const scegli = (id) => { docs.value = docs.value.includes(id) ? docs.value.filter((x) => x !== id) : [...docs.value, id] }
const direttore = ref(props.prova.direttoreDiGara || ''), giudice = ref(props.prova.giudiceDiGara || '')
const ora = new Date().toLocaleString('it-IT', { dateStyle: 'short', timeStyle: 'short' })
const lavoro = ref(false), errore = ref('')

const anteprimaUrl = ref('')
// i documenti seguono l'ordine dell'elenco, non quello dei tocchi
const ordinati = () => docsDisponibili.value.map((d) => d.id).filter((id) => docs.value.includes(id))
const pdfBlob = () => fipsasApi.pdf(props.prova._id, ordinati(), direttore.value, giudice.value)
async function scarica() {
  lavoro.value = true; errore.value = ''
  try {
    const blob = await pdfBlob()
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a'); a.href = url; a.download = `classifiche-prova-${props.prova.provaNumero}.pdf`; a.click()
    setTimeout(() => URL.revokeObjectURL(url), 5000)
  } catch { errore.value = t('gare.stampa.errore') } finally { lavoro.value = false }
}
// Anteprima: lo stesso PDF che si scarica, mostrato in una pagina A4 (verticale) prima della stampa.
async function anteprima() {
  lavoro.value = true; errore.value = ''
  try {
    const blob = await pdfBlob()
    if (anteprimaUrl.value) URL.revokeObjectURL(anteprimaUrl.value)
    anteprimaUrl.value = URL.createObjectURL(blob)
  } catch { errore.value = t('gare.stampa.errore') } finally { lavoro.value = false }
}
onBeforeUnmount(() => { if (anteprimaUrl.value) URL.revokeObjectURL(anteprimaUrl.value) })
</script>

<style scoped>
.gs-fig { margin: 0; display: grid; gap: 8px; }
.gs-a { color: var(--ac); font-weight: 800; text-decoration: underline; text-underline-offset: 3px; }
</style>
