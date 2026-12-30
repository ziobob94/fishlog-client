<template>
  <section class="st-screen" :role="role">
    <Fishy :expr="expr" :size="size" />
    <h2 class="st-h">{{ title }}</h2>
    <p v-if="text" class="st-p">{{ text }}</p>
    <div v-if="$slots.default" class="st-act"><slot /></div>
    <p v-if="note" class="st-note">{{ note }}</p>
  </section>
</template>
<script setup>
import Fishy from './Fishy.vue'
defineProps({
  expr: { type: String, default: 'perplesso' },
  size: { type: Number, default: 120 },
  title: { type: String, required: true },
  text: { type: String, default: '' },
  note: { type: String, default: '' },
  role: { type: String, default: 'status' },
})
</script>
<style scoped>
.st-screen { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 10px; padding: 28px 8px 12px; max-width: 30rem; margin: 0 auto; }
.st-h { font-family: var(--font-display, inherit); font-size: 1.5rem; font-weight: 800; line-height: 1.2; margin: 6px 0 0; color: var(--fg); }
.st-p { margin: 0; font-size: 1.0625rem; line-height: 1.4; color: var(--fg); }
.st-act { display: flex; flex-direction: column; gap: 10px; width: 100%; margin-top: 8px; }
.st-act > * { width: 100%; }
.st-note { margin: 8px 0 0; font-size: 1rem; line-height: 1.4; color: var(--fg); opacity: .85; }
</style>
