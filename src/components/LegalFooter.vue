<template>
  <footer class="legal-footer">
    <span class="brand icon-inline"><Fish :size="18" aria-hidden="true" /> FishLog</span>
    <span class="dot">·</span>
    <RouterLink to="/privacy-policy">Privacy</RouterLink>
    <span class="dot">·</span>
    <RouterLink to="/termini">Termini</RouterLink>
    <span class="dot">·</span>
    <RouterLink to="/cookie-policy">Cookie</RouterLink>
  </footer>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { Fish } from 'lucide-vue-next'
</script>

<style scoped>
.legal-footer { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 4px 8px; padding: 12px 16px; font-size: 0.95rem; color: var(--fg2); }
.icon-inline { display: inline-flex; align-items: center; gap: 6px; }
.brand { font-weight: 800; color: var(--fg); }
.legal-footer a { display: inline-flex; align-items: center; min-height: 48px; padding: 0 10px; color: var(--ac); font-weight: 800; text-decoration: underline; text-underline-offset: 3px; }
.dot { opacity: .5; }
</style>
