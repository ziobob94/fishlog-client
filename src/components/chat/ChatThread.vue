<template>
  <div v-if="error" class="error-banner"><AlertTriangle :size="16" /> {{ error }}</div>

  <div v-else class="thread">
    <div ref="scrollEl" class="messages-list">
      <div v-if="chatStore.loading && !chatStore.messages.length" class="state-center"><div class="m-spinner"></div></div>

      <div class="am-msgs">
      <template v-for="(m, i) in chatStore.messages" :key="m._id">
        <p v-if="showDateSeparator(m, i)" class="am-day">{{ formatDateSeparator(m.createdAt) }}</p>

        <div class="am-msg" :class="{ mine: isMine(m) }">
          <RouterLink v-if="showSender(m) && m.sender?._id" :to="`/users/${m.sender._id}`" class="am-who">{{ m.sender?.displayName || m.sender?.email }}</RouterLink>
          <span v-else-if="showSender(m)" class="am-who">{{ m.sender?.displayName || m.sender?.email }}</span>

          <span v-if="m.deleted" class="am-bubble del"><Ban :size="16" aria-hidden="true" /> {{ t('chat.deletedMessage') }}</span>

          <template v-else>
            <component :is="isMine(m) && (!m.type || m.type === 'text') ? 'button' : 'div'" v-if="!m.type || m.type === 'text'" :type="isMine(m) ? 'button' : undefined" class="am-bubble" :aria-label="isMine(m) ? t('amici.chat.changeThis', { text: m.body }) : undefined" @click="isMine(m) && openSheet(m)">{{ m.body }}</component>

            <a v-else-if="m.type === 'image'" :href="m.media?.url" target="_blank" rel="noopener" class="am-card-msg" :aria-label="t('amici.chat.photo')">
              <img :src="m.media?.url" class="am-media" alt="" @error="$event.target.style.display = 'none'" />
              <b>{{ t('amici.chat.photo') }}</b>
            </a>

            <div v-else-if="m.type === 'video'" class="am-card-msg"><video :src="m.media?.url" controls class="am-media" playsinline></video></div>

            <AudioMessage v-else-if="m.type === 'audio'" :src="m.media?.url" :seed="m._id" />

            <a v-else-if="m.type === 'file'" :href="m.media?.url" target="_blank" rel="noopener" class="am-card-msg">
              <span class="am-voice-top"><span class="sx-o" aria-hidden="true"><FileText :size="22" /></span><span class="am-pt"><b>{{ m.media?.originalName || t('amici.chat.file') }}</b><small v-if="m.media?.size">{{ formatSize(m.media?.size) }}</small></span></span>
              <span class="sx-btn"><Download :size="20" aria-hidden="true" /> {{ t('amici.chat.openFile') }}</span>
            </a>

            <div v-else-if="m.type === 'location'" class="am-card-msg">
              <MapDisplay class="am-map" :lat="m.location.lat" :lng="m.location.lng" />
              <b>{{ m.location.name || t('amici.chat.place') }}</b>
              <a :href="mapsLink(m.location)" target="_blank" rel="noopener" class="sx-btn"><MapPin :size="20" aria-hidden="true" /> {{ t('amici.chat.takeMe') }}</a>
            </div>
          </template>

          <span class="am-time">
            <template v-if="m.editedAt && !m.deleted">{{ t('chat.edited') }}, </template>{{ formatTime(m.createdAt) }}<template v-if="isMine(m) && !m.deleted && m.readBy?.length">, {{ t('amici.chat.read') }}</template>
          </span>
        </div>
      </template>
      </div>
      <p v-if="hasOwn" class="am-hint">{{ t('amici.chat.tapToChange') }}</p>
    </div>

    <div class="am-compose" :class="{ editing: editingId }">
      <div v-if="editingId" class="am-edit">
        <Pencil :size="18" aria-hidden="true" /> {{ t('amici.chat.changing') }}
        <button type="button" @click="cancelEdit">{{ t('amici.chat.leave') }}</button>
      </div>

      <div v-if="recording" class="am-rec" role="status"><i aria-hidden="true"></i> {{ t('amici.chat.recording') }} {{ formatElapsed(elapsedSeconds) }}</div>
      <div v-if="recording" class="am-compose-row">
        <button class="sx-btn" type="button" style="background:var(--sf);color:var(--fg);border-color:var(--bd2);box-shadow:none" @click="cancelVoice">{{ t('common.cancel') }}</button>
        <button class="sx-btn" type="button" @click="stopAndSendVoice"><SendHorizontal :size="20" aria-hidden="true" /> {{ t('amici.chat.send') }}</button>
      </div>
      <form v-else class="am-compose-row" @submit.prevent="send">
        <input v-model="draft" type="text" class="fs-inp" :aria-label="placeholder" :placeholder="placeholder" enterkeyhint="send" />
        <button class="sx-btn" type="submit" :disabled="!draft.trim()"><SendHorizontal :size="20" aria-hidden="true" /> {{ editingId ? t('amici.chat.saveChange') : t('amici.chat.send') }}</button>
      </form>

      <div v-if="!editingId && !recording" class="am-four">
        <button type="button" class="sx-btn" @click="triggerMediaInput"><ImageIcon :size="20" aria-hidden="true" /> {{ t('chat.attach.media') }}</button>
        <button type="button" class="sx-btn" @click="startVoice"><Mic :size="20" aria-hidden="true" /> {{ t('amici.chat.voiceBtn') }}</button>
        <button type="button" class="sx-btn" @click="shareLocation"><MapPin :size="20" aria-hidden="true" /> {{ t('amici.chat.placeBtn') }}</button>
        <button type="button" class="sx-btn" @click="triggerFileInput"><FileText :size="20" aria-hidden="true" /> {{ t('chat.attach.file') }}</button>
      </div>
      <input ref="mediaInputEl" type="file" accept="image/*,video/*" class="hidden-input" tabindex="-1" aria-hidden="true" @change="onFileChosen" />
      <input ref="fileInputEl" type="file" class="hidden-input" tabindex="-1" aria-hidden="true" @change="onFileChosen" />
    </div>

    <!-- Il tuo messaggio (F17) -->
    <BottomSheet v-model="sheetOpen" :label="t('amici.chat.yourMessage')">
      <div class="am-sheet">
        <h2>{{ t('amici.chat.yourMessage') }}</h2>
        <button v-if="sheetMsg && (!sheetMsg.type || sheetMsg.type === 'text')" type="button" class="sx-btn" @click="editFromSheet"><Pencil :size="20" aria-hidden="true" /> {{ t('amici.chat.changeIt') }}</button>
        <button type="button" class="sx-btn am-btn-dg" @click="deleteFromSheet"><Trash2 :size="20" aria-hidden="true" /> {{ t('amici.chat.deleteForAll') }}</button>
        <button type="button" class="sx-btn sx-btn-main" @click="sheetOpen = false"><ChevronLeft :size="22" aria-hidden="true" /> {{ t('amici.chat.goBack') }}</button>
      </div>
    </BottomSheet>
  </div>
