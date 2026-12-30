<template>
  <!-- H3: chi partecipa, raggruppato per squadra. Con ?c=<id> si apre H11: c'è, assente, retrocesso, escluso. -->
  <div v-if="persona">
    <PageHeader :title="nomeDi(persona)" :subtitle="sottoPersona" :back="`/gare/${prova._id}/iscritti`" fishy="always" tone="gare" />
    <main class="fs-page gs-page">
      <p v-if="!org" class="sx-tip"><Lock :size="22" aria-hidden="true" /> <span>{{ t('gare.soloOrganizzatore') }}</span></p>
      <ul class="gs-choices" role="radiogroup" :aria-label="t('gare.col.stato')">
        <li v-for="s in stati" :key="s.id">
          <button type="button" class="gs-choice m-press" :class="{ on: nuovoStato === s.id }" role="radio" :aria-checked="nuovoStato === s.id" :disabled="!org" @click="nuovoStato = s.id">
            <span class="gs-o" :class="s.tono" aria-hidden="true"><component :is="s.icona" :size="24" /></span>
            <span class="sx-rt"><b>{{ t(`gare.stato.${s.id}`) }}</b><span>{{ t(`gare.statoDesc.${s.id}`) }}</span></span>
            <span class="gs-radio" aria-hidden="true"><Check :size="22" :stroke-width="3" /></span>
          </button>
        </li>
      </ul>
      <ul class="sx-kv"><li><span>{{ t('gare.col.societa') }}</span><b>{{ persona.societa || '–' }}</b></li></ul>
      <button v-if="org && !bloccato" type="button" class="sx-btn gs-del m-press" :disabled="lavoro" @click="togli"><Trash2 :size="22" aria-hidden="true" /> {{ t('gare.chi.togli') }}</button>
      <p v-else-if="org" class="sx-note">{{ t('gare.chi.toglierePrima') }}</p>
    </main>
    <div v-if="org" class="fs-bar"><div class="fs-bar-in">
      <button type="button" class="sx-btn sx-btn-main m-press" :disabled="lavoro" @click="salvaStato"><Check :size="26" aria-hidden="true" /> {{ t('common.save') }}</button>
    </div></div>
  </div>

  <div v-else>
    <PageHeader :title="t('gare.hub.chi')" :subtitle="sotto" :back="`/gare/${prova._id}`" fishy="always" tone="gare" />
    <main class="fs-page gs-page gs-nobar">
      <RouterLink v-if="org && !bloccato" :to="`/gare/${prova._id}/aggiungi`" class="sx-btn sx-btn-main m-press"><Plus :size="26" aria-hidden="true" /> {{ t('gare.hub.aggiungi') }}</RouterLink>
      <p v-else-if="org" class="sx-tip"><Lock :size="22" aria-hidden="true" /> <span>{{ t('gare.iscritti.bloccato') }}</span></p>

      <label class="gs-search"><Search :size="22" aria-hidden="true" /><input v-model="filtro" class="fs-inp" type="search" :placeholder="t('gare.chi.cerca')" :aria-label="t('gare.iscritti.cerca')" /></label>
      <div class="gs-tiles">
        <div><b>{{ info.concorrenti.length }}</b><span>{{ t('gare.chi.persone') }}</span></div>
        <div><b>{{ info.squadreCompleteN }}</b><span>{{ t('gare.chi.squadreComplete') }}</span></div>
        <div><b>{{ info.senzaSquadra }}</b><span>{{ t('gare.chi.daSoli') }}</span></div>
      </div>
      <p class="sx-note">{{ t('gare.chi.nota') }}</p>
      <p v-for="s in info.squadreIncomplete" :key="s.societa + s.squadra" class="sx-tip" role="alert"><AlertTriangle :size="22" aria-hidden="true" /> <span>{{ t('gare.iscritti.incompleta', { sq: s.squadra, societa: s.societa, n: s.componenti, tot: s.richiesti }) }}</span></p>

      <div v-if="caricamento" class="state-center"><div class="m-spinner"></div></div>
      <p v-else-if="fallito" class="fs-banner fs-banner-dg" role="alert"><AlertTriangle :size="22" aria-hidden="true" /><span>{{ t('common.error') }}</span><button type="button" @click="carica">{{ t('common.retry') }}</button></p>
      <p v-else-if="!info.concorrenti.length" class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ t('gare.iscritti.vuoto') }}</span></p>
      <p v-else-if="!visibili.length" class="sx-note" role="status">{{ t('gare.chi.nessunRisultato') }}</p>
      <template v-for="g in visibili" :key="g.chiave">
        <h2 class="sx-h">{{ g.titolo }}</h2>
        <ul class="sx-list">
          <li v-for="c in g.righe" :key="c._id">
            <component :is="org ? RouterLink : 'div'" v-bind="org ? { to: { query: { c: c._id } } } : {}" class="sx-row gs-nowrap" :class="{ 'm-press': org }">
              <GaraAvatar :name="c.nome || c.cognome" />
              <span class="sx-rt"><b>{{ nomeDi(c) }}</b><span>{{ sottoRiga(c) }}</span></span>
              <span class="gs-st" :class="`gs-st-${c.stato === 'presente' ? 'ok' : c.stato === 'retrocesso' ? 'sun' : 'dg'}`">{{ c.stato === 'presente' ? t('gare.stato.presenteBreve') : t(`gare.stato.${c.stato}`) }}</span>
            </component>
          </li>
        </ul>
      </template>
      <button v-if="altre > 0" type="button" class="sx-btn m-press" @click="tutte = true"><ChevronDown :size="22" aria-hidden="true" /> {{ t('gare.chi.altre', { n: altre }) }}</button>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Plus, Search, Lock, Check, X, ChevronDown, Trash2, AlertTriangle, HelpCircle } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import GaraAvatar from './GaraAvatar.vue'
