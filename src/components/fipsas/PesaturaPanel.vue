<template>
  <!-- H5: la pesata di una persona (?c=<id>). -->
  <div v-if="riga">
    <PageHeader :title="t('gare.hub.pesatura')" :subtitle="t('gare.pesa.sottoPersona', { l: riga.lettera, n: posizione, tot: totalePersone })" :back="`/gare/${prova._id}/pesatura`" :fishy="false" tone="gare" />
    <main class="fs-page gs-page fs-tall">
      <div class="gs-who">
        <GaraAvatar :name="riga.nome || riga.cognome" large />
        <span class="sx-rt"><b>{{ nomeDi(riga) }}</b><span>{{ [t('gare.pesa.posto', { n: postoNelSettore }), riga.squadra && riga.squadra !== '*' ? t('gare.pesa.squadra', { s: riga.squadra }) : t('gare.pesa.senzaSquadra')].join(', ') }}</span><span>{{ [t('gare.chi.numero', { n: riga.gara }), riga.societa].filter(Boolean).join(' · ') }}</span></span>
      </div>
      <GaraStepper v-model="val.catture" id="p-catture" :label="t('gare.pesa.presi')" :unit="t('gare.pesa.pesci', val.catture)" :min="0" :max="999" />
      <GaraStepper v-model="val.catturaValide" id="p-valide" :label="t('gare.pesa.valgono')" :unit="t('gare.pesa.pesci', val.catturaValide)" :min="0" :max="val.catture" />
      <label class="gs-field"><span class="fs-lab">{{ t('gare.pesa.quantoPesano') }}</span>
        <span class="fs-inp-ic"><Scale :size="22" aria-hidden="true" /><input v-model.number="val.grammi" class="fs-inp" type="number" inputmode="numeric" min="0" :placeholder="t('gare.pesa.grammiPh')" /></span></label>
      <div>
        <label class="gs-field"><span class="fs-lab">{{ t('gare.pesa.puntiPiu') }}</span>
          <span class="fs-inp-ic"><Plus :size="22" aria-hidden="true" /><input v-model.number="val.bonus" class="fs-inp" type="number" inputmode="numeric" min="0" aria-describedby="p-bonus-h" @input="manuale = true" /></span></label>
        <p id="p-bonus-h" class="fs-hint">{{ manuale ? t('gare.pesa.bonusManuale') : t('gare.pesa.bonusAuto', { n: regole.bonusPerCattura }) }}</p>
        <button v-if="manuale" type="button" class="gs-linkbtn m-press" @click="ripristinaBonus">{{ t('gare.pesatura.calcolaBonus') }}</button>
      </div>
      <div class="gs-result" aria-live="polite">
        <div><span>{{ t('gare.pesa.punteggio') }}</span><b>{{ fmtPunti(anteprima.punteggio) }}</b></div>
        <div><span>{{ t('gare.pesa.postoSettore') }}</span><b>{{ anteprima.posto === null ? '–' : `${fmtPos(anteprima.posto)}°` }}</b></div>
      </div>
      <p v-if="errore" class="fs-err" role="alert">{{ errore }}</p>
      <div class="fs-two">
        <button type="button" class="sx-btn m-press" :disabled="lavoro" @click="cappotto"><X :size="22" aria-hidden="true" /> {{ t('gare.pesa.niente') }}</button>
        <button v-if="riga.pesato" type="button" class="sx-btn m-press" :disabled="lavoro" @click="annulla"><Undo2 :size="22" aria-hidden="true" /> {{ t('gare.pesa.annulla') }}</button>
      </div>
    </main>
    <div class="fs-bar"><div class="fs-bar-in">
      <button type="button" class="sx-btn sx-btn-main m-press" :disabled="lavoro" @click="salva"><Check :size="26" aria-hidden="true" /> {{ prossimo ? t('gare.pesa.salvaProssimo') : t('common.save') }}</button>
      <button v-if="precedente" type="button" class="fs-link" @click="vaiA(precedente)">{{ t('gare.pesa.tornaPrima') }}</button>
    </div></div>
  </div>

  <!-- H12: la pesatura di un settore. -->
  <div v-else>
    <PageHeader :title="t('gare.hub.pesatura')" :subtitle="t('gare.pesa.sottoTutti', { a: pesatiTot, b: totaleTot })" :back="`/gare/${prova._id}`" fishy="always" tone="gare" />
    <main class="fs-page gs-page gs-nobar">
      <p v-if="!sorteggiata" class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ t('gare.pesatura.senzaSorteggio') }}</span></p>
      <template v-else>
        <div v-if="caricamento" class="state-center"><div class="m-spinner"></div></div>
        <p v-else-if="fallito" class="fs-banner fs-banner-dg" role="alert"><AlertTriangle :size="22" aria-hidden="true" /><span>{{ t('common.error') }}</span><button type="button" @click="carica">{{ t('common.retry') }}</button></p>
        <template v-else-if="settori.length">
          <div class="sx-seg" role="radiogroup" :aria-label="t('gare.settore')">
            <button v-for="s in settori" :key="s.lettera" type="button" role="radio" :aria-checked="corrente === s.lettera" @click="corrente = s.lettera">{{ t('gare.settoreN', { l: s.lettera }) }}</button>
          </div>
          <p class="gs-sky" role="status"><WifiOff :size="22" aria-hidden="true" /> <span><b v-if="!online">{{ t('gare.pesa.seiOffline') }} </b>{{ t('gare.pesa.senzaRete', { n: inCoda }) }}</span></p>
          <div class="fs-fl"><h2 class="sx-h">{{ t('gare.settoreN', { l: corrente }) }}</h2><b>{{ t('gare.pesa.sottoSettore', { a: sett.pesati, b: sett.totale }) }}</b></div>
          <p v-if="sett.chiuso" class="sx-tip"><Lock :size="22" aria-hidden="true" /> <span>{{ t('gare.pesatura.chiuso') }}</span></p>
          <ul class="sx-list" :aria-label="t('gare.pesatura.elenco', { l: corrente })">
            <li v-for="r in righeVista" :key="r.id" :class="{ 'gs-hi': r.id === prossimoId && puoModificare }">
              <component :is="puoModificare ? 'button' : 'div'" class="sx-row gs-nowrap" :class="{ 'm-press': puoModificare, 'gs-row-static': !puoModificare }" :type="puoModificare ? 'button' : undefined" @click="puoModificare && vaiA(r.id)">
                <span class="gs-num">{{ r.gara }}</span>
                <GaraAvatar v-if="r.pesato || r.stato !== 'presente'" :name="r.nome || r.cognome" />
                <span v-else class="gs-o" aria-hidden="true"><Users :size="24" /></span>
                <span class="sx-rt"><b>{{ nomeDi(r) }}</b><span>{{ sotto(r) }}</span></span>
                <span class="gs-st" :class="`gs-st-${destra(r).tono}`">{{ destra(r).testo }}</span>
              </component>
            </li>
          </ul>
          <button v-if="giudice && !sett.chiuso" type="button" class="sx-btn m-press" :disabled="!!inCoda" @click="chiudi"><Lock :size="22" aria-hidden="true" /> {{ t('gare.pesa.chiudiSettore', { l: corrente }) }}</button>
          <button v-else-if="giudice && sett.chiuso" type="button" class="sx-btn m-press" @click="riapri"><Unlock :size="22" aria-hidden="true" /> {{ t('gare.pesatura.riapri') }}</button>
          <p class="sx-note gs-center">{{ t('gare.pesa.nota') }}</p>
          <p v-if="!giudice" class="sx-note gs-center">{{ t('gare.giudici.solo') }}</p>
        </template>
        <p v-else class="sx-note">{{ t('gare.pesatura.senzaSorteggio') }}</p>
      </template>
    </main>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { WifiOff, Scale, Plus, X, Undo2, Check, Lock, Unlock, Users, AlertTriangle, HelpCircle } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import GaraAvatar from './GaraAvatar.vue'
