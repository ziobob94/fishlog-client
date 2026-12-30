<template>
  <!-- H6: la classifica della gara, con le scorciatoie per stampare e condividere. -->
  <div>
    <PageHeader :title="t('gare.class.titolo')" :subtitle="`${prova.manifestazione}, ${t('gare.provaNminuscolo', { n: prova.provaNumero })}`" :back="`/gare/${prova._id}`" fishy="always" tone="gare" />
    <main class="fs-page gs-page gs-nobar" :class="{ 'gs-wide': deskSide }">
      <div v-if="caricamento" class="state-center"><div class="m-spinner"></div></div>
      <p v-else-if="errore" class="fs-banner fs-banner-dg" role="alert"><AlertTriangle :size="22" aria-hidden="true" /><span>{{ t('common.error') }}</span><button type="button" @click="carica">{{ t('common.retry') }}</button></p>
      <ClassificheTabelle v-else-if="data" :data="data" :titoli="prova.titoli || {}">
        <template #azioni>
          <RouterLink :to="`/gare/${prova._id}/stampa`" class="sx-btn sx-btn-main m-press"><Printer :size="26" aria-hidden="true" /> {{ t('gare.class.stampa') }}</RouterLink>
        </template>
        <template #fine>
          <RouterLink :to="`/gare/${prova._id}/link`" class="sx-btn m-press"><Link2 :size="22" aria-hidden="true" /> {{ t('gare.hub.link') }}</RouterLink>
        </template>
      </ClassificheTabelle>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Printer, Link2, AlertTriangle } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import ClassificheTabelle from './ClassificheTabelle.vue'
import { fipsasApi } from '../../composables/useFipsas.js'
import { deskSide } from '../../composables/useDeskSide.js'

const props = defineProps({ prova: { type: Object, required: true } })
const { t } = useI18n()
const data = ref(null), caricamento = ref(true), errore = ref(false)
async function carica() {
  caricamento.value = true; errore.value = false
  try { data.value = await fipsasApi.classifiche(props.prova._id) } catch { errore.value = true } finally { caricamento.value = false }
}
onMounted(carica)
</script>
