<template>
  <!-- Stella per salvare o togliere un posto dalle preferite: stesso componente nella Home e nell'header del Meteo.
       Al limite (e se il posto non è già salvato) è disattivata (aria-disabled) e dice perché. -->
  <div v-if="asSwitch" class="fs-sw">
    <div class="fs-sw-t"><b>{{ t('weather.mineQ') }}</b><span>{{ t('weather.mineSub') }}</span></div>
    <div class="fs-sw-seg" role="group" :aria-label="t('weather.mineQ')">
      <button type="button" class="m-press" :class="{ on: saved }" :aria-pressed="saved ? 'true' : 'false'" :aria-label="`${t('weather.yes')}: ${t('favorites.save', { name })}`" :aria-disabled="(!saved && blocked) || undefined" @click="!saved && onClick()">{{ t('weather.yes') }}</button>
      <button type="button" class="m-press" :class="{ on: !saved }" :aria-pressed="!saved ? 'true' : 'false'" :aria-label="`${t('weather.no')}: ${t('favorites.unsave', { name })}`" @click="saved && onClick()">{{ t('weather.no') }}</button>
    </div>
    <span :id="msgId + 's'" class="fs-msg" :hidden="!blocked || undefined">{{ t('favorites.limit', { n: MAX }) }}</span>
  </div>
  <span v-else class="fs-wrap">
    <button type="button" class="fs-btn m-press" :class="{ 'is-on': saved, 'fs-lab': labelled }" :aria-pressed="saved ? 'true' : 'false'" :aria-disabled="blocked || undefined"
      :aria-describedby="blocked ? msgId : undefined" :aria-label="saved ? t('favorites.unsave', { name }) : t('favorites.save', { name })" :title="saved ? t('favorites.unsave', { name }) : t('favorites.save', { name })" @click="onClick">
      <Star :size="22" aria-hidden="true" :fill="saved ? 'currentColor' : 'none'" /><span v-if="labelled">{{ saved ? t('weather.sx.saved') : t('weather.sx.save') }}</span>
    </button>
    <span :id="msgId" class="fs-msg" :class="{ 'fs-sr': !showMessage }" :hidden="!blocked || undefined">{{ t('favorites.limit', { n: MAX }) }}</span>
  </span>
</template>

<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { Star } from 'lucide-vue-next'
import { useFavoritesStore } from '../../stores/favorites.js'
import { useFavoriteActions } from '../../composables/useFavoriteActions.js'
import { MAX_FAVORITES as MAX } from '../../utils/favorites.js'

const props = defineProps({ place: { type: Object, default: null }, showMessage: Boolean, asSwitch: Boolean, labelled: Boolean })   // place: { name, lat, lon|lng }
const { t } = useI18n()
const fav = useFavoritesStore()
const { toggle, report } = useFavoriteActions()
const name = computed(() => props.place?.name || t('weather.yourPosition'))
const saved = computed(() => !!props.place && !!fav.findSame(props.place))
const blocked = computed(() => !saved.value && fav.limitReached)
const msgId = `fs-msg-${Math.random().toString(36).slice(2, 8)}`
function onClick() {
  if (!props.place) return
  if (blocked.value) { report('limit'); return }
  toggle({ ...props.place, name: name.value })
}
</script>

<style scoped>
.fs-wrap { display: inline-flex; flex-direction: column; align-items: center; }
.fs-btn { min-width: 48px; min-height: 48px; display: inline-flex; align-items: center; justify-content: center; border: 0; border-radius: 12px; background: none; color: rgb(var(--color-muted)); cursor: pointer; }
.fs-btn.fs-lab { gap: 10px; width: 100%; min-height: 58px; padding: 8px 14px; border-radius: 20px; border: 2px solid var(--bd2); background: var(--sf); color: var(--fg); font: inherit; font-size: 1.06rem; font-weight: 800; }
.fs-wrap:has(.fs-lab) { display: flex; flex-direction: column; align-items: stretch; }
.fs-btn.is-on { color: rgb(var(--color-sand)); }
.fs-btn[aria-disabled='true'] { opacity: .45; cursor: not-allowed; }
.fs-btn:focus-visible { outline: 2px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
.fs-msg { font-size: 0.9rem; font-weight: 600; color: rgb(var(--color-sand-text)); }
.fs-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.fs-sw { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; padding: 14px 16px; border-radius: 24px; border: 2px solid var(--bd); background: var(--sf); }
.fs-sw-t { display: flex; flex-direction: column; min-width: 0; flex: 1 1 10rem; }
.fs-sw-t b { font-size: 1.12rem; font-weight: 800; }
.fs-sw-t span { color: rgb(var(--color-muted)); font-weight: 600; }
.fs-sw-seg { display: inline-flex; border-radius: 24px; border: 2px solid var(--bd2); overflow: hidden; }
.fs-sw-seg button { min-width: 64px; min-height: 52px; padding: 0 18px; border: 0; background: var(--sf); color: var(--fg); font: inherit; font-weight: 900; cursor: pointer; }
.fs-sw-seg button.on { background: var(--fg); color: var(--bg); }
.fs-sw-seg button[aria-disabled='true'] { opacity: .45; cursor: not-allowed; }
.fs-sw-seg button:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: -3px; }
.fs-sw .fs-msg { flex-basis: 100%; }
</style>
