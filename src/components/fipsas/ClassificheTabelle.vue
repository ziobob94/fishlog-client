<template>
  <!-- Le classifiche (H6, e H15 sulla pagina per tutti): un elenco semplice per vista; «Tutte le colonne» mostra le tabelle complete.
       Riceve solo i dati calcolati dal server. -->
  <section class="gs-cl">
    <div class="sx-seg" role="radiogroup" :aria-label="t('gare.classifiche.titolo')">
      <button v-for="v in viste" :key="v.id" type="button" role="radio" :aria-checked="vista === v.id" @click="vista = v.id">{{ v.label }}</button>
    </div>

    <p v-if="data.aggiornato" class="sx-note">{{ t('gare.classifiche.aggiornata', { ora }) }}</p>

    <div v-if="vista === 'settore' && data.settori.length" class="sx-seg" role="radiogroup" :aria-label="t('gare.settore')">
      <button v-for="s in data.settori" :key="s.lettera" type="button" role="radio" :aria-checked="lettera === s.lettera" @click="lettera = s.lettera">{{ t('gare.settoreN', { l: s.lettera }) }}</button>
    </div>

    <p v-if="vuoto" class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ t('gare.classifiche.vuoto') }}</span></p>

    <!-- elenco semplice -->
    <template v-else-if="!colonne">
      <ul v-if="vista === 'giornata'" class="gs-rank" :aria-label="titoli.giornata || t('gare.classifiche.giornata')">
        <li v-for="r in data.giornata" :key="r.id" :class="{ top: r.classe === 1, me: r.id === meId }">
          <span class="gs-num">{{ r.classe }}</span><GaraAvatar :name="r.nome || r.cognome" />
          <span class="sx-rt"><b>{{ nomeDi(r) }}</b><span>{{ dettaglio(r) }}<span v-if="r.cappotto" class="gs-tag">{{ t('gare.cappotto') }}</span><span v-if="r.stato !== 'presente'" class="gs-tag gs-tag-dg">{{ t(`gare.stato.${r.stato}`) }}</span></span><span v-if="r.societa">{{ r.societa }}</span></span>
          <span class="gs-pen"><span class="sr-only">{{ t('gare.col.penEff') }} </span>{{ fmtPos(r.penalita) }}</span>
        </li>
      </ul>

      <ul v-else-if="vista === 'settore'" class="gs-rank" :aria-label="titoli.settore || t('gare.classifiche.settoreTitolo', { l: lettera })">
        <li v-for="r in settoreCorrente.righe" :key="r.id" :class="{ top: r.penalita === 1, me: r.id === meId }">
          <span class="gs-num">{{ r.penalita === null ? '–' : fmtPos(r.penalita) }}</span><GaraAvatar :name="r.nome || r.cognome" />
          <span class="sx-rt"><b>{{ nomeDi(r) }}</b><span>{{ r.pesato ? dettaglio(r) : (r.stato !== 'presente' ? '' : t('gare.pesatura.nonPesato')) }}<span v-if="ex(r.penalita)" class="gs-tag">{{ t('gare.exaequo') }}</span><span v-if="r.cappotto" class="gs-tag">{{ t('gare.cappotto') }}</span><span v-if="r.stato !== 'presente'" class="gs-tag gs-tag-dg">{{ t(`gare.stato.${r.stato}`) }}</span></span><span v-if="r.societa">{{ r.societa }}</span></span>
          <span class="gs-pen">{{ fmtPunti(r.punteggio) }}<small>{{ t('gare.class.punti') }}</small></span>
        </li>
      </ul>

      <ul v-else-if="vista === 'progressiva'" class="gs-rank" :aria-label="titoli.progressiva || t('gare.classifiche.progressiva')">
        <li v-for="r in data.progressiva" :key="r.classe + r.cognome + r.nome" :class="{ top: r.classe === 1 }">
          <span class="gs-num">{{ r.classe }}</span><GaraAvatar :name="r.nome || r.cognome" />
          <span class="sx-rt"><b>{{ nomeDi(r) }}</b><span>{{ t('gare.class.pesciPunti', { c: r.catture, p: fmtPunti(r.punteggioTot) }) }}</span><span>{{ t('gare.class.piazzamenti', { p: r.piazzProve.map(fmtPos).join(' - ') }) }}<template v-if="r.societa"> · {{ r.societa }}</template></span></span>
          <span class="gs-pen"><span class="sr-only">{{ t('gare.col.piazzTot') }} </span>{{ fmtPos(r.piazzTot) }}</span>
        </li>
      </ul>

      <ul v-else-if="vista === 'squadre'" class="gs-rank" :aria-label="titoli.squadre || t('gare.classifiche.squadre')">
        <li v-for="r in data.squadre" :key="r.classe + r.societa + r.squadra" :class="{ top: r.classe === 1 }">
          <span class="gs-num">{{ r.classe }}</span><span class="gs-av gs-av-1" aria-hidden="true">{{ r.squadra }}</span>
          <span class="sx-rt"><b>{{ r.societa || '–' }}<span v-if="r.incompleta" class="gs-tag gs-tag-dg">{{ t('gare.squadraIncompleta') }}</span></b><span>{{ t('gare.class.squadraPeso', { s: r.squadra, p: fmtPunti(r.peso) }) }}</span><span>{{ t('gare.class.penProve', { p: r.penaliteProve.map(fmtPos).join(' - ') }) }}</span></span>
          <span class="gs-pen"><span class="sr-only">{{ t('gare.col.penEff') }} </span>{{ fmtPos(r.penalita) }}</span>
        </li>
      </ul>

      <div v-else class="gs-cards">
        <div v-for="s in data.settori" :key="s.lettera" class="sx-card">
          <h3 class="sx-t">{{ t('gare.settoreN', { l: s.lettera }) }} <small>{{ s.totale }}/{{ s.capacita }}</small></h3>
          <ol>
            <li v-for="r in [...s.righe].sort((a, b) => a.gara - b.gara)" :key="r.id"><span>{{ r.gara }}</span>{{ nomeDi(r) }}</li>
          </ol>
        </div>
      </div>
    </template>

    <!-- tutte le colonne -->
    <div v-else-if="vista === 'settore'" class="gs-scroll" tabindex="0" :aria-label="titoli.settore || t('gare.classifiche.settoreTitolo', { l: lettera })">
      <table class="gs-tbl">
        <caption class="sr-only">{{ titoli.settore || t('gare.classifiche.settoreTitolo', { l: lettera }) }}</caption>
        <thead><tr>
          <th scope="col" class="n">{{ t('gare.col.posto') }}</th><th scope="col" class="n">{{ t('gare.col.gara') }}</th><th scope="col">{{ t('gare.col.concorrente') }}</th><th scope="col">{{ t('gare.col.societa') }}</th>
          <th scope="col" class="n">{{ t('gare.col.conversione') }}</th><th scope="col" class="n">{{ t('gare.col.catture') }}</th><th scope="col" class="n">{{ t('gare.col.bonus') }}</th>
          <th scope="col" class="n">{{ t('gare.col.punteggio') }}</th><th scope="col" class="n">{{ t('gare.col.penalita') }}</th><th scope="col">{{ t('gare.col.sq') }}</th>
        </tr></thead>
        <tbody>
          <tr v-for="r in settoreCorrente.righe" :key="r.id" :class="{ me: r.id === meId }">
            <td class="n">{{ fmtPos(r.penalita) }}<span v-if="ex(r.penalita)" class="gs-tag">{{ t('gare.exaequo') }}</span><span v-if="r.cappotto" class="gs-tag">{{ t('gare.cappotto') }}</span><span v-if="r.stato !== 'presente'" class="gs-tag gs-tag-dg">{{ t(`gare.stato.${r.stato}`) }}</span></td>
            <td class="n">{{ r.gara }}</td><td>{{ nomeDi(r) }}</td><td>{{ r.societa }}</td>
            <td class="n">{{ fmtPunti(r.conversione) }}</td><td class="n">{{ r.catture }}</td><td class="n">{{ fmtPunti(r.bonus) }}</td>
            <td class="n">{{ fmtPunti(r.punteggio) }}</td><td class="n">{{ fmtPos(r.penalita) }}</td><td>{{ r.squadra }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else-if="vista === 'giornata'" class="gs-scroll" tabindex="0" :aria-label="titoli.giornata || t('gare.classifiche.giornata')">
      <table class="gs-tbl">
        <caption class="sr-only">{{ titoli.giornata || t('gare.classifiche.giornata') }}</caption>
        <thead><tr><th scope="col" class="n">{{ t('gare.col.class') }}</th><th scope="col">{{ t('gare.col.cognome') }}</th><th scope="col">{{ t('gare.col.nome') }}</th><th scope="col">{{ t('gare.col.societa') }}</th><th scope="col" class="n">{{ t('gare.col.penEff') }}</th><th scope="col" class="n">{{ t('gare.col.peso') }}</th></tr></thead>
        <tbody>
          <tr v-for="r in data.giornata" :key="r.id" :class="{ me: r.id === meId }">
            <td class="n">{{ r.classe }}</td><td>{{ r.cognome }}</td><td>{{ r.nome }}</td><td>{{ r.societa }}</td><td class="n">{{ fmtPos(r.penalita) }}</td><td class="n">{{ fmtPunti(r.punteggio) }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else-if="vista === 'progressiva'" class="gs-scroll" tabindex="0" :aria-label="titoli.progressiva || t('gare.classifiche.progressiva')">
      <table class="gs-tbl">
        <caption class="sr-only">{{ titoli.progressiva || t('gare.classifiche.progressiva') }}</caption>
        <thead><tr><th scope="col" class="n">{{ t('gare.col.class') }}</th><th scope="col">{{ t('gare.col.concorrente') }}</th><th scope="col">{{ t('gare.col.societa') }}</th><th scope="col" class="n">{{ t('gare.col.piazzTot') }}</th><th scope="col" class="n">{{ t('gare.col.piazzProve') }}</th><th scope="col" class="n">{{ t('gare.col.punteggioTot') }}</th><th scope="col" class="n">{{ t('gare.col.catturaTot') }}</th></tr></thead>
        <tbody>
          <tr v-for="r in data.progressiva" :key="r.classe + r.cognome + r.nome">
            <td class="n">{{ r.classe }}</td><td>{{ nomeDi(r) }}</td><td>{{ r.societa }}</td><td class="n">{{ fmtPos(r.piazzTot) }}</td><td class="n">{{ r.piazzProve.map(fmtPos).join(' - ') }}</td><td class="n">{{ fmtPunti(r.punteggioTot) }}</td><td class="n">{{ r.catture }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else-if="vista === 'squadre'" class="gs-scroll" tabindex="0" :aria-label="titoli.squadre || t('gare.classifiche.squadre')">
      <table class="gs-tbl">
        <caption class="sr-only">{{ titoli.squadre || t('gare.classifiche.squadre') }}</caption>
        <thead><tr><th scope="col" class="n">{{ t('gare.col.class') }}</th><th scope="col">{{ t('gare.col.societa') }}</th><th scope="col">{{ t('gare.col.sq') }}</th><th scope="col" class="n">{{ t('gare.col.penEffShort') }}</th><th scope="col" class="n">{{ t('gare.col.penProve') }}</th><th scope="col" class="n">{{ t('gare.col.pesoTot') }}</th></tr></thead>
        <tbody>
          <tr v-for="r in data.squadre" :key="r.classe + r.societa + r.squadra">
            <td class="n">{{ r.classe }}</td><td>{{ r.societa }}<span v-if="r.incompleta" class="gs-tag gs-tag-dg">{{ t('gare.squadraIncompleta') }}</span></td><td>{{ r.squadra }}</td>
            <td class="n">{{ fmtPos(r.penalita) }}</td><td class="n">{{ r.penaliteProve.map(fmtPos).join(' - ') }}</td><td class="n">{{ fmtPunti(r.peso) }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-else class="gs-cards">
      <div v-for="s in data.settori" :key="s.lettera" class="sx-card">
        <h3 class="sx-t">{{ t('gare.settoreN', { l: s.lettera }) }} <small>{{ s.totale }}/{{ s.capacita }}</small></h3>
        <ol>
          <li v-for="r in [...s.righe].sort((a, b) => a.gara - b.gara)" :key="r.id"><span>{{ r.gara }}</span>{{ nomeDi(r) }}</li>
        </ol>
      </div>
    </div>

    <p v-if="!vuoto && vista !== 'pieni'" class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ t(`gare.class.tip.${vista}`) }}</span></p>
    <p class="sx-note">{{ t('gare.classifiche.legenda') }} <template v-if="ordine">{{ ordine }}</template></p>

    <slot name="azioni" />
    <button v-if="vista !== 'pieni'" type="button" class="sx-btn m-press" :aria-pressed="colonne" @click="colonne = !colonne"><component :is="colonne ? Rows3 : List" :size="22" aria-hidden="true" /> {{ colonne ? t('gare.class.pocheColonne') : t('gare.class.tutteColonne') }}</button>
    <slot name="fine" />
  </section>
</template>

<script setup>
import { computed, ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { HelpCircle, List, Rows3 } from 'lucide-vue-next'
import GaraAvatar from './GaraAvatar.vue'
import { fmtPos, fmtPunti } from '../../utils/fipsas.js'
import { deskSide } from '../../composables/useDeskSide.js'

// Le quattro classifiche (settore, giornata, progressiva individuale, progressiva squadre) più «settori pieni».
// Usata sia nell'area riservata sia nella pagina pubblica: riceve solo i dati calcolati dal server.
const props = defineProps({ data: { type: Object, required: true }, titoli: { type: Object, default: () => ({}) }, meId: { type: String, default: '' }, inizio: { type: String, default: 'giornata' } })
const { t } = useI18n()

const vista = ref(props.inizio)
const colonne = ref(deskSide.value)   // sul computer (P4) la classifica si apre con tutte le colonne
const lettera = ref(props.data.settori?.[0]?.lettera || 'A')
watch(() => props.data, (d) => { if (!d.settori?.some((s) => s.lettera === lettera.value)) lettera.value = d.settori?.[0]?.lettera || 'A' })

const viste = computed(() => [
  { id: 'giornata', label: t('gare.class.oggi') }, { id: 'progressiva', label: t('gare.class.tutteProve') }, { id: 'squadre', label: t('gare.class.squadre') },
  { id: 'settore', label: t('gare.class.unSettore') }, { id: 'pieni', label: t('gare.class.pieni') },
])
const settoreCorrente = computed(() => props.data.settori.find((s) => s.lettera === lettera.value) || { righe: [] })
const ora = computed(() => (props.data.aggiornato ? new Date(props.data.aggiornato).toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit' }) : ''))
const vuoto = computed(() => {
  if (vista.value === 'pieni') return false
  if (vista.value === 'settore') return !settoreCorrente.value.righe.some((r) => r.pesato || r.stato !== 'presente')
  if (vista.value === 'giornata') return !props.data.giornata.length
  if (vista.value === 'progressiva') return !props.data.progressiva.length
  return !props.data.squadre.length
})
const ordine = computed(() => ({ giornata: t('gare.classifiche.ordineGiornata'), progressiva: t('gare.classifiche.ordineProgressiva'), squadre: t('gare.classifiche.ordineSquadre') }[vista.value] || ''))
const nomeDi = (c) => [c.nome, c.cognome].filter(Boolean).join(' ')
const dettaglio = (r) => `${t('gare.pesa.pesciN', { n: r.catture }, r.catture)}, ${t('gare.pesa.grammiN', { n: fmtPunti(r.grammi) })}`
// pari merito: stesso posto medio mostrato a più concorrenti (es. 4,5)
const ex = (p) => p !== null && Number.isFinite(p) && !Number.isInteger(p)
</script>

<style scoped>
.gs-cl { display: grid; gap: 16px; min-width: 0; }
.sx-t small { font-weight: 700; color: var(--fg2); font-size: .95rem; }
</style>
