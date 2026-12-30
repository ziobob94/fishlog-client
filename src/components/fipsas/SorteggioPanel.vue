<template>
  <!-- H4: chi sta in quale posto della spiaggia, un settore alla volta. -->
  <div>
    <PageHeader :title="t('gare.hub.sorteggio')" :subtitle="t('gare.sorteggio.sotto', { n: cap })" :back="`/gare/${prova._id}`" fishy="always" tone="gare" />
    <main class="fs-page gs-page" :class="{ 'gs-nobar': !fatto }">
      <div v-if="!fatto" class="sx-card">
        <p class="sx-p">{{ t('gare.sorteggio.nota', { n: cap }) }}</p>
        <button v-if="org" type="button" class="sx-btn sx-btn-main m-press" :disabled="lavoro" @click="esegui(false)"><Dices :size="26" aria-hidden="true" /> {{ t('gare.sorteggio.esegui') }}</button>
        <p v-else class="sx-mu">{{ t('gare.sorteggio.soloOrg') }}</p>
      </div>
      <p v-if="errore" class="fs-err" role="alert">{{ errore }}</p>
      <p v-if="esito?.conflittiSquadra" class="sx-tip" role="alert"><AlertTriangle :size="22" aria-hidden="true" /> <span>{{ t('gare.sorteggio.conflitti', { n: esito.conflittiSquadra }) }}</span></p>
      <p v-if="esito?.settoreTecnico" class="sx-tip" role="alert"><AlertTriangle :size="22" aria-hidden="true" /> <span>{{ t('gare.sorteggio.tecnico', { l: esito.settoreTecnico.lettera, n: esito.settoreTecnico.concorrenti }) }}</span></p>

      <template v-if="fatto && settori.length">
        <div class="sx-seg" role="radiogroup" :aria-label="t('gare.settore')">
          <button v-for="s in settori" :key="s.lettera" type="button" role="radio" :aria-checked="corrente === s.lettera" @click="corrente = s.lettera">{{ t('gare.settoreN', { l: s.lettera }) }}</button>
        </div>
        <div class="gs-beach" role="img" :aria-label="t('gare.sorteggio.spiaggia', { n: cap })">
          <div class="gs-beach-sea"><svg viewBox="0 0 390 14" preserveAspectRatio="none" aria-hidden="true"><path d="M0 7C30 0 60 0 100 6s80 8 120 3 70-8 110-3 40 3 60 1v7H0Z" fill="var(--b-pesca)" /></svg></div>
          <div class="gs-beach-spots"><span v-for="k in cap" :key="k" class="gs-spot" :class="{ on: k <= sett.righe.length }">{{ k }}</span></div>
        </div>
        <ul class="sx-list" :aria-label="t('gare.settoreN', { l: corrente })">
          <li v-for="c in sett.righe" :key="c._id" class="sx-row gs-row-static">
            <span class="gs-num">{{ c.numeroGara }}</span>
            <span class="sx-rt"><b>{{ nomeDi(c) }}</b><span v-if="c.societa">{{ c.societa }}</span></span>
            <span class="gs-st gs-st-mu">{{ c.squadra === '*' ? t('gare.chi.daSoliTitolo') : t('gare.chi.squadraCorta', { s: c.squadra }) }}</span>
          </li>
        </ul>
        <p v-if="sett.righe.length < cap" class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ t('gare.sorteggio.nonPieno') }} ({{ sett.righe.length }}/{{ cap }})</span></p>
        <p class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ t('gare.sorteggio.stessaSquadra') }}</span></p>
        <button v-if="org" type="button" class="sx-btn m-press" :disabled="lavoro" @click="rifai"><Dices :size="22" aria-hidden="true" /> {{ t('gare.sorteggio.rifai') }}</button>
        <p class="sx-note gs-center">{{ t('gare.sorteggio.fatto', { quando }) }}</p>
        <p class="sx-note gs-center">{{ t('gare.sorteggio.legenda') }}</p>
      </template>
      <p v-else-if="fatto && !caricamento" class="sx-note">{{ t('gare.sorteggio.vuoto') }}</p>
    </main>
    <div v-if="fatto" class="fs-bar"><div class="fs-bar-in">
      <RouterLink :to="`/gare/${prova._id}/pesatura`" class="sx-btn sx-btn-main m-press"><Scale :size="26" aria-hidden="true" /> {{ giudice ? t('gare.sorteggio.iniziaAPesare') : t('gare.hub.vediPesatura') }}</RouterLink>
    </div></div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Dices, Scale, AlertTriangle, HelpCircle } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import { fipsasApi } from '../../composables/useFipsas.js'
import { confirmDialog } from '../../composables/useConfirm.js'

const props = defineProps({ prova: { type: Object, required: true } })
const emit = defineEmits(['cambiato'])
const { t } = useI18n()
const org = computed(() => props.prova.ruolo === 'organizer')
const giudice = computed(() => !!props.prova.isJudge)
const fatto = computed(() => !!props.prova.sorteggio?.confirmedAt)
const cap = computed(() => props.prova.regole.concorrentiPerSettore)
const quando = computed(() => (fatto.value ? new Date(props.prova.sorteggio.confirmedAt).toLocaleString('it-IT', { day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' }) : ''))
const lavoro = ref(false), errore = ref(''), esito = ref(null), elenco = ref([]), caricamento = ref(true), corrente = ref('A')
const nomeDi = (c) => [c.nome, c.cognome].filter(Boolean).join(' ')
const settori = computed(() => {
  const m = new Map()
  for (const c of elenco.value) if (c.settore) { if (!m.has(c.settore)) m.set(c.settore, []); m.get(c.settore).push(c) }
  return [...m.entries()].sort().map(([lettera, righe]) => ({ lettera, righe: righe.sort((a, b) => a.numeroGara - b.numeroGara) }))
})
const sett = computed(() => settori.value.find((s) => s.lettera === corrente.value) || { righe: [] })
async function carica() {
  try { elenco.value = (await fipsasApi.concorrenti(props.prova._id)).concorrenti } catch { errore.value = t('common.error') } finally { caricamento.value = false }
  if (!settori.value.some((s) => s.lettera === corrente.value)) corrente.value = settori.value[0]?.lettera || 'A'
}
onMounted(carica)

async function esegui(conferma) {
  lavoro.value = true; errore.value = ''
  try { esito.value = await fipsasApi.sorteggio(props.prova._id, conferma); emit('cambiato'); await carica() }
  catch (e) { errore.value = e.response?.data?.error || t('common.error') } finally { lavoro.value = false }
}
async function rifai() {
  if (await confirmDialog(t('gare.sorteggio.rifaiAvviso'), { title: t('gare.sorteggio.rifai'), confirmLabel: t('gare.sorteggio.rifai') })) esegui(true)
}
</script>

<style scoped>
.gs-center { text-align: center; }
.gs-row-static { cursor: default; }
</style>
