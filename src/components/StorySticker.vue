<template>
  <component :is="to ? 'RouterLink' : 'div'" :to="to" class="sticker" :class="[sticker.kind, { link: !!to }]" @click.stop>
    <span v-if="sticker.kind === 'catch'" class="eyebrow">{{ t('stories.hookLabel') }}</span>
    <span class="label">{{ sticker.label }}</span>
    <span v-if="sticker.subtitle" class="sub">{{ sticker.subtitle }}</span>
  </component>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
defineProps({ sticker: { type: Object, required: true }, to: { type: [String, Object], default: null } })
const { t } = useI18n()
</script>

<style scoped>
.sticker { display: inline-flex; flex-direction: column; gap: 2px; max-width: 100%; padding: 10px 18px 12px; border-radius: 20px; text-decoration: none; transform: rotate(-4deg); box-shadow: 0 8px 20px rgba(0,0,0,.28); background: #fff; color: #2a1a12; }
.sticker.place, .sticker.water { transform: rotate(2deg); }
.sticker.catch { background: #ffe8b3; }
.eyebrow { font-size: 15px; font-weight: 800; }
.label { font-size: 1.3rem; font-weight: 800; line-height: 1.15; overflow-wrap: break-word; }
.sticker.place .label, .sticker.water .label { font-size: 1.1rem; }
.sub { font-size: 15px; opacity: .8; font-weight: 700; }
</style>
