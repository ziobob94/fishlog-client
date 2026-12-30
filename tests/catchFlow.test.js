import { describe, it, expect } from 'vitest'
import { STEPS, stepNumber, canAdvance, guardPage, measuresLine, stepValue, saveDraft, loadDraft, clearDraft, isEmptyDraft, resumeStep, atTime, timeFixOptions } from '../src/utils/catchFlow.js'
import { fishArtKey } from '../src/utils/fishArt.js'

const mem = () => { const m = new Map(); return { getItem: k => m.get(k) ?? null, setItem: (k, v) => m.set(k, v), removeItem: k => m.delete(k), size: () => m.size } }

describe('un pesce in tre passi', () => {
  it('i passi sono tre, in ordine: quale, quanto è grande, foto e salva', () => {
    expect(STEPS).toEqual(['pesce', 'misure', 'foto'])
    expect(STEPS.map(stepNumber)).toEqual([1, 2, 3])
    expect(stepNumber('altro')).toBe(0)
  })
  it('dal primo passo si va avanti solo con un pesce; le misure sono facoltative', () => {
    expect(canAdvance('pesce', { species: '' })).toBe(false)
    expect(canAdvance('pesce', { species: ' Spigola ' })).toBe(true)
    expect(canAdvance('misure', { species: 'Spigola' })).toBe(true)
    expect(canAdvance('foto', { species: 'Spigola' })).toBe(true)
  })
  it('senza pesce una pagina avanzata riparte dal primo passo', () => {
    expect(guardPage('foto', { species: '' })).toBe('pesce')
    expect(guardPage('foto', { species: 'Orata' })).toBe('foto')
    expect(guardPage('cerca', {})).toBe('cerca')
    expect(guardPage('boh', { species: 'Orata' })).toBe('pesce')
  })
  it('le misure si scrivono «58 cm, 2,1 kg» e, se mancano, nessuna riga', () => {
    expect(measuresLine({ lengthCm: 58, weightKg: 2.1 })).toBe('58 cm, 2,1 kg')
    expect(measuresLine({ weightKg: 0.4 })).toBe('0,4 kg')
    expect(measuresLine({ species: 'Orata' })).toBe('')
  })
  it('più e meno: partono da un valore comune, non scendono sotto zero, un decimale per i chili', () => {
    expect(stepValue(null, 1, { start: 30 })).toBe(31)
    expect(stepValue(0, -1, { start: 30 })).toBe(0)
    expect(stepValue(2.1, 0.1, { decimals: 1, start: 1 })).toBe(2.2)
    expect(stepValue(0.1 + 0.2, 0.1, { decimals: 1, start: 1 })).toBe(0.4)
  })
  it('l\'ora si dice «alle 9:15»', () => { expect(atTime('09:15')).toBe('alle 9:15'); expect(atTime('')).toBe('') })
})

describe('la bozza del pesce non si perde', () => {
  it('si salva, si ritrova e si cancella', () => {
    const s = mem()
    saveDraft(s, 'S1', 'new', { species: 'Spigola', lengthCm: 58, media: [{ url: 'x' }] })
    expect(loadDraft(s, 'S1', 'new')).toEqual({ species: 'Spigola', lengthCm: 58 })
    clearDraft(s, 'S1', 'new')
    expect(loadDraft(s, 'S1', 'new')).toBe(null)
  })
  it('una bozza vuota non viene tenuta', () => {
    const s = mem()
    saveDraft(s, 'S1', 'new', { species: '', released: false })
    expect(s.size()).toBe(0)
    expect(isEmptyDraft({ species: '', weightKg: null })).toBe(true)
    expect(isEmptyDraft({ species: 'Orata' })).toBe(false)
  })
  it('una bozza vecchia di giorni si butta, ogni uscita ha la sua', () => {
    const s = mem()
    saveDraft(s, 'S1', 'new', { species: 'Orata' })
    expect(loadDraft(s, 'S2', 'new')).toBe(null)
    expect(loadDraft(s, 'S1', 'new', -1)).toBe(null)
  })
  it('riprendendo una bozza con il pesce si riparte dalle misure', () => {
    expect(resumeStep({ species: 'Orata' })).toBe('misure')
    expect(resumeStep({})).toBe('pesce')
  })
})

describe('ora fuori dalla giornata e pesci disegnati', () => {
  it('propone di allungare dalla parte giusta', () => {
    expect(timeFixOptions({ ok: true })).toBe(null)
    expect(timeFixOptions({ ok: false, side: 'after', time: '13:10' })).toEqual({ side: 'after', time: '13:10', extendKey: 'end' })
    expect(timeFixOptions({ ok: false, side: 'before', time: '05:00' }).extendKey).toBe('start')
  })
  it('i nomi diversi della stessa specie hanno lo stesso disegno', () => {
    expect(fishArtKey('Spigola')).toBe('spigola')
    expect(fishArtKey('Branzino')).toBe('spigola')
    expect(fishArtKey('Orata (Sparus aurata)')).toBe('orata')
    expect(fishArtKey('Leccia')).toBe(null)
    expect(fishArtKey('')).toBe(null)
  })
})

import { catchHeadline } from '../src/utils/catchFlow.js'
describe('Bravo! con l\'articolo giusto', () => {
  it('spigola e orata sono femminili, sarago maschile', () => {
    expect(catchHeadline('Spigola')).toBe('Una spigola')
    expect(catchHeadline('Orata')).toBe("Un'orata")
    expect(catchHeadline('Sarago')).toBe('Un sarago')
    expect(catchHeadline('Leccia')).toBe('Una leccia')
    expect(catchHeadline('Luccio')).toBe('Un luccio')
    expect(catchHeadline('')).toBe(null)
  })
})

import { sinceParts } from '../src/utils/catchFlow.js'
describe('da quanto pesco', () => {
  it('lo dice in parole', () => {
    expect(sinceParts(3)).toEqual({ key: 'justStarted' })
    expect(sinceParts(25)).toEqual({ key: 'minutes', n: 25 })
    expect(sinceParts(75)).toEqual({ key: 'hour' })
    expect(sinceParts(300)).toEqual({ key: 'hours', n: 5 })
  })
})

import { hoursWords } from '../src/utils/catchFlow.js'
describe('ore di pesca in parole', () => {
  it('arrotonda alle ore intere, sotto l\'ora dice i minuti', () => {
    expect(hoursWords(288)).toEqual({ key: 'fiveHours', n: 5 })
    expect(hoursWords(65)).toEqual({ key: 'oneHour', n: 1 })
    expect(hoursWords(20)).toEqual({ key: 'minutes', n: 20 })
    expect(hoursWords(0)).toEqual({ key: 'minutes', n: 1 })
  })
})

import { definiteName } from '../src/utils/catchFlow.js'
describe('«ho tolto la spigola»', () => {
  it('articolo e genere', () => {
    expect(definiteName('Spigola')).toEqual({ text: 'la spigola', feminine: true })
    expect(definiteName('Orata')).toEqual({ text: "l'orata", feminine: true })
    expect(definiteName('Sarago')).toEqual({ text: 'il sarago', feminine: false })
    expect(definiteName('')).toBe(null)
  })
})
