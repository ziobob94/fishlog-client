<template>
  <div class="am am-bar-sm">
    <PageHeader :title="t('amici.story.title')" :subtitle="t('amici.story.sub')" back="/feed" tone="amici" />

    <div class="am-spre" :style="previewUrl && !isVideo ? { backgroundImage: `url(${previewUrl})` } : null">
      <video v-if="isVideo" :src="previewUrl" class="am-spre-v" autoplay muted loop playsinline></video>
      <video v-show="liveOn && !previewUrl" ref="liveEl" class="am-spre-v" autoplay muted playsinline :aria-label="t('stories.cameraLive')"></video>
      <div v-if="camUnavailable && !previewUrl" class="am-spre-off" role="status">
        <b>{{ t('stories.cameraUnavailable') }}</b>
        <span>{{ t('stories.cameraUnavailableHint') }}</span>
      </div>
      <p v-else-if="!previewUrl && !liveOn && !previewStickers.length" class="am-spre-off">{{ session ? t('stories.empty') : t('stories.noSession') }}</p>
      <div class="am-spre-st">
        <StorySticker v-for="s in previewStickers" :key="s.kind" :sticker="s" />
      </div>
    </div>

    <div>
      <span class="fs-lab" id="lab-adh">{{ t('amici.story.addSticker') }}<small>{{ t('amici.story.stickerHint') }}</small></span>
      <div class="fs-chips" role="group" aria-labelledby="lab-adh">
        <button type="button" :aria-pressed="catchOn" :disabled="!hasCatches" @click="toggleCatch">{{ t('amici.story.theFish') }}</button>
        <button type="button" :aria-pressed="placeOn" :disabled="!session" @click="placeOn = !placeOn">{{ t('amici.story.thePlace') }}</button>
        <button type="button" :aria-pressed="waterOn" :disabled="!hasWater" @click="waterOn = !waterOn">{{ t('amici.story.theSea') }}</button>
      </div>
    </div>

    <div class="am-three">
      <button v-if="!previewUrl" type="button" class="sx-btn" :disabled="!liveOn" @click="snap"><Camera :size="20" aria-hidden="true" /> {{ t('stories.takePhoto') }}</button>
      <button v-else type="button" class="sx-btn" @click="reset"><RotateCw :size="20" aria-hidden="true" /> {{ t('stories.redo') }}</button>
      <button type="button" class="sx-btn" :disabled="!liveOn || !!previewUrl" @click="switchCamera"><SwitchCamera :size="20" aria-hidden="true" /> {{ t('amici.story.flip') }}</button>
      <button type="button" class="sx-btn" @click="galleryInput.click()"><ImageIcon :size="20" aria-hidden="true" /> {{ t('amici.story.fromPhotos') }}</button>
      <input ref="galleryInput" type="file" accept="image/*,video/*" class="sr-only" tabindex="-1" aria-hidden="true" @change="pickFile" />
    </div>

    <div>
      <span class="fs-lab" id="lab-aud">{{ t('amici.story.whoSees') }}</span>
      <div class="fs-chips" role="group" aria-labelledby="lab-aud">
        <button type="button" :aria-pressed="audience === 'all'" @click="audience = 'all'">{{ t('stories.everyone') }}</button>
        <button type="button" :aria-pressed="audience === 'friends'" @click="audience = 'friends'">{{ t('stories.friendsOnly') }}</button>
      </div>
      <p class="fs-hint">{{ t('stories.ttlHint') }}</p>
    </div>

    <div v-if="failed" class="fs-banner fs-banner-dg" role="alert" style="flex-wrap:wrap">
      <span><b>{{ t('stories.failedTitle') }}</b><br />{{ store.error || t('stories.failedHint') }}</span>
    </div>

    <BottomSheet v-model="catchPicker" :label="t('stories.pickCatch')">
      <div class="am-sheet">
        <h2>{{ t('stories.pickCatch') }}</h2>
        <button v-for="c in session?.catches || []" :key="c._id" type="button" class="sx-btn" @click="chooseCatch(c._id)">{{ c.species }}<template v-if="c.lengthCm">, {{ c.lengthCm }} cm</template></button>
        <button type="button" class="fs-link" @click="catchPicker = false">{{ t('amici.compose.backBtn') }}</button>
      </div>
    </BottomSheet>

    <div class="fs-bar"><div class="fs-bar-in">
      <div v-if="publishing && file" class="am-upl" role="progressbar" aria-valuemin="0" aria-valuemax="100" :aria-valuenow="progress"><i><b :style="{ width: progress + '%' }"></b></i></div>
      <template v-if="failed">
        <div class="fs-bar-two">
          <button type="button" class="sx-btn sx-btn-main" :disabled="publishing" @click="publish"><RotateCw :size="22" aria-hidden="true" /> {{ t('stories.retry') }}</button>
          <button type="button" class="sx-btn am-btn-dg" :disabled="publishing" @click="discard"><Trash2 :size="20" aria-hidden="true" /> {{ t('stories.discard') }}</button>
        </div>
      </template>
      <button v-else type="button" class="sx-btn sx-btn-main" :disabled="publishing || !canPublish" @click="publish">
        <SendHorizontal :size="24" aria-hidden="true" />
        {{ publishing ? (file ? t('stories.sending', { n: progress }) : t('stories.publishing')) : t('stories.publish') }}
      </button>
    </div></div>
  </div>
