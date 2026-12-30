<template>
  <!-- Manda la giornata (D8): a schermo intero, si vede e non si vede, copia il link, spegni il link -->
  <Teleport to="body">
    <div class="gs-over" role="dialog" aria-modal="true" :aria-label="t('giornate.share.title')" @keydown.esc="$emit('close')">
      <header class="gs-ovh">
        <button ref="back" type="button" class="fs-back" @click="$emit('close')"><ChevronLeft :size="22" aria-hidden="true" /> {{ t('common.backShort') }}</button>
        <h1 class="fs-title">{{ t('giornate.share.title') }}</h1>
        <p class="fs-sub">{{ t('giornate.share.sub') }}</p>
      </header>
      <div class="gs-over-body">
        <div class="sx-card gs-prev">
          <span class="gs-prev-art"><img v-if="art" :src="art" alt="" /><Fish v-else :size="40" aria-hidden="true" /></span>
          <span class="sx-rt"><b>{{ title }}</b><span>{{ t('giornate.share.preview') }}</span></span>
        </div>
        <section class="sx-card">
          <h2 class="sx-t">{{ t('giornate.share.seen') }}</h2>
          <ul class="gs-yn"><li v-for="k in ['y1', 'y2']" :key="k"><Check :size="22" aria-hidden="true" />{{ t(`giornate.share.${k}`) }}</li></ul>
          <h2 class="sx-t">{{ t('giornate.share.notSeen') }}</h2>
          <ul class="gs-yn gs-no"><li v-for="k in ['n1', 'n2']" :key="k"><X :size="22" aria-hidden="true" />{{ t(`giornate.share.${k}`) }}</li></ul>
        </section>
        <template v-if="url">
          <input class="fs-inp" readonly :value="url" :aria-label="t('session.share.linkLabel')" @focus="$event.target.select()" />
          <button type="button" class="sx-btn m-press" @click="copy"><Copy :size="22" aria-hidden="true" /> {{ copied ? t('session.share.copied') : t('giornate.share.copy') }}</button>
          <button type="button" class="sx-btn gs-danger m-press" :disabled="busy" @click="revoke"><X :size="22" aria-hidden="true" /> {{ t('giornate.share.off') }}</button>
          <p class="sx-note gs-c">{{ t('giornate.share.offHint') }}</p>
        </template>
        <p v-if="error" class="fs-err" role="alert">{{ error }}</p>
      </div>
      <div class="fs-bar"><div class="fs-bar-in">
        <button v-if="!url" type="button" class="sx-btn sx-btn-main m-press" :disabled="busy" @click="create"><Send :size="26" aria-hidden="true" /> {{ t('giornate.share.send') }}</button>
        <button v-else-if="canNative" type="button" class="sx-btn sx-btn-main m-press" @click="share"><Send :size="26" aria-hidden="true" /> {{ t('giornate.share.send') }}</button>
        <button v-else type="button" class="sx-btn sx-btn-main m-press" @click="$emit('close')"><Check :size="26" aria-hidden="true" /> {{ t('giornate.share.done') }}</button>
      </div></div>
    </div>
  </Teleport>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { ChevronLeft, Check, X, Copy, Send, Fish } from 'lucide-vue-next'
import { sessionShareApi } from '../utils/sessionShare.js'
import { nativeShare, copyText } from '../utils/nativeShare.js'
import { sessionArt } from '../utils/giornate.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'
import '../assets/giornate-simple.css'

const props = defineProps({ session: { type: Object, required: true } })
const emit = defineEmits(['close', 'changed'])
const { t } = useI18n()

const url = ref('')
const busy = ref(false)
const copied = ref(false)
const error = ref('')
const back = ref(null)
const canNative = computed(() => typeof navigator !== 'undefined' && !!navigator.share)
const title = computed(() => props.session.title || props.session.location?.name || t('session.untitled'))
const art = computed(() => sessionArt(props.session))

// Una giornata già condivisa mostra subito il suo link (la POST è idempotente);
// una non condivisa aspetta il consenso esplicito dell'autore.
async function create() {
  busy.value = true; error.value = ''
  try {
    const r = await sessionShareApi.create(props.session._id)
    url.value = r.url
    emit('changed', r.shareToken)
    if (canNative.value) share()
  } catch (e) { error.value = e.response?.data?.error || t('common.error') }
  finally { busy.value = false }
}
async function revoke() {
  busy.value = true; error.value = ''
  try {
    await sessionShareApi.revoke(props.session._id)
    url.value = ''
    emit('changed', null)
  } catch (e) { error.value = e.response?.data?.error || t('common.error') }
  finally { busy.value = false }
}
async function copy() {
  if (await copyText(url.value)) { copied.value = true; setTimeout(() => (copied.value = false), 2000) }
}
async function share() {
  const r = await nativeShare({ title: title.value, text: t('session.share.text', { title: title.value }), url: url.value })
  if (r === 'unsupported') copy()
}
onMounted(() => { back.value?.focus(); if (props.session.shareToken) create() })
</script>
