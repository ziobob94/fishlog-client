<template>
  <BottomSheet :model-value="open" :label="t('profile.io.menuTitle')" @update:model-value="v => { if (!v) $emit('close') }">
    <div class="io">
      <h2 class="io-h" style="margin-top:0">{{ t('profile.io.menuTitle') }}</h2>
      <ul class="io-list">
        <li v-for="o in options" :key="o.key">
          <RouterLink :to="o.to" class="io-row" @click="$emit('close')">
            <span class="io-o" :class="o.tone"><component :is="o.icon" :size="24" aria-hidden="true" /></span>
            <span class="io-rt"><b>{{ o.title }}</b><span v-if="o.sub">{{ o.sub }}</span></span>
            <ChevronRight class="io-chev" :size="22" aria-hidden="true" />
          </RouterLink>
        </li>
      </ul>
      <button type="button" class="io-btn" @click="logout"><LogOut :size="22" aria-hidden="true" /> {{ t('profile.io.logout') }}</button>
      <button type="button" class="io-btn" @click="$emit('close')"><X :size="22" aria-hidden="true" /> {{ t('createMenu.close') }}</button>
    </div>
  </BottomSheet>
</template>

<script setup>
import BottomSheet from '../motion/BottomSheet.vue'
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { X, ChevronRight, Pencil, Lock, Bell, LogOut, Settings } from 'lucide-vue-next'
import { useAuthStore } from '../../stores/auth.js'
import '../../assets/io-simple.css'

defineProps({ open: { type: Boolean, default: false } })
defineEmits(['close'])

const { t } = useI18n()
const auth = useAuthStore()

// Menù del profilo: stesse voci di «Io», con le parole di tutti i giorni
const options = computed(() => [
  { key: 'edit', tone: 't-amici', icon: Pencil, title: t('profile.io.photoName'), sub: t('profile.menu.editSub'), to: '/profile/edit' },
  { key: 'privacy', tone: 't-sea', icon: Lock, title: t('profile.io.privacy'), sub: t('profile.menu.privacySub'), to: { path: '/profile', query: { section: 'privacy' } } },
  { key: 'notif', tone: 't-sun', icon: Bell, title: t('profile.io.whichAlerts'), sub: t('profile.menu.notificationsSub'), to: { path: '/profile', query: { section: 'notifications' } } },
  { key: 'io', tone: 't-pesca', icon: Settings, title: t('profile.io.settings'), sub: '', to: '/profile' }
])

function logout() { auth.logout(); window.location.assign('/login') }
</script>
