<template>
  <div class="io-pub">
    <PageHeader :title="t('register.io.title')" :subtitle="t('register.io.subtitle')" back="/login" :fishy="false" />
    <form id="reg-form" class="io io-bar-pad" @submit.prevent="handleRegister">
      <p class="io-fishy"><Fishy expression="happy" :size="72" />{{ t('register.io.fishy') }}</p>

      <template v-if="features.loaded && !features.passwordAuthEnabled">
        <p class="io-tip"><Lock :size="22" aria-hidden="true" />{{ t('register.passwordAuthDisabled') }}</p>
      </template>
      <template v-else>
        <div class="io-field">
          <label class="io-lab" for="rg-name">{{ t('register.io.name') }}</label>
          <input id="rg-name" v-model="displayName" class="io-inp" type="text" :placeholder="t('register.io.namePlaceholder')" autocomplete="name" />
        </div>
        <div class="io-field">
          <label class="io-lab" for="rg-email">{{ t('register.io.email') }}</label>
          <input id="rg-email" v-model="email" class="io-inp" type="email" :placeholder="t('login.io.emailPlaceholder')" required autocomplete="email" />
        </div>
        <div class="io-field">
          <label class="io-lab" for="rg-pw">{{ t('register.io.password') }}</label>
          <PasswordInput id="rg-pw" v-model="password" :placeholder="t('register.io.passwordPlaceholder')" required autocomplete="new-password" />
          <p class="io-hint">{{ t('register.io.passwordHint') }}</p>
        </div>
        <label class="io-check">
          <input v-model="acceptTerms" type="checkbox" required />
          <span>{{ t('register.io.accept1') }} <RouterLink to="/termini" target="_blank">{{ t('register.io.terms') }}</RouterLink> {{ t('register.io.and') }} <RouterLink to="/privacy-policy" target="_blank">{{ t('register.io.privacy') }}</RouterLink>.</span>
        </label>
        <p v-if="error" class="io-err" role="alert">{{ error }}</p>
      </template>
      <p class="io-p">{{ t('register.io.hasAccount') }} <RouterLink to="/login">{{ t('register.io.enter') }}</RouterLink></p>
      <p class="io-mu">{{ t('register.io.oauthNote1') }} <RouterLink to="/termini" target="_blank">{{ t('register.io.terms') }}</RouterLink> {{ t('register.io.and') }} <RouterLink to="/privacy-policy" target="_blank">{{ t('register.io.privacy') }}</RouterLink>.</p>

      <div class="io-bar"><div class="io-bar-in">
        <button v-if="features.passwordAuthEnabled || !features.loaded" type="submit" class="io-main" :disabled="loading || !acceptTerms">
          <span v-if="loading" class="m-spinner" style="width:15px;height:15px"></span><Check v-else :size="26" aria-hidden="true" />
          {{ loading ? t('register.loading') : t('register.io.submit') }}
        </button>
        <div class="io-two keep">
          <a :href="apiBase + '/auth/google'" class="io-btn sm">{{ t('register.io.useGoogle') }}</a>
          <a :href="apiBase + '/auth/facebook'" class="io-btn sm">{{ t('register.io.useFacebook') }}</a>
        </div>
      </div></div>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Check, Lock } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import PasswordInput from '../components/PasswordInput.vue'
import { useAuthStore } from '../stores/auth.js'
import { useFeaturesStore } from '../stores/features.js'
import '../assets/io-simple.css'

const { t }       = useI18n()
const auth        = useAuthStore()
const features    = useFeaturesStore()
const router      = useRouter()
const displayName = ref('')
const email       = ref('')
const password    = ref('')
const acceptTerms = ref(false)
const loading     = ref(false)
const error       = ref('')

const apiBase = `${import.meta.env.VITE_API_BASE_URL || 'http://localhost:3001'}/api`

async function handleRegister() {
  if (!acceptTerms.value) return
  loading.value = true; error.value = ''
  try {
    await auth.register(email.value, password.value, displayName.value, acceptTerms.value)
    router.push('/')
  } catch (e) {
    error.value = e.response?.data?.error || t('register.error')
  } finally {
    loading.value = false
  }
}
</script>
