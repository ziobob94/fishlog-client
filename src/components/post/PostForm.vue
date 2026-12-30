<template>
  <form :id="formId" class="am" novalidate @submit.prevent="submit">
    <!-- Foto e video: si caricano solo quando si pubblica -->
    <template v-if="form.type === 'post'">
      <div>
        <p class="fs-lab">{{ t('posts.form.mediaLabel') }}</p>
        <div class="am-photos" :class="{ dragging }" @dragover.prevent="dragging = true" @dragleave="dragging = false" @drop.prevent="onDrop">
          <div v-for="(item, i) in pendingFiles" :key="item.id" class="am-ph">
            <img v-if="!item.isVideo" :src="item.previewUrl" alt="" />
            <video v-else :src="item.previewUrl" muted />
            <button type="button" :aria-label="t('amici.compose.takeOffN', { n: i + 1 })" @click.stop="removeFile(item)">{{ t('amici.compose.takeOff') }}</button>
          </div>
          <button type="button" class="am-ph-add" @click="fileInput.click()"><Plus :size="30" aria-hidden="true" />{{ t('amici.compose.add') }}</button>
        </div>
      </div>
    </template>

    <div v-if="form.type === 'event'">
      <label for="post-title" class="fs-lab">{{ t('amici.compose.what') }}</label>
      <input id="post-title" v-model="form.title" type="text" class="fs-inp" :placeholder="t('amici.compose.whatPh')" autocomplete="off" maxlength="120" />
    </div>

    <div>
      <label for="post-body" class="fs-lab">{{ form.type === 'event' ? t('amici.compose.more') : t('amici.compose.whatToSay') }}</label>
      <textarea id="post-body" v-model="form.body" class="fs-inp" rows="3" :placeholder="form.type === 'event' ? t('amici.compose.morePh') : t('posts.form.bodyPlaceholder')"></textarea>
    </div>

    <template v-if="form.type === 'event'">
      <div class="fs-two">
        <div>
          <label for="post-date" class="fs-lab">{{ t('amici.compose.day') }}</label>
          <input id="post-date" type="date" class="fs-inp" :value="when.day" @input="e => setWhen({ day: e.target.value })" />
        </div>
        <div>
          <label for="post-time" class="fs-lab">{{ t('amici.compose.time') }}</label>
          <input id="post-time" type="time" class="fs-inp" :value="when.time" @input="e => setWhen({ time: e.target.value })" />
        </div>
      </div>
      <div>
        <span class="fs-lab">{{ t('amici.compose.where') }}</span>
        <LocationPicker
          :lat="form.event.location.lat"
          :lng="form.event.location.lng"
          :name="form.event.location.name"
          :name-placeholder="t('posts.form.locationPlaceholder')"
          @update:lat="v => form.event.location.lat = v"
          @update:lng="v => form.event.location.lng = v"
          @update:name="v => form.event.location.name = v"
        />
      </div>
      <div>
        <div v-if="pendingFiles.length" class="am-photos" style="margin-bottom:12px">
          <div v-for="(item, i) in pendingFiles" :key="item.id" class="am-ph">
            <img v-if="!item.isVideo" :src="item.previewUrl" alt="" />
            <video v-else :src="item.previewUrl" muted />
            <button type="button" :aria-label="t('amici.compose.takeOffN', { n: i + 1 })" @click.stop="removeFile(item)">{{ t('amici.compose.takeOff') }}</button>
          </div>
        </div>
        <button type="button" class="sx-btn" @click="fileInput.click()"><Camera :size="22" aria-hidden="true" /> {{ t('amici.compose.addPhoto') }}</button>
      </div>
    </template>
    <input ref="fileInput" type="file" multiple accept="image/*,video/*" class="hidden" tabindex="-1" aria-hidden="true" @change="onFileChange" />

    <div v-if="saving && pendingFiles.length" class="am-upl" role="status">
      <b>{{ t('posts.form.uploadingPhotos', { n: currentPhoto, total: pendingFiles.length }) }}</b>
      <i role="progressbar" aria-valuemin="0" aria-valuemax="100" :aria-valuenow="uploadProgress"><b :style="{ width: uploadProgress + '%' }"></b></i>
    </div>

    <!-- Da quale giornata? (solo racconto): luogo, specie e misure compaiono sul racconto, le coordinate esatte restano nascoste -->
    <template v-if="form.type === 'post' && mySessions.length">
      <div>
        <span class="fs-lab" id="lab-day">{{ t('amici.compose.fromDay') }}</span>
        <button type="button" class="am-day" aria-labelledby="lab-day day-txt" @click="daySheet = true">
          <span class="sx-o sx-o-sea" aria-hidden="true"><CalendarDays :size="24" /></span>
          <span class="sx-rt" id="day-txt"><b>{{ chosenSession ? dayLabel(chosenSession) : t('amici.compose.dayNone') }}</b><span>{{ chosenSession ? t('amici.compose.dayHint') : t('amici.compose.pickDay') }}</span></span>
          <ChevronRight class="sx-chev" :size="24" aria-hidden="true" />
        </button>
      </div>
      <div v-if="chosenSession?.catches?.length">
        <span class="fs-lab" id="lab-fish">{{ t('amici.compose.whichFish') }}</span>
        <div class="fs-chips" role="group" aria-labelledby="lab-fish">
          <button v-for="c in chosenSession.catches" :key="c._id" type="button" :aria-pressed="form.featuredCatchId === c._id" @click="form.featuredCatchId = c._id">{{ c.species }}<template v-if="c.lengthCm"> {{ c.lengthCm }} cm</template></button>
          <button type="button" :aria-pressed="!form.featuredCatchId" @click="form.featuredCatchId = ''">{{ t('amici.compose.noFish') }}</button>
        </div>
      </div>
    </template>

    <div>
      <span class="fs-lab" id="lab-who">{{ form.type === 'event' ? t('amici.compose.whoInvite') : t('amici.compose.whoSees') }}</span>
      <div class="fs-chips" role="group" aria-labelledby="lab-who">
        <button v-for="v in ['public', 'group', 'private']" :key="v" type="button" :aria-pressed="form.visibility === v" @click="form.visibility = v">{{ whoLabel(v) }}</button>
      </div>
      <p v-if="form.visibility !== 'group'" class="fs-hint">{{ t('amici.compose.groupHint') }}</p>
    </div>
    <div v-if="form.visibility === 'group'">
      <span class="fs-lab">{{ t('amici.compose.whichGroup') }}</span>
      <ul v-if="groups.length" class="am-radio" role="group" :aria-label="t('amici.compose.whichGroup')">
        <li v-for="g in groups" :key="g._id">
          <button type="button" class="am-pick" :aria-pressed="form.allowedGroups[0] === g._id" @click="form.allowedGroups = [g._id]">
            <span class="sx-o" aria-hidden="true"><Users :size="24" /></span>
            <span class="am-pt"><b>{{ g.name }}</b><small>{{ t('amici.compose.peopleN', { n: g.members?.length || 0 }, g.members?.length || 0) }}</small></span>
            <span class="am-circle" aria-hidden="true"><Check v-if="form.allowedGroups[0] === g._id" :size="22" /></span>
            <span class="sr-only">{{ form.allowedGroups[0] === g._id ? t('amici.newChat.chosen') : t('amici.newChat.notChosen') }}</span>
          </button>
        </li>
      </ul>
      <div v-else class="sx-card">
        <p class="sx-p">{{ t('amici.compose.noGroups') }}</p>
        <RouterLink to="/groups?nuovo=1" class="sx-btn"><Plus :size="20" aria-hidden="true" /> {{ t('amici.compose.makeGroup') }}</RouterLink>
      </div>
    </div>

    <button v-if="!hideSubmit" type="submit" class="sx-btn sx-btn-main" :disabled="saving">
      {{ saving ? t('amici.compose.publishing') : t('amici.compose.publish') }}
    </button>
    <p v-if="error" class="fs-err" role="alert">{{ error }}</p>
    <button v-if="error && createdPost" type="submit" class="sx-btn" :disabled="saving"><RotateCw :size="20" aria-hidden="true" /> {{ t('amici.compose.retry') }}</button>

    <BottomSheet v-model="daySheet" :label="t('amici.compose.pickDayTitle')">
      <div class="am-sheet">
        <h2>{{ t('amici.compose.pickDayTitle') }}</h2>
        <button type="button" class="sx-btn" :aria-pressed="!form.sessionId" @click="chooseDay('')">{{ t('amici.compose.noDay') }}</button>
        <button v-for="s in mySessions" :key="s._id" type="button" class="sx-btn" :aria-pressed="form.sessionId === s._id" @click="chooseDay(s._id)">{{ dayLabel(s) }}</button>
        <button type="button" class="fs-link" @click="daySheet = false">{{ t('amici.compose.backBtn') }}</button>
      </div>
    </BottomSheet>
  </form>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch } from 'vue'