</template>

<script setup>
import { confirmDialog } from '../../composables/useConfirm.js'
  import { ref, computed, watch, onMounted, onBeforeUnmount, nextTick } from 'vue'
  import { useI18n } from 'vue-i18n'
  import { AlertTriangle, Image as ImageIcon, SendHorizontal, Mic, MapPin, FileText, Download, Pencil, Trash2, Ban, ChevronLeft } from 'lucide-vue-next'
  import { useChatStore } from '../../stores/chat.js'
  import { useAuthStore } from '../../stores/auth.js'
  import { useToast } from '../../composables/useToast.js'
  import { RouterLink } from 'vue-router'
  import BottomSheet from '../motion/BottomSheet.vue'
  import '../../assets/weather-simple.css'
  import '../../assets/fishing-simple.css'
  import '../../assets/amici-simple.css'
  import { useVoiceRecorder } from '../../composables/useVoiceRecorder.js'
  import MapDisplay from '../MapDisplay.vue'
  import AudioMessage from './AudioMessage.vue'

  // Vista di un thread singolo (diretto o di gruppo): riceve l'id della
  // conversazione già risolto e gestisce da sé cronologia, invio, allegati
  // e polling. Usata sia da ChatView (chat 1:1) sia da GroupChatView.
  const props = defineProps({
    conversationId: { type: String, required: true },
    // Nei gruppi mostriamo il nome del mittente sopra ogni messaggio altrui,
    // per distinguere chi ha scritto cosa; nelle chat dirette è superfluo.
    showSenderNames: { type: Boolean, default: false },
    // Come si chiama l'altra persona (per «Scrivi a Luca»)
    partner: { type: String, default: '' }
  })

  const { t } = useI18n()
  const chatStore = useChatStore()
  const auth = useAuthStore()
  const { toast } = useToast()

  const error = ref('')
  const draft = ref('')
  const scrollEl = ref(null)
  const editingId = ref(null)
  let pollTimer = null

  function showSender(m) {
    return props.showSenderNames && !m.deleted && m.sender?._id !== auth.user?._id
  }

  function startEdit(m) {
    editingId.value = m._id
    draft.value = m.body || ''
  }

  function cancelEdit() {
    editingId.value = null
    draft.value = ''
  }

  const isMine = m => String(m.sender?._id || m.sender) === String(auth.user?._id)
  const hasOwn = computed(() => chatStore.messages.some(m => isMine(m) && !m.deleted))
  const placeholder = computed(() => props.partner ? t('amici.chat.writeTo', { name: props.partner }) : t('chat.messagePlaceholder'))
  // Un tocco su un proprio messaggio apre «Il tuo messaggio»: cambialo o cancellalo per tutti.
  const sheetOpen = ref(false)
  const sheetMsg = ref(null)
  function openSheet(m) { sheetMsg.value = m; sheetOpen.value = true }
  function editFromSheet() { const m = sheetMsg.value; sheetOpen.value = false; if (m) startEdit(m) }
  async function deleteFromSheet() { const m = sheetMsg.value; sheetOpen.value = false; if (m) await removeMessage(m._id) }

  async function removeMessage(messageId) {
    if (!(await confirmDialog(t('chat.confirmDelete')))) return
    await chatStore.deleteMessage(messageId)
  }

  // Allegati: menu "+" (media/file/posizione) e registrazione vocale
  const mediaInputEl = ref(null)
  const fileInputEl = ref(null)
  const { recording, elapsedSeconds, start: startRecording, stop: stopRecording, cancel: cancelRecording } = useVoiceRecorder()


  function triggerMediaInput() { mediaInputEl.value?.click() }
  function triggerFileInput() { fileInputEl.value?.click() }

  async function onFileChosen(e) {
    const file = e.target.files?.[0]
    e.target.value = ''
    if (!file) return
    await chatStore.sendMedia(props.conversationId, file)
    await scrollToBottom()
  }

  function shareLocation() {
    if (!navigator.geolocation) { toast(t('chat.attach.locationUnsupported'), { type: 'danger' }); return }
    navigator.geolocation.getCurrentPosition(
      async (pos) => {
        await chatStore.sendLocation(props.conversationId, { lat: pos.coords.latitude, lng: pos.coords.longitude })
        await scrollToBottom()
      },
      () => toast(t('chat.attach.locationDenied'), { type: 'danger' })
    )
  }

  async function startVoice() {
    try {
      await startRecording()
    } catch (e) {
      const key = e?.name === 'NotAllowedError' ? 'chat.attach.micDenied' : 'chat.attach.micUnsupported'
      toast(t(key), { type: 'danger' })
    }
  }

  async function stopAndSendVoice() {
    const blob = await stopRecording()
    if (!blob) { toast(t('chat.attach.voiceEmpty'), { type: 'danger' }); return }
    // L'estensione riflette il mimetype reale negoziato dal browser (webm su
    // Chrome/Firefox, mp4 su Safari): forzarla a .webm su file non-webm rende
    // il file illeggibile ai player (durata 0 / errore di riproduzione).
    const ext = blob.type.includes('mp4') ? 'm4a' : blob.type.includes('ogg') ? 'ogg' : 'webm'
    const file = new File([blob], `vocale-${Date.now()}.${ext}`, { type: blob.type })
    await chatStore.sendMedia(props.conversationId, file)
    await scrollToBottom()
  }

  function cancelVoice() { cancelRecording() }

  function formatElapsed(s) {
    const m = Math.floor(s / 60).toString().padStart(2, '0')
    const sec = (s % 60).toString().padStart(2, '0')
    return `${m}:${sec}`
  }

  function formatTime(date) {
    return new Date(date).toLocaleTimeString('it-IT', { hour: '2-digit', minute: '2-digit' })
  }

  function isSameDay(a, b) {
    const d1 = new Date(a)
    const d2 = new Date(b)
    return d1.getFullYear() === d2.getFullYear() && d1.getMonth() === d2.getMonth() && d1.getDate() === d2.getDate()
  }

  // Separatore di giornata prima del primo messaggio e ad ogni cambio di
  // giorno, come nelle app di messaggistica più comuni.
  function showDateSeparator(m, i) {
    if (i === 0) return true
    return !isSameDay(m.createdAt, chatStore.messages[i - 1].createdAt)
  }

  function formatDateSeparator(date) {
    const d = new Date(date)
    const startOfDay = (x) => new Date(x.getFullYear(), x.getMonth(), x.getDate())
    const diffDays = Math.round((startOfDay(new Date()) - startOfDay(d)) / 86400000)

    if (diffDays === 0) return t('chat.today')
    if (diffDays === 1) return t('chat.yesterday')
    if (diffDays < 7) return d.toLocaleDateString('it-IT', { weekday: 'long' })
    return d.toLocaleDateString('it-IT', { day: '2-digit', month: 'long', year: d.getFullYear() !== new Date().getFullYear() ? 'numeric' : undefined })
  }

  function formatSize(bytes) {
    if (!bytes) return ''
    const units = ['B', 'KB', 'MB', 'GB']
    let n = bytes, i = 0
    while (n >= 1024 && i < units.length - 1) { n /= 1024; i++ }
    return `${n.toFixed(i > 0 && n < 10 ? 1 : 0)} ${units[i]}`
  }

  function mapsLink(loc) {
    return `https://maps.google.com/?q=${loc.lat},${loc.lng}`
  }

  async function scrollToBottom() {
    await nextTick()
    if (scrollEl.value) scrollEl.value.scrollTop = scrollEl.value.scrollHeight
  }

  async function loadThread(conversationId) {
    error.value = ''
    try {
      await chatStore.fetchMessages(conversationId)
      await chatStore.markRead(conversationId)
      await chatStore.fetchUnreadCount()
      await scrollToBottom()
      clearInterval(pollTimer)
      pollTimer = setInterval(async () => {
        const before = chatStore.messages.length
        await chatStore.fetchMessages(conversationId)
        if (chatStore.messages.length > before) {
          await chatStore.markRead(conversationId)
          await chatStore.fetchUnreadCount()
          await scrollToBottom()
        }
      }, 4000)
    } catch (e) {
      error.value = e.response?.data?.error || t('common.error')
    }
  }

  async function send() {
    const body = draft.value.trim()
    if (!body) return
    draft.value = ''
    if (editingId.value) {
      const id = editingId.value
      editingId.value = null
      await chatStore.editMessage(id, body)
      return
    }
    await chatStore.sendMessage(props.conversationId, body)
    await scrollToBottom()
  }

  watch(() => props.conversationId, (id) => {
    clearInterval(pollTimer)
    chatStore.messages = []
    editingId.value = null
    if (id) loadThread(id)
  }, { immediate: true })

  onBeforeUnmount(() => {
    clearInterval(pollTimer)
  })
</script>
<style scoped>
  .error-banner { @apply bg-danger/10 border border-danger rounded-sm text-danger-text px-4 py-3 mb-4 inline-flex items-center gap-2; }
  .thread { display: flex; flex-direction: column; gap: 12px; flex: 1; min-height: 0; max-width: 640px; width: 100%; }
  .messages-list { flex: 1; min-height: 0; overflow-y: auto; overscroll-behavior: contain; -webkit-overflow-scrolling: touch; display: flex; flex-direction: column; gap: 10px; padding: 4px 2px 8px; }
  .am-msgs { margin-top: auto; }
  .am-compose { flex: none; padding: 12px 0 calc(8px + env(safe-area-inset-bottom)); border-top: 2px solid var(--bd); background: var(--bg); }
  .am-bubble { white-space: pre-wrap; }
  .hidden-input { display: none; }
</style>
