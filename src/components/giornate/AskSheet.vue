<template>
  <!-- Domanda con Fishy (D9 «Cancello questa giornata?», D18 «Esci senza salvare?»): il bottone sicuro è quello grande, l'altro è il bordo rosso. -->
  <BottomSheet :model-value="modelValue" :label="title" @update:model-value="v => { if (!v) $emit('no') ; $emit('update:modelValue', v) }">
    <div class="gs-ask">
      <Fishy expr="perplesso" :size="104" />
      <h2>{{ title }}</h2>
      <p v-if="text">{{ text }}</p>
      <button type="button" class="sx-btn sx-btn-main m-press" @click="$emit('no'); $emit('update:modelValue', false)"><Check :size="26" aria-hidden="true" /> {{ safe }}</button>
      <button type="button" class="sx-btn gs-ask-danger m-press" :disabled="busy" @click="$emit('yes')">
        <span v-if="busy" class="m-spinner" style="width:20px;height:20px"></span><component :is="icon" v-else :size="22" aria-hidden="true" /> {{ risky }}
      </button>
    </div>
  </BottomSheet>
</template>

<script setup>
import { Check, Trash2 } from 'lucide-vue-next'
import BottomSheet from '../motion/BottomSheet.vue'
import Fishy from '../Fishy.vue'

defineProps({
  modelValue: Boolean,
  title: { type: String, required: true },
  text: { type: String, default: '' },
  safe: { type: String, required: true },   // «No, tienila» / «Resta qui»
  risky: { type: String, required: true },  // «Sì, cancella» / «Esci lo stesso»
  icon: { type: [Object, Function], default: () => Trash2 },
  busy: Boolean
})
defineEmits(['update:modelValue', 'yes', 'no'])
</script>