import GaraStepper from './GaraStepper.vue'
import { fipsasApi, leggiCache, salvaPesata, fmtPos, fmtPunti } from '../../composables/useFipsas.js'
import { useOfflineStore } from '../../stores/offline.js'
import { useToast } from '../../composables/useToast.js'
import { confirmDialog } from '../../composables/useConfirm.js'
import { classificaSettore, conversione, bonusSuggerito } from '../../shared/fipsas/calc.ts'
import api from '../../utils/api.js'
import { prossimoInElenco, prossimoDopo, precedenteDi } from '../../utils/gareFlusso.js'

const props = defineProps({ prova: { type: Object, required: true } })
const emit = defineEmits(['cambiato'])
const { t } = useI18n()
const route = useRoute(), router = useRouter()
const { toast } = useToast()
const offline = useOfflineStore()

const sorteggiata = computed(() => !!props.prova.sorteggio?.confirmedAt)
const giudice = computed(() => !!props.prova.isJudge)
const online = computed(() => offline.online)
const mie = (i) => i.meta?.kind === 'fipsas-pesata' && i.meta.provaId === props.prova._id
const inCoda = computed(() => offline.outbox.filter((i) => mie(i) && i.status !== 'error').length)
const nomeDi = (c) => [c.nome, c.cognome].filter(Boolean).join(' ')

