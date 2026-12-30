<template>
  <!-- Una gara passo per passo (H2) e le sue pagine: ogni pagina ha la sua intestazione e il suo «Indietro». -->
  <div>
    <template v-if="caricamento || errore">
      <PageHeader :title="t('gare.titolo')" back="/gare" fishy="always" tone="gare" />
      <main class="fs-page gs-page gs-nobar">
        <div v-if="caricamento" class="state-center"><div class="m-spinner"></div></div>
        <p v-else class="fs-banner fs-banner-dg" role="alert"><AlertTriangle :size="22" aria-hidden="true" /><span>{{ errore }}</span><button v-if="riprova" type="button" @click="avvia">{{ t('common.retry') }}</button></p>
      </main>
    </template>
    <component :is="vista" v-else-if="prova" :key="sezione" :prova="prova" @aggiornata="aggiorna" @cambiato="ricarica" @duplica="duplica" />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { AlertTriangle } from 'lucide-vue-next'
import PageHeader from '../../components/PageHeader.vue'
import GaraHub from '../../components/fipsas/GaraHub.vue'
import DatiGara from '../../components/fipsas/DatiGara.vue'
import RegoleGara from '../../components/fipsas/RegoleGara.vue'
import GiudiciGara from '../../components/fipsas/GiudiciGara.vue'
import IscrittiPanel from '../../components/fipsas/IscrittiPanel.vue'
import AggiungiPersone from '../../components/fipsas/AggiungiPersone.vue'
import SorteggioPanel from '../../components/fipsas/SorteggioPanel.vue'
import PesaturaPanel from '../../components/fipsas/PesaturaPanel.vue'
import ClassifichePagina from '../../components/fipsas/ClassifichePagina.vue'
import StampaPanel from '../../components/fipsas/StampaPanel.vue'
import LinkGara from '../../components/fipsas/LinkGara.vue'
import { fipsasApi, leggiCache } from '../../composables/useFipsas.js'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'
import '../../assets/gare-simple.css'

const { t } = useI18n()
const route = useRoute(), router = useRouter()
// Le pagine sono le «sezioni» del percorso /gare/:id/:sezione. Senza sezione c'è il passo per passo.
const viste = { '': GaraHub, prova: DatiGara, regole: RegoleGara, giudici: GiudiciGara, iscritti: IscrittiPanel, aggiungi: AggiungiPersone, sorteggio: SorteggioPanel, pesatura: PesaturaPanel, classifiche: ClassifichePagina, stampa: StampaPanel, link: LinkGara }
const sezione = computed(() => (route.params.sezione in viste ? route.params.sezione : ''))
const vista = computed(() => viste[sezione.value])
// se c'è l'ultima copia salvata si parte da quella (senza attesa, e senza rete) e intanto arriva la nuova
const prova = ref(leggiCache('prova', route.params.id)), caricamento = ref(!prova.value), errore = ref(''), riprova = ref(false)

async function ricarica() { prova.value = await fipsasApi.get(route.params.id) }
const aggiorna = async (p) => { prova.value = { ...(prova.value || {}), ...p }; await ricarica() }
async function avvia() {
  caricamento.value = !prova.value; errore.value = ''
  try { await ricarica() } catch (e) {
    if (prova.value && !e.response) return   // senza rete resta la copia salvata
    const nonTrovata = e.response?.status === 404
    errore.value = nonTrovata ? t('gare.nonTrovata') : t('common.error'); riprova.value = !nonTrovata
  } finally { caricamento.value = false }
}
onMounted(avvia)
async function duplica() {
  try { const p = await fipsasApi.duplica(route.params.id); await router.push(`/gare/${p._id}`); location.reload() } catch { errore.value = t('common.error') }
}
</script>
