import { describe, it, expect } from 'vitest'
import { avatarToneIndex, avatarTone, avatarLetter, AVATAR_TONES, agoParts, splitDateTime, joinDateTime, goingTotals, longDayOf, clockOf } from '../src/utils/amici.js'

describe('Amici: avatar', () => {
  it('stessa persona, stesso colore, sempre dentro la tavolozza', () => {
    const a = { _id: 'u3', displayName: 'Luca' }
    expect(avatarToneIndex(a)).toBe(avatarToneIndex({ displayName: 'luca' }))
    expect(avatarToneIndex(a)).toBeGreaterThanOrEqual(0)
    expect(avatarToneIndex(a)).toBeLessThan(AVATAR_TONES.length)
    expect(avatarTone(null)).toBeTruthy()
  })
  it('una lettera maiuscola, anche senza nome', () => {
    expect(avatarLetter({ displayName: 'giulia' })).toBe('G')
    expect(avatarLetter({ email: 'x@y.it' })).toBe('X')
    expect(avatarLetter(null)).toBe('?')
  })
  it('colori diversi per qualche persona di esempio', () => {
    const set = new Set(['Luca', 'Giulia', 'Sergio', 'Paola', 'Nino', 'Mauro'].map(n => avatarToneIndex({ displayName: n })))
    expect(set.size).toBeGreaterThan(2)
  })
})

describe('Amici: quanto tempo fa', () => {
  const now = new Date('2026-12-30T12:00:00').getTime()
  it('minuti, ore, ieri, giorni, data', () => {
    expect(agoParts('2026-12-30T11:59:40', now)).toEqual({ key: 'now', n: 0 })
    expect(agoParts('2026-12-30T11:50:00', now)).toEqual({ key: 'minutes', n: 10 })
    expect(agoParts('2026-12-30T09:00:00', now)).toEqual({ key: 'hours', n: 3 })
    expect(agoParts('2026-12-29T09:00:00', now).key).toBe('yesterday')
    expect(agoParts('2026-12-27T09:00:00', now)).toEqual({ key: 'days', n: 3 })
    expect(agoParts('2026-11-01T09:00:00', now).key).toBe('date')
    expect(agoParts(null, now)).toBeNull()
  })
})

describe('Amici: giorno e ora dell\'uscita insieme', () => {
  it('si dividono e si rimettono insieme', () => {
    expect(splitDateTime('2027-01-03T06:30')).toEqual({ day: '2027-01-03', time: '06:30' })
    expect(splitDateTime('')).toEqual({ day: '', time: '' })
    expect(joinDateTime('2027-01-03', '06:30')).toBe('2027-01-03T06:30')
    expect(joinDateTime('2027-01-03', '')).toBe('2027-01-03T00:00')
    expect(joinDateTime('', '06:30')).toBe('')
  })
  it('giorno per esteso con la maiuscola', () => { expect(longDayOf('2027-01-03T06:30')).toMatch(/^Domenica 3 gennaio/) ; expect(clockOf('2027-01-03T06:30')).toMatch(/6[:.]30/) })
  it('chi viene e gli ospiti', () => {
    expect(goingTotals([{ status: 'going', guests: 1 }, { status: 'going' }, { status: 'maybe', guests: 4 }, { status: 'not_going' }])).toEqual({ going: 2, guests: 1 })
    expect(goingTotals()).toEqual({ going: 0, guests: 0 })
  })
})
