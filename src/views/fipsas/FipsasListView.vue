<template>
  <!-- H1: elenco delle gare. «Prepara una gara» apre i quattro dati per cominciare, il resto si fa passo per passo (H2). -->
  <div>
    <PageHeader :title="t('gare.titolo')" :subtitle="t('gare.sottotitolo')" back="/" fishy="always" tone="gare" />
    <main class="fs-page gs-page gs-nobar">
      <button v-if="!nuova" type="button" class="sx-btn sx-btn-main m-press" @click="nuova = true"><Plus :size="26" aria-hidden="true" /> {{ t('gare.nuovaProva') }}</button>

      <form v-else class="sx-card" @submit.prevent="crea">
        <h2 class="sx-t">{{ t('gare.nuovaProvaTitolo') }}</h2>
        <label class="gs-field"><span class="fs-lab">{{ t('gare.prova.manifestazione') }}</span>
          <input v-model="n.manifestazione" class="fs-inp" maxlength="160" required :placeholder="t('gare.prova.manifestazionePh')" /></label>
        <div class="fs-two">
          <label class="gs-field"><span class="fs-lab">{{ t('gare.prova.numero') }}</span>
            <input v-model.number="n.provaNumero" class="fs-inp" type="number" inputmode="numeric" min="1" required /></label>
          <label class="gs-field"><span class="fs-lab">{{ t('gare.prova.data') }}</span>
            <input v-model="n.data" class="fs-inp" type="date" required /></label>
        </div>
        <label class="gs-field"><span class="fs-lab">{{ t('gare.prova.campo') }}</span>
          <input v-model="n.campoDiGara" class="fs-inp" maxlength="160" /></label>
        <p v-if="errore" class="fs-err" role="alert">{{ errore }}</p>
        <button class="sx-btn sx-btn-main m-press" :disabled="creando"><Check :size="24" aria-hidden="true" /> {{ t('gare.crea') }}</button>
        <button type="button" class="sx-btn m-press" @click="nuova = false"><X :size="22" aria-hidden="true" /> {{ t('common.cancel') }}</button>
      </form>

      <div v-if="caricamento" class="state-center"><div class="m-spinner"></div></div>
      <p v-else-if="fallito" class="fs-banner fs-banner-dg" role="alert"><AlertTriangle :size="22" aria-hidden="true" /><span>{{ t('common.error') }}</span><button type="button" @click="carica">{{ t('common.retry') }}</button></p>
      <template v-else-if="!prove.length">
        <p class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ t('gare.nessunaProva') }}</span></p>
      </template>
      <template v-else>
        <h2 class="sx-h">{{ t('gare.leTue') }}</h2>
        <RouterLink v-if="oggi" :to="`/gare/${oggi._id}`" class="gs-today m-press">
          <span class="gs-today-k">{{ t('gare.oggiSiPesa') }}</span>
          <span class="gs-today-t">{{ oggi.manifestazione }}</span>
          <span class="gs-today-s">{{ [t('gare.provaN', { n: oggi.provaNumero }), oggi.campoDiGara].filter(Boolean).join(', ') }}</span>
          <span class="gs-today-r">{{ t(`gare.ruolo.${oggi.ruolo}`) }}</span>
        </RouterLink>
        <ul v-if="altre.length" class="sx-list">
          <li v-for="p in altre" :key="p._id">
            <RouterLink :to="`/gare/${p._id}`" class="sx-row m-press">
              <span class="gs-o" :class="finita(p) ? 'gs-o-sun' : 'gs-o-sea'" aria-hidden="true"><Trophy v-if="finita(p)" :size="24" /><Flag v-else :size="24" /></span>
              <span class="sx-rt">
                <b>{{ p.manifestazione }}, {{ t('gare.provaNminuscolo', { n: p.provaNumero }) }}<template v-if="finita(p)">, {{ t('gare.finita') }}</template></b>
                <span>{{ finita(p) ? t('gare.guardaClassifica') : giorno(p.data) }} · {{ t(`gare.ruolo.${p.ruolo}`) }}</span>
              </span>
              <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
            </RouterLink>
          </li>
        </ul>
      </template>
    </main>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Plus, Check, X, Trophy, Flag, ChevronRight, AlertTriangle, HelpCircle } from 'lucide-vue-next'
import PageHeader from '../../components/PageHeader.vue'
import { fipsasApi } from '../../composables/useFipsas.js'
import { gareFinita } from '../../utils/gareFlusso.js'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'
import '../../assets/gare-simple.css'

const { t } = useI18n()
const router = useRouter()
const prove = ref([]), caricamento = ref(true), fallito = ref(false), nuova = ref(false), errore = ref(''), creando = ref(false)
const n = reactive({ manifestazione: '', provaNumero: 1, data: new Date().toISOString().slice(0, 10), campoDiGara: '' })

const giornoDi = (d) => new Date(d).toISOString().slice(0, 10)
const oggiStr = () => new Date().toISOString().slice(0, 10)
const finita = (p) => gareFinita(giornoDi(p.data), oggiStr())
const oggi = computed(() => prove.value.find((p) => giornoDi(p.data) === oggiStr()))
const altre = computed(() => prove.value.filter((p) => p !== oggi.value))
const giorno = (d) => new Date(d).toLocaleDateString('it-IT', { weekday: 'long', day: 'numeric', month: 'long' })

async function carica() {
  caricamento.value = true; fallito.value = false
  try { prove.value = await fipsasApi.list() } catch { fallito.value = true } finally { caricamento.value = false }
}
onMounted(carica)
async function crea() {
  errore.value = ''; creando.value = true
  try { const p = await fipsasApi.create({ ...n }); router.push(`/gare/${p._id}`) } catch (e) { errore.value = e.response?.data?.error || t('common.error') } finally { creando.value = false }
}
</script>

<style scoped>
.gs-today { display: grid; gap: 4px; padding: 16px 18px; border-radius: 28px; background: var(--b-gare); color: var(--fg); text-decoration: none; }
.gs-today:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
.gs-today-k { font-weight: 800; }
.gs-today-t { font-family: var(--font-display); font-weight: 800; font-size: 1.9rem; line-height: 1.1; margin: 6px 0; overflow-wrap: break-word; }
.gs-today-s { font-weight: 700; overflow-wrap: break-word; }
.gs-today-r { font-weight: 700; color: var(--fg2); }
</style>
