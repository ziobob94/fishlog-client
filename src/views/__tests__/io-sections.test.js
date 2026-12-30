import { describe, it, expect } from 'vitest'
import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import { dirname, join } from 'node:path'

// Le pagine di Io e di gestione stanno sulle rotte di sempre (/profile e /admin) e si distinguono da «?section=» e «?parte=»:
// ogni collegamento deve portare a una parte che esiste, e nessuna funzione di prima deve mancare.
const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..')
const src = f => readFileSync(join(root, f), 'utf8')
const profile = src('views/ProfileView.vue')
const admin = src('views/AdminView.vue')

describe('Io (ProfileView)', () => {
  const parts = [...profile.matchAll(/section === '([a-z]+)'/g)].map(m => m[1])
  it('ha tutte le parti del disegno più negozio e gusti', () => {
    expect(parts.sort()).toEqual(['accesso', 'aspetto', 'dati', 'gusti', 'negozio', 'notifications', 'privacy', 'telefono', 'tutto'])
  })
  it('ogni collegamento a «?section=» punta a una parte esistente', () => {
    const links = new Set()
    for (const f of ['views/ProfileView.vue', 'components/profile/ProfileMenu.vue', 'views/NotificationsView.vue', 'layout/AppSidebar.vue', 'views/MyBoardView.vue']) {
      const s = src(f)
      for (const m of s.matchAll(/section: '([a-z]+)'/g)) links.add(m[1])
      for (const m of s.matchAll(/go\('([a-z]+)'\)/g)) links.add(m[1])
    }
    for (const l of links) expect(parts).toContain(l)
  })
  it('tiene tutte le funzioni di prima', () => {
    for (const needle of [
      'auth.changePassword', 'auth.changeEmail', 'auth.updateNotificationPreferences', 'auth.updateProfile', 'auth.updateShop', 'auth.updateMarketPreferences',
      'auth.deleteAccount', "api.get('/auth/me/export')", 'setMotionPreference', 'theme.setTextSize', 'theme.setMode', 'theme.setAuto', 'marketMessagesFromStrangers',
      'defaultVisibility', 'MotionDebug', 'auth.logout()', 'auth.user?.providers?.google', 'auth.user?.providers?.facebook', 'pendingEmail', 'verificationStatus',
      '/market/sell', '/market/mine', '/privacy-policy', '/termini', '/cookie-policy', '/groups', '/board', '/gare', '/classifica', '/species', '/admin'
    ]) expect(profile, needle).toContain(needle)
  })
  it('le quattro visibilità di prima restano', () => {
    for (const v of ['private', 'users', 'group', 'public']) expect(profile).toContain(`value: '${v}'`)
  })
})

describe('Gestione (AdminView)', () => {
  const parts = [...admin.matchAll(/parte === '([a-z]+)'/g)].map(m => m[1])
  it('ha le sette schermate N1–N7', () => {
    expect(['persone', 'giornate', 'negozi', 'server', 'leggi', 'legge'].every(p => parts.includes(p))).toBe(true)
  })
  it('ogni collegamento «to(…)» punta a una parte esistente', () => {
    const links = [...admin.matchAll(/to\('([a-z]+)'\)/g)].map(m => m[1])
    expect(links.length).toBeGreaterThan(5)
    for (const l of links) expect(parts).toContain(l)
  })
  it('chiama le stesse API di prima', () => {
    for (const needle of [
      "'/admin/users'", '/admin/users/${user._id}/role', "'/admin/sessions'", '/sessions/${s._id}/hide', "'/admin/shops/pending'", '/admin/shops/${u._id}/approve', '/admin/shops/${u._id}/reject',
      '/admin/shops/${u._id}/document', "'/admin/config'", "'/regulations/admin'", '/regulations/admin/${_id}', "'/admin/weather-usage'"
    ]) expect(admin, needle).toContain(needle)
  })
})
