import { describe, it, expect, vi, afterEach } from 'vitest'
import { setNoBottomNav } from '../src/composables/useNoBottomNav.js'

// Gli altri test girano senza browser: qui basta una finta <html> con classList.
function fakeHtml() {
  const set = new Set()
  vi.stubGlobal('document', { documentElement: { classList: { toggle: (c, on) => (on ? set.add(c) : set.delete(c)) } } })
  return set
}
afterEach(() => vi.unstubAllGlobals())

describe('setNoBottomNav', () => {
  it('mette e toglie la classe che nasconde la barra in basso', () => {
    const set = fakeHtml()
    setNoBottomNav(true)
    expect(set.has('no-bottom-nav')).toBe(true)
    setNoBottomNav(false)
    expect(set.has('no-bottom-nav')).toBe(false)
  })
  it('un valore vuoto vale «spenta»', () => {
    const set = fakeHtml()
    setNoBottomNav(true); setNoBottomNav(undefined)
    expect(set.size).toBe(0)
  })
})