const dati = ref(leggiCache('classifiche', props.prova._id) || { settori: [] })
let iniziato = false
const corrente = ref('A'), caricamento = ref(!dati.value.settori.length), fallito = ref(false)
// valori scritti in locale (anche offline) in attesa del server: id concorrente -> pesata
const locale = reactive({})
const settori = computed(() => dati.value.settori)
const sett = computed(() => settori.value.find((s) => s.lettera === corrente.value) || { righe: [], pesati: 0, totale: 0, chiuso: false })
const puoModificare = computed(() => giudice.value && !sett.value.chiuso)
const pesatiTot = computed(() => settori.value.reduce((s, x) => s + x.pesati, 0))
const totaleTot = computed(() => settori.value.reduce((s, x) => s + x.totale, 0))

async function carica() {
  caricamento.value = !settori.value.length   // senza copia il primo giro mostra l'attesa; gli aggiornamenti no
  fallito.value = false
  try {
    dati.value = await fipsasApi.classifiche(props.prova._id)
    if (!settori.value.some((s) => s.lettera === corrente.value)) corrente.value = settori.value[0]?.lettera || 'A'
    else if (!iniziato) corrente.value = (settori.value.find((s) => !s.chiuso && s.righe.some((r) => r.stato === 'presente' && !r.pesato)) || settori.value[0]).lettera
    iniziato = true
    // pesate ancora in coda: restano visibili finché non arrivano al server
    for (const k of Object.keys(locale)) delete locale[k]
    for (const i of offline.outbox.filter(mie)) locale[i.meta.concorrenteId] = { ...i.data, inCoda: true }
  } catch { fallito.value = true } finally { caricamento.value = false }
}
onMounted(carica)
watch(inCoda, (n, v) => { if (v > 0 && n === 0) carica() })

const regole = computed(() => props.prova.regole)
const unisci = (r) => {
  const l = locale[r.id]
  if (!l) return r
  const conv = conversione(l.grammi, regole.value)
  return { ...r, pesato: true, catture: l.catture, catturaValide: l.catturaValide, grammi: l.grammi, bonus: l.bonus, conversione: conv, punteggio: conv + l.bonus, inCoda: !!l.inCoda }
}
// posti calcolati in locale con lo stesso calc.ts del server, così si aggiornano mentre si inserisce
function posti(settore, righe, sostituzione) {
  const base = righe.map((r) => (sostituzione && sostituzione.id === r.id ? { ...r, ...sostituzione } : r))
  const inGioco = base.filter((r) => r.stato !== 'presente' || r.pesato || settore.chiuso)
  const ris = classificaSettore(inGioco.map((r) => ({ conversione: r.conversione, bonus: r.bonus, catture: r.catture, stato: r.stato })), Math.max(regole.value.concorrentiPerSettore, settore.capacita || 0))
  const out = new Map()
  inGioco.forEach((r, i) => out.set(r.id, ris[i].penalita))
  return out
}
const vistaDi = (settore) => {
  const righe = settore.righe.map(unisci).sort((a, b) => a.gara - b.gara)
  const p = posti(settore, righe)
  return righe.map((r) => ({ ...r, lettera: settore.lettera, posto: p.get(r.id) ?? null }))
}
const righeVista = computed(() => vistaDi(sett.value))
// il prossimo da pesare: il primo presente senza pesata, in ordine di numero di gara
const prossimoId = computed(() => prossimoInElenco(righeVista.value))

