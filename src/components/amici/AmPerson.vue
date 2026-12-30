<template>
  <!-- Una persona in un elenco: tondo con la lettera, nome, riga sotto, e a destra le azioni con la parola. -->
  <li class="am-person">
    <component :is="to ? RouterLink : 'div'" :to="to || undefined" class="am-person-main">
      <UserAvatar :user="user" :size="size" plain />
      <span class="am-pt">
        <b>{{ name }}</b>
        <small v-if="sub">{{ sub }}</small>
      </span>
      <ChevronRight v-if="to && chevron" :size="22" class="sx-chev" aria-hidden="true" />
    </component>
    <div v-if="$slots.default" class="am-person-act"><slot /></div>
  </li>
</template>

<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { ChevronRight } from 'lucide-vue-next'
import UserAvatar from '../UserAvatar.vue'

const props = defineProps({
  user: { type: Object, default: null },
  sub: { type: String, default: '' },
  to: { type: [String, Object], default: null },
  size: { type: Number, default: 56 },
  chevron: { type: Boolean, default: false }
})
const name = computed(() => props.user?.displayName || props.user?.username || props.user?.email || '?')
</script>
