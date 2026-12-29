<template>
  <div class="wx-bar">
    <div class="pb-btns">
      <button type="button" class="pb-b m-press" :aria-expanded="panel ? 'true' : 'false'" @click="togglePanel">
        <Search :size="22" aria-hidden="true" /> <span>{{ panel ? t('weather.closeSearch') : t('weather.change') }}</span>
      </button>
      <button v-if="place" type="button" class="pb-b m-press" :aria-disabled="offline || refreshing || undefined" @click="!offline && !refreshing && $emit('refresh')">
        <span v-if="refreshing" class="m-spinner" style="width:20px;height:20px" aria-hidden="true"></span><RefreshCw v-else :size="22" aria-hidden="true" />
        <span>{{ refreshing ? t('weather.refreshingShort') : t('weather.refreshShort') }}</span>
      </button>
    </div>

    <!-- Quale posto? Cerca, dove sono ora, un mare intero -->
    <div v-if="panel" class="wx-search">
      <PlaceInput always-down v-model="query" :placeholder="t('weather.search.placeholder')" :lat="place?.lat ?? null" :lng="place?.lng ?? null" @place="onPlace" />
      <button type="button" class="pb-wide m-press" :aria-pressed="mode === 'here'" @click="onHere"><LocateFixed :size="22" aria-hidden="true" /> {{ t('weather.useHere') }}</button>
      <h2 class="pb-h">{{ t('weather.wholeSea') }}</h2>
      <ul class="pb-seas" role="list" :aria-label="t('weather.search.zones')">
        <li v-for="z in zones" :key="z.key">
          <button type="button" class="pb-sea m-press" @click="onPlace({ name: t(`home.zones.items.${z.key}`), lat: z.lat, lng: z.lng })">
            <span class="pb-so" aria-hidden="true"><Waves :size="22" /></span>
            <span class="pb-sn">{{ t(`home.zones.items.${z.key}`) }}</span>
            <ChevronRight :size="22" aria-hidden="true" />
          </button>
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup>
// «Cambia posto» (cerca un luogo, usa la posizione, scegli un mare intero) e «Aggiorna». Il nome del luogo e l'ora stanno nell'intestazione della pagina.
import { ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { LocateFixed, Search, RefreshCw, Waves, ChevronRight } from 'lucide-vue-next'
import PlaceInput from '../form/PlaceInput.vue'
const props = defineProps({
  mode: { type: String, default: 'here' }, place: { type: Object, default: null }, updated: { type: String, default: '' },
  offline: Boolean, refreshing: Boolean, startOpen: Boolean,
})
const emit = defineEmits(['here', 'search', 'pick', 'refresh'])
const { t } = useI18n()
const query = ref('')
const panel = ref(props.startOpen)
watch(() => props.place?.name, n => { if (n && panel.value) query.value = n }, { immediate: true })
function togglePanel() { panel.value = !panel.value; if (panel.value) emit('search') }
function onPlace(p) { panel.value = false; emit('pick', p) }
function onHere() { panel.value = false; emit('here') }
const zones = [
  { key: 'adriatic', lat: 43.6, lng: 14.0 }, { key: 'tyrrhenian', lat: 40.0, lng: 12.3 }, { key: 'ligurian', lat: 43.7, lng: 8.6 },
  { key: 'ionian', lat: 38.3, lng: 17.3 }, { key: 'sicily', lat: 37.2, lng: 12.2 },
]
</script>

<style scoped>
.pb-btns { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.pb-b, .pb-wide { display: flex; align-items: center; justify-content: center; gap: 8px; min-height: 58px; padding: 8px 8px; border-radius: 20px; border: 2px solid var(--bd2); background: var(--sf); color: var(--fg); font: inherit; font-size: 1.06rem; font-weight: 800; line-height: 1.15; cursor: pointer; }
.pb-b[aria-disabled='true'] { opacity: .55; cursor: not-allowed; }
.pb-wide { width: 100%; }
.pb-b:focus-visible, .pb-wide:focus-visible, .pb-sea:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
.wx-search { display: grid; gap: 12px; }
.pb-h { font-size: 1.4rem; margin: 6px 0 0; }
.pb-seas { list-style: none; margin: 0; padding: 0; border-radius: 24px; border: 2px solid var(--bd); background: var(--sf); overflow: hidden; }
.pb-seas li + li { border-top: 2px solid var(--bd); }
.pb-sea { display: flex; align-items: center; gap: 14px; width: 100%; min-height: 68px; padding: 8px 14px; border: 0; background: none; color: var(--fg); font: inherit; font-size: 1.12rem; font-weight: 800; text-align: left; cursor: pointer; }
.pb-so { width: 44px; height: 44px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex: none; background: var(--b-gior); color: var(--ac); }
.pb-sn { flex: 1; min-width: 0; }
</style>
