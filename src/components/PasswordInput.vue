<template>
  <!-- Password (versione semplice): chiave a sinistra e, sotto, il bottone con la parola «Fammela vedere». -->
  <div class="io-pwb">
    <span class="io-pw">
      <KeyRound :size="22" aria-hidden="true" />
      <input
        :id="id || undefined"
        class="io-inp"
        :type="visible ? 'text' : 'password'"
        :value="modelValue"
        :placeholder="placeholder"
        :required="required"
        :autocomplete="autocomplete"
        @input="$emit('update:modelValue', $event.target.value)"
      />
    </span>
    <button v-if="reveal" type="button" class="io-pw-show" :aria-pressed="visible" @click="visible = !visible">
      <component :is="visible ? EyeOff : Eye" :size="22" aria-hidden="true" /> {{ visible ? t('profile.io.hidePassword') : t('profile.io.showPassword') }}
    </button>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { Eye, EyeOff, KeyRound } from 'lucide-vue-next'
import '../assets/io-simple.css'

const { t } = useI18n()
const visible = ref(false)

defineProps({
  modelValue: { type: String, default: '' },
  placeholder: { type: String, default: '' },
  required: { type: Boolean, default: false },
  id: { type: String, default: '' },
  autocomplete: { type: String, default: 'off' },
  reveal: { type: Boolean, default: true }
})
defineEmits(['update:modelValue'])
</script>

<style scoped>
.io-pwb { display: grid; gap: 8px; min-width: 0; }
.io-pw-show { justify-self: start; display: inline-flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 6px; border: 0; background: none; color: var(--ac); font: inherit; font-weight: 800; text-decoration: underline; text-underline-offset: 4px; cursor: pointer; }
.io-pw-show:focus-visible { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 2px; border-radius: 12px; }
</style>
