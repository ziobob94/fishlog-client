<template>
  <!-- H7: i dati che vanno in cima alle classifiche stampate. -->
  <div>
    <PageHeader :title="t('gare.dati.titolo')" :subtitle="t('gare.prova.datiNota')" :back="`/gare/${prova._id}`" :fishy="false" tone="gare" />
    <form id="dati-gara" class="fs-page gs-page" @submit.prevent="salva">
      <p v-if="!org" class="sx-tip"><Lock :size="22" aria-hidden="true" /> <span>{{ t('gare.soloOrganizzatore') }}</span></p>
      <label class="gs-field"><span class="fs-lab">{{ t('gare.dati.nome') }}</span><input v-model="f.manifestazione" class="fs-inp" :disabled="!org" maxlength="160" required /></label>
      <div class="fs-two">
        <label class="gs-field"><span class="fs-lab">{{ t('gare.prova.numero') }}</span><input v-model.number="f.provaNumero" class="fs-inp" type="number" inputmode="numeric" min="1" :disabled="!org" required /></label>
        <label class="gs-field"><span class="fs-lab">{{ t('gare.dati.giorno') }}</span><input v-model="f.data" class="fs-inp" type="date" :disabled="!org" required /></label>
      </div>
      <label class="gs-field"><span class="fs-lab">{{ t('gare.dati.dove') }}</span>
        <span class="fs-inp-ic"><MapPin :size="22" aria-hidden="true" /><input v-model="f.campoDiGara" class="fs-inp" :disabled="!org" maxlength="160" :placeholder="t('gare.prova.campo')" /></span></label>
      <label class="gs-field"><span class="fs-lab">{{ t('gare.dati.chi') }}</span><input v-model="f.organizzazione" class="fs-inp" :disabled="!org" maxlength="160" :placeholder="t('gare.prova.organizzazione')" /></label>
      <label class="gs-field"><span class="fs-lab">{{ t('gare.dati.societa') }}</span><input v-model="f.societaOrganizzatrice" class="fs-inp" :disabled="!org" maxlength="160" :placeholder="t('gare.prova.societa')" /></label>
      <label class="gs-field"><span class="fs-lab">{{ t('gare.prova.direttore') }}</span><input v-model="f.direttoreDiGara" class="fs-inp" :disabled="!org" maxlength="160" :placeholder="t('gare.dati.nomeCognome')" /></label>
      <label class="gs-field"><span class="fs-lab">{{ t('gare.prova.giudice') }}</span><input v-model="f.giudiceDiGara" class="fs-inp" :disabled="!org" maxlength="160" :placeholder="t('gare.dati.nomeCognome')" /></label>
      <p v-if="errore" class="fs-err" role="alert">{{ errore }}</p>
    </form>
    <div v-if="org" class="fs-bar"><div class="fs-bar-in">
      <button type="submit" form="dati-gara" class="sx-btn sx-btn-main m-press" :disabled="salvando"><Check :size="26" aria-hidden="true" /> {{ t('common.save') }}</button>
    </div></div>
  </div>
</template>

<script setup>
import { reactive, ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Check, Lock, MapPin } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import { fipsasApi } from '../../composables/useFipsas.js'
import { useToast } from '../../composables/useToast.js'

const props = defineProps({ prova: { type: Object, required: true } })
const emit = defineEmits(['aggiornata'])
const { t } = useI18n()
const router = useRouter()
const { toast } = useToast()
const org = computed(() => props.prova.ruolo === 'organizer')
const p = props.prova
const f = reactive({
  organizzazione: p.organizzazione || '', manifestazione: p.manifestazione || '', provaNumero: p.provaNumero, data: String(p.data).slice(0, 10),
  campoDiGara: p.campoDiGara || '', societaOrganizzatrice: p.societaOrganizzatrice || '', direttoreDiGara: p.direttoreDiGara || '', giudiceDiGara: p.giudiceDiGara || '',
})
const salvando = ref(false), errore = ref('')
async function salva() {
  salvando.value = true; errore.value = ''
  try {
    emit('aggiornata', await fipsasApi.patch(props.prova._id, { ...f }))
    toast(t('gare.prova.salvata'), { type: 'success' })
    router.push(`/gare/${props.prova._id}`)
  } catch (e) { errore.value = e.response?.data?.error || t('common.error') } finally { salvando.value = false }
}
</script>
