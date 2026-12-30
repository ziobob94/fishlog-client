<template>
  <!-- H9: chi scrive le pesate. -->
  <div>
    <PageHeader :title="t('gare.giudici.titolo')" :subtitle="t('gare.giudici.sotto')" :back="`/gare/${prova._id}`" fishy="always" tone="gare" />
    <main class="fs-page gs-page gs-nobar">
      <ul v-if="giudici.length" class="sx-list">
        <li v-for="g in giudici" :key="g._id" class="sx-row gs-row-static">
          <GaraAvatar :name="g.displayName" />
          <span class="sx-rt"><b>{{ g.displayName }}</b><span>{{ t('gare.ruolo.judge') }}</span></span>
          <button v-if="org" type="button" class="gs-mini gs-mini-dg m-press" :aria-label="`${t('gare.giudici.togli')} ${g.displayName}`" :disabled="lavoro" @click="rimuovi(g)">{{ t('gare.giudici.togli') }}</button>
        </li>
      </ul>
      <p v-else class="sx-note">{{ t('gare.giudici.nessuno') }}</p>

      <template v-if="org">
        <h2 class="sx-h">{{ t('gare.giudici.aggiungiTitolo') }}</h2>
        <label class="gs-search"><Search :size="22" aria-hidden="true" /><input v-model="ricerca" class="fs-inp" type="search" :placeholder="t('gare.giudici.cercaBreve')" :aria-label="t('gare.giudici.cerca')" @input="cerca" /></label>
        <p v-if="cercando" class="sx-note" role="status">{{ t('gare.giudici.cercando') }}</p>
        <p v-else-if="ricerca.trim().length >= 2 && !trovati.length" class="sx-note" role="status">{{ t('gare.giudici.nessunTrovato') }}</p>
        <ul v-if="trovati.length" class="sx-list">
          <li v-for="u in trovati" :key="u._id" class="sx-row gs-row-static">
            <GaraAvatar :name="u.displayName" />
            <span class="sx-rt"><b>{{ u.displayName }}</b></span>
            <button type="button" class="gs-mini m-press" :aria-label="`${t('common.add')} ${u.displayName}`" :disabled="lavoro" @click="aggiungi(u)">{{ t('common.add') }}</button>
          </li>
        </ul>
      </template>
      <p class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /> <span>{{ org ? t('gare.giudici.nota') : t('gare.giudici.solo') }}</span></p>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, watch, onBeforeUnmount } from 'vue'
import { useI18n } from 'vue-i18n'
import { Search, HelpCircle } from 'lucide-vue-next'
import PageHeader from '../PageHeader.vue'
import GaraAvatar from './GaraAvatar.vue'
import api from '../../utils/api.js'
import { fipsasApi } from '../../composables/useFipsas.js'
import { useToast } from '../../composables/useToast.js'

const props = defineProps({ prova: { type: Object, required: true } })
const emit = defineEmits(['aggiornata'])
const { t } = useI18n()
const { toast } = useToast()
const org = computed(() => props.prova.ruolo === 'organizer')

// elenco corrente dal server; ricerca utenti con l'endpoint già usato per amici e gruppi
const giudici = ref([...(props.prova.giudiciElenco || [])])
watch(() => props.prova.giudiciElenco, (g) => { giudici.value = [...(g || [])] })
const ricerca = ref(''), trovati = ref([]), cercando = ref(false), lavoro = ref(false)
let timer
onBeforeUnmount(() => clearTimeout(timer))
function cerca() {
  clearTimeout(timer)
  timer = setTimeout(async () => {
    if (ricerca.value.trim().length < 2) { trovati.value = []; return }
    cercando.value = true
    try {
      const { data } = await api.get('/users', { params: { search: ricerca.value.trim() } })
      trovati.value = (data.data || []).filter((u) => !giudici.value.some((g) => g._id === u._id))
    } catch { trovati.value = [] } finally { cercando.value = false }
  }, 300)
}
async function salvaGiudici(lista) {
  lavoro.value = true
  try {
    await fipsasApi.giudici(props.prova._id, lista.map((g) => g._id))
    giudici.value = lista
    emit('aggiornata', await fipsasApi.get(props.prova._id))
  } catch (e) { toast(e.response?.data?.error || t('common.error'), { type: 'danger' }) } finally { lavoro.value = false }
}
const aggiungi = (u) => { trovati.value = []; ricerca.value = ''; salvaGiudici([...giudici.value, u]) }
const rimuovi = (g) => salvaGiudici(giudici.value.filter((x) => x._id !== g._id))
</script>

<style scoped>
.gs-row-static { cursor: default; }
.gs-mini { flex: none; min-height: 48px; padding: 0 16px; border-radius: 999px; border: 2px solid var(--bd2); background: var(--sf); color: var(--fg); font: inherit; font-weight: 800; cursor: pointer; }
.gs-mini-dg { color: var(--dg); border-color: var(--dg); }
.gs-mini:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
.gs-mini:disabled { opacity: .55; }
</style>
