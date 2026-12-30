<template>
  <div class="grid" role="list">
    <RouterLink v-for="it in items" :key="it.id" :to="it.to" class="tile" role="listitem" :aria-label="it.label">
      <img v-if="it.url && !it.isVideo" :src="it.url" alt="" loading="lazy" />
      <video v-else-if="it.url" :src="it.url" muted preload="metadata" playsinline></video>
      <span v-else-if="it.session" class="ph ph-session">
        <Fish :size="30" :stroke-width="1.5" class="ph-ico" />
        <span class="ph-date">{{ shortDate(it.date) }}</span>
        <span class="ph-place">{{ it.place }}</span>
        <span class="ph-ticks" aria-hidden="true"></span>
      </span>
      <span v-else class="ph"><ImageIcon v-if="!it.text" :size="26" /><span v-else class="txt">{{ it.text }}</span></span>
      <span v-if="it.isVideo" class="badge fl-mono"><Play :size="12" fill="currentColor" /></span>
      <span v-else-if="it.multi" class="badge"><Layers :size="14" /></span>
    </RouterLink>
  </div>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { Image as ImageIcon, Play, Layers, Fish } from 'lucide-vue-next'
defineProps({ items: { type: Array, default: () => [] } })
function shortDate(d) { return d ? new Date(d).toLocaleDateString('it-IT', { day: '2-digit', month: 'short' }) : '' }
</script>

<style scoped>
.grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
.tile { position: relative; aspect-ratio: 1; background: var(--b-casa); display: block; overflow: hidden; color: var(--fg); border-radius: 22px; border: 2px solid var(--bd); }
.tile:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
.tile img, .tile video { width: 100%; height: 100%; object-fit: cover; display: block; }
.ph { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; padding: 8px; }
.txt { font-size: 15px; line-height: 1.3; font-weight: 700; display: -webkit-box; -webkit-line-clamp: 5; -webkit-box-orient: vertical; overflow: hidden; text-align: center; overflow-wrap: anywhere; }
.ph-session { flex-direction: column; gap: 3px; padding: 8px; }
.ph-ico { color: var(--ac); }
.ph-date { font-size: 15px; font-weight: 800; }
.ph-place { font-size: 15px; line-height: 1.2; max-width: 100%; text-align: center; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; overflow-wrap: anywhere; }
.ph-ticks { display: none; }
.badge { position: absolute; top: 6px; right: 6px; color: #fff; display: flex; align-items: center; gap: 3px; filter: drop-shadow(0 1px 2px rgba(0,0,0,.6)); }
</style>
