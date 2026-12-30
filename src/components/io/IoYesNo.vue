<template>
  <!-- Sì / No: due bottoni con la parola, mai un interruttore muto. -->
  <span class="io-yn" role="radiogroup" :aria-label="label">
    <button type="button" role="radio" :aria-checked="modelValue === true" :disabled="disabled" @click="$emit('update:modelValue', true)">{{ t('profile.io.yes') }}</button>
    <button type="button" role="radio" :aria-checked="modelValue !== true" :disabled="disabled" @click="$emit('update:modelValue', false)">{{ t('profile.io.no') }}</button>
  </span>
</template>

<script setup>
import { useI18n } from 'vue-i18n'
import '../../assets/io-simple.css'
defineProps({ modelValue: { type: Boolean, default: false }, label: { type: String, default: '' }, disabled: { type: Boolean, default: false } })
defineEmits(['update:modelValue'])
const { t } = useI18n()
</script>
