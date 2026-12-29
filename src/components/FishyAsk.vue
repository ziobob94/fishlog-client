<template>
  <!-- «Dillo a Fishy»: il bottone largo di Casa e della giornata in corso. Un tocco apre Fishy e l'ascolto parte subito.
       Mantiene gli stati del vecchio bottone tondo: ascolto (con Ferma), invio, riuscito, errore, richieste in attesa. -->
  <div v-if="auth.isLoggedIn" class="fk">
    <div v-if="state === 'listening'" class="fk-listen" role="group" :aria-label="t('fishy.fabAria')">
      <span class="fk-rec" aria-hidden="true"></span>
      <span class="fl-mono fk-timer">{{ elapsedLabel }}</span>
      <button type="button" class="fk-stop" @click="finish"><Square :size="16" fill="currentColor" aria-hidden="true" /> {{ t('fishy.stop') }}</button>
    </div>
    <button v-else type="button" class="fk-btn m-press" :class="`st-${state}`" :aria-label="t('home.askFishy') + (badge ? ', ' + t('fishy.state.pendingTitle', queued) : '')" @click="talk()">
      <span v-if="state === 'busy'" class="m-spinner" aria-hidden="true"></span>
      <Check v-else-if="state === 'success'" :size="22" :stroke-width="3" aria-hidden="true" />
      <AlertTriangle v-else-if="state === 'error'" :size="22" aria-hidden="true" />
      <Mic v-else :size="22" aria-hidden="true" />
      <span>{{ state === 'idle' || state === 'first' ? t('home.askFishy') : t(`fishy.btn.${state}`) }}</span>
      <span v-if="badge" class="fk-badge fl-mono" aria-hidden="true">{{ badge }}</span>
    </button>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { Mic, Square, Check, AlertTriangle } from 'lucide-vue-next'
import { useAuthStore } from '../stores/auth.js'
import { useFishyVoice } from '../composables/useFishyVoice.js'
import { badgeLabel } from '../utils/fishyFab.js'

const { t } = useI18n()
const auth = useAuthStore()
const { state, queued, elapsedLabel, finish, talk } = useFishyVoice()
const badge = computed(() => queued.value > 0 && (state.value === 'offline' || state.value === 'limit') ? badgeLabel(queued.value) : '')
</script>

<style scoped>
.fk { width: 100%; }
.fk-btn { position: relative; display: flex; align-items: center; justify-content: center; gap: 10px; width: 100%; min-height: 58px; padding: 8px 14px; border-radius: 20px; background: var(--sf); color: var(--fg); border: 2px solid var(--bd2); font: inherit; font-size: 1.06rem; font-weight: 800; line-height: 1.15; cursor: pointer; }
.fk-btn:focus-visible, .fk-stop:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
.st-success { border-color: rgb(var(--color-success)); }
.st-error { border-color: rgb(var(--color-danger)); border-style: dashed; }
.st-offline { border-color: rgb(var(--color-muted)); }
.st-limit { border-color: rgb(var(--color-sand-text)); border-style: dotted; }
.fk-badge { min-width: 28px; height: 28px; padding: 0 8px; border-radius: 14px; display: inline-flex; align-items: center; justify-content: center; background: rgb(var(--color-sand)); color: #2b1d14; font-size: 0.9rem; font-weight: 800; }
.fk-listen { display: flex; align-items: center; gap: 10px; min-height: 58px; padding: 0 8px 0 16px; border-radius: 20px; background: var(--sf); border: 2px solid rgb(var(--color-sand-text)); }
.fk-rec { width: 12px; height: 12px; border-radius: 3px; background: rgb(var(--color-danger)); }
.fk-timer { font-size: 1.05rem; flex: 1; }
.fk-stop { min-height: 48px; padding: 0 18px; border-radius: 16px; border: 0; background: rgb(var(--color-sand)); color: #2b1d14; font: inherit; font-weight: 800; display: inline-flex; align-items: center; gap: 8px; cursor: pointer; }
</style>
