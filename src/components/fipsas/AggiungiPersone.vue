<template>
  <!-- H10: una alla volta, oppure tutte insieme da un file CSV o incollando l'elenco. -->
  <div>
    <PageHeader :title="t('gare.hub.aggiungi')" :subtitle="t('gare.agg.sotto', { n: totale })" :back="`/gare/${prova._id}/iscritti`" :fishy="false" tone="gare" />
    <main class="fs-page gs-page gs-nobar">
      <p v-if="!org" class="sx-tip"><Lock :size="22" aria-hidden="true" /> <span>{{ t('gare.soloOrganizzatore') }}</span></p>
      <p v-else-if="bloccato" class="sx-tip"><Lock :size="22" aria-hidden="true" /> <span>{{ t('gare.iscritti.bloccato') }}</span></p>
      <template v-else>
        <form class="gs-card-in" @submit.prevent="aggiungi">
          <h2 class="sx-h">{{ t('gare.agg.unaAlla') }}</h2>
          <div class="fs-two">
            <label class="gs-field"><span class="fs-lab">{{ t('gare.col.cognome') }}</span><input v-model="n.cognome" class="fs-inp" maxlength="80" required :placeholder="t('gare.agg.cognomePh')" /></label>
            <label class="gs-field"><span class="fs-lab">{{ t('gare.col.nome') }}</span><input v-model="n.nome" class="fs-inp" maxlength="80" :placeholder="t('gare.agg.nomePh')" /></label>
          </div>
          <label class="gs-field"><span class="fs-lab">{{ t('gare.col.societa') }}</span><input v-model="n.societa" class="fs-inp" maxlength="120" :placeholder="t('gare.agg.societaPh')" /></label>
          <div>
            <span id="agg-sq" class="fs-lab">{{ t('gare.agg.squadra') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="agg-sq">
              <button v-for="s in squadre" :key="s.v" type="button" :aria-pressed="n.squadra === s.v" @click="n.squadra = s.v">{{ s.l }}</button>
            </div>
          </div>
          <button class="sx-btn sx-btn-main m-press" :disabled="lavoro"><Plus :size="26" aria-hidden="true" /> {{ t('common.add') }}</button>
        </form>

        <h2 class="sx-h">{{ t('gare.agg.oppure') }}</h2>
        <p class="sx-mu">{{ t('gare.iscritti.csvNota') }}</p>
        <label class="sx-btn m-press gs-file"><FileText :size="22" aria-hidden="true" /> {{ t('gare.agg.scegliCsv') }}
          <input type="file" class="gs-file-in" accept=".csv,text/csv,text/plain" :aria-label="t('gare.iscritti.file')" @change="leggiFile" /></label>
        <label class="gs-field"><span class="fs-lab">{{ t('gare.agg.incolla') }}</span>
          <textarea v-model="csv" class="fs-inp" rows="4" spellcheck="false" :placeholder="t('gare.agg.esempio')" :aria-label="t('gare.iscritti.csvTesto')" @input="anteprima"></textarea></label>
        <div v-if="prev" class="sx-card" role="status" aria-live="polite">
          <b class="gs-ok">{{ t('gare.agg.vannoBene', { n: prev.validi }) }}</b>
          <template v-if="prev.errori.length">
            <b class="gs-no">{{ t('gare.agg.daSistemare', { n: prev.errori.length }) }}</b>
            <ul class="sx-mu"><li v-for="e in prev.errori.slice(0, 10)" :key="e.riga">{{ e.riga ? t('gare.iscritti.riga', { n: e.riga }) + ': ' : '' }}{{ e.errore }}</li></ul>
          </template>
        </div>
        <button v-if="prev" type="button" class="sx-btn m-press" :disabled="!prev.validi || lavoro" @click="conferma"><Check :size="22" aria-hidden="true" /> {{ t('gare.agg.aggiungiQueste', { n: prev.validi }, prev.validi) }}</button>
        <p class="sx-note">{{ t('gare.agg.dopo') }}</p>
      </template>
    </main>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Plus, Check, FileText, Lock } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import { fipsasApi, leggiCsv } from '../../composables/useFipsas.js'
import { useToast } from '../../composables/useToast.js'

const props = defineProps({ prova: { type: Object, required: true } })
const emit = defineEmits(['cambiato'])
const { t } = useI18n()
const router = useRouter()
const { toast } = useToast()
const org = computed(() => props.prova.ruolo === 'organizer')
const bloccato = computed(() => !!props.prova.sorteggio?.confirmedAt)
const squadre = computed(() => [{ v: 'A', l: 'A' }, { v: 'B', l: 'B' }, { v: 'C', l: 'C' }, { v: '*', l: t('gare.chi.daSoliTitolo') }])

const totale = ref(0), lavoro = ref(false)
async function conta() { try { totale.value = (await fipsasApi.concorrenti(props.prova._id)).concorrenti.length } catch { /* resta 0 */ } }
onMounted(conta)

const n = reactive({ cognome: '', nome: '', societa: '', squadra: '*' })
async function aggiungi() {
  lavoro.value = true
  try {
    await fipsasApi.addConcorrente(props.prova._id, n)
    toast(t('gare.agg.aggiunta', { nome: [n.nome, n.cognome].filter(Boolean).join(' ') }), { type: 'success' })
    Object.assign(n, { cognome: '', nome: '', squadra: '*' }); await conta(); emit('cambiato')
  } catch (e) { toast(e.response?.data?.error || t('common.error'), { type: 'danger' }) } finally { lavoro.value = false }
}

const csv = ref(''), prev = ref(null)
function leggiFile(e) { const file = e.target.files?.[0]; if (!file) return; file.text().then((tx) => { csv.value = tx; anteprima() }) }
async function anteprima() {
  const rows = leggiCsv(csv.value)
  prev.value = rows.length ? await fipsasApi.importa(props.prova._id, rows, true).catch((e) => ({ validi: 0, errori: [{ riga: 0, errore: e.response?.data?.error || t('common.error') }] })) : null
}
async function conferma() {
  lavoro.value = true
  try {
    const r = await fipsasApi.importa(props.prova._id, leggiCsv(csv.value), false)
    toast(t('gare.iscritti.importati', { n: r.importati }), { type: 'success' })
    csv.value = ''; prev.value = null; emit('cambiato'); router.push(`/gare/${props.prova._id}/iscritti`)
  } catch (e) { toast(e.response?.data?.error || t('common.error'), { type: 'danger' }) } finally { lavoro.value = false }
}
</script>

<style scoped>
.gs-file { position: relative; cursor: pointer; overflow: hidden; }
.gs-file-in { position: absolute; inset: 0; opacity: 0; cursor: pointer; width: 100%; height: 100%; }
.gs-file:focus-within { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
.gs-ok { color: var(--ok); } .gs-no { color: var(--dg); }
textarea.fs-inp { font-family: inherit; }
</style>
