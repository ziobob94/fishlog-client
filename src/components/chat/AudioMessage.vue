<template>
  <!-- Messaggio a voce (F8): titolo con i secondi, «Ascolta», «Più veloce», «Scaricalo» -->
  <div class="am-voice">
    <div class="am-voice-top"><span class="sx-o" aria-hidden="true"><Mic :size="22" /></span><span>{{ t('amici.chat.voice', { n: seconds }, seconds) }}</span></div>
    <audio ref="el" :src="src" preload="metadata" playsinline @loadedmetadata="onMeta" @durationchange="onMeta" @timeupdate="onTime" @play="onPlay" @pause="playing = false" @ended="onEnded"></audio>
    <div class="am-voice-btns">
      <button type="button" class="sx-btn" :aria-pressed="playing" @click="toggle">{{ playing ? t('amici.chat.pause') : t('amici.chat.listen') }}</button>
      <button type="button" class="sx-btn" :aria-label="t('amici.chat.fasterAria')" @click="cycleRate">{{ rateLabel }}</button>
    </div>
    <label v-if="duration" class="am-seek">
      <span class="sr-only">{{ t('amici.chat.where') }}</span>
      <input type="range" min="0" :max="duration" step="0.1" :value="current" @input="onSeek" />
      <span class="am-time">{{ fmt(playing || current ? current : duration) }}</span>
    </label>
    <button type="button" class="am-textlink" :disabled="downloading" @click="download"><Download :size="18" aria-hidden="true" />&nbsp;{{ t('amici.chat.download') }}</button>
  </div>
</template>

<script setup>
  import { ref, computed } from 'vue'
  import { Download, Mic } from 'lucide-vue-next'
  import { useI18n } from 'vue-i18n'

  const { t } = useI18n()
  const props = defineProps({ src: { type: String, default: '' }, seed: { type: String, default: '' } })

  const el = ref(null)
  const rate = ref(1)
  const downloading = ref(false)
  const playing = ref(false)
  const duration = ref(0)
  const current = ref(0)
  const progress = computed(() => (duration.value ? current.value / duration.value : 0))

  // Lo stato `playing` segue gli eventi reali dell'elemento (play/pause), non il tocco:
  // su iOS/Safari il primo play() può fallire o ritardare e lo stato ottimistico
  // faceva sembrare l'audio "avviato" costringendo a un secondo tocco.
  async function toggle() {
    const a = el.value
    if (!a) return
    if (!a.paused) { a.pause(); return }
    try {
      await a.play()
      a.playbackRate = rate.value
    } catch {
      // Primo tentativo rifiutato (risorsa non ancora pronta): ricarica e riprova nel contesto del gesto.
      try { a.load(); await a.play() } catch { playing.value = false }
    }
  }
  function onMeta() {
    const a = el.value
    if (!a) return
    if (isFinite(a.duration)) { duration.value = a.duration; return }
    // Registrazioni MediaRecorder (webm): durata Infinity finché non si forza la lettura fino in fondo.
    const fix = () => { a.removeEventListener('timeupdate', fix); a.currentTime = 0; onMeta() }
    a.addEventListener('timeupdate', fix)
    a.currentTime = 1e101
  }

  const rateLabel = computed(() => rate.value === 1 ? t('amici.chat.faster') : t('amici.chat.speed', { n: String(rate.value).replace('.', ',') }))
  const seconds = computed(() => Math.max(1, Math.round(duration.value || 0)))
  function cycleRate() {
    rate.value = rate.value === 1 ? 1.5 : rate.value === 1.5 ? 2 : 1
    if (el.value) el.value.playbackRate = rate.value
  }

  function onSeek(e) {
    const a = el.value
    if (!a || !duration.value) return
    a.currentTime = Number(e.target.value)
    current.value = a.currentTime
  }

  async function download() {
    if (!props.src || downloading.value) return
    downloading.value = true
    try {
      const blob = await (await fetch(props.src)).blob()
      const ext = (blob.type.split('/')[1] || 'webm').split(';')[0].replace('mpeg', 'mp3').replace('x-m4a', 'm4a')
      const url = URL.createObjectURL(blob)
      const link = document.createElement('a')
      link.href = url
      link.download = `vocale-${props.seed || Date.now()}.${ext}`
      document.body.appendChild(link)
      link.click()
      link.remove()
      setTimeout(() => URL.revokeObjectURL(url), 10000)
    } catch {
      window.open(props.src, '_blank')
    } finally {
      downloading.value = false
    }
  }
  function onTime() { current.value = el.value.currentTime }
  function onPlay() { playing.value = true; if (el.value) el.value.playbackRate = rate.value }
  function onEnded() { playing.value = false; current.value = 0 }
  // iOS azzera playbackRate al cambio di sorgente/load: riapplica a ogni play.
  function fmt(s) {
    s = Math.round(s || 0)
    return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`
  }
</script>
<style scoped>
.am-seek { display: flex; align-items: center; gap: 12px; }
.am-seek input { flex: 1; min-width: 0; height: 48px; accent-color: var(--pb); }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
</style>
