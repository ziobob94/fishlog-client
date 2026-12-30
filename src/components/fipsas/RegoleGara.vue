<template>
  <!-- H8: quante persone per settore e per squadra, come si contano i punti, regole ancora da confermare. -->
  <div>
    <PageHeader :title="t('gare.hub.regole')" :subtitle="t('gare.regole.sotto')" :back="`/gare/${prova._id}`" :fishy="false" tone="gare" />
    <form id="regole-gara" class="fs-page gs-page" @submit.prevent="salva">
      <p v-if="!org" class="sx-tip"><Lock :size="22" aria-hidden="true" /> <span>{{ t('gare.soloOrganizzatore') }}</span></p>
      <GaraStepper v-model="f.concorrentiPerSettore" id="r-sett" :label="t('gare.regole.perSettore')" :min="2" :max="40" :disabled="!org || sorteggiata" :hint="sorteggiata ? t('gare.regole.settoreBloccato') : ''" />
      <GaraStepper v-model="f.componentiPerSquadra" id="r-sq" :label="t('gare.regole.perSquadra')" :min="1" :max="10" :disabled="!org" />
      <div class="fs-two">
        <label class="gs-field"><span class="fs-lab">{{ t('gare.regole.grammi') }}</span><input v-model.number="f.grammiPerPunto" class="fs-inp" type="number" inputmode="decimal" step="any" min="0.01" :disabled="!org" /></label>
        <label class="gs-field"><span class="fs-lab">{{ t('gare.regole.bonus') }}</span><input v-model.number="f.bonusPerCattura" class="fs-inp" type="number" inputmode="numeric" min="30" max="100" :disabled="!org" aria-describedby="r-bonus-h" /><span id="r-bonus-h" class="fs-hint">{{ t('gare.regole.bonusIntervallo') }}</span></label>
      </div>
      <ul class="sx-kv gs-rules">
        <li><b>{{ t('gare.regole.penalita') }}</b><span>{{ t('gare.prova.rPenalita') }}</span></li>
        <li><b>{{ t('gare.regole.pari') }}</b><span>{{ t('gare.prova.rPari') }}</span></li>
        <li><b>{{ t('gare.regole.cappotto') }}</b><span>{{ t('gare.prova.rCappotto') }}</span></li>
        <li><b>{{ t('gare.regole.assente') }}</b><span>{{ t('gare.prova.rAssente') }}</span></li>
      </ul>
      <p class="sx-tip" role="note"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ t('gare.regole.daConfermare') }}</span></p>
      <button type="button" class="sx-btn m-press" :aria-expanded="aperte" aria-controls="r-confermare" @click="aperte = !aperte">
        <component :is="aperte ? ChevronUp : ChevronDown" :size="22" aria-hidden="true" /> {{ aperte ? t('gare.regole.nascondi') : t('gare.regole.vedi', { n: daConfermare.length }) }}
      </button>
      <ul v-show="aperte" id="r-confermare" class="sx-kv gs-rules">
        <li v-for="k in daConfermare" :key="k"><span>{{ t(`gare.daConfermare.${k}`) }}</span></li>
      </ul>
      <p v-if="errore" class="fs-err" role="alert">{{ errore }}</p>
    </form>
    <div v-if="org" class="fs-bar"><div class="fs-bar-in">
      <button type="submit" form="regole-gara" class="sx-btn sx-btn-main m-press" :disabled="salvando"><Check :size="26" aria-hidden="true" /> {{ t('common.save') }}</button>
    </div></div>
  </div>
</template>

<script setup>
import { reactive, ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Check, Lock, HelpCircle, ChevronDown, ChevronUp } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import GaraStepper from './GaraStepper.vue'
import { fipsasApi } from '../../composables/useFipsas.js'
import { useToast } from '../../composables/useToast.js'

const props = defineProps({ prova: { type: Object, required: true } })
const emit = defineEmits(['aggiornata'])
const { t } = useI18n()
const router = useRouter()
const { toast } = useToast()
const org = computed(() => props.prova.ruolo === 'organizer')
const sorteggiata = computed(() => !!props.prova.sorteggio?.confirmedAt)
const daConfermare = ['bonus-per-catture-valide', 'conversione-da-tabella-cm', 'cappotto-con-assenti', 'settore-tecnico', 'riserve-di-squadra', 'scarti-nelle-selettive', 'spareggio-squadre-per-prova']
const f = reactive({ ...props.prova.regole })
const aperte = ref(false), salvando = ref(false), errore = ref('')
async function salva() {
  salvando.value = true; errore.value = ''
  try {
    const regole = { ...f }
    if (sorteggiata.value) regole.concorrentiPerSettore = undefined   // dopo il sorteggio i settori non si ridimensionano
    emit('aggiornata', await fipsasApi.patch(props.prova._id, { regole }))
    toast(t('gare.prova.salvata'), { type: 'success' })
    router.push(`/gare/${props.prova._id}`)
  } catch (e) { errore.value = e.response?.data?.error || t('common.error') } finally { salvando.value = false }
}
</script>

<style scoped>
.gs-rules li { display: grid; gap: 2px; }
.gs-rules li > b { text-align: left; }
.gs-rules li > span { color: var(--fg); }
</style>