</template>

<script setup>
import { ref, computed, nextTick, onMounted, onBeforeUnmount } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Camera, SwitchCamera, Image as ImageIcon, SendHorizontal, RotateCw, Trash2 } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import BottomSheet from '../components/motion/BottomSheet.vue'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/amici-simple.css'
import api from '../utils/api.js'
import StorySticker from '../components/StorySticker.vue'
import { useStoryStore } from '../stores/stories.js'
import { useToast } from '../composables/useToast.js'

const { t } = useI18n()
const router = useRouter()
const route = useRoute()
const store = useStoryStore()
const { toast } = useToast()

const session = ref(null)
const file = ref(null)
const previewUrl = ref('')
const isVideo = computed(() => file.value?.type?.startsWith('video/'))
const audience = ref('friends')
const publishing = ref(false)
const catchOn = ref(false), catchId = ref(null), catchPicker = ref(false)
const galleryInput = ref(null)
const placeOn = ref(false), waterOn = ref(false)

const failed = ref(false)
const progress = ref(0)

// Fotocamera live: se manca o il permesso è negato, si propone la galleria.
const liveEl = ref(null)
const liveOn = ref(false)
const camUnavailable = ref(false)
const facing = ref('environment')
let stream = null

function stopLive() {
  stream?.getTracks().forEach(tr => tr.stop())
  stream = null
  liveOn.value = false
}
async function startLive() {
  stopLive()
  if (!navigator.mediaDevices?.getUserMedia) { camUnavailable.value = true; return }
  try {
    stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: facing.value }, audio: false })
    liveOn.value = true
    camUnavailable.value = false
    await nextTick()
    if (liveEl.value) { liveEl.value.srcObject = stream; liveEl.value.play?.().catch(() => {}) }
  } catch {
    camUnavailable.value = true
  }
}
function switchCamera() { facing.value = facing.value === 'environment' ? 'user' : 'environment'; startLive() }
function snap() {
  const v = liveEl.value
  if (!v?.videoWidth) return
  const c = document.createElement('canvas')
  c.width = v.videoWidth; c.height = v.videoHeight
  c.getContext('2d').drawImage(v, 0, 0)
  c.toBlob(b => { if (b) setFile(new File([b], 'storia.jpg', { type: 'image/jpeg' })) }, 'image/jpeg', 0.92)
}
function setFile(f) {
  if (previewUrl.value) URL.revokeObjectURL(previewUrl.value)
  file.value = f
  previewUrl.value = URL.createObjectURL(f)
  stopLive()
}

