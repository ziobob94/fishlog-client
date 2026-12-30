import { describe, it, expect } from 'vitest'
import { kgLabel, totalKg, dayLong, monthHead, groupByMonth, bestOf, ordinalF, clock, durationTile, windName, metres, seconds, monthParts, topPlaceOf } from '../src/utils/giornate.js'

const NOW = new Date('2026-12-30T10:00:00Z')

describe('giornate: numeri e parole', () => {
  it('kgLabel mostra un decimale solo se serve', () => {
    expect(kgLabel(2.6)).toBe('2,6')
    expect(kgLabel(2)).toBe('2')
    expect(kgLabel('x')).toBe('')
  })
  it('totalKg somma e tollera dati mancanti', () => {
    expect(totalKg([{ weightKg: 1.5 }, { weightKg: 2 }, {}])).toBe(3.5)
    expect(totalKg(undefined)).toBe(0)
  })
  it('dayLong e monthHead aggiungono l\'anno solo se diverso', () => {
    expect(dayLong('2026-12-29T07:00:00Z', NOW)).toMatch(/^Martedì 29 dicembre$/)
    expect(dayLong('2025-10-18T07:00:00Z', NOW)).toContain('2025')
    expect(monthHead('2026-11-05T07:00:00Z', NOW)).toBe('Novembre')
    expect(monthHead('2025-10-05T07:00:00Z', NOW)).toBe('Ottobre 2025')
    expect(dayLong('boh', NOW)).toBe('')
  })
  it('groupByMonth raggruppa le giornate vicine', () => {
    const g = groupByMonth([{ date: '2026-12-29' }, { date: '2026-12-02' }, { date: '2026-11-20' }], NOW)
    expect(g.map(x => [x.label, x.items.length])).toEqual([['Dicembre', 2], ['Novembre', 1]])
  })
  it('bestOf sceglie per peso, poi per lunghezza', () => {
    expect(bestOf([{ _id: 'a', weightKg: 1 }, { _id: 'b', weightKg: 2 }, { _id: 'c', weightKg: 2, lengthCm: 50 }])._id).toBe('c')
    expect(bestOf([])).toBeNull()
  })
  it('ordinalF e clock', () => {
    expect(ordinalF(3)).toBe('terza')
    expect(ordinalF(14)).toBe('14ª')
    expect(clock('07:30')).toBe('7:30')
    expect(clock('10:42')).toBe('10:42')
  })
  it('durationTile', () => {
    expect(durationTile(null)).toBeNull()
    expect(durationTile(45)).toEqual({ value: '45', unit: 'minutes' })
    expect(durationTile(60)).toEqual({ value: '1', unit: 'hour' })
    expect(durationTile(330)).toEqual({ value: '5,5', unit: 'hours' })
  })
  it('vento, onde e secondi', () => {
    expect(windName('Maestrale (NW)')).toBe('Maestrale')
    expect(windName('NO')).toBe('NO')
    expect(metres('0.3 m')).toBe(0.3)
    expect(metres('30cm')).toBe(0.3)
    expect(metres('')).toBeNull()
    expect(seconds('4 secondi')).toBe(4)
    expect(seconds(null)).toBeNull()
  })
})

describe('pesci: statistiche', () => {
  it('monthParts legge entrambe le forme', () => {
    expect(monthParts({ month: '2026-10' })).toEqual({ year: 2026, month: 10 })
    expect(monthParts({ month: 3, year: 2026 })).toEqual({ year: 2026, month: 3 })
  })
  it('topPlaceOf vuole almeno due giornate nello stesso posto', () => {
    const s = n => ({ location: { name: n } })
    expect(topPlaceOf([s('Molo'), s('Molo'), s('Faro')])).toEqual({ name: 'Molo', n: 2 })
    expect(topPlaceOf([s('Molo'), s('Faro')])).toBeNull()
    expect(topPlaceOf([])).toBeNull()
  })
})
