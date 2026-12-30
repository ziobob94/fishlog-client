<template>
  <!-- Foto della cattura o della giornata: una foto grande che si sfoglia (con «Foto 1 di 4») e il visualizzatore a schermo intero (D19). -->
  <div v-if="items.length" class="cg" :class="variant">
    <div class="cg-frame">
      <div ref="slider" class="cg-slider" @scroll.passive="onSlide">
        <button v-for="(m, i) in items" :key="m._id || m.url" type="button" class="cg-slide" :aria-label="t('catchGallery.open', { n: i + 1, total: items.length })" @click="open(i, $event.currentTarget)">
          <img v-if="m.type !== 'video'" :src="m.url" :alt="m.caption || ''" loading="lazy" draggable="false" />
          <span v-else class="cg-video"><Clapperboard :size="44" aria-hidden="true" /><b>{{ t('giornate.photo.video') }}</b></span>
        </button>
      </div>
      <span class="cg-count">{{ t('giornate.photo.count', { n: Math.min(slide, items.length - 1) + 1, total: items.length }) }}</span>
    </div>
  </div>

  <Teleport to="body">
    <Transition name="cg-fade">
      <div v-if="viewing" class="cg-viewer" role="dialog" aria-modal="true" :aria-label="t('catchGallery.viewer')" @keydown="onKey">
        <div class="cgv-top">
          <button ref="closeBtn" type="button" class="cgv-btn" @click="close"><X :size="22" aria-hidden="true" /> {{ t('giornate.photo.close') }}</button>
          <span class="cgv-count">{{ t('giornate.photo.viewing', { n: Math.min(vIndex, items.length - 1) + 1, total: items.length }) }}</span>
        </div>
        <div ref="vSlider" class="cgv-slider" @scroll.passive="onVSlide">
          <div v-for="(m, i) in items" :key="m._id || m.url" class="cgv-slide">
            <img v-if="m.type !== 'video'" :src="m.url" :alt="m.caption || ''" loading="lazy" />
            <video v-else :src="m.url" controls preload="metadata" playsinline></video>
          </div>
        </div>
        <div v-if="meta" class="cgv-meta">
          <strong v-if="meta.title">{{ [meta.title, meta.measures].filter(Boolean).join(', ') }}</strong>
          <span v-if="meta.when" class="cgv-when">{{ meta.when }}</span>
          <span v-if="items[vIndex]?.caption" class="cgv-when">{{ items[vIndex].caption }}</span>
        </div>
        <div class="cgv-nav">
          <button type="button" class="cgv-go" :disabled="vIndex <= 0" @click="step(-1)"><ChevronLeft :size="22" aria-hidden="true" /> {{ t('giornate.photo.prev') }}</button>
          <button type="button" class="cgv-go" :disabled="vIndex >= items.length - 1" @click="step(1)"><ChevronRight :size="22" aria-hidden="true" /> {{ t('giornate.photo.next') }}</button>
        </div>
        <button v-if="canDelete" ref="trashBtn" type="button" class="cgv-del" @click="askRemove"><Trash2 :size="20" aria-hidden="true" /> {{ t('giornate.photo.remove') }}</button>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, computed, nextTick, watch, onBeforeUnmount } from 'vue'
import { useI18n } from 'vue-i18n'
import { X, Trash2, Clapperboard, ChevronLeft, ChevronRight } from 'lucide-vue-next'
import { visibleMedia, slideIndexAt } from '../utils/catchMedia.js'

const props = defineProps({
  media: { type: Array, default: () => [] },
  variant: { type: String, default: 'hero' }, // 'hero' | 'strip'
  canDelete: { type: Boolean, default: false },
  meta: { type: Object, default: null }       // { title, measures, when } mostrati sotto la foto a schermo intero
})
const emit = defineEmits(['remove'])
const { t } = useI18n()

const items = computed(() => visibleMedia(props.media))
const slider = ref(null), vSlider = ref(null), closeBtn = ref(null), trashBtn = ref(null)
const slide = ref(0)
const viewing = ref(false)
const vIndex = ref(0)
let returnEl = null

const onSlide = () => { const el = slider.value; if (el) slide.value = slideIndexAt(el.scrollLeft, el.firstElementChild?.clientWidth || el.clientWidth, items.value.length) }
const onVSlide = () => { const el = vSlider.value; if (el) vIndex.value = slideIndexAt(el.scrollLeft, el.clientWidth, items.value.length) }

