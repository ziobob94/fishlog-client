<template>
  <div class="io io-login">
    <div class="io-hero">
      <span class="sun" aria-hidden="true"></span>
      <Fishy class="fy" expression="rest" :size="132" />
      <svg class="sea" viewBox="0 0 390 56" preserveAspectRatio="none" aria-hidden="true">
        <path d="M0 22C40 6 80 6 130 20s90 14 130 0 80-14 130 2v32H0Z" fill="var(--w1)" />
        <path d="M0 32C50 18 90 20 140 32s80 10 120-2 90-8 130 4v22H0Z" fill="var(--w2)" />
        <path d="M0 44C40 36 90 36 140 44s90 6 130-2 80-4 120 2v12H0Z" fill="var(--w3)" />
        <path d="M0 52C60 48 120 50 190 52s140 0 200-2v6H0Z" fill="var(--bg)" />
      </svg>
    </div>

    <div class="io-brand">
      <h1 class="w"><b>Fish</b><b>Log</b></h1>
      <p class="s">{{ t('login.io.tagline') }}</p>
    </div>

    <a :href="apiBase + '/auth/google'" class="io-main">{{ t('login.io.google') }}</a>
    <a :href="apiBase + '/auth/facebook'" class="io-btn">{{ t('login.io.facebook') }}</a>

    <template v-if="features.loaded && !features.passwordAuthEnabled">
      <div class="io-or">{{ t('login.io.orEmail') }}</div>
      <p class="io-tip"><Lock :size="22" aria-hidden="true" />{{ t('register.passwordAuthDisabled') }}</p>
    </template>
    <template v-else>
      <div class="io-or">{{ t('login.io.orEmail') }}</div>
      <form class="io" @submit.prevent="handleLogin">
        <div class="io-field">
          <label class="io-lab" for="lg-email">{{ t('login.emailLabel') }}</label>
          <input id="lg-email" v-model="email" class="io-inp" type="email" :placeholder="t('login.io.emailPlaceholder')" required autocomplete="email" />
        </div>
        <div class="io-field">
          <label class="io-lab" for="lg-pw">{{ t('login.passwordLabel') }}</label>
          <PasswordInput id="lg-pw" v-model="password" required autocomplete="current-password" />
        </div>
        <p v-if="error" class="io-err" role="alert">{{ error }}</p>
        <button type="submit" class="io-btn" :disabled="loading">
          <span v-if="loading" class="m-spinner" style="width:15px;height:15px"></span><Check v-else :size="22" aria-hidden="true" />
          {{ loading ? t('login.loading') : t('login.io.enter') }}
        </button>
        <RouterLink to="/forgot-password" class="io-link">{{ t('login.io.forgot') }}</RouterLink>
      </form>
    </template>

    <div class="io-first">
      <span>{{ t('login.io.firstTime') }}</span>
      <RouterLink v-if="features.passwordAuthEnabled" to="/register" class="io-btn"><Plus :size="22" aria-hidden="true" /> {{ t('login.io.create') }}</RouterLink>
      <span v-else class="io-mu">{{ t('login.io.create') }} ({{ t('home.hub.comingSoon') }})</span>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Check, Lock, Plus } from 'lucide-vue-next'
import Fishy from '../components/Fishy.vue'
import PasswordInput from '../components/PasswordInput.vue'
import { useAuthStore } from '../stores/auth.js'
import { useFeaturesStore } from '../stores/features.js'
import '../assets/io-simple.css'

const { t }    = useI18n()
const auth     = useAuthStore()
const features = useFeaturesStore()
const router   = useRouter()
const email    = ref('')
const password = ref('')
const loading  = ref(false)
const error    = ref('')

const apiBase = `${import.meta.env.VITE_API_BASE_URL || 'http://localhost:3001'}/api`

async function handleLogin() {
  loading.value = true; error.value = ''
  try {
    await auth.login(email.value, password.value)
    router.push('/')
  } catch (e) {
    error.value = e.response?.data?.error || t('login.error')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.io-login { margin: 0 auto; }
</style>
