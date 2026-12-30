<template>
  <!-- Foto e video (D17): una scheda per ognuno con «Cosa si vede?» e «Togli», poi «Scatta» e «Dalle foto».
       variant «tile»: solo il riquadro «+ Foto» tratteggiato (D3, foto del pesce). -->
  <div class="mu" :class="{ 'mu-tile': variant === 'tile' }">
    <input ref="camInput" type="file" accept="image/*,video/*" capture="environment" class="gs-hide" @change="onFileChange" />
    <input ref="fileInput" type="file" multiple accept="image/*,video/*" class="gs-hide" @change="onFileChange" />

    <button v-if="variant === 'tile'" type="button" class="mu-add m-press" :disabled="uploading" @click="fileInput.click()">
      <span v-if="uploading" class="m-spinner" style="width:22px;height:22px"></span><Plus v-else :size="30" aria-hidden="true" />
      <b>{{ t('giornate.photo.addShort') }}</b>
    </button>

    <template v-else>
      <ul v-if="media.length" class="mu-list" role="list">
        <li v-for="(item, i) in media" :key="item._id" class="mu-card">
          <button v-if="item.type !== 'video'" type="button" class="mu-pic" :aria-label="t('catchGallery.open', { n: i + 1, total: media.length })" @click="gal?.open(i, $event.currentTarget)">
            <img :src="item.url" alt="" loading="lazy" />
          </button>
          <button v-else type="button" class="mu-pic mu-vid" @click="gal?.open(i, $event.currentTarget)"><Clapperboard :size="28" aria-hidden="true" /> {{ t('giornate.photo.video') }}</button>
          <div class="mu-body">
            <label class="fs-lab" :for="`cap-${item._id}`">{{ t('giornate.photo.what') }}</label>
            <input :id="`cap-${item._id}`" v-model="item.caption" type="text" class="fs-inp" :placeholder="t('giornate.photo.captionPh')" @blur="saveCaption(item)" @keydown.enter.prevent="saveCaption(item)" />
            <button type="button" class="sx-btn gs-danger m-press" @click="deleteTarget = item"><Trash2 :size="22" aria-hidden="true" /> {{ item.type !== 'video' ? t('giornate.photo.removeThis') : t('giornate.photo.removeVideo') }}</button>
          </div>
        </li>
      </ul>

      <div v-if="uploading" class="mu-prog" role="status">
        <div class="mu-bar"><i :style="{ width: progress + '%' }"></i></div>
        <span>{{ t('mediaUploader.uploadProgress', { progress }) }}</span>
      </div>
      <p v-if="error" class="fs-err" role="alert">{{ error }}</p>

      <div class="fs-two">
        <button type="button" class="sx-btn m-press" :disabled="uploading" @click="camInput.click()"><Camera :size="22" aria-hidden="true" /> {{ t('giornate.photo.shoot') }}</button>
        <button type="button" class="sx-btn m-press" :disabled="uploading" @click="fileInput.click()"><ImageIcon :size="22" aria-hidden="true" /> {{ t('giornate.photo.pick') }}</button>
      </div>
      <p class="fs-hint mu-hint">{{ t('giornate.photo.hint') }}</p>
    </template>

    <div class="gs-hide"><CatchGallery v-if="media.length" ref="gal" :media="media" /></div>

    <AskSheet v-model="askOpen" :title="t('giornate.photo.askTitle')" :text="t('giornate.photo.askText')" :safe="t('giornate.photo.askKeep')" :risky="t('giornate.photo.askRemove')" :busy="removing" @yes="doDelete" @no="deleteTarget = null" />
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { Plus, Camera, Image as ImageIcon, Trash2, Clapperboard } from 'lucide-vue-next'
import api from '../utils/api.js'
import { compressAll } from '../utils/image.js'
import CatchGallery from './CatchGallery.vue'
import AskSheet from './giornate/AskSheet.vue'

const { t } = useI18n()
const props = defineProps({
  sessionId: { type: String, required: true },
  media:     { type: Array, default: () => [] },
  variant:   { type: String, default: 'cards' },   // 'cards' | 'tile'
  // Permettono di puntare l'uploader ai media di una singola cattura invece
  // che a quelli della sessione, riusando lo stesso componente/endpoint base.
  uploadUrl: { type: String, default: null },
  itemBaseUrl: { type: String, default: null }
})
const emit = defineEmits(['update'])

const uploadEndpoint = props.uploadUrl || `/media/upload/${props.sessionId}`
const itemEndpoint   = props.itemBaseUrl || `/media/${props.sessionId}`

const fileInput    = ref(null)
const camInput     = ref(null)
const gal          = ref(null)
const uploading    = ref(false)
const progress     = ref(0)
const error        = ref('')
const deleteTarget = ref(null)
const removing     = ref(false)
const askOpen = computed({ get: () => !!deleteTarget.value, set: v => { if (!v) deleteTarget.value = null } })

function onFileChange(e) { upload([...e.target.files]); e.target.value = '' }

async function upload(files) {
  if (!files.length) return
  uploading.value = true; progress.value = 0; error.value = ''
  const fd = new FormData()
  for (const f of await compressAll(files)) fd.append('files', f)
  try {
    // Niente Content-Type esplicito: senza il boundary generato dal browser
    // per il FormData, il multipart non è più parsabile lato server.
    await api.post(uploadEndpoint, fd, {
      onUploadProgress: e => { progress.value = Math.round((e.loaded / (e.total || e.loaded || 1)) * 100) }
    })
    emit('update')
  } catch {
    error.value = navigator.onLine === false ? t('giornate.photo.offline') : t('giornate.photo.failed')
  } finally { uploading.value = false; progress.value = 0 }
}

async function saveCaption(item) {
  try { await api.patch(`${itemEndpoint}/${item._id}/caption`, { caption: item.caption }) } catch { error.value = t('giornate.photo.captionFailed') }
}

async function doDelete() {
  const item = deleteTarget.value
  if (!item) return
  removing.value = true
  try {
    await api.delete(`${itemEndpoint}/${item._id}`)
    emit('update')
    deleteTarget.value = null
  } catch { error.value = t('giornate.photo.removeFailed'); deleteTarget.value = null }
  finally { removing.value = false }
}
</script>

<style scoped>
.mu { display: grid; gap: 16px; min-width: 0; }
.mu-tile { display: block; }
.mu-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 16px; }
.mu-card { border-radius: 24px; background: var(--sf); border: 2px solid var(--bd); overflow: hidden; min-width: 0; }
.mu-pic { display: block; width: 100%; padding: 0; border: 0; background: var(--b-casa); cursor: pointer; }
.mu-pic img { display: block; width: 100%; max-height: 240px; object-fit: cover; }
.mu-pic:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: -4px; }
.mu-vid { display: flex; align-items: center; justify-content: center; gap: 10px; min-height: 120px; background: var(--fg); color: var(--bg); font: inherit; font-weight: 800; font-size: 1.1rem; }
.mu-body { display: grid; gap: 10px; padding: 12px 14px 14px; }
.mu-body .fs-lab { margin: 0; }
.mu-prog { display: grid; gap: 6px; text-align: center; font-weight: 700; }
.mu-bar { height: 12px; border-radius: 8px; background: var(--bd); overflow: hidden; }
.mu-bar i { display: block; height: 100%; background: var(--pb); border-radius: 8px; }
.mu-hint { text-align: center; margin: 0; }
.mu-add { width: 100%; height: 100%; min-height: 84px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; border-radius: 20px; border: 2px dashed var(--bd2); background: none; color: var(--fg); font: inherit; cursor: pointer; }
.mu-add:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
</style>
