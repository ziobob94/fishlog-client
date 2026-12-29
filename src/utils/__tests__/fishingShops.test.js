import { describe, it, expect } from 'vitest'
import { isFishingShop, distanceKm, formatDistance, directionsUrl, telHref, todayHours, mergeShops } from '../fishingShops.js'

describe('fishingShops', () => {
  it('distanza haversine', () => { expect(distanceKm({ lat: 41.9, lng: 12.5 }, { lat: 41.9, lng: 12.5 })).toBe(0); expect(distanceKm({ lat: 0, lng: 0 }, { lat: 0, lng: 1 })).toBeCloseTo(111.19, 1) })
  it('formatta la distanza', () => { expect(formatDistance(0.43)).toBe('430 m'); expect(formatDistance(2.46)).toBe('2,5 km'); expect(formatDistance(14.6)).toBe('15 km'); expect(formatDistance(null)).toBe('') })
  it('link indicazioni e telefono', () => { expect(directionsUrl({ id: 'x', lat: 1, lng: 2 })).toContain('destination=1%2C2&destination_place_id=x'); expect(telHref('+39 050 123 456')).toBe('tel:+39050123456'); expect(telHref('')).toBe('') })
  it('orario di oggi (lunedì = indice 0)', () => {
    const d = ['lunedì: 9–19', 'martedì: 9–19', 'mercoledì: chiuso', 'giovedì: 1', 'venerdì: 2', 'sabato: 3', 'domenica: Chiuso']
    expect(todayHours(d, new Date('2026-12-29T10:00:00'))).toBe('9–19')   // martedì
    expect(todayHours(d, new Date('2026-12-30T10:00:00'))).toBe('chiuso')  // mercoledì
    expect(todayHours(d, new Date('2027-01-03T10:00:00'))).toBe('Chiuso')  // domenica
    expect(todayHours([], new Date())).toBe('')
  })
  it('unisce, scarta doppioni e chiusi, ordina per distanza', () => {
    const o = { lat: 0, lng: 0 }
    const out = mergeShops([[{ id: 'a', name: 'Pesca Sport', lat: 0, lng: 0.1 }, { id: 'b', name: 'Fishing Shop', lat: 0, lng: 0.05 }, { id: 'c', name: 'Pesca', lat: 0, lng: 0.01, status: 'CLOSED_PERMANENTLY' }], [{ id: 'a', name: 'Pesca Sport', lat: 0, lng: 0.1 }, { id: 'far', name: 'Pesca', lat: 0, lng: 5 }, { id: 'x', name: 'Supermercato', lat: 0, lng: 0.02 }]], o)
    expect(out.map(s => s.id)).toEqual(['b', 'a'])
  })
})

import { classifyPlacesError } from '../fishingShops.js'
describe('classifyPlacesError', () => {
  const k = (m, st) => classifyPlacesError(new Error(m), st).kind
  it('riconosce le cause più comuni', () => {
    expect(k('missing-key')).toBe('missingKey')
    expect(k('Requests from referer https://x are blocked. API_KEY_HTTP_REFERRER_BLOCKED')).toBe('referrer')
    expect(k('Requests to this API places.googleapis.com method ... are blocked. API_KEY_SERVICE_BLOCKED')).toBe('serviceBlocked')
    expect(k('Places API (New) has not been used in project 123 before or it is disabled')).toBe('apiDisabled')
    expect(k('You must enable Billing on the Google Cloud Project')).toBe('billing')
    expect(k('API key not valid')).toBe('invalidKey')
    expect(k('Failed to fetch')).toBe('network')
    expect(k('boh')).toBe('unknown')
    expect(k('x', { code: 'RefererNotAllowedMapError' })).toBe('referrer')
  })
})

describe('isFishingShop', () => {
  const sp = { primaryType: 'sporting_goods_store' }
  it('tiene i negozi di pesca', () => {
    for (const n of ['Pesca Sport', 'Il Mondo della Pesca', 'Fishing Planet', 'Esche Vive Rossi', 'Carp Tackle Italia', 'Armeria e Pesca Verdi', 'Mulinelli & Canne']) expect(isFishingShop({ name: n })).toBe(true)
  })
  it('scarta luoghi non pertinenti', () => {
    for (const n of ['Risparmio & Qualità', 'Armeria & Pet Shop', 'Lago Elena Lavello', 'Supermercato Coop']) expect(isFishingShop({ name: n, ...sp })).toBe(false)
    expect(isFishingShop({ name: 'Da Mario', types: ['restaurant'], primaryType: 'restaurant' })).toBe(false)
  })
  it('senza parole di pesca serve la categoria articoli sportivi', () => {
    expect(isFishingShop({ name: 'Da Mario Sport', ...sp })).toBe(true)
    expect(isFishingShop({ name: 'Da Mario', primaryType: 'store' })).toBe(false)
  })
})
