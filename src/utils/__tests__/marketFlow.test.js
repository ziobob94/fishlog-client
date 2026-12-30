import { describe, it, expect } from 'vitest'
import {
  LISTING_STEPS, listingStepNumber, canAdvanceListing, guardListingStep, stepPrice, hasPrice, formatEuro,
  activeFilterKeys, hasAnyFilter, EMPTY_FILTERS, homeCategories, saveListingDraft, loadListingDraft, clearListingDraft,
  isEmptyListing, artOf, listingSub, shopRequestErrors
} from '../marketFlow.js'

const store = () => { const m = new Map(); return { getItem: k => m.get(k) ?? null, setItem: (k, v) => m.set(k, v), removeItem: k => m.delete(k) } }

describe('mettere in vendita in tre passi (G5, G6, G7)', () => {
  it('ha tre passi numerati da 1', () => {
    expect(LISTING_STEPS).toEqual(['cosa', 'prezzo', 'riepilogo'])
    expect(LISTING_STEPS.map(listingStepNumber)).toEqual([1, 2, 3])
    expect(listingStepNumber('boh')).toBe(1)
  })
  it('dal primo passo serve il nome', () => {
    expect(canAdvanceListing('cosa', { title: '' })).toBe(false)
    expect(canAdvanceListing('cosa', { title: '   ' })).toBe(false)
    expect(canAdvanceListing('cosa', { title: 'Mulinello' })).toBe(true)
  })
  it('dal secondo passo serve il prezzo, anche zero', () => {
    expect(canAdvanceListing('prezzo', { price: null })).toBe(false)
    expect(canAdvanceListing('prezzo', { price: '' })).toBe(false)
    expect(canAdvanceListing('prezzo', { price: 0 })).toBe(true)
    expect(canAdvanceListing('prezzo', { price: 60 })).toBe(true)
    expect(canAdvanceListing('prezzo', { price: -3 })).toBe(false)
    expect(hasPrice('abc')).toBe(false)
  })
  it('con «I miei gruppi» serve almeno un gruppo', () => {
    expect(canAdvanceListing('riepilogo', { visibility: 'all' })).toBe(true)
    expect(canAdvanceListing('riepilogo', { visibility: 'groups', allowedGroups: [] })).toBe(false)
    expect(canAdvanceListing('riepilogo', { visibility: 'groups', allowedGroups: ['g1'] })).toBe(true)
  })
  it('un link a un passo avanzato senza i dati riparte dal primo che manca', () => {
    expect(guardListingStep('riepilogo', { title: '' })).toBe('cosa')
    expect(guardListingStep('riepilogo', { title: 'A', price: null })).toBe('prezzo')
    expect(guardListingStep('riepilogo', { title: 'A', price: 5 })).toBe('riepilogo')
    expect(guardListingStep('xx', { title: 'A' })).toBe('cosa')
  })
})

describe('prezzo con + e − (G6)', () => {
  it('da 5 in 5 da 20 euro in su, da 1 in 1 sotto', () => {
    expect(stepPrice(60, 1)).toBe(65)
    expect(stepPrice(60, -1)).toBe(55)
    expect(stepPrice(20, -1)).toBe(19)
    expect(stepPrice(19, 1)).toBe(20)
    expect(stepPrice(12, 1)).toBe(13)
  })
  it('mai sotto zero; vuoto parte da zero', () => {
    expect(stepPrice(0, -1)).toBe(0)
    expect(stepPrice('', 1)).toBe(1)
    expect(stepPrice(null, -1)).toBe(0)
  })
  it('scrive il prezzo in euro, senza decimali se è tondo', () => {
    expect(formatEuro(45).replace(/\s/g, ' ')).toBe('45 €')
    expect(formatEuro(12.5)).toContain('12,50')
    expect(formatEuro(null)).toBe('')
  })
})