import { storeToRefs } from 'pinia'
import { useI18n } from 'vue-i18n'
import { Plus, Camera, CalendarDays, ChevronRight, Users, Check, RotateCw } from 'lucide-vue-next'
import { RouterLink } from 'vue-router'
import BottomSheet from '../motion/BottomSheet.vue'
import { splitDateTime, joinDateTime } from '../../utils/amici.js'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'
import '../../assets/amici-simple.css'
import { useGroupStore } from '../../stores/groups.js'
import { useAuthStore } from '../../stores/auth.js'
import LocationPicker from '../form/LocationPicker.vue'
import api from '../../utils/api.js'
import { compressAll, uploadErrorMessage } from '../../utils/image.js'

const emit = defineEmits(['created', 'state'])
const props = defineProps({
  createFn: { type: Function, required: true },
  initialType: { type: String, default: 'post' },
  formId: { type: String, default: 'post-form' },
  hideSubmit: { type: Boolean, default: false }
})

const { t } = useI18n()
const groupStore = useGroupStore()
const authStore  = useAuthStore()
const { groups } = storeToRefs(groupStore)

const saving = ref(false)
const error  = ref('')
const uploadProgress = ref(0)
// Se il post è stato creato ma le foto non sono salite, «Riprova» ricarica solo le foto (niente doppioni).
const createdPost = ref(null)
const currentPhoto = computed(() => Math.min(pendingFiles.value.length, Math.max(1, Math.ceil(uploadProgress.value / 100 * pendingFiles.value.length))))
const isNetworkError = e => !!e && !e.response && (e.code === 'ERR_NETWORK' || e.message === 'Network Error')