const sotto = (r) => {
  if (r.stato !== 'presente') return t(`gare.stato.${r.stato}`)
  if (!r.pesato) return r.id === prossimoId.value && puoModificare.value ? t('gare.pesa.tocca') : t('gare.pesatura.nonPesato')
  const base = r.catture === 0 ? t('gare.cappotto').replace(/^./, (c) => c.toUpperCase()) : `${t('gare.pesa.pesciN', { n: r.catture }, r.catture)}, ${t('gare.pesa.grammiN', { n: fmtPunti(r.grammi) })}`
  return r.catture === 0 && r.posto !== null ? `${base}, ${t('gare.pesa.postoMedio', { n: fmtPos(r.posto) })}` : base
}
const destra = (r) => {
  if (r.stato !== 'presente') return { testo: '–', tono: 'mu' }
  if (r.pesato) {
    const attesa = r.inCoda ? ` ${t('gare.pesa.inAttesa')}` : ''
    return r.catture === 0 ? { testo: t('gare.pesa.fatto') + attesa, tono: 'ok' } : { testo: `${r.posto !== null ? fmtPos(r.posto) + '°' : '–'}${attesa}`, tono: 'ok' }
  }
  return r.id === prossimoId.value && puoModificare.value ? { testo: t('gare.pesa.pesa'), tono: 'dg' } : { testo: t('gare.pesatura.nonPesato'), tono: 'sun' }
}

// ── una persona (H5) ───────────────────────────────────────────────────────
const tutte = computed(() => settori.value.flatMap(vistaDi).sort((a, b) => a.gara - b.gara))
const riga = computed(() => {
  const c = route.query.c
  if (!c || !giudice.value || caricamento.value) return null
  const s = settori.value.find((x) => x.righe.some((r) => r.id === c))
  if (!s || s.chiuso) return null
  return vistaDi(s).find((r) => r.id === c) || null
})
const totalePersone = computed(() => tutte.value.length)
const postoNelSettore = computed(() => (riga.value ? vistaDi(settori.value.find((s) => s.lettera === riga.value.lettera)).findIndex((r) => r.id === riga.value.id) + 1 : 0))
const posizione = computed(() => tutte.value.findIndex((r) => r.id === riga.value?.id) + 1)
const delSettore = computed(() => (riga.value ? vistaDi(settori.value.find((s) => s.lettera === riga.value.lettera)) : []))
const prossimo = computed(() => prossimoDopo(delSettore.value, riga.value.id))
const precedente = computed(() => precedenteDi(delSettore.value, riga.value.id))
const vaiA = (id) => router.push({ query: { c: id } })

const lavoro = ref(false), errore = ref(''), manuale = ref(false)
const val = reactive({ catture: 0, catturaValide: 0, grammi: 0, bonus: 0 })
watch(() => riga.value?.id, (id) => {
  if (!id) return
  const r = riga.value
  errore.value = ''
  Object.assign(val, { catture: r.catture || 0, catturaValide: r.pesato ? r.catturaValide : 0, grammi: r.grammi || 0, bonus: r.pesato ? r.bonus : 0 })
  manuale.value = r.pesato && r.bonus !== bonusSuggerito(r.catturaValide, regole.value)
  corrente.value = r.lettera
  window.scrollTo?.(0, 0)
}, { immediate: true })
// in genere ogni pesce preso vale: «valgono» segue «presi» finché si tengono uguali
watch(() => val.catture, (n, o) => { if (n > o && val.catturaValide === o) val.catturaValide = n; if (val.catturaValide > n) val.catturaValide = n })
// il bonus segue i pesci che valgono finché non lo si scrive a mano
watch(() => val.catturaValide, (v) => { if (!manuale.value) val.bonus = bonusSuggerito(v, regole.value) })
const ripristinaBonus = () => { manuale.value = false; val.bonus = bonusSuggerito(val.catturaValide, regole.value) }
const anteprima = computed(() => {
  if (!riga.value) return { punteggio: 0, posto: null }
  const conv = conversione(val.grammi || 0, regole.value)
  const s = settori.value.find((x) => x.lettera === riga.value.lettera)
  const p = posti(s, s.righe.map(unisci), { id: riga.value.id, pesato: true, conversione: conv, bonus: val.bonus || 0, catture: val.catture || 0 })
  return { punteggio: conv + (val.bonus || 0), posto: p.get(riga.value.id) ?? null }
})