describe('filtri (G1, G10)', () => {
  it('conta solo le scelte fuori vista: stato, zona, prezzo', () => {
    const f = { ...EMPTY_FILTERS(), search: 'canna', category: 'canne' }
    expect(activeFilterKeys(f)).toEqual([])
    expect(activeFilterKeys({ ...f, condition: 'usato', priceMax: 50 })).toEqual(['condition', 'priceMax'])
    expect(activeFilterKeys({ ...f, priceMin: 0 })).toEqual(['priceMin'])
  })
  it('sa se c’è qualcosa da togliere', () => {
    expect(hasAnyFilter(EMPTY_FILTERS())).toBe(false)
    expect(hasAnyFilter({ ...EMPTY_FILTERS(), category: 'esche' })).toBe(true)
  })
  it('in pagina ci sono tre categorie, più quella scelta se è un’altra', () => {
    const all = ['canne', 'mulinelli', 'esche', 'ami_terminali', 'altro']
    expect(homeCategories(all, '')).toEqual(['canne', 'mulinelli', 'esche'])
    expect(homeCategories(all, 'altro')).toEqual(['canne', 'mulinelli', 'esche', 'altro'])
    expect(homeCategories(all, 'canne')).toEqual(['canne', 'mulinelli', 'esche'])
    expect(homeCategories(all, 'inventata')).toEqual(['canne', 'mulinelli', 'esche'])
  })
})

describe('bozza dell’annuncio sul telefono', () => {
  const form = { title: 'Mulinello 4000', description: '', price: 60, location: { name: 'Senigallia' } }
  it('salva e rilegge', () => {
    const s = store()
    saveListingDraft(s, form)
    expect(loadListingDraft(s)).toEqual(form)
  })
  it('una bozza vuota non resta', () => {
    const s = store()
    saveListingDraft(s, form)
    saveListingDraft(s, { title: '', description: '', price: null, location: { name: '' } })
    expect(loadListingDraft(s)).toBeNull()
    expect(isEmptyListing({ title: '', price: null, location: {} })).toBe(true)
  })
  it('una bozza vecchia di più di tre giorni si butta', () => {
    const s = store()
    s.setItem('fl-listing-draft', JSON.stringify({ at: Date.now() - 4 * 24 * 3600 * 1000, form }))
    expect(loadListingDraft(s)).toBeNull()
  })
  it('dopo la pubblicazione si cancella', () => {
    const s = store()
    saveListingDraft(s, form); clearListingDraft(s)
    expect(loadListingDraft(s)).toBeNull()
  })
})

describe('disegni e righe', () => {
  it('ogni categoria ha il suo disegno, le sconosciute la scatola', () => {
    expect(artOf('canne')).toBe('canna')
    expect(artOf('abbigliamento')).toBe('stivali')
    expect(artOf('boh')).toBe('scatola')
  })
  it('«Usato, Senigallia»', () => {
    const c = k => ({ usato: 'Usato', nuovo: 'Nuovo' }[k])
    expect(listingSub({ condition: 'usato', location: { name: 'Senigallia' } }, c)).toBe('Usato, Senigallia')
    expect(listingSub({ condition: 'nuovo' }, c)).toBe('Nuovo')
    expect(listingSub({}, c)).toBe('')
  })
})

describe('registrare il negozio (G9)', () => {
  const ok = { legalName: 'Pesca Srl', vatNumber: '12345678901', city: 'Fano', phone: '+39 333 1234567' }
  it('con tutto compilato si può mandare', () => {
    expect(shopRequestErrors(ok, { docFile: {}, confirmed: true })).toEqual([])
  })
  it('dice che cosa manca, nell’ordine della pagina', () => {
    expect(shopRequestErrors({}, {})).toEqual(['legalName', 'vatNumber', 'city', 'phone', 'document', 'confirmed'])
  })
  it('la partita IVA vuole 11 cifre', () => {
    expect(shopRequestErrors({ ...ok, vatNumber: '1234567890' }, { docFile: {}, confirmed: true })).toEqual(['vatNumber'])
    expect(shopRequestErrors({ ...ok, vatNumber: '1234567890a' }, { docFile: {}, confirmed: true })).toEqual(['vatNumber'])
  })
  it('il documento già caricato basta', () => {
    expect(shopRequestErrors(ok, { hasDocument: true, confirmed: true })).toEqual([])
    expect(shopRequestErrors(ok, { confirmed: true })).toEqual(['document'])
  })
  it('serve il sì alle condizioni', () => {
    expect(shopRequestErrors(ok, { docFile: {}, confirmed: false })).toEqual(['confirmed'])
  })
})
