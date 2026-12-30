import { describe, it, expect, vi, beforeEach } from 'vitest'
import { setActivePinia, createPinia } from 'pinia'

// Senza browser: finto localStorage.
function fakeStorage() {
  const m = new Map()
  const s = { getItem: k => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)), removeItem: k => m.delete(k), clear: () => m.clear(), key: i => [...m.keys()][i], get length() { return m.size } }
  const prox = new Proxy(s, { ownKeys: () => [...m.keys()], getOwnPropertyDescriptor: (t, k) => (m.has(k) ? { enumerable: true, configurable: true, value: m.get(k) } : Object.getOwnPropertyDescriptor(t, k)) })
  vi.stubGlobal('localStorage', prox)
  return m
}

describe('uscire dall\'app cancella i dati locali delle gare', () => {
  beforeEach(() => { setActivePinia(createPinia()) })
  it('le chiavi fl_fipsas_* spariscono, le altre no', async () => {
    const m = fakeStorage()
    m.set('fl_fipsas_prova_f1', '{}'); m.set('fl_fipsas_concorrenti_f1', '[]'); m.set('fl_fipsas_trofeo-inverno', '{}'); m.set('fishlog_theme', 'dark')
    const { useAuthStore } = await import('../src/stores/auth.js')
    useAuthStore().logout()
    expect([...m.keys()]).toEqual(['fishlog_theme'])
  })
})

describe('un gesto senza internet non lascia errori non gestiti', () => {
  it('senzaErrori ridà il risultato, oppure undefined con un avviso', async () => {
    const { senzaErrori } = await import('../src/utils/offlineAction.js')
    const { toastState } = await import('../src/components/motion/useToast.js')
    expect(await senzaErrori(async () => 5)).toBe(5)
    expect(await senzaErrori(async () => { throw new Error('Network Error') })).toBeUndefined()
    expect(toastState.items.at(-1).message).toMatch(/Senza internet/)
    expect(toastState.items.at(-1).kind).toBe('warning')
    expect(await senzaErrori(async () => { throw Object.assign(new Error('x'), { response: { status: 500 } }) })).toBeUndefined()
    expect(toastState.items.at(-1).kind).toBe('error')
  })
})
