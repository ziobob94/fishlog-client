<template>
  <!-- H2: cinque cose da fare, una alla volta, poi «Altro». -->
  <div>
    <PageHeader :title="prova.manifestazione" :subtitle="`${t('gare.provaN', { n: prova.provaNumero })}, ${giorno}`" back="/gare" fishy="always" tone="gare" />
    <main class="fs-page gs-page gs-nobar">
      <p class="gs-top">{{ t('gare.hub.intro') }}</p>
      <ul class="sx-list">
        <li v-for="(p, i) in passi" :key="p.id" :class="{ 'gs-hi': i === corrente }">
          <RouterLink :to="p.to" class="sx-row m-press">
            <span class="gs-o" :class="p.fatto ? 'gs-o-ok' : i === corrente ? 'gs-o-now' : ''" aria-hidden="true"><Check v-if="p.fatto" :size="26" /><template v-else>{{ i + 1 }}</template></span>
            <span class="sx-rt"><b>{{ p.titolo }}</b><span>{{ p.sotto }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </RouterLink>
        </li>
      </ul>
      <RouterLink :to="principale.to" class="sx-btn sx-btn-main m-press"><component :is="principale.icona" :size="26" aria-hidden="true" /> {{ principale.testo }}</RouterLink>

      <h2 class="sx-h">{{ t('gare.hub.altro') }}</h2>
      <ul class="sx-list">
        <li v-for="a in altro" :key="a.id">
          <component :is="a.to ? RouterLink : 'button'" v-bind="a.to ? { to: a.to } : { type: 'button' }" class="sx-row m-press" @click="a.fa && a.fa()">
            <span class="gs-o" :class="a.tono" aria-hidden="true"><component :is="a.icona" :size="24" /></span>
            <span class="sx-rt"><b>{{ a.titolo }}</b><span>{{ a.sotto }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </component>
        </li>
      </ul>
      <p v-if="!org" class="sx-note">{{ t('gare.hub.soloLettura') }}</p>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Check, ChevronRight, Plus, Dices, Scale, Trophy, Users, BookOpen, Printer, Link2, Copy } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import { fipsasApi, leggiCache } from '../../composables/useFipsas.js'
import { passoCorrente } from '../../utils/gareFlusso.js'

const props = defineProps({ prova: { type: Object, required: true } })
const emit = defineEmits(['duplica'])
const { t } = useI18n()
const org = computed(() => props.prova.ruolo === 'organizer')
const giudice = computed(() => !!props.prova.isJudge)
const base = computed(() => `/gare/${props.prova._id}`)
const giorno = computed(() => new Date(props.prova.data).toLocaleDateString('it-IT', { weekday: 'long', day: 'numeric', month: 'long' }))

const info = ref(leggiCache('concorrenti', props.prova._id) || { concorrenti: [], squadreCompleteN: 0, squadreIncomplete: [] })
const cl = ref(leggiCache('classifiche', props.prova._id) || { settori: [] })
onMounted(async () => {
  try { info.value = await fipsasApi.concorrenti(props.prova._id) } catch { /* resta vuoto: la pagina funziona lo stesso */ }
  try { cl.value = await fipsasApi.classifiche(props.prova._id) } catch { /* idem */ }
})

// senza elenco (niente rete e mai visto) le persone si contano dai settori del sorteggio
const persone = computed(() => info.value.concorrenti.length || cl.value.settori.reduce((s, x) => s + x.totale, 0))
const squadre = computed(() => info.value.squadreCompleteN + info.value.squadreIncomplete.length)
const sorteggiata = computed(() => !!props.prova.sorteggio?.confirmedAt)
const presenti = computed(() => cl.value.settori.flatMap((s) => s.righe).filter((r) => r.stato === 'presente'))
const pesati = computed(() => presenti.value.filter((r) => r.pesato).length)
const tuttiPesati = computed(() => sorteggiata.value && presenti.value.length > 0 && (pesati.value >= presenti.value.length || cl.value.settori.every((s) => s.chiuso)))
const settoriN = computed(() => cl.value.settori.length)

const passi = computed(() => [
  { id: 'prova', to: `${base.value}/prova`, fatto: true, titolo: t('gare.hub.dati'), sotto: props.prova.campoDiGara || t('gare.hub.datiSotto') },
  { id: 'iscritti', to: `${base.value}/iscritti`, fatto: persone.value > 0, titolo: t('gare.hub.chi'), sotto: !persone.value ? t('gare.hub.chiVuoto') : info.value.concorrenti.length ? t('gare.hub.chiSotto', { n: persone.value, s: squadre.value }) : t('gare.hub.chiSoloPersone', { n: persone.value }) },
  { id: 'sorteggio', to: `${base.value}/sorteggio`, fatto: sorteggiata.value, titolo: t('gare.hub.sorteggio'), sotto: sorteggiata.value ? t('gare.hub.sorteggioSotto', { s: settoriN.value, n: props.prova.regole.concorrentiPerSettore }) : t('gare.hub.sorteggioDaFare') },
  { id: 'pesatura', to: `${base.value}/pesatura`, fatto: tuttiPesati.value, titolo: t('gare.hub.pesatura'), sotto: !sorteggiata.value ? t('gare.hub.pesaturaPrima') : tuttiPesati.value ? t('gare.hub.pesaturaFinita', { a: pesati.value, b: presenti.value.length }) : t('gare.hub.pesaturaSotto', { a: pesati.value, b: presenti.value.length }) },
  { id: 'classifiche', to: `${base.value}/classifiche`, fatto: false, titolo: t('gare.hub.classifica'), sotto: tuttiPesati.value ? t('gare.hub.classificaPronta') : t('gare.hub.classificaPrima') },
])
// il primo passo da fare è quello evidenziato, e il bottone in fondo ci porta lì
const corrente = computed(() => passoCorrente({ persone: persone.value, sorteggiata: sorteggiata.value, tuttiPesati: tuttiPesati.value }))
const principale = computed(() => {
  const b = base.value
  switch (corrente.value) {
    case 1: return { to: org.value ? `${b}/aggiungi` : `${b}/iscritti`, icona: org.value ? Plus : Users, testo: org.value ? t('gare.hub.aggiungi') : t('gare.hub.vediChi') }
    case 2: return { to: `${b}/sorteggio`, icona: Dices, testo: org.value ? t('gare.hub.faiSorteggio') : t('gare.hub.vediSorteggio') }
    case 3: return { to: `${b}/pesatura`, icona: Scale, testo: giudice.value ? t('gare.hub.continua') : t('gare.hub.vediPesatura') }
    default: return { to: `${b}/classifiche`, icona: Trophy, testo: t('gare.hub.vediClassifica') }
  }
})

const altro = computed(() => {
  const b = base.value
  const l = [
    { id: 'giudici', to: `${b}/giudici`, icona: Users, tono: 'gs-o-sea', titolo: t('gare.giudici.titolo'), sotto: t('gare.hub.giudiciSotto', { n: props.prova.giudiciElenco?.length ?? props.prova.giudici ?? 0 }, props.prova.giudiciElenco?.length ?? props.prova.giudici ?? 0) },
    { id: 'regole', to: `${b}/regole`, icona: BookOpen, tono: 'gs-o-sun', titolo: t('gare.hub.regole'), sotto: t('gare.hub.regoleSotto') },
    { id: 'stampa', to: `${b}/stampa`, icona: Printer, tono: 'gs-o-gre', titolo: t('gare.hub.stampa'), sotto: t('gare.hub.stampaSotto') },
    { id: 'link', to: `${b}/link`, icona: Link2, tono: 'gs-o-sun', titolo: t('gare.hub.link'), sotto: props.prova.isPublic ? t('gare.hub.linkAcceso') : t('gare.hub.linkSpento') },
  ]
  if (org.value) l.push({ id: 'duplica', fa: () => emit('duplica'), icona: Copy, tono: 'gs-o-red', titolo: t('gare.hub.copia'), sotto: t('gare.hub.copiaSotto') })
  return l
})
</script>