import { fipsasApi, leggiCache } from '../../composables/useFipsas.js'
import { useToast } from '../../composables/useToast.js'
import { confirmDialog } from '../../composables/useConfirm.js'
import { raggruppaPerSquadra } from '../../utils/gareFlusso.js'

const props = defineProps({ prova: { type: Object, required: true } })
const emit = defineEmits(['cambiato'])
const { t } = useI18n()
const route = useRoute(), router = useRouter()
const { toast } = useToast()
const org = computed(() => props.prova.ruolo === 'organizer')
const bloccato = computed(() => !!props.prova.sorteggio?.confirmedAt)

const info = ref(leggiCache('concorrenti', props.prova._id) || { concorrenti: [], squadreIncomplete: [], squadreCompleteN: 0, societa: 0, senzaSquadra: 0 })
const caricamento = ref(!info.value.concorrenti.length), fallito = ref(false)
async function carica() {
  caricamento.value = !info.value.concorrenti.length; fallito.value = false
  try { info.value = await fipsasApi.concorrenti(props.prova._id) } catch { fallito.value = true } finally { caricamento.value = false }
}
onMounted(carica)

const nomeDi = (c) => [c.nome, c.cognome].filter(Boolean).join(' ')
const sotto = computed(() => t('gare.chi.sotto', { n: info.value.concorrenti.length, s: info.value.squadreCompleteN + info.value.squadreIncomplete.length, c: info.value.societa }))
const sottoRiga = (c) => [c.numeroGara != null ? t('gare.chi.numero', { n: c.numeroGara }) : '', c.settore ? t('gare.settoreN', { l: c.settore }) : '', c.squadra === '*' ? c.societa : ''].filter(Boolean).join(' · ')

// ── elenco per squadra ──
const filtro = ref(''), tutte = ref(false)
const gruppi = computed(() => raggruppaPerSquadra(info.value.concorrenti, filtro.value, { daSoli: t('gare.chi.daSoliTitolo'), squadra: (societa, sq) => t('gare.chi.squadra', { societa, sq }) }))
const mostraTutte = computed(() => tutte.value || !!filtro.value.trim())
const visibili = computed(() => (mostraTutte.value ? gruppi.value : gruppi.value.slice(0, 2)))
const altre = computed(() => (mostraTutte.value ? 0 : Math.max(0, gruppi.value.length - 2)))

// ── H11: una persona ──
const persona = computed(() => (route.query.c ? info.value.concorrenti.find((c) => c._id === route.query.c) : null))
const stati = [
  { id: 'presente', icona: Check, tono: 'gs-o-sun' }, { id: 'assente', icona: X, tono: 'gs-o-red' },
  { id: 'retrocesso', icona: ChevronDown, tono: 'gs-o-sun' }, { id: 'escluso', icona: Lock, tono: 'gs-o-dg' },
]
const nuovoStato = ref('presente'), lavoro = ref(false)
const sottoPersona = computed(() => (persona.value ? [persona.value.squadra && persona.value.squadra !== '*' ? t('gare.chi.squadraCorta', { s: persona.value.squadra }) : t('gare.chi.senzaSquadra'), persona.value.settore ? t('gare.chi.settore', { l: persona.value.settore }) : '', persona.value.numeroGara != null ? t('gare.chi.numero', { n: persona.value.numeroGara }).toLowerCase() : ''].filter(Boolean).join(', ') : ''))
watch(persona, (p) => { if (p) nuovoStato.value = p.stato }, { immediate: true })
const indietro = () => router.push(`/gare/${props.prova._id}/iscritti`)
async function salvaStato() {
  lavoro.value = true
  try {
    await fipsasApi.patchConcorrente(props.prova._id, persona.value._id, { stato: nuovoStato.value })
    persona.value.stato = nuovoStato.value
    toast(t('gare.chi.salvato'), { type: 'success' }); emit('cambiato'); indietro()
  } catch (e) { toast(e.response?.data?.error || t('common.error'), { type: 'danger' }) } finally { lavoro.value = false }
}
async function togli() {
  if (!(await confirmDialog(t('gare.chi.togliAvviso', { nome: nomeDi(persona.value) }), { title: t('gare.chi.togli'), confirmLabel: t('gare.chi.togli') }))) return
  lavoro.value = true
  try { await fipsasApi.delConcorrente(props.prova._id, persona.value._id); emit('cambiato'); await carica(); indietro() }
  catch (e) { toast(e.response?.data?.error || t('common.error'), { type: 'danger' }) } finally { lavoro.value = false }
}
</script>
