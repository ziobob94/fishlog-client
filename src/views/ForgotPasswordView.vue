<template>
  <div class="io-pub">
    <PageHeader :title="t('forgotPassword.io.title')" :subtitle="t('forgotPassword.io.subtitle')" back="/login" :fishy="false" />
    <form class="io io-bar-pad" @submit.prevent="handleSubmit">
      <template v-if="!features.passwordAuthEnabled">
        <p class="io-tip"><Lock :size="22" aria-hidden="true" />{{ t('forgotPassword.disabled') }}</p>
      </template>
      <template v-else-if="sent">
        <p class="io-fishy"><Fishy expression="happy" :size="72" />{{ t('forgotPassword.io.sentFishy') }}</p>
        <p class="io-tip ok" role="status"><Check :size="22" aria-hidden="true" />{{ t('forgotPassword.sent') }} {{ t('forgotPassword.io.spam') }}</p>
      </template>
      <template v-else>
        <p class="io-fishy"><Fishy expression="rest" :size="72" />{{ t('forgotPassword.io.fishy') }}</p>
        <div class="io-field">
          <label class="io-lab" for="fp-email">{{ t('forgotPassword.io.email') }}</label>
          <input id="fp-email" v-model="email" class="io-inp" type="email" :placeholder="t('login.io.emailPlaceholder')" required autocomplete="email" />
        </div>
        <p class="io-tip ok"><Check :size="22" aria-hidden="true" />{{ t('forgotPassword.io.spamHint') }}</p>
        <p v-if="error" class="io-err" role="alert">{{ error }}</p>
      </template>
      <div class="io-bar"><div class="io-bar-in">
        <button v-if="features.passwordAuthEnabled && !sent" type="submit" class="io-main" :disabled="loading">
          <Send :size="26" aria-hidden="true" /> {{ loading ? t('forgotPassword.sending') : t('forgotPassword.io.submit') }}
        </button>
        <RouterLink v-else to="/login" class="io-btn"><ArrowLeft :size="22" aria-hidden="true" /> {{ t('forgotPassword.io.backToLogin') }}</RouterLink>
      </div></div>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Send, Check, Lock, ArrowLeft } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import { useAuthStore } from '../stores/auth.js'
import { useFeaturesStore } from '../stores/features.js'
import '../assets/io-simple.css'

const { t } = useI18n()
const auth  = useAuthStore()
const features = useFeaturesStore()

const email   = ref('')
const loading = ref(false)
const error   = ref('')
const sent    = ref(false)

async function handleSubmit() {
  loading.value = true
  error.value = ''
  try {
    await auth.forgotPassword(email.value)
    sent.value = true
  } catch (e) {
    error.value = e.response?.data?.error || t('common.error')
  } finally { loading.value = false }
}
</script>