const hasCatches = computed(() => !!session.value?.catches?.length)
const hasWater = computed(() => {
  const s = session.value
  return !!s && (Object.values(s.sea || {}).some(v => v && typeof v !== 'object') || Object.values(s.weather || {}).some(v => v && typeof v !== 'object'))
})

const fmtCoords = c => (c?.lat != null && c?.lng != null) ? `${Number(c.lat).toFixed(2)}°N · ${Number(c.lng).toFixed(2)}°E` : ''
const previewStickers = computed(() => {
  const s = session.value, out = []
  if (!s) return out
  if (catchOn.value) {
    const c = s.catches.find(x => x._id === catchId.value)
    if (c) out.push({ kind: 'catch', label: [c.species, c.lengthCm ? `${c.lengthCm} cm` : (c.weightKg ? `${c.weightKg} kg` : '')].filter(Boolean).join(' · '), subtitle: fmtCoords(s.location?.coords) })
  }
  if (placeOn.value) out.push({ kind: 'place', label: s.location?.name || s.title, subtitle: fmtCoords(s.location?.coords) })
  if (waterOn.value) {
    const sea = s.sea || {}, w = s.weather || {}
    out.push({ kind: 'water', label: [sea.waterTemp != null && `${sea.waterTemp}°`, w.windSpeed != null && `${w.windSpeed} km/h`, w.tempAir != null && `aria ${w.tempAir}°C`].filter(Boolean).join(' · ') || t('stories.stickerWater') })
  }
  return out
})
const canPublish = computed(() => !!file.value || previewStickers.value.length > 0)

onMounted(async () => {
  startLive()
  try {
    const { data: list } = await api.get('/sessions', { params: { mine: 'true', limit: 1 } })
    const first = (list.data || list)[0]
    if (first) { const { data } = await api.get(`/sessions/${first._id}`); session.value = data }
  } catch { session.value = null }
})
onBeforeUnmount(() => { stopLive(); if (previewUrl.value) URL.revokeObjectURL(previewUrl.value) })

function pickFile(e) {
  const f = e.target.files?.[0]
  e.target.value = ''
  if (!f) return
  setFile(f)
}

function toggleCatch() {
  if (catchOn.value) { catchOn.value = false; return }
  if (session.value.catches.length === 1) { chooseCatch(session.value.catches[0]._id) } else { catchPicker.value = true }
}
function chooseCatch(id) { catchId.value = id; catchOn.value = true; catchPicker.value = false }

function reset() {
  if (previewUrl.value) URL.revokeObjectURL(previewUrl.value)
  file.value = null; previewUrl.value = ''; catchOn.value = false; catchId.value = null; placeOn.value = false; waterOn.value = false; catchPicker.value = false
  if (!camUnavailable.value) startLive()
}

async function publish() {
  if (!canPublish.value) return
  publishing.value = true
  failed.value = false
  progress.value = 0
  const stickers = []
  const sid = session.value?._id
  if (catchOn.value) stickers.push({ kind: 'catch', sessionId: sid, catchId: catchId.value })
  if (placeOn.value) stickers.push({ kind: 'place', sessionId: sid })
  if (waterOn.value) stickers.push({ kind: 'water', sessionId: sid })
  const created = await store.create({ audience: audience.value, stickers, file: file.value, onProgress: p => { progress.value = p } })
  publishing.value = false
  if (!created) { failed.value = true; return }
  toast(t('stories.published'), { type: 'success' })
  router.replace(route.query.from === 'board' ? '/board' : '/feed')
}

async function discard() {
  await store.discardDraft()
  failed.value = false
}
</script>
<style scoped>
.am-three { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
.am-three .sx-btn { min-height: 56px; padding: 6px; font-size: 1rem; gap: 6px; flex-wrap: wrap; }
:root[data-text='large'] .am-three, :root[data-text='xlarge'] .am-three { grid-template-columns: 1fr; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
</style>
