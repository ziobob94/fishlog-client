<template>
  <div class="auth-page">
    <div class="auth-card card overflow-hidden">
      <div class="auth-hero">
        <IsobathBg />
        <Bobber class="auth-bobber" :size="44" />
        <FishLogo :size="44" />
        <div>
          <h2>{{ t('register.title') }}</h2>
          <p class="auth-sub">{{ t('register.subtitle') }}</p>
        </div>
      </div>

      <div class="oauth-buttons">
        <a :href="apiBase + '/auth/google'" class="btn btn-oauth">
          <svg width="18" height="18" viewBox="0 0 24 24"><path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/><path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/><path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l3.66-2.84z"/><path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/></svg>
          {{ t('register.google') }}
        </a>
        <a :href="apiBase + '/auth/facebook'" class="btn btn-oauth">
          <svg width="18" height="18" viewBox="0 0 24 24"><path fill="#1877F2" d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>
          {{ t('register.facebook') }}
        </a>
      </div>
      <p class="oauth-terms-note">
        Continuando con Google o Facebook confermi di avere almeno 14 anni e accetti
        <RouterLink to="/termini" target="_blank">Termini</RouterLink> e
        <RouterLink to="/privacy-policy" target="_blank">Privacy</RouterLink>.
      </p>

      <template v-if="features.loaded && !features.passwordAuthEnabled">
        <div class="divider"><span>{{ t('common.or') }}</span></div>
        <p class="coming-soon">
          <span class="badge badge-sand">{{ t('home.hub.comingSoon') }}</span>
          {{ t('register.passwordAuthDisabled') }}
        </p>
      </template>
      <template v-else>
        <div class="divider"><span>{{ t('common.or') }}</span></div>

        <form @submit.prevent="handleRegister">
          <div class="form-group mb-1">
            <label>{{ t('register.nameLabel') }}</label>
            <input v-model="displayName" type="text" :placeholder="t('register.namePlaceholder')" />
          </div>
          <div class="form-group mb-1">
            <label>{{ t('login.emailLabel') }}</label>
            <input v-model="email" type="email" :placeholder="t('login.emailPlaceholder')" required />
          </div>
          <div class="form-group mb-2">
            <label>{{ t('login.passwordLabel') }}</label>
            <PasswordInput v-model="password" :placeholder="t('register.passwordPlaceholder')" required />
          </div>
          <label class="terms-check">
            <input v-model="acceptTerms" type="checkbox" required />
            <span>
              Ho almeno 14 anni e accetto
              <RouterLink to="/termini" target="_blank">Termini di Servizio</RouterLink>
              e
              <RouterLink to="/privacy-policy" target="_blank">Informativa Privacy</RouterLink>
            </span>
          </label>
          <div v-if="error" class="error-msg">{{ error }}</div>
          <button type="submit" class="btn btn-primary w-full" :disabled="loading || !acceptTerms">
            <span v-if="loading" class="m-spinner" style="width:15px;height:15px"></span>
            {{ loading ? t('register.loading') : t('register.submit') }}
          </button>
        </form>
      </template>

      <p class="auth-switch">
        {{ t('register.hasAccount') }}
        <RouterLink to="/login">{{ t('common.login') }}</RouterLink>
      </p>
    </div>
  </div>
</template>

<script setup>
import IsobathBg from '../components/IsobathBg.vue'
import Bobber from '../components/Bobber.vue'
import FishLogo from '../components/FishLogo.vue'
import { ref } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { useAuthStore } from '../stores/auth.js'
import { useFeaturesStore } from '../stores/features.js'
import PasswordInput from '../components/PasswordInput.vue'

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

<style scoped>
.auth-page  { @apply flex items-center justify-center min-h-[80vh]; }
.auth-card  { @apply max-w-sm w-full p-8; }
.auth-hero { @apply relative -mx-8 -mt-8 mb-4 px-8 pt-8 pb-6 bg-sea-deep flex flex-col gap-3 items-start; }
.auth-bobber { @apply absolute top-6 right-6; }
.auth-logo  { @apply text-2xl font-extrabold mb-1; }
.oauth-buttons { @apply flex flex-col gap-4 mt-4; }
.btn-oauth  {
  @apply flex items-center justify-center gap-2.5 bg-surface-2 border border-border
         rounded-sm text-foam text-sm font-semibold px-4 py-2.5
         transition-colors duration-base hover:border-ocean;
}
.divider {
  @apply flex items-center gap-3 text-muted text-xs my-5;
}
.divider::before, .divider::after { content: ''; @apply flex-1 h-px bg-border; }
.error-msg {
  @apply bg-danger/10 border border-danger rounded-sm text-danger-text text-sm px-3 py-2 mb-3;
}
.terms-check {
  @apply flex items-start gap-2 text-xs text-muted mb-3 cursor-pointer;
}
.terms-check input { @apply mt-0.5 shrink-0; }
.terms-check a { @apply text-ocean-text hover:underline; }
.oauth-terms-note { @apply text-[0.9rem] text-muted text-center mt-2; }
.oauth-terms-note a { @apply text-ocean-text hover:underline; }
.auth-switch { @apply text-muted text-sm text-center mt-5; }
.coming-soon { @apply flex items-center gap-2 text-muted text-sm; }

.auth-sub { @apply text-muted text-sm mt-1; }
@media (max-width: 639px) {
  .auth-page { @apply -mx-4 -mt-6 items-start min-h-0; }
  .auth-card { @apply max-w-none rounded-none border-0 bg-transparent shadow-none px-5 pb-8 pt-0; }
  .auth-hero { @apply -mx-5 mb-6 px-5 pt-10 pb-7; border-radius: 0 0 24px 24px; }
}
</style>