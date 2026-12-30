import { describe, it, expect } from 'vitest'
import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { dirname, join } from 'node:path'

// Io e gestione (lotto «io-gestione»): ogni chiave di testo usata dalle pagine del lotto deve esistere in it.json.
const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..')
const loc = JSON.parse(readFileSync(join(root, 'i18n/locales/it.json'), 'utf8'))
const get = key => key.split('.').reduce((o, k) => (o == null ? undefined : o[k]), loc)

const FILES = [
  'views/ProfileView.vue', 'views/ProfileSettingsView.vue', 'views/LoginView.vue', 'views/RegisterView.vue', 'views/ForgotPasswordView.vue',
  'views/ResetPasswordView.vue', 'views/ConfirmEmailView.vue', 'views/AuthCallbackView.vue', 'views/NotificationsView.vue', 'views/AdminView.vue',
  'components/PasswordInput.vue', 'components/io/IoYesNo.vue', 'components/profile/ProfileMenu.vue'
]
const src = f => readFileSync(join(root, f), 'utf8')

describe('chiavi di testo del lotto Io e gestione', () => {
  for (const f of FILES) {
    it(`${f}: tutte le chiavi t('…') esistono`, () => {
      const keys = [...src(f).matchAll(/\bt\('([a-zA-Z0-9_.]+)'/g)].map(m => m[1])
      const missing = keys.filter(k => get(k) === undefined)
      expect(missing).toEqual([])
    })
  }

  it('le chiavi costruite (avvisi per email, gruppi di avvisi) esistono', () => {
    for (const k of ['emailChatMessages', 'emailComments', 'emailLikes', 'emailFriendRequests']) expect(get(`profile.io.n_${k}`)).toBeTruthy()
    expect(get('profile.io.n_emailChatMessages_sub')).toBeTruthy()
    expect(get('profile.io.n_emailComments_sub')).toBeTruthy()
    for (const k of ['new', 'earlier']) expect(get(`notifications.io.${k}`)).toBeTruthy()
    for (const k of ['friend_request', 'friend_accept', 'chat_message', 'post_like', 'post_comment', 'comment_like', 'comment_reply', 'comment_reaction']) expect(get(`notifications.messages.${k}`)).toBeTruthy()
    for (const k of ['none', 'pending', 'verified', 'rejected']) expect(get(`profile.shop.status.${k}`)).toBeTruthy()
  })

  it('le parole nuove non contengono la chiocciola scoperta né barre che spezzano il messaggio', () => {
    const bad = []
    const walk = (o, path) => {
      for (const [k, v] of Object.entries(o)) {
        if (v && typeof v === 'object') walk(v, `${path}.${k}`)
        else if (typeof v === 'string' && /@/.test(v) && !/\{'@'\}/.test(v) && !/\{[a-z]+\}/.test(v)) bad.push(`${path}.${k}`)
      }
    }
    for (const g of ['profile', 'notifications', 'login', 'register', 'forgotPassword', 'resetPassword', 'confirmEmail', 'admin']) walk(loc[g].io, `${g}.io`)
    expect(bad).toEqual([])
  })

  it('le parole del disegno sono quelle di tutti i giorni', () => {
    expect(loc.profile.io.look).toBe('Scritte e colori')
    expect(loc.profile.io.alerts).toBe('Avvisi')
    expect(loc.profile.io.privacy).toBe('Chi vede le mie cose')
    expect(loc.admin.io.title).toBe('Per chi gestisce')
    expect(loc.notifications.messages.friend_request).toBe('vuole diventare tuo amico')
  })
})
