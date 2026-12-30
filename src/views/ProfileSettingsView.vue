<template>
  <div class="ps">
    <PageHeader :title="t('profile.io.photoName')" back :fishy="false" />

    <form class="io io-bar-pad" @submit.prevent="save">
      <div class="photo">
        <span class="io-av big" aria-hidden="true"><img v-if="auth.user?.avatar" :src="auth.user.avatar" alt="" /><template v-else>{{ initials }}</template></span>
        <div class="photo-btns">
          <input ref="cameraInput" type="file" accept="image/jpeg,image/png" capture="user" class="hidden" @change="onPhoto" />
          <input ref="fileInput" type="file" accept="image/jpeg,image/png" class="hidden" @change="onPhoto" />
          <button type="button" class="io-btn sm" :disabled="uploading" @click="cameraInput.click()"><Camera :size="22" aria-hidden="true" /> {{ t('profile.io.snap') }}</button>
          <button type="button" class="io-btn sm" :disabled="uploading" @click="fileInput.click()"><ImageIcon :size="22" aria-hidden="true" /> {{ t('profile.io.fromPhotos') }}</button>
        </div>
      </div>
      <p class="io-hint ph-hint">{{ t('profile.settings.photoHint') }}</p>
      <p v-if="photoError" class="io-err" role="alert">{{ photoError }}</p>

      <div class="io-field">
        <label class="io-lab" for="ps-name">{{ t('profile.io.whatName') }}</label>
        <input id="ps-name" v-model="form.displayName" class="io-inp" type="text" required autocomplete="name" />
      </div>

      <div class="io-field">
        <label class="io-lab" for="ps-user">{{ t('profile.io.userName') }}</label>
        <span class="io-at"><span aria-hidden="true">@</span><input id="ps-user" v-model="form.username" class="io-inp" type="text" autocomplete="username" autocapitalize="none" spellcheck="false" pattern="[a-zA-Z0-9._]{3,30}" :title="t('profile.settings.usernameFormat')" @input="onUsername" /></span>
        <p class="io-hint">{{ t('profile.io.userNameHint') }}</p>
      </div>

      <div class="io-field">
        <label class="io-lab" for="ps-bio">{{ t('profile.io.bio') }}</label>
        <textarea id="ps-bio" v-model="form.bio" class="io-inp" rows="3" maxlength="150"></textarea>
        <p class="io-hint counter">{{ form.bio.length }} / 150</p>
      </div>

      <div class="io-field">
        <label class="io-lab" for="ps-loc">{{ t('profile.io.where') }}</label>
        <PlaceInput id="ps-loc" mode="city" v-model="form.location" @pick="p => picked = p" />
        <p class="io-hint">{{ t('profile.settings.locationHint') }}</p>
      </div>

      <p v-if="error" class="io-err" role="alert">{{ error }}</p>

      <div class="io-bar"><div class="io-bar-in">
        <button type="submit" class="io-main" :disabled="saving">
          <span v-if="saving" class="m-spinner" style="width:15px;height:15px"></span><Check v-else :size="26" aria-hidden="true" />
          {{ saving ? t('profile.account.saving') : t('profile.io.saveBtn') }}
        </button>
      </div></div>
    </form>
  </div>
</template>

<script setup>
import PlaceInput from '../components/form/PlaceInput.vue'
import { geocodeText } from '../utils/places.js'
import { computed, reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Camera, Image as ImageIcon, MapPin, Check } from 'lucide-vue-next'
import '../assets/io-simple.css'
import PageHeader from '../components/PageHeader.vue'
import { useAuthStore } from '../stores/auth.js'
import { firstLetter } from '../utils/initials.js'
import { showError, clearError, focusFirstInvalid } from '../utils/formValidation.js'

const { t } = useI18n()
const router = useRouter()
const auth = useAuthStore()

const form = reactive({
  displayName: auth.user?.displayName || '',
  username: auth.user?.username || '',
  bio: auth.user?.bio || '',
  location: auth.user?.location?.name || ''
})
const saving = ref(false)
const uploading = ref(false)
const error = ref('')
const photoError = ref('')
const fileInput = ref(null)
const cameraInput = ref(null)
const initials = computed(() => firstLetter(form.displayName || auth.user?.email))

function onUsername(e) { form.username = form.username.toLowerCase(); clearError(e.target) }

async function onPhoto(e) {
  const file = e.target.files?.[0]
  e.target.value = ''
  photoError.value = ''
  if (!file) return
  if (file.size > 5 * 1024 * 1024) { photoError.value = t('profile.settings.photoTooBig'); return }
  uploading.value = true
  try { await auth.uploadAvatar(file) } catch (err) { photoError.value = err.response?.data?.error || t('common.error') } finally { uploading.value = false }
}

// Coordinate della zona (facoltative): ricerca best-effort del luogo scritto
const picked = ref(null)
async function geocode(name) {
  if (!name) return {}
  const r = await geocodeText(name)
  return r ? { lat: r.lat, lng: r.lng } : {}
}

async function save() {
  error.value = ''
  saving.value = true
  try {
    const name = form.location.trim()
    const prev = auth.user?.location
    const coords = name && name === picked.value?.name && picked.value.lat != null ? { lat: picked.value.lat, lng: picked.value.lng }
      : name && name === prev?.name && prev.lat != null ? { lat: prev.lat, lng: prev.lng } : await geocode(name)
    await auth.updateProfile({ displayName: form.displayName.trim(), username: form.username.trim(), bio: form.bio, location: { name, ...coords } })
    router.replace('/board')
  } catch (e) {
    const msg = e.response?.data?.error || t('common.error')
    if (e.response?.status === 409 || /nome utente/i.test(msg)) {
      const el = document.getElementById('ps-user')
      showError(el, msg); focusFirstInvalid(el.closest('form'))
    } else error.value = msg
  } finally { saving.value = false }
}
</script>

<style scoped>
.ps { max-width: 560px; }
.photo { display: flex; align-items: center; gap: 16px; flex-wrap: wrap; }
.photo-btns { flex: 1 1 11rem; min-width: 0; display: grid; gap: 10px; }
.hidden { display: none; }
.ph-hint { margin-top: -8px; }
.counter { text-align: right; }
.io-at { position: relative; display: block; }
.io-at > span { position: absolute; left: 18px; top: 50%; transform: translateY(-50%); font-weight: 800; color: var(--ac); pointer-events: none; }
.io-at .io-inp { padding-left: 38px; }
</style>
