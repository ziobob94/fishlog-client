<template>
  <div class="io-state" role="status">
    <Fishy expression="think" :size="96" />
    <div class="m-spinner"></div>
    <p class="io-p">{{ message }}</p>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { useAuthStore } from '../stores/auth.js'
import api from '../utils/api.js'
import Fishy from '../components/Fishy.vue'
import '../assets/io-simple.css'

const { t }   = useI18n()
const router  = useRouter()
const auth    = useAuthStore()
const message = ref(t('auth.callback.loggingIn'))

onMounted(async () => {
  const params = new URLSearchParams(window.location.search)
  const token  = params.get('token')

  if (!token) {
    message.value = t('auth.callback.missingToken')
    setTimeout(() => router.push('/login'), 2000)
    return
  }

  try {
    api.defaults.headers.common['Authorization'] = `Bearer ${token}`
    const { data: user } = await api.get('/auth/me')
    auth.setAuth(token, user)
    router.push('/')
  } catch {
    message.value = t('auth.callback.authError')
    setTimeout(() => router.push('/login'), 2000)
  }
})
</script>