const fileInput = ref(null)
const dragging  = ref(false)
const pendingFiles = ref([])
watch([saving, uploadProgress], () => emit('state', { saving: saving.value, progress: uploadProgress.value }))

function defaultVisibility() {
  const pref = authStore.user?.defaultVisibility
  return ['public', 'group', 'private'].includes(pref) ? pref : 'public'
}

function emptyForm() {
  return {
    type: props.initialType === 'event' ? 'event' : 'post',
    title: '',
    body: '',
    visibility: defaultVisibility(),
    allowedGroups: [],
    sessionId: '',
    featuredCatchId: '',
    event: { location: { name: '', lat: null, lng: null }, date: '' }
  }
}
const form = ref(emptyForm())

watch(() => props.initialType, (value) => {
  form.value.type = value === 'event' ? 'event' : 'post'
})

const mySessions = ref([])
const chosenSession = computed(() => mySessions.value.find(s => s._id === form.value.sessionId) || null)
const fmtDate = d => new Date(d).toLocaleDateString('it-IT', { day: '2-digit', month: 'short' })

onMounted(async () => {
  if (!groups.value.length) groupStore.fetchGroups()
  try {
    const { data } = await api.get('/sessions', { params: { mine: true, limit: 20 } })
    mySessions.value = (data.data || []).filter(s => s.status !== 'ongoing' && !s._pending)
  } catch { /* il collegamento all'uscita è facoltativo */ }
})
onBeforeUnmount(() => clearPendingFiles())

function addFiles(files) {
  for (const file of files) {
    if (!/^image\/|^video\//.test(file.type)) continue
    pendingFiles.value.push({
      id: `${Date.now()}_${Math.random()}`,
      file,
      isVideo: file.type.startsWith('video/'),
      previewUrl: URL.createObjectURL(file)
    })
  }
}
function onFileChange(e) { addFiles([...e.target.files]); e.target.value = '' }
function onDrop(e) { dragging.value = false; addFiles([...e.dataTransfer.files]) }

function removeFile(item) {
  URL.revokeObjectURL(item.previewUrl)
  pendingFiles.value = pendingFiles.value.filter(f => f.id !== item.id)
}

function clearPendingFiles() {
  pendingFiles.value.forEach(f => URL.revokeObjectURL(f.previewUrl))
  pendingFiles.value = []
}

function fail(msg, id) {
  error.value = msg
  if (id) document.getElementById(id)?.focus()
}

const when = computed(() => splitDateTime(form.value.event.date))
function setWhen(part) {
  const cur = when.value
  form.value.event.date = joinDateTime(part.day ?? cur.day, part.time ?? cur.time)
}
const whoLabel = v => v === 'public' ? t('amici.compose.everyone') : v === 'group' ? t('amici.compose.aGroup') : t('amici.compose.onlyMe')
const daySheet = ref(false)
function chooseDay(id) { form.value.sessionId = id; form.value.featuredCatchId = ''; daySheet.value = false }
const dayLabel = s => {
  const day = new Date(s.date).toLocaleDateString('it-IT', { day: 'numeric', month: 'long' })
  const place = s.title || s.location?.name
  return place ? `${day}, ${place}` : day
}

async function submit() {
  error.value = ''
  const ev = form.value.type === 'event'
  if (ev && !form.value.title.trim()) return fail(t('amici.compose.needTitle'), 'post-title')
  if (ev && !form.value.event.date) return fail(t('amici.compose.needDay'), 'post-date')
  if (!ev && !form.value.body.trim()) return fail(t('amici.compose.needText'), 'post-body')
  if (form.value.visibility === 'group' && !form.value.allowedGroups[0]) return fail(t('amici.compose.needGroup'))
  saving.value = true
  uploadProgress.value = 0
  try {
    const payload = { ...form.value }
    if (!payload.body.trim()) payload.body = payload.title
    if (payload.type !== 'event') delete payload.event
    if (payload.type === 'event' || !payload.sessionId) { delete payload.sessionId; delete payload.featuredCatchId }
    if (!payload.featuredCatchId) delete payload.featuredCatchId
    let created = createdPost.value || await props.createFn(payload)
    createdPost.value = created

    if (pendingFiles.value.length) {
      const fd = new FormData()
      for (const f of await compressAll(pendingFiles.value.map(i => i.file))) fd.append('files', f)
      // Niente Content-Type esplicito: senza il boundary generato dal browser
      // per il FormData, il multipart non è più parsabile lato server.
      await api.post(`/media/upload/post/${created._id}`, fd, {
        onUploadProgress: e => { uploadProgress.value = Math.round((e.loaded / e.total) * 100) }
      })
      const { data } = await api.get(`/posts/${created._id}`)
      created = data
    }

    createdPost.value = null
    emit('created', created)
    clearPendingFiles()
    form.value = emptyForm()
  } catch (e) {
    error.value = isNetworkError(e) ? t('posts.form.networkError') : uploadErrorMessage(e, t)
  } finally {
    saving.value = false
    uploadProgress.value = 0
  }
}
</script>

<style scoped>
.hidden { display: none; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
textarea.fs-inp { resize: none; }
</style>