// `trigger`: elemento a cui restituire il focus alla chiusura (miniatura o diapositiva).
async function open(i = 0, trigger = null) {
  if (!items.value.length) return
  returnEl = trigger || document.activeElement
  vIndex.value = Math.min(i, items.value.length - 1)
  viewing.value = true
  document.body.style.overflow = 'hidden'
  await nextTick()
  if (vSlider.value) vSlider.value.scrollLeft = vIndex.value * vSlider.value.clientWidth
  closeBtn.value?.focus()
}
function close() {
  if (!viewing.value) return
  viewing.value = false
  document.body.style.overflow = ''
  const el = returnEl; returnEl = null
  nextTick(() => { if (el?.isConnected) el.focus?.() })
}
function onKey(e) {
  if (e.key === 'Escape') { e.stopPropagation(); close(); return }
  if (e.key === 'Tab') { // il focus resta nel visualizzatore
    const btns = [...document.querySelectorAll('.cg-viewer button:not(:disabled)')]
    const idx = btns.indexOf(document.activeElement)
    if (!btns.length) return
    e.preventDefault()
    btns[(idx + (e.shiftKey ? btns.length - 1 : 1)) % btns.length].focus()
  }
  if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
    const el = vSlider.value
    if (el) el.scrollBy({ left: (e.key === 'ArrowRight' ? 1 : -1) * el.clientWidth, behavior: 'smooth' })
  }
}
function step(d) {
  const el = vSlider.value
  if (!el) return
  const next = Math.max(0, Math.min(items.value.length - 1, vIndex.value + d))
  vIndex.value = next
  el.scrollTo({ left: next * el.clientWidth, behavior: document.documentElement.dataset.motion === 'reduce' ? 'auto' : 'smooth' })
}
function askRemove() {
  const m = items.value[vIndex.value]
  if (m) emit('remove', m)
}

// Se la foto aperta viene eliminata: resta il visualizzatore sulla successiva, o si chiude se non ce ne sono più.
watch(() => items.value.length, n => {
  if (!n) close()
  else if (vIndex.value >= n) vIndex.value = n - 1
  if (slide.value >= n) slide.value = Math.max(0, n - 1)
})
onBeforeUnmount(() => { if (viewing.value) document.body.style.overflow = '' })

defineExpose({ open, close })
</script>

<style scoped>
.cg-frame { position: relative; border-radius: 28px; overflow: hidden; background: var(--b-casa); border: 2px solid var(--bd); }
.cg.hero .cg-frame { height: min(62vw, 280px); }
.cg.strip .cg-frame { height: 170px; border-radius: 22px; }
.cg-slider { display: flex; height: 100%; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; overscroll-behavior-x: contain; }
.cg-slider::-webkit-scrollbar { display: none; }
.cg-slide { flex: 0 0 100%; scroll-snap-align: center; padding: 0; margin: 0; border: 0; background: none; cursor: pointer; position: relative; min-width: 0; display: block; }
.cg-slide:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: -4px; }
.cg-slide img { width: 100%; height: 100%; object-fit: cover; display: block; }
.cg-video { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; width: 100%; height: 100%; background: var(--fg); color: var(--bg); }
.cg-count { position: absolute; right: 12px; top: 12px; display: inline-block; padding: 5px 12px; border-radius: 14px; background: var(--fg); color: var(--bg); font-size: 1rem; font-weight: 800; }

.cg-viewer { position: fixed; inset: 0; z-index: 1000; background: #2b1d14; color: #fff4e6; display: flex; flex-direction: column; gap: 10px; padding: 0 16px calc(16px + env(safe-area-inset-bottom)); }
.cgv-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; padding-top: calc(12px + env(safe-area-inset-top)); }
.cgv-btn { display: inline-flex; align-items: center; gap: 6px; min-height: 52px; padding: 0 16px 0 10px; border: 2px solid #d3b48d; border-radius: 999px; background: #fff8ef; color: #2b1d14; font: inherit; font-weight: 800; font-size: 1.05rem; cursor: pointer; }
.cgv-btn:focus-visible, .cgv-go:focus-visible, .cgv-del:focus-visible { outline: 3px solid #5cd0d6; outline-offset: 3px; }
.cgv-count { font-weight: 800; font-size: 1.05rem; text-align: right; }
.cgv-slider { flex: 1; min-height: 0; display: flex; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; overscroll-behavior: contain; }
.cgv-slider::-webkit-scrollbar { display: none; }
.cgv-slide { flex: 0 0 100%; scroll-snap-align: center; display: flex; align-items: center; justify-content: center; min-width: 0; padding: 4px 0; }
.cgv-slide img, .cgv-slide video { max-width: 100%; max-height: 100%; object-fit: contain; border-radius: 28px; }
.cgv-meta { display: flex; flex-direction: column; align-items: center; gap: 2px; text-align: center; }
.cgv-meta strong { font-size: 1.15rem; font-weight: 800; overflow-wrap: break-word; }
.cgv-when { color: #ead9c4; font-size: 1rem; overflow-wrap: break-word; }
.cgv-nav { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.cgv-go { display: flex; align-items: center; justify-content: center; gap: 6px; min-height: 56px; border-radius: 20px; border: 2px solid #d3b48d; background: #fff8ef; color: #2b1d14; font: inherit; font-weight: 800; font-size: 1.06rem; cursor: pointer; }
.cgv-go:disabled { opacity: .45; cursor: default; }
.cgv-del { display: flex; align-items: center; justify-content: center; gap: 8px; min-height: 56px; border-radius: 20px; border: 2px solid #ff8a8a; background: #fff8ef; color: #b3261e; font: inherit; font-weight: 800; font-size: 1.06rem; cursor: pointer; }
@media (max-width: 400px) { :root[data-text='xlarge'] .cgv-nav { grid-template-columns: 1fr; } }

.cg-fade-enter-active { transition: opacity var(--motion-base) var(--ease-enter); }
.cg-fade-leave-active { transition: opacity var(--motion-fast) var(--ease-exit); }
.cg-fade-enter-from, .cg-fade-leave-to { opacity: 0; }
@media (prefers-reduced-motion: reduce) { .cg-slider, .cgv-slider { scroll-behavior: auto; } }
</style>
