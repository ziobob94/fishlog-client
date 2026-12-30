// Un pesce in tre passi (B4, B6, B7) e le pagine facoltative (B8, B11, B12, B13).
// Qui sta tutto ciò che si decide senza schermo: i passi, la bozza salvata sul telefono, il riepilogo.

export const STEPS = ['pesce', 'misure', 'foto']          // 1 di 3, 2 di 3, 3 di 3
export const EXTRA = ['cerca', 'altro', 'amo', 'ora', 'manca', 'scrivo']
export const stepNumber = step => { const i = STEPS.indexOf(step); return i < 0 ? 0 : i + 1 }
export const isStep = step => STEPS.includes(step)
export const isKnownPage = page => STEPS.includes(page) || EXTRA.includes(page)

// Si può andare avanti? Dal primo passo serve il nome del pesce; le misure sono sempre facoltative.
export function canAdvance(step, draft) {
  if (step === 'pesce') return !!String(draft?.species || '').trim()
  return true
}
// Se si arriva a un passo avanzato (ricarica, link) senza pesce, si riparte dal primo.
export function guardPage(page, draft) {
  if (page && page !== 'pesce' && page !== 'cerca' && page !== 'manca' && !canAdvance('pesce', draft)) return 'pesce'
  return isKnownPage(page) ? page : 'pesce'
}

// Misure: «58 cm, 2,1 kg» — se non c'è niente, riga vuota.
const num = n => String(n).replace('.', ',')
export function measuresLine(c) {
  const out = []
  if (c?.lengthCm) out.push(`${num(c.lengthCm)} cm`)
  if (c?.weightKg) out.push(`${num(c.weightKg)} kg`)
  return out.join(', ')
}
// Passi da 1 cm e da 0,1 kg; mai sotto zero; vuoto resta vuoto finché non si tocca.
export function stepValue(current, delta, { start, min = 0, decimals = 0 } = {}) {
  const base = current == null || current === '' || Number.isNaN(Number(current)) ? start : Number(current)
  const v = Math.max(min, base + delta)
  const f = 10 ** decimals
  return Math.round(v * f) / f
}

// ─── Bozza sul telefono: tornare indietro, chiudere l'app o perdere la rete non cancella ───
const KEY = 'fl-catch-draft:'
export const draftKey = (sessionId, index) => `${KEY}${sessionId}:${index}`
export function saveDraft(storage, sessionId, index, draft) {
  try {
    if (!draft || isEmptyDraft(draft)) { storage.removeItem(draftKey(sessionId, index)); return }
    storage.setItem(draftKey(sessionId, index), JSON.stringify({ at: Date.now(), draft: { ...draft, media: undefined } }))
  } catch { /* spazio finito: si perde solo la bozza, non il pesce */ }
}
export function loadDraft(storage, sessionId, index, maxAgeMs = 3 * 24 * 3600 * 1000) {
  try {
    const raw = storage.getItem(draftKey(sessionId, index))
    if (!raw) return null
    const { at, draft } = JSON.parse(raw)
    if (!draft || Date.now() - at > maxAgeMs) { storage.removeItem(draftKey(sessionId, index)); return null }
    return draft
  } catch { return null }
}
export function clearDraft(storage, sessionId, index) { try { storage.removeItem(draftKey(sessionId, index)) } catch { /* niente */ } }
export function isEmptyDraft(d) {
  return !Object.entries(d || {}).some(([k, v]) => k !== 'released' && k !== 'media' && v !== '' && v != null && !Number.isNaN(v)) && !d?.released
}

// Che passo mostrare riprendendo una bozza: il pesce c'è, quindi si riparte dalle misure.
export const resumeStep = draft => (draft?.species ? 'misure' : 'pesce')

// «Alle 10:42» nell'elenco
export const atTime = time => (time ? `alle ${String(time).replace(/^0/, '')}` : '')

// B12: allunga la giornata o scegli di nuovo l'ora
export function timeFixOptions(windowCheck) {
  if (!windowCheck || windowCheck.ok !== false) return null
  return { side: windowCheck.side, time: windowCheck.time, extendKey: windowCheck.side === 'before' ? 'start' : 'end' }
}

// B7 «Bravo! Una spigola!»: l'articolo giusto. Nomi al femminile noti, altrimenti «a» finale = femminile.
const FEM = new Set(['spigola', 'orata', 'mormora', 'triglia', 'occhiata', 'sogliola', 'aragosta', 'trota', 'carpa', 'anguilla', 'tinca', 'alborella', 'seppia', 'murena', 'ricciola', 'palamita', 'lampuga', 'scorfano', 'cernia', 'aguglia', 'tracina', 'razza', 'rana pescatrice', 'boga', 'salpa', 'castagnola', 'lucertola', 'leccia'])
const MASC_A = new Set(['luccio', 'sarago', 'sgombro', 'cefalo', 'dentice', 'pagro', 'persico', 'barbo', 'cavedano', 'polpo', 'calamaro', 'tonno', 'merluzzo', 'nasello', 'pesce'])
export function catchHeadline(species) {
  const raw = String(species || '').trim()
  if (!raw) return null
  const w = raw.toLowerCase()
  const fem = FEM.has(w) || (!MASC_A.has(w) && /a$/.test(w))
  const vowel = /^[aeiouàèéìòù]/.test(w)
  const art = fem ? (vowel ? "Un'" : 'Una ') : 'Un '
  return art + w
}

// «Dalle 7:30 · da 5 ore» / «hai appena iniziato»: da quanto si pesca, in parole
export function sinceParts(mins) {
  const m = Math.max(0, Math.floor(Number(mins) || 0))
  if (m < 10) return { key: 'justStarted' }
  if (m < 60) return { key: 'minutes', n: m }
  if (m < 120) return { key: 'hour' }
  return { key: 'hours', n: Math.floor(m / 60) }
}

// Ore di pesca in parole semplici: sotto l'ora in minuti, poi ore intere (arrotondate).
export function hoursWords(mins) {
  const m = Math.max(0, Math.round(Number(mins) || 0))
  if (m < 60) return { key: 'minutes', n: Math.max(1, m) }
  const h = Math.round(m / 60)
  return { key: h === 1 ? 'oneHour' : 'fiveHours', n: h }
}

// «ho tolto la spigola», «l'orata», «il sarago»: articolo determinativo e genere (lo stesso dell'articolo di «Bravo!»)
export function definiteName(species) {
  const raw = String(species || '').trim()
  if (!raw) return null
  const h = catchHeadline(raw)               // «Una spigola», «Un'orata», «Un sarago»
  const w = raw.toLowerCase()
  const fem = h.startsWith('Un\'') ? /a$/.test(w) && !MASC_A.has(w) || FEM.has(w) : h.startsWith('Una')
  const vowel = /^[aeiouàèéìòù]/.test(w)
  const art = vowel ? "l'" : fem ? 'la ' : 'il '
  return { text: art + w, feminine: fem }
}
