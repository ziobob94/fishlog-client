import { describe, it, expect, vi, afterEach } from 'vitest'
import { effectScope, ref, nextTick } from 'vue'
import { setNoBottomNav, useNoBottomNav } from '../src/composables/useNoBottomNav.js'

// Gli altri test girano senza browser: qui basta una finta <html> con classList.
function fakeHtml() {
  const set = new Set()
  vi.stubGlobal('document', { documentElement: { classList: { toggle: (c, on) => (on ? set.add(c) : set.delete(c)) } } })
  return set
}
afterEach(() => vi.unstubAllGlobals())

describe('setNoBottomNav (una sola regola per nascondere la barra in basso)', () => {
  it('mette e toglie la classe che nasconde la barra in basso', () => {
    const set = fakeHtml()
    setNoBottomNav(true)
    expect(set.has('no-bottom-nav')).toBe(true)
    setNoBottomNav(false)
    expect(set.has('no-bottom-nav')).toBe(false)
  })
  it('due pagine che la nascondono: resta nascosta finché non smettono tutte e due', () => {
    const set = fakeHtml()
    setNoBottomNav(true); setNoBottomNav(true)
    setNoBottomNav(false)
    expect(set.has('no-bottom-nav')).toBe(true)
    setNoBottomNav(false)
    expect(set.has('no-bottom-nav')).toBe(false)
  })
  it('un «spegni» di troppo non fa uscire dal conteggio', () => {
    const set = fakeHtml()
    setNoBottomNav(false)
    setNoBottomNav(true)
    expect(set.has('no-bottom-nav')).toBe(true)
    setNoBottomNav(false)
  })
  it('useNoBottomNav segue la condizione della pagina', async () => {
    const set = fakeHtml()
    const aperto = ref(false)
    const scope = effectScope()
    scope.run(() => useNoBottomNav(() => aperto.value))
    expect(set.has('no-bottom-nav')).toBe(false)
    aperto.value = true; await nextTick()
    expect(set.has('no-bottom-nav')).toBe(true)
    aperto.value = false; await nextTick()
    expect(set.has('no-bottom-nav')).toBe(false)
    scope.stop()
  })
})
