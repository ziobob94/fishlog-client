import { describe, it, expect, beforeEach, vi } from 'vitest'
import { setActivePinia, createPinia } from 'pinia'

const memStorage = () => { const m = new Map(); return { getItem: k => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)), removeItem: k => m.delete(k) } }
let dark = false
const attrs = {}

async function load() {
  vi.resetModules()
  return (await import('../theme.js')).useThemeStore
}

beforeEach(() => {
  dark = false
  for (const k of Object.keys(attrs)) delete attrs[k]
  vi.stubGlobal('localStorage', memStorage())
  vi.stubGlobal('window', { matchMedia: () => ({ get matches() { return dark }, addEventListener: () => {} }) })
  vi.stubGlobal('document', {
    documentElement: { setAttribute: (k, v) => { attrs[k] = v }, removeAttribute: k => { delete attrs[k] } },
    querySelector: () => null
  })
  setActivePinia(createPinia())
})

describe('colori: «Da solo»', () => {
  it('senza scelta salvata il tema è «da solo» e segue il telefono', async () => {
    dark = true
    const s = (await load())()
    expect(s.auto).toBe(true)
    expect(s.mode).toBe('dark')
  })
  it('scegliere Sole o Sera lo salva e spegne «da solo»', async () => {
    const s = (await load())()
    s.setMode('dark')
    expect(s.auto).toBe(false)
    expect(localStorage.getItem('fishlog_theme')).toBe('dark')
    expect(attrs['data-theme']).toBe('dark')
  })
  it('«Da solo» toglie la scelta e riprende i colori del telefono', async () => {
    const s = (await load())()
    s.setMode('dark')
    dark = false
    s.setAuto()
    expect(s.auto).toBe(true)
    expect(localStorage.getItem('fishlog_theme')).toBeNull()
    expect(s.mode).toBe('light')
    expect(attrs['data-theme']).toBe('light')
  })
  it('una scelta salvata prima resta tale dopo il riavvio', async () => {
    localStorage.setItem('fishlog_theme', 'light')
    dark = true
    const s = (await load())()
    expect(s.auto).toBe(false)
    expect(s.mode).toBe('light')
  })
  it('le tre misure delle scritte restano', async () => {
    const s = (await load())()
    for (const v of ['normal', 'large', 'xlarge']) { s.setTextSize(v); expect(s.textSize).toBe(v) }
  })
})
