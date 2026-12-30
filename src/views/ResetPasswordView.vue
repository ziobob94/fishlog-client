<template>
  <div class="io-pub">
    <PageHeader :title="t('resetPassword.io.title')" back="/login" :fishy="false" />
    <form class="io io-bar-pad" @submit.prevent="handleSubmit">
      <p v-if="!token" class="io-tip dg" role="alert"><X :size="22" aria-hidden="true" />{{ t('resetPassword.missingToken') }}</p>
      <p v-else-if="done" class="io-tip ok" role="status"><Check :size="22" aria-hidden="true" />{{ t('resetPassword.success') }}</p>
      <template v-else>
        <div class="io-field">
          <label class="io-lab" for="rs-pw">{{ t('resetPassword.newPasswordLabel') }}</label>
          <PasswordInput id="rs-pw" v-model="newPassword" required :placeholder="t('register.io.passwordPlaceholder')" autocomplete="new-password" />
        </div>
        <p v-if="error" class="io-err" role="alert">{{ error }}</p>
      </template>
      <div class="io-bar"><div class="io-bar-in">
        <button v-if="token && !done" type="submit" class="io-main" :disabled="loading"><Check :size="26" aria-hidden="true" /> {{ loading ? t('profile.account.saving') : t('common.save') }}</button>
        <RouterLink v-else-if="done" to="/login" class="io-main"><Check :size="26" aria-hidden="true" /> {{ t('login.io.enter') }}</RouterLink>
        <RouterLink v-else to="/forgot-password" class="io-main"><Send :size="26" aria-hidden="true" /> {{ t('resetPassword.io.askAnother') }}</RouterLink>
      </div></div>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Check, X, Send } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import PasswordInput from '../components/PasswordInput.vue'
import { useAuthStore } from '../stores/auth.js'
import '../assets/io-simple.css'

const { t } = useI18n()
const auth  = useAuthStore()
const route = useRoute()

const token       = route.query.token || ''
const newPassword = ref('')
const loading     = ref(false)
const error       = ref('')
const done        = ref(false)

async function handleSubmit() {
  loading.value = true
  error.value = ''
  try {
    await auth.resetPassword(token, newPassword.value)
    done.value = true
  } catch (e) {
    error.value = e.response?.data?.error || t('common.error')
  } finally { loading.value = false }
}
</script>
