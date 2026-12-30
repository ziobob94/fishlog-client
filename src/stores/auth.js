import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../utils/api.js'
import { useOfflineStore } from './offline.js'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('fl_token') || null)
  const user  = ref(JSON.parse(localStorage.getItem('fl_user') || 'null'))

  const isLoggedIn = computed(() => !!token.value)

  function setAuth(t, u) {
    token.value = t
    user.value  = u
    localStorage.setItem('fl_token', t)
    localStorage.setItem('fl_user', JSON.stringify(u))
    api.defaults.headers.common['Authorization'] = `Bearer ${t}`
    useOfflineStore().reloadForUser() // la coda offline segue l'utente collegato
  }

  function clearAuth() {
    token.value = null
    user.value  = null
    localStorage.removeItem('fl_token')
    localStorage.removeItem('fl_user')
    // Le copie locali delle gare contengono i nomi dei concorrenti: chi esce non le lascia sul telefono
    for (const k of Object.keys(localStorage)) if (k.startsWith('fl_fipsas_')) localStorage.removeItem(k)
    delete api.defaults.headers.common['Authorization']
    useOfflineStore().outbox = [] // la coda dell'utente uscito non deve restare visibile
  }

  function initAuth() {
    if (token.value) {
      api.defaults.headers.common['Authorization'] = `Bearer ${token.value}`
    }
  }

  async function login(email, password) {
    const { data } = await api.post('/auth/login', { email, password })
    setAuth(data.token, data.user)
    return data.user
  }

  async function register(email, password, displayName, acceptTerms) {
    const { data } = await api.post('/auth/register', { email, password, displayName, acceptTerms })
    setAuth(data.token, data.user)
    return data.user
  }

  async function fetchMe() {
    const { data } = await api.get('/auth/me')
    user.value = data
    localStorage.setItem('fl_user', JSON.stringify(data))
    return data
  }

  function logout() {
    clearAuth()
  }

  function persistUser(u) {
    user.value = u
    localStorage.setItem('fl_user', JSON.stringify(u))
  }

  async function updateProfile(payload) {
    const { data } = await api.patch('/auth/me', payload)
    persistUser(data)
    return data
  }

  async function updateNotificationPreferences(payload) {
    const { data } = await api.patch('/auth/me/notifications', payload)
    persistUser(data)
    return data
  }

  async function updateMarketPreferences(payload) {
    const { data } = await api.patch('/auth/me/market-preferences', payload)
    persistUser(data)
    return data
  }

  async function uploadAvatar(file) {
    const form = new FormData()
    form.append('file', file)
    const { data } = await api.post('/auth/me/avatar', form, { headers: { 'Content-Type': 'multipart/form-data' } })
    persistUser(data)
    return data
  }

  async function uploadShopLogo(file) {
    const body = new FormData()
    body.append('file', file)
    const { data } = await api.post('/auth/me/shop/logo', body)
    user.value = data
    localStorage.setItem('fl_user', JSON.stringify(data))
    return data
  }

  async function uploadShopDocument(file) {
    const body = new FormData()
    body.append('file', file)
    const { data } = await api.post('/auth/me/shop/document', body)
    user.value = data
    localStorage.setItem('fl_user', JSON.stringify(data))
    return data
  }

  async function requestShopSite(requested) {
    const { data } = await api.post('/auth/me/shop/site-request', { requested })
    user.value = data
    localStorage.setItem('fl_user', JSON.stringify(data))
    return data
  }

  async function updateShop(payload) {
    const { data } = await api.patch('/auth/me/shop', payload)
    persistUser(data)
    return data
  }

  async function changePassword(currentPassword, newPassword) {
    await api.patch('/auth/me/password', { currentPassword, newPassword })
  }

  async function changeEmail(newEmail, currentPassword) {
    const { data } = await api.patch('/auth/me/email', { newEmail, currentPassword })
    persistUser({ ...user.value, pendingEmail: data.pendingEmail })
    return data
  }

  async function deleteAccount(password) {
    await api.delete('/auth/me', { data: { password } })
    clearAuth()
  }

  async function forgotPassword(email) {
    await api.post('/auth/forgot-password', { email })
  }

  async function resetPassword(token, newPassword) {
    await api.post('/auth/reset-password', { token, newPassword })
  }

  return {
    token, user, isLoggedIn, setAuth, clearAuth, initAuth, login, register, fetchMe, logout,
    updateProfile, updateNotificationPreferences, updateMarketPreferences, updateShop, requestShopSite, uploadShopDocument, uploadShopLogo, uploadAvatar, changePassword, changeEmail, deleteAccount,
    forgotPassword, resetPassword
  }
})