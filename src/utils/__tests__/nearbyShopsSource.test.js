import { describe, it, expect } from 'vitest'
import { readFileSync } from 'node:fs'

// Regressione: `const { Map } = await loadMap()` oscurava il Map di JavaScript, e `new Map()` per i segnaposto
// creava una mappa Google senza contenitore («Expected mapDiv of type HTMLElement but was passed undefined»).
describe('NearbyShops.vue', () => {
  it('non oscura il Map di JavaScript con quello di Google', () => {
    const src = readFileSync(new URL('../../components/market/NearbyShops.vue', import.meta.url), 'utf8')
    expect(src).not.toMatch(/const\s*\{\s*Map\s*\}/)
    expect(src).toMatch(/Map:\s*GMap/)
  })
})
