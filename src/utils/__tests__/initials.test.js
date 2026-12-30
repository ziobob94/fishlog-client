import { describe, it, expect } from 'vitest'
import { firstLetter, toInitials } from '../initials.js'

describe('iniziali', () => {
  it('una sola lettera maiuscola per gli avatar di Io e degli avvisi', () => {
    expect(firstLetter('Mauro')).toBe('M')
    expect(firstLetter('  luca')).toBe('L')
    expect(firstLetter('')).toBe('?')
    expect(firstLetter(undefined)).toBe('?')
  })
  it('le due iniziali di prima non cambiano', () => {
    expect(toInitials('Mario Rossi')).toBe('MR')
    expect(toInitials('giorgio.r')).toBe('GR')
  })
})
