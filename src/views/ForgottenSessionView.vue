<template>
  <div class="fg-page">
    <PageHeader :title="t('forgotten.title')" :subtitle="sub" back="/" />
    <StateScreen v-if="sessions.ongoing" expr="perplesso" :title="t('forgotten.headline')" :text="t('forgotten.since', { when })">
      <RouterLink :to="`/session/${sessions.ongoing._id}/close`" class="fl-btn1 m-press">{{ t('forgotten.finish') }}</RouterLink>
      <button type="button" class="fl-btn2 m-press" @click="stay">{{ t('forgotten.still') }}</button>
    </StateScreen>
    <StateScreen v-else expr="riposo" :title="t('toFix.nothing')"><RouterLink to="/" class="fl-btn1 m-press">{{ t('nav.home') }}</RouterLink></StateScreen>
  </div>
</template>
<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRouter } from 'vue-router'
import PageHeader from '../components/PageHeader.vue'
import StateScreen from '../components/StateScreen.vue'
import { useSessionStore } from '../stores/sessions.js'
import { elapsedLabel } from '../utils/sessionTime.js'

const { t } = useI18n()
const router = useRouter()
const sessions = useSessionStore()
const hours = computed(() => Number((elapsedLabel(sessions.ongoing, Date.now()) || '0').split(':')[0]))
const place = computed(() => sessions.ongoing?.location?.name || sessions.ongoing?.place || '')
const sub = computed(() => t('forgotten.sub', { place: place.value, h: hours.value }).replace(/^,\s*/, ''))
const when = computed(() => hours.value >= 12 && hours.value < 24 ? t('forgotten.whenYesterday') : t('forgotten.whenHours', { h: hours.value }))
function stay() { try { sessionStorage.setItem('fl_forgotten_seen', '1') } catch { /* privato */ } router.replace('/') }
</script>
<style scoped>.fg-page { display: grid; gap: 12px; padding-bottom: 24px; } .fg-page :deep(.fl-btn1), .fg-page :deep(.fl-btn2) { display: flex; align-items: center; justify-content: center; }</style>
