// Piccole funzioni delle pagine «giornate» e «pesci» (versione semplice): parole e numeri di tutti i giorni.
import { fishArtUrl } from './fishArt.js'

export const num = v => String(v).replace('.', ',')
export const cap = s => (s ? s.charAt(0).toUpperCase() + s.slice(1) : '')

// 2,6 — un decimale solo se serve
export function kgLabel(kg) {
  const n = Math.round(Number(kg) * 10) / 10
  return Number.isFinite(n) ? num(n) : ''
}

export function totalKg(catches) {
  return (Array.isArray(catches) ? catches : []).reduce((s, c) => s + (Number(c.weightKg) || 0), 0)
}

// «Domenica 22 novembre» (con l'anno se non è quello in corso)
export function dayLong(d, now = new Date()) {
  const x = new Date(d)
  if (isNaN(x)) return ''
  const o = { weekday: 'long', day: 'numeric', month: 'long' }
  if (x.getFullYear() !== now.getFullYear()) o.year = 'numeric'
  return cap(x.toLocaleDateString('it-IT', o))
}

// «Novembre» o «Ottobre 2025»
export function monthHead(d, now = new Date()) {
  const x = new Date(d)
  if (isNaN(x)) return ''
  const o = { month: 'long' }
  if (x.getFullYear() !== now.getFullYear()) o.year = 'numeric'
  return cap(x.toLocaleDateString('it-IT', o))
}

// Raggruppa le giornate (già in ordine di data) per mese
export function groupByMonth(list, now = new Date()) {
  const out = []
  for (const s of list) {
    const x = new Date(s.date)
    const key = isNaN(x) ? '?' : `${x.getFullYear()}-${x.getMonth()}`
    let g = out[out.length - 1]
    if (!g || g.key !== key) { g = { key, label: monthHead(s.date, now), items: [] }; out.push(g) }
    g.items.push(s)
  }
  return out
}

// Il pesce più grande della giornata (per peso, poi per lunghezza)
export function bestOf(catches) {
  const list = Array.isArray(catches) ? catches : []
  return [...list].sort((a, b) => (Number(b.weightKg) || 0) - (Number(a.weightKg) || 0) || (Number(b.lengthCm) || 0) - (Number(a.lengthCm) || 0))[0] || null
}

// Il disegno della giornata: la foto, altrimenti il pesce più grande disegnato, altrimenti niente
export function sessionArt(s) {
  const best = bestOf(s?.catches)
  const name = best?.species || String(s?.bestCatch || '').replace(/\s*\(.*$/, '')
  return fishArtUrl(name)
}

// Posizione nella classifica personale della specie: «la tua terza spigola più grande»
const ORD = ['', 'prima', 'seconda', 'terza', 'quarta', 'quinta', 'sesta', 'settima', 'ottava', 'nona', 'decima']
export const ordinalF = n => ORD[n] || `${n}ª`

// «7:30» (senza lo zero davanti)
export const clock = v => String(v || '').replace(/^0(\d:)/, '$1')

// Quanto è durata la giornata, per il riquadro: 5 ore, 5,5 ore, 45 minuti
export function durationTile(mins) {
  if (mins == null || !(mins > 0)) return null
  if (mins < 60) return { value: String(Math.max(1, Math.round(mins))), unit: 'minutes' }
  const h = Math.round(mins / 30) / 2
  return { value: num(h), unit: h === 1 ? 'hour' : 'hours' }
}

// Il nome del vento senza il codice: «Maestrale (NW)» → «Maestrale»; «NO» resta «NO»
export const windName = v => String(v || '').replace(/\s*\(.*\)\s*$/, '').trim()

// Numero dentro un testo come «0.3 m», «30cm» o 0.3 → metri
export function metres(v) {
  if (v == null || v === '') return null
  const m = /(-?\d+(?:[.,]\d+)?)\s*(cm|m)?/i.exec(String(v))
  if (!m) return null
  const n = Number(m[1].replace(',', '.'))
  return m[2]?.toLowerCase() === 'cm' ? n / 100 : n
}
export function seconds(v) {
  const m = /(\d+(?:[.,]\d+)?)/.exec(String(v ?? ''))
  return m ? Number(m[1].replace(',', '.')) : null
}

// Mese di un punto delle statistiche: «2026-10» oppure { month: 10, year: 2026 }
export function monthParts(m) {
  if (typeof m?.month === 'string') {
    const [y, mo] = m.month.split('-').map(Number)
    return { year: y, month: mo }
  }
  return { year: m?.year, month: Number(m?.month) }
}

// Il posto dove si va più spesso (almeno 2 giornate), contato dal nome
export function topPlaceOf(sessions) {
  const c = new Map()
  for (const s of sessions || []) {
    const n = (s?.location?.name || '').trim()
    if (n) c.set(n, (c.get(n) || 0) + 1)
  }
  let top = null
  for (const [name, n] of c) if (!top || n > top.n) top = { name, n }
  return top && top.n >= 2 ? top : null
}
