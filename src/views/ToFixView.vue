<template>
  <div class="tf-page">
    <PageHeader :title="t('toFix.title')" :subtitle="t('toFix.sub')" back="/" />

    <StateScreen v-if="!errors.length && !waiting.length" expr="contento" :title="t('toFix.nothing')" :text="t('toFix.nothingText')">
      <RouterLink to="/" class="fl-btn1 m-press">{{ t('nav.home') }}</RouterLink>
    </StateScreen>

    <template v-else>
      <ul v-if="errors.length" class="tf-list" :aria-label="t('toFix.title')">
        <li v-for="i in errors" :key="i.localId" class="tf-card tf-err">
          <h2 class="tf-h">{{ kindLabel(i) }}</h2>
          <p class="tf-p">{{ i.errorMsg }}</p>
          <p class="tf-s">{{ t('toFix.onlyHere') }}</p>
          <div class="tf-act">
            <RouterLink v-if="fixLink(i)" :to="fixLink(i)" class="fl-btn1 m-press">{{ t('toFix.fix') }}</RouterLink>
            <button type="button" class="fl-btn2 m-press" @click="off.retry(i.localId)">{{ t('toFix.retry') }}</button>
            <button type="button" class="tf-drop m-press" @click="off.removeFromQueue(i.localId)">{{ t('toFix.drop') }}</button>
          </div>
        </li>
      </ul>

      <section v-if="waiting.length" class="tf-wait">
        <h2 class="tf-h2">{{ t('toFix.waiting') }}</h2>
        <p class="tf-s">{{ t('toFix.waitingSub') }}</p>
        <ul class="tf-list">
          <li v-for="i in waiting" :key="i.localId" class="tf-card"><h3 class="tf-h">{{ kindLabel(i) }}</h3></li>
        </ul>
      </section>
    </template>
  </div>
</template>
<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import PageHeader from '../components/PageHeader.vue'
import StateScreen from '../components/StateScreen.vue'
import { useOfflineStore } from '../stores/offline.js'

const { t, te } = useI18n()
const off = useOfflineStore()
const errors = computed(() => off.outbox.filter(i => i.status === 'error'))
const waiting = computed(() => off.outbox.filter(i => i.status !== 'error'))
const kindLabel = i => te(`toFix.kind.${i.meta?.kind}`) ? t(`toFix.kind.${i.meta.kind}`) : t('toFix.kind.other')
const fixLink = i => {
  const k = i.meta?.kind
  if (k === 'session-create') return `/session/${i.localId}`
  if (k === 'session-update') return `/session/${i.meta.sessionId}`
  return ''
}
</script>
<style scoped>
.tf-page { display: grid; gap: 16px; padding-bottom: 24px; }
.tf-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 12px; }
.tf-card { background: var(--sf); border: 2px solid var(--bd); border-radius: 24px; padding: 16px; display: grid; gap: 6px; color: var(--fg); }
.tf-err { border-color: var(--dg); background: var(--dgb); }
.tf-h { margin: 0; font-size: 1.2rem; font-weight: 800; line-height: 1.25; }
.tf-h2 { margin: 8px 0 0; font-size: 1.25rem; font-weight: 800; color: var(--fg); }
.tf-p { margin: 0; font-size: 1.0625rem; line-height: 1.4; }
.tf-s { margin: 0; color: var(--fg2); font-size: 1rem; line-height: 1.4; }
.tf-act { display: grid; gap: 10px; margin-top: 8px; }
.tf-drop { min-height: 48px; border: 0; background: none; color: var(--fg); font: inherit; font-weight: 800; text-decoration: underline; cursor: pointer; }
.tf-act > * { display: flex; align-items: center; justify-content: center; text-align: center; }
@media (min-width: 640px) { .tf-act { display: flex; flex-wrap: wrap; } }
</style>
