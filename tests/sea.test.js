import { describe, it, expect } from 'vitest'
import { waveHeightToSeaState, windState, stayAshore, stayText } from '../src/utils/sea.js'

describe('parole del mare: una sola scala', () => {
  it('onde: soglie 10 cm, 50 cm, 1,25 m, 2,5 m', () => {
    expect(waveHeightToSeaState(0)).toBe('piatto')
    expect(waveHeightToSeaState(0.1)).toBe('piatto')
    expect(waveHeightToSeaState(0.11)).toBe('poco_mosso')
    expect(waveHeightToSeaState(0.5)).toBe('poco_mosso')
    expect(waveHeightToSeaState(0.51)).toBe('mosso')
    expect(waveHeightToSeaState(1.25)).toBe('mosso')
    expect(waveHeightToSeaState(1.26)).toBe('molto_mosso')
    expect(waveHeightToSeaState(2.5)).toBe('molto_mosso')
    expect(waveHeightToSeaState(2.51)).toBe('agitato')
  })
  it('dato mancante: mai «Piatto»', () => {
    expect(waveHeightToSeaState(null)).toBe('')
    expect(waveHeightToSeaState(undefined)).toBe('')
    expect(waveHeightToSeaState('')).toBe('')
    expect(waveHeightToSeaState(NaN)).toBe('')
  })
})

describe('parole del vento', () => {
  it('soglie 12, 29 e 50 km/h', () => {
    expect(windState(0)).toBe('leggero')
    expect(windState(11.9)).toBe('leggero')
    expect(windState(12)).toBe('medio')
    expect(windState(28)).toBe('medio')
    expect(windState(29)).toBe('molto')
    expect(windState(49)).toBe('molto')
    expect(windState(50)).toBe('forte')
    expect(windState(null)).toBe('')
  })
})

describe('«Meglio restare a terra»', () => {
  const calm = { windSpeed: 8, windGust: 14, waveHeight: 0.3 }
  it('non compare con vento, raffiche e mare tranquilli', () => { expect(stayAshore(calm).stay).toBe(false) })
  it('compare da 29 km/h di vento', () => {
    expect(stayAshore({ ...calm, windSpeed: 28 }).stay).toBe(false)
    expect(stayAshore({ ...calm, windSpeed: 29 }).reasons).toEqual(['wind'])
  })
  it('compare da 50 km/h di raffiche', () => {
    expect(stayAshore({ ...calm, windGust: 49 }).stay).toBe(false)
    expect(stayAshore({ ...calm, windGust: 50 }).reasons).toEqual(['gust'])
  })
  it('compare con mare molto mosso o agitato, non con mare mosso', () => {
    expect(stayAshore({ ...calm, waveHeight: 1.25 }).stay).toBe(false)
    expect(stayAshore({ ...calm, waveHeight: 1.3 }).reasons).toEqual(['sea'])
    expect(stayAshore({ ...calm, waveHeight: 3 }).reasons).toEqual(['sea'])
  })
  it('un dato che manca non conta come buono: è elencato', () => {
    const r = stayAshore({ windSpeed: 5, windGust: null, waveHeight: undefined })
    expect(r.stay).toBe(false)
    expect(r.missing).toEqual(['gust', 'sea'])
  })
  it('più motivi insieme, nella frase', () => {
    const t = (k, v) => (v ? `${k}:${JSON.stringify(v)}` : k)
    const txt = stayText(t, { windSpeed: 40, windGust: 60, waveHeight: 2 })
    expect(txt).toContain('sea.stayText')
    expect(txt).toContain('sea.why.wind')
    expect(txt).toContain('sea.why.gust')
    expect(txt).toContain('sea.why.sea')
    expect(stayText(t, calm)).toBe('')
  })
})
