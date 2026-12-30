// Mercatino (G1–G17): tutto ciò che si decide senza schermo.
// Passi per mettere in vendita, prezzo con + e −, filtri attivi, bozza sul telefono, riga di stato dell'annuncio.

export const LISTING_STEPS = ['cosa', 'prezzo', 'riepilogo']        // 1 di 3, 2 di 3, 3 di 3
export const listingStepNumber = step => { const i = LISTING_STEPS.indexOf(step); return i < 0 ? 1 : i + 1 }
export const isListingStep = step => LISTING_STEPS.includes(step)

export const hasPrice = p => p !== '' && p != null && Number.isFinite(Number(p)) && Number(p) >= 0

// Si può andare avanti? Passo 1 serve il nome; passo 2 serve il prezzo; passo 3 serve almeno un gruppo se si scelgono i gruppi.
export function canAdvanceListing(step, f) {
  if (step === 'cosa') return !!String(f?.title || '').trim()
  if (step === 'prezzo') return hasPrice(f?.price)
  if (step === 'riepilogo') return f?.visibility !== 'groups' || (f?.allowedGroups || []).length > 0
  return true
}
// Se si arriva a un passo avanzato (ricarica, link) senza i dati dei passi prima, si riparte dal primo che manca.
export function guardListingStep(step, f) {
  const want = isListingStep(step) ? step : 'cosa'
  for (const s of LISTING_STEPS) {
    if (s === want) return s
    if (!canAdvanceListing(s, f)) return s
  }
  return want
}

// Prezzo con + e −: da 5 in 5 da 20 € in su, da 1 in 1 sotto (mai sotto zero). Vuoto parte da 0.
export const priceStep = current => (Number(current) >= 20 ? 5 : 1)
export function stepPrice(current, dir) {
  const base = current === '' || current == null || Number.isNaN(Number(current)) ? 0 : Number(current)
  const s = dir > 0 ? priceStep(base) : priceStep(base - 1)
  return Math.max(0, Math.round((base + dir * s) * 100) / 100)
}
export function formatEuro(price, currency = 'EUR') {
  if (price == null || price === '') return ''
  const n = Number(price)
  return new Intl.NumberFormat('it-IT', { style: 'currency', currency: currency || 'EUR', minimumFractionDigits: Number.isInteger(n) ? 0 : 2 }).format(n)
}

// «Usato, Senigallia» — riga sotto il titolo di una scheda.
export function listingSub(l, conditionLabel) {
  return [l?.condition ? conditionLabel(l.condition) : '', l?.location?.name].filter(Boolean).join(', ')
}

// Filtri: tutto tranne testo e tipo di cosa fa il numero sul pulsante «Altre scelte e prezzo».
export const EMPTY_FILTERS = () => ({ search: '', category: '', condition: '', location: '', priceMin: '', priceMax: '' })
const filled = v => v !== '' && v != null
export function activeFilterKeys(f) {
  return ['condition', 'location', 'priceMin', 'priceMax'].filter(k => filled(f?.[k]))
}
export const hasAnyFilter = f => Object.values(f || {}).some(filled)
// I chip sulla pagina del mercatino: le prime 3 categorie, più quella scelta se è un'altra.
export function homeCategories(all = [], selected = '') {
  const first = all.slice(0, 3)
  if (selected && !first.includes(selected) && all.includes(selected)) first.push(selected)
  return first
}

// ─── Bozza sul telefono: tornare indietro o chiudere l'app non cancella quello che hai scritto ───
export const LISTING_DRAFT_KEY = 'fl-listing-draft'
export function isEmptyListing(f) {
  return !String(f?.title || '').trim() && !String(f?.description || '').trim() && !hasPrice(f?.price) && !String(f?.location?.name || '').trim()
}
export function saveListingDraft(storage, form) {
  try {
    if (!form || isEmptyListing(form)) { storage.removeItem(LISTING_DRAFT_KEY); return }
    storage.setItem(LISTING_DRAFT_KEY, JSON.stringify({ at: Date.now(), form }))
  } catch { /* spazio finito: si perde solo la bozza */ }
}
export function loadListingDraft(storage, maxAgeMs = 3 * 24 * 3600 * 1000) {
  try {
    const raw = storage.getItem(LISTING_DRAFT_KEY)
    if (!raw) return null
    const { at, form } = JSON.parse(raw)
    if (!form || Date.now() - at > maxAgeMs) { storage.removeItem(LISTING_DRAFT_KEY); return null }
    return form
  } catch { return null }
}
export function clearListingDraft(storage) { try { storage.removeItem(LISTING_DRAFT_KEY) } catch { /* niente */ } }

// Disegno di esempio per le cose senza foto: una categoria dell'app → uno dei disegni.
export const ART_OF = { canne: 'canna', mulinelli: 'mulinello', esche: 'esche', ami_terminali: 'ami', abbigliamento: 'stivali', accessori: 'secchio', imbarcazioni: 'barca', altro: 'scatola' }
export const artOf = category => ART_OF[category] || 'scatola'
// Tecniche del «Cosa ti interessa?». «Non importa» = nessuna preferenza (stringa vuota, come prima).
export const TECHNIQUES = ['surfcasting', 'feeder', 'spinning', 'bolentino', 'mosca', 'altro']

// ─── Registrare il negozio (G9): cosa manca prima di mandare la richiesta ───
// Ritorna le chiavi dei campi da correggere (vuoto = si può mandare).
export function shopRequestErrors(f, { hasDocument = false, docFile = null, confirmed = false } = {}) {
  const miss = []
  if (!String(f?.legalName || '').trim()) miss.push('legalName')
  if (!/^\d{11}$/.test(String(f?.vatNumber || '').trim())) miss.push('vatNumber')
  if (!String(f?.city || '').trim()) miss.push('city')
  if (!String(f?.phone || '').trim()) miss.push('phone')
  if (!hasDocument && !docFile) miss.push('document')
  if (!confirmed) miss.push('confirmed')
  return miss
}
