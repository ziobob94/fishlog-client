import { describe, it, expect, beforeEach, vi } from 'vitest'
import { setActivePinia, createPinia } from 'pinia'

vi.mock('../src/utils/offlineDb.js', () => ({
  getAllOutboxItems: async () => [], putOutboxItem: async () => {}, removeOutboxItem: async () => {},
}))
vi.mock('../src/utils/api.js', () => ({ default: { post: vi.fn().mockResolvedValue({ data: {} }) } }))

import { useOfflineStore } from '../src/stores/offline.js'

describe('M6: da sistemare, riprova', () => {
  beforeEach(() => {
    const m = new Map([['fl_user', JSON.stringify({ _id: 'u1' })]])
    vi.stubGlobal('localStorage', { getItem: k => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)), removeItem: k => m.delete(k) })
    vi.stubGlobal('navigator', { onLine: true })
    vi.stubGlobal('crypto', { randomUUID: () => Math.random().toString(36).slice(2) })
    setActivePinia(createPinia())
  })
  it('retry rimette in coda un item con errore e lo manda', async () => {
    const off = useOfflineStore()
    const item = await off.enqueue('post', '/sessions', {}, { kind: 'session-create' })
    item.status = 'error'; item.errorMsg = 'Manca il posto'
    expect(off.hasErrors).toBe(true)
    await off.retry(item.localId)
    expect(off.outbox.find(i => i.localId === item.localId)).toBeUndefined()
    expect(off.hasErrors).toBe(false)
  })
  it('retry su un item che non c\'è non fa niente', async () => {
    const off = useOfflineStore()
    await expect(off.retry('nope')).resolves.toBeUndefined()
  })
})
