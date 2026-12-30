<template>
  <!-- H14: la classifica per chi non ha FishLog, con link e codice QR. -->
  <div>
    <PageHeader :title="t('gare.hub.link')" :subtitle="t('gare.link.sotto')" :back="`/gare/${prova._id}`" fishy="always" tone="gare" />
    <main class="fs-page gs-page" :class="{ 'gs-nobar': !acceso }">
      <div class="gs-switch">
        <span id="lk-vis" class="sx-rt"><b>{{ t('gare.link.visibile') }}</b><span>{{ t('gare.link.senzaIscriversi') }}</span></span>
        <div v-if="org" class="fs-seg2" role="group" aria-labelledby="lk-vis">
          <button type="button" :aria-pressed="acceso" :disabled="lavoro" @click="imposta(true)">{{ t('gare.link.si') }}</button>
          <button type="button" :aria-pressed="!acceso" :disabled="lavoro" @click="imposta(false)">{{ t('gare.link.no') }}</button>
        </div>
        <b v-else :class="acceso ? 'gs-st-ok' : 'gs-st-mu'">{{ acceso ? t('gare.link.si') : t('gare.link.no') }}</b>
      </div>

      <template v-if="acceso && prova.slug">
        <div class="gs-sheet">
          <div class="gs-qr" role="img" :aria-label="t('gare.pubblica.qrAlt')" v-html="qr"></div>
          <b>{{ t('gare.link.stampalo') }}</b>
          <span class="sx-note">{{ t('gare.link.qrEsempio') }}</span>
          <p class="gs-linktxt" tabindex="0" :aria-label="t('gare.pubblica.link')">{{ link }}</p>
        </div>
        <button type="button" class="sx-btn sx-btn-main m-press" @click="copia"><component :is="copiato ? Check : Copy" :size="26" aria-hidden="true" /> {{ copiato ? t('gare.pubblica.copiato') : t('gare.link.copia') }}</button>
        <RouterLink :to="`/gare/p/${prova.slug}`" class="sx-btn m-press"><Eye :size="22" aria-hidden="true" /> {{ t('gare.link.guarda') }}</RouterLink>
        <p class="sx-tip"><Eye :size="22" aria-hidden="true" /> <span>{{ t('gare.pubblica.privacy') }}</span></p>
      </template>
      <template v-else>
        <p class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ org ? t('gare.link.spentoOrg') : t('gare.pubblica.nonAttiva') }}</span></p>
        <p class="sx-note">{{ t('gare.pubblica.nota') }}</p>
      </template>
      <p v-if="errore" class="fs-err" role="alert">{{ errore }}</p>
    </main>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Copy, Check, Eye, HelpCircle } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import { fipsasApi } from '../../composables/useFipsas.js'
import { qrSvg } from '../../utils/qr.js'

const props = defineProps({ prova: { type: Object, required: true } })
const emit = defineEmits(['aggiornata'])
const { t } = useI18n()
const org = computed(() => props.prova.ruolo === 'organizer')
const acceso = computed(() => !!props.prova.isPublic)
const copiato = ref(false), lavoro = ref(false), errore = ref('')
const link = computed(() => `${location.origin}/gare/p/${props.prova.slug}`)
const qr = computed(() => { try { return qrSvg(link.value) } catch { return '' } })
async function imposta(v) {
  if (v === acceso.value) return
  lavoro.value = true; errore.value = ''
  try { emit('aggiornata', await fipsasApi.patch(props.prova._id, { isPublic: v })) } catch (e) { errore.value = e.response?.data?.error || t('common.error') } finally { lavoro.value = false }
}
async function copia() { try { await navigator.clipboard.writeText(link.value); copiato.value = true; setTimeout(() => (copiato.value = false), 2000) } catch { /* link già selezionabile nel testo */ } }
</script>
