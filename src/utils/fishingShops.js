// Negozi di pesca ed esche vicino a un punto, con Google Places (stessa chiave e stesso loader delle mappe).
// Le funzioni pure (distanza, ordinamento, orari, link) sono esportate a parte per poterle testare.
import { loadGoogle, flagPlacesError, placesStatus, GEO_LANG } from './places.js'

export const SHOP_RADIUS_M = 25000
const QUERIES = ['negozio di pesca', 'articoli per la pesca esche']
const FIELDS = ['id', 'displayName', 'location', 'formattedAddress', 'nationalPhoneNumber', 'regularOpeningHours', 'rating', 'userRatingCount', 'googleMapsURI', 'businessStatus']

// Dal messaggio grezzo di Google a un motivo che l'utente (o l'admin) può capire e correggere.
// Kind: missingKey | referrer | apiDisabled | serviceBlocked | billing | quota | invalidKey | network | unknown.
export function classifyPlacesError(e, status = {}) {
  const raw = [status.code, status.detail, e?.message, e?.code, e?.status].filter(Boolean).join(' | ')
  const detail = raw.slice(0, 240)
  const m = (re) => re.test(raw)
  let kind = 'unknown'
  if (m(/missing-key|MissingKey/i) || status.error === 'missing') kind = 'missingKey'
  else if (m(/Referer|HTTP_REFERRER/i)) kind = 'referrer'
  else if (m(/SERVICE_BLOCKED|ApiTargetBlocked|API_KEY_SERVICE|are blocked/i)) kind = 'serviceBlocked'
  else if (m(/has not been used|is disabled|SERVICE_DISABLED|ApiNotActivated|not enabled/i)) kind = 'apiDisabled'
  else if (m(/Billing/i)) kind = 'billing'
  else if (m(/OverQuota|RESOURCE_EXHAUSTED|quota/i)) kind = 'quota'
  else if (m(/InvalidKey|API_KEY_INVALID|ExpiredKey|API key not valid/i)) kind = 'invalidKey'
  else if (status.error === 'blocked' || status.error === 'timeout' || m(/Failed to fetch|NetworkError|network/i)) kind = 'network'
  return { kind, detail }
}

export function distanceKm(a, b) {
  const rad = d => (d * Math.PI) / 180
  const h = Math.sin(rad(b.lat - a.lat) / 2) ** 2 + Math.cos(rad(a.lat)) * Math.cos(rad(b.lat)) * Math.sin(rad(b.lng - a.lng) / 2) ** 2
  return 2 * 6371 * Math.asin(Math.sqrt(h))
}

export function formatDistance(km) {
  if (km == null || !Number.isFinite(km)) return ''
  return km < 1 ? `${Math.max(10, Math.round(km * 100) * 10)} m` : `${km < 10 ? km.toFixed(1).replace('.', ',') : Math.round(km)} km`
}

export function directionsUrl(shop) {
  const dest = `${shop.lat},${shop.lng}`
  return `https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent(dest)}${shop.id ? `&destination_place_id=${encodeURIComponent(shop.id)}` : ''}`
}

export const telHref = (phone) => phone ? `tel:${String(phone).replace(/[^\d+]/g, '')}` : ''

// weekdayDescriptions di Google parte da lunedì ("lunedì: 09:00–19:00"): restituisce la riga di oggi senza il nome del giorno.
export function todayHours(descriptions, date = new Date()) {
  if (!Array.isArray(descriptions) || descriptions.length !== 7) return ''
  const line = descriptions[(date.getDay() + 6) % 7] || ''
  return line.replace(/^[^:]+:\s*/, '')
}

// Unisce i risultati di più ricerche (stesso id = stesso negozio), scarta i chiusi per sempre, calcola la distanza e ordina.
export function mergeShops(lists, origin, maxKm = SHOP_RADIUS_M / 1000) {
  const byId = new Map()
  for (const s of lists.flat()) {
    if (!s?.id || s.lat == null || s.lng == null || s.status === 'CLOSED_PERMANENTLY') continue
    if (!byId.has(s.id)) byId.set(s.id, { ...s, km: distanceKm(origin, s) })
  }
  return [...byId.values()].filter(s => s.km <= maxKm).sort((a, b) => a.km - b.km)
}

function toShop(p) {
  return {
    id: p.id, name: p.displayName || '', address: p.formattedAddress || '',
    lat: p.location.lat(), lng: p.location.lng(),
    phone: p.nationalPhoneNumber || '', hours: p.regularOpeningHours?.weekdayDescriptions || [],
    rating: p.rating ?? null, ratings: p.userRatingCount ?? 0, mapsUrl: p.googleMapsURI || '', status: p.businessStatus || '',
    openNow: null, _place: p
  }
}

// Cerca intorno a {lat,lng}. Lancia se Google non è disponibile (il chiamante mostra placesMessage).
export async function findFishingShops(origin) {
  const g = await loadGoogle()
  const { Place } = await g.maps.importLibrary('places')
  const results = await Promise.all(QUERIES.map(async (textQuery) => {
    try {
      const { places } = await Place.searchByText({
        textQuery, fields: FIELDS, language: GEO_LANG, region: 'it', maxResultCount: 20,
        locationBias: { center: { lat: origin.lat, lng: origin.lng }, radius: SHOP_RADIUS_M }
      })
      return places.map(toShop)
    } catch (e) { flagPlacesError(e); throw e }
  }))
  const shops = mergeShops(results, origin)
  await Promise.all(shops.map(async (s) => { try { s.openNow = await s._place.isOpen() ?? null } catch { s.openNow = null } }))
  shops.forEach(s => { delete s._place })
  return shops
}