async function scrivi(valori) {
  lavoro.value = true; errore.value = ''
  const id = riga.value.id, dopo = prossimo.value
  try {
    const r = await salvaPesata(props.prova._id, id, valori)
    if (r.queued) locale[id] = { ...valori, inCoda: true }
    else await carica()
    toast(r.queued ? t('gare.pesatura.inCodaToast') : t('gare.pesatura.salvata'), { type: r.queued ? 'info' : 'success' })
    emit('cambiato')
    if (dopo) router.replace({ query: { c: dopo } }); else router.replace({ query: {} })
  } catch (e) { errore.value = e.response?.data?.error || t('common.error') } finally { lavoro.value = false }
}
const salva = () => {
  if (val.catturaValide > val.catture) { errore.value = t('gare.pesatura.validiMaggiori'); return }
  return scrivi({ catture: val.catture, catturaValide: val.catturaValide, grammi: val.grammi || 0, bonus: val.bonus || 0 })
}
const cappotto = () => scrivi({ catture: 0, catturaValide: 0, grammi: 0, bonus: 0 })
async function annulla() {
  if (!(await confirmDialog(t('gare.pesatura.annullaAvviso'), { title: t('gare.pesa.annulla'), confirmLabel: t('gare.pesa.annulla') }))) return
  try { await api.delete(`/fipsas/${props.prova._id}/pesate/${riga.value.id}`); await carica(); emit('cambiato'); router.replace({ query: {} }) }
  catch (e) { errore.value = e.response?.data?.error || t('common.error') }
}

// ── chiudi e riapri il settore ─────────────────────────────────────────────
async function chiudi() {
  const mancano = sett.value.totale - sett.value.pesati
  const msg = mancano > 0 ? t('gare.pesatura.chiudiAvvisoMancano', { n: mancano }) : t('gare.pesatura.chiudiAvviso')
  if (!(await confirmDialog(msg, { title: t('gare.pesa.chiudiSettore', { l: corrente.value }), destructive: false, confirmLabel: t('gare.pesatura.chiudi') }))) return
  try { await fipsasApi.chiudiSettore(props.prova._id, corrente.value); await carica(); emit('cambiato') } catch (e) { toast(e.response?.data?.error || t('common.error'), { type: 'danger' }) }
}
async function riapri() {
  try { await fipsasApi.riapriSettore(props.prova._id, corrente.value); await carica(); emit('cambiato') } catch (e) { toast(e.response?.data?.error || t('common.error'), { type: 'danger' }) }
}
</script>

<style scoped>
.gs-center { text-align: center; }
.gs-row-static { cursor: default; }
.gs-who { display: flex; align-items: center; gap: 14px; padding: 14px 16px; border-radius: 24px; background: var(--b-gare); }
.gs-who .sx-rt > b { font-family: var(--font-display); font-size: 1.5rem; }
.gs-sky { display: flex; align-items: flex-start; gap: 12px; margin: 0; padding: 14px 16px; border-radius: 20px; background: var(--sky); color: var(--fg); font-weight: 700; line-height: 1.4; }
.gs-sky svg { flex: none; margin-top: 2px; color: var(--ac); }
.gs-result { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; padding: 14px 16px; border-radius: 24px; background: var(--sunb); text-align: center; }
.gs-result > div { display: grid; gap: 2px; justify-items: center; min-width: 0; }
.gs-result span { font-weight: 800; overflow-wrap: anywhere; }
.gs-result b { font-family: var(--font-display); font-weight: 800; font-size: 2.6rem; line-height: 1.05; }
.gs-linkbtn { margin-top: 6px; min-height: 48px; padding: 0 4px; border: 0; background: none; color: var(--ac); font: inherit; font-weight: 800; text-decoration: underline; text-underline-offset: 4px; cursor: pointer; }
</style>
