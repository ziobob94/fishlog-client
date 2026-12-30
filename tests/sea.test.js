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
    expect(txt).toContain('ea.stayText')
    expect(txt).toContain('sea.why.wind')
    expect(txt).toContain('sea.why.gust')
    expect(txt).toContain('sea.why.sea')
    expect(stayText(t, calm)).toBe('')
  })
})

import { fishyStay, waveDistance, stayText } from '../src/utils/sea.js'
import { visibleFactors, FACTOR_KEYS } from '../src/utils/fishActivity.js'

describe('Fishy in Casa con mare grosso o vento forte', () => {
  it('con mare agitato non invita a pescare: dice del mare', () => {
    expect(fishyStay({ windSpeed: 55, windGust: 75, waveHeight: 3 })).toEqual({ key: 'sea', sea: 'agitato' })
  })
  it('con solo vento dice del vento, con sole raffiche dice delle raffiche', () => {
    expect(fishyStay({ windSpeed: 32, windGust: 40, waveHeight: 0.4 })).toEqual({ key: 'wind', wind: 'molto' })
    expect(fishyStay({ windSpeed: 20, windGust: 55, waveHeight: 0.4 })).toEqual({ key: 'gust' })
  })
  it('con mare e vento tranquilli Fishy invita a pescare (nessun avviso)', () => {
    expect(fishyStay({ windSpeed: 8, windGust: 14, waveHeight: 0.3 })).toBeNull()
  })
})

describe('Pagina «I pesci oggi»', () => {
  const five = FACTOR_KEYS.map(key => ({ key, effect: 'up' }))
  it('mostra tutti e cinque i motivi, il foglio solo i primi tre', () => {
    expect(visibleFactors(five, 5)).toHaveLength(5)
    expect(visibleFactors(five)).toHaveLength(3)
  })
})

describe('Altezza delle onde a parole', () => {
  it('sotto il metro in centimetri', () => {
    expect(waveDistance(0.3)).toBe('30 cm')
    expect(waveDistance(0.05)).toBe('5 cm')
  })
  it('da un metro in su in metri, con la virgola', () => {
    expect(waveDistance(1)).toBe('1 metro')
    expect(waveDistance(1.2)).toBe('1,2 metri')
    expect(waveDistance(3)).toBe('3 metri')
    expect(waveDistance(null)).toBe('')
  })
  it('l\'avviso ha la maiuscola solo all\'inizio', () => {
    const t = (k, p = {}) => ({
      'sea.stayText': `${p.why}: meglio restare a terra o scegliere un posto riparato.`,
      'sea.why.wind': `${p.word} a ${p.n} km/h`, 'sea.why.gust': `raffiche a ${p.n} km/h`, 'sea.why.sea': `mare ${p.sea}`,
      'sea.wind.forte': 'Vento forte', 'sea.state.agitato': 'Agitato',
    }[k] ?? k)
    expect(stayText(t, { windSpeed: 55, windGust: 75, waveHeight: 3 }))
      .toBe('Vento forte a 55 km/h, raffiche a 75 km/h, mare agitato: meglio restare a terra o scegliere un posto riparato.')
  })
})

import { homeSeaKind, placesCardsDown } from '../src/utils/sea.js'
describe('Casa e I miei posti senza dati', () => {
  it('senza meteo o senza altezza delle onde Fishy non sa com\'è il mare', () => {
    expect(homeSeaKind(null)).toBe('unknown')
    expect(homeSeaKind({ marine: { available: true, waveHeight: null } })).toBe('unknown')
    expect(homeSeaKind({ marine: { available: true, waveHeight: 0.3 } })).toBe('sea')
  })
  it('in un lago o fiume il mare non c\'è: il titolo parla del tempo', () => {
    expect(homeSeaKind({ marine: { available: false } })).toBe('land')
  })
  it('le schede dei posti dicono quando il meteo non risponde', () => {
    expect(placesCardsDown('error')).toBe(true)
    expect(placesCardsDown('offline')).toBe(true)
    expect(placesCardsDown('loading')).toBe(false)
    expect(placesCardsDown('ok')).toBe(false)
  })
})
