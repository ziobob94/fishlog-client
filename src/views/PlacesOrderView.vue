<template>
  <!-- Metti in ordine (A13): un posto per riga, «Su», «Giù», «Togli». Tolto per sbaglio si rimette subito. -->
  <div class="places-order">
    <PageHeader :title="t('favorites.orderTitle')" :subtitle="t('places.orderSub')" back="/posti" tone="casa" :fishy="false" />
    <div class="sx">
      <p class="wx-sr" role="status" aria-live="polite">{{ announce }}</p>
      <ul class="sx-list">
        <li class="po-row po-lock">
          <span class="sx-o sx-o-sea" aria-hidden="true"><Lock :size="22" /></span>
          <span class="sx-rt"><b>{{ t('places.hereNow') }}</b><span>{{ t('places.alwaysFirst') }}</span></span>
        </li>
        <li v-for="(p, i) in fav.places" :key="p.id" class="po-row" :data-id="p.id">
          <div class="po-top"><span class="sx-o sx-o-sea" aria-hidden="true"><MapPin :size="22" /></span><b class="po-name">{{ p.name }}</b></div>
          <div class="po-btns">
            <button type="button" class="po-b m-press" data-act="up" :disabled="i === 0 || busy" :aria-label="t('favorites.moveUp', { name: p.name })" @click="step(p.id, -1)"><ChevronUp :size="22" aria-hidden="true" /> {{ t('favorites.up') }}</button>
            <button type="button" class="po-b m-press" data-act="down" :disabled="i === fav.places.length - 1 || busy" :aria-label="t('favorites.moveDown', { name: p.name })" @click="step(p.id, 1)"><ChevronDown :size="22" aria-hidden="true" /> {{ t('favorites.down') }}</button>
            <button type="button" class="po-b po-del m-press" :disabled="busy" :aria-label="t('favorites.remove', { name: p.name })" @click="remove(p.id)"><Trash2 :size="22" aria-hidden="true" /> {{ t('favorites.takeOff') }}</button>
          </div>
        </li>
      </ul>
      <p v-if="!fav.places.length" class="sx-note">{{ t('favorites.manageEmpty') }}</p>
      <p class="sx-tip po-undo"><Undo2 :size="22" aria-hidden="true" /> <span>{{ t('favorites.undoNote') }}</span></p>
    </div>
    <div class="po-done"><button type="button" class="sx-btn sx-btn-main m-press" @click="router.push('/posti')"><Check :size="24" aria-hidden="true" /> {{ t('favorites.done') }}</button></div>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRouter } from 'vue-router'
import { Lock, MapPin, ChevronUp, ChevronDown, Trash2, Undo2, Check } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import { useFavoritesStore } from '../stores/favorites.js'
import { useFavoriteActions } from '../composables/useFavoriteActions.js'
import '../assets/weather-simple.css'

const { t } = useI18n()
const router = useRouter()
const fav = useFavoritesStore()
const { report, removeWithUndo } = useFavoriteActions()
const busy = ref(false), announce = ref('')
onMounted(() => { if (!fav.loaded) fav.load() })

async function step(id, dir) {
  const from = fav.places.findIndex(p => p.id === id), to = from + dir
  if (to < 0 || to >= fav.places.length) return
  busy.value = true
  const s = await fav.move(from, to)
  busy.value = false
  if (!report(s)) return
  announce.value = t('favorites.moved', { name: fav.places[to]?.name || '', pos: to + 1, total: fav.places.length })
  await nextTick()     // il focus resta sullo stesso pulsante anche se la riga si è spostata
  document.querySelector(`.po-row[data-id="${id}"] [data-act="${dir < 0 ? 'up' : 'down'}"]:not(:disabled)`)?.focus()
    ?? document.querySelector(`.po-row[data-id="${id}"] [data-act="${dir < 0 ? 'down' : 'up'}"]`)?.focus()
}
const remove = id => removeWithUndo(id)
</script>

<style scoped>
.places-order { display: grid; gap: 16px; padding-bottom: calc(100px + env(safe-area-inset-bottom)); }
.po-row { display: grid; gap: 10px; padding: 12px 14px; }
.po-lock { display: flex; align-items: center; gap: 14px; }
.po-top { display: flex; align-items: center; gap: 14px; min-width: 0; }
.po-name { font-size: 1.06rem; min-width: 0; overflow-wrap: break-word; }
.po-btns { display: grid; grid-template-columns: repeat(auto-fit, minmax(5.2rem, 1fr)); gap: 8px; }
.po-b { display: flex; align-items: center; justify-content: center; gap: 6px; min-height: 52px; padding: 0 8px; border-radius: 18px; border: 2px solid var(--bd2); background: var(--sf); color: var(--fg); font: inherit; font-weight: 800; cursor: pointer; }
.po-b:disabled { opacity: .45; cursor: not-allowed; }
.po-del { color: var(--dg); }
.po-b:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
.po-undo { background: var(--b-casa); }
.po-done { position: fixed; left: 0; right: 0; bottom: 0; z-index: 5; padding: 12px 16px calc(12px + env(safe-area-inset-bottom)); background: var(--bg); border-top: 2px solid var(--bd); }
@media (min-width: 768px) { .po-done { position: static; padding: 0; border: 0; } .places-order { padding-bottom: 0; } }
</style>
