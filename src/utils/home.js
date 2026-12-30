// Parole semplici per la Casa: saluto dell'ora e durata della giornata in corso. Mare e vento: utils/sea.js.
export function greetingKey(hour) {
  if (hour >= 5 && hour < 12) return 'morning'
  if (hour >= 12 && hour < 18) return 'afternoon'
  if (hour >= 18 && hour < 22) return 'evening'
  return 'night'
}
export const capital = s => (s ? s.charAt(0).toUpperCase() + s.slice(1) : s)
// «3 ore» oppure «40 minuti», da ore e minuti trascorsi.
export function spanParts(h, m) {
  const hh = Number(h) || 0, mm = Number(m) || 0
  return hh >= 1 ? { key: 'durH', n: hh } : { key: 'durM', n: mm }
}
