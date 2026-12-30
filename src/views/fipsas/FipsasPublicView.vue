<template>
  <!-- H15: la pagina per tutti. Si legge senza FishLog; senza internet resta l'ultima classifica salvata, con l'ora. -->
  <div class="gs-pub">
    <header class="gs-pub-head">
      <FishLogo :size="38" />
      <svg class="gs-wave" viewBox="0 0 390 22" preserveAspectRatio="none" aria-hidden="true"><path d="M0 10C30 1 60 1 100 9s80 12 120 4 70-12 110-4 40 4 60 1v12H0Z" fill="var(--bg)" /></svg>
    </header>
    <main class="fs-page gs-page gs-nobar">
      <div v-if="!online || daCache" class="gs-sky" role="status"><WifiOff :size="22" aria-hidden="true" /> <span>{{ t('gare.pubblica.offline', { quando: salvatoIl }) }}</span></div>
      <div v-if="caricamento" class="state-center"><div class="m-spinner"></div></div>
      <div v-else-if="nonValido" class="state-center"><h1 class="gs-pub-title">{{ t('gare.pubblica.nonValido') }}</h1><p class="sx-mu">{{ t('gare.pubblica.nonValidoNota') }}</p></div>
      <template v-else-if="dati">
        <header>
          <p v-if="dati.prova.organizzazione" class="sx-note">{{ dati.prova.organizzazione }}</p>
          <h1 class="gs-pub-title gs-left">{{ dati.prova.manifestazione }}</h1>
          <p class="gs-top">{{ [t('gare.provaN', { n: dati.prova.provaNumero }), dati.prova.campoDiGara].filter(Boolean).join(', ') }}. {{ new Date(dati.prova.data).toLocaleDateString('it-IT', { day: 'numeric', month: 'long', year: 'numeric' }) }}<template v-if="dati.prova.societaOrganizzatrice"> · {{ dati.prova.societaOrganizzatrice }}</template></p>
        </header>
        <ClassificheTabelle :data="dati" :titoli="dati.prova.titoli || {}" />
        <p class="sx-note">{{ t('gare.pubblica.piede', { direttore: dati.prova.direttoreDiGara || '—', giudice: dati.prova.giudiceDiGara || '—' }) }}</p>
      </template>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { WifiOff } from 'lucide-vue-next'
import FishLogo from '../../components/FishLogo.vue'
import ClassificheTabelle from '../../components/fipsas/ClassificheTabelle.vue'
import { fipsasApi } from '../../composables/useFipsas.js'
import { useOnline } from '../../composables/useOnline.js'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'
import '../../assets/gare-simple.css'

const { t } = useI18n()
const route = useRoute()
const online = useOnline()
const dati = ref(null), caricamento = ref(true), nonValido = ref(false), daCache = ref(false), quando = ref(null)
const chiave = `fl_fipsas_${route.params.slug}`
const salvatoIl = computed(() => (quando.value ? new Date(quando.value).toLocaleString('it-IT', { dateStyle: 'short', timeStyle: 'short' }) : ''))

// «Offline (dati salvati)»: l'ultima classifica vista resta nel dispositivo (localStorage, solo come comodità).
function leggiCache() { try { return JSON.parse(localStorage.getItem(chiave) || 'null') } catch { return null } }
onMounted(async () => {
  try {
    dati.value = await fipsasApi.pubblica(route.params.slug)
    try { localStorage.setItem(chiave, JSON.stringify({ t: Date.now(), d: dati.value })) } catch { /* cache non disponibile */ }
  } catch (e) {
    if (e.response?.status === 404) nonValido.value = true
    else { const c = leggiCache(); if (c) { dati.value = c.d; quando.value = c.t; daCache.value = true } else nonValido.value = true }
  } finally { caricamento.value = false }
})
</script>

<style scoped>
.gs-left { text-align: left; }
</style>
