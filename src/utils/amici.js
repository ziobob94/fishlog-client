// Amici, versione semplice: pezzi senza interfaccia (colore degli avatar, «quanto tempo fa», data dell'uscita insieme).

// Sei colori fissi per gli avatar: la stessa persona ha sempre lo stesso colore, in Sole e in Sera.
export const AVATAR_TONES = [
  { bg: '#0f6b72', fg: '#ffffff' },   // verde acqua
  { bg: '#ffc83d', fg: '#2b1d14' },   // giallo
  { bg: '#2a7135', fg: '#ffffff' },   // verde
  { bg: '#8a4a2a', fg: '#ffffff' },   // marrone
  { bg: '#c8431b', fg: '#ffffff' },   // rosso pesca
  { bg: '#f6a58f', fg: '#2b1d14' }    // salmone
]

export function avatarToneIndex(user) {
  const key = String(user?.displayName || user?.username || user?.email || user?._id || user?.id || '?').trim().toLowerCase()
  let h = 7
  for (const ch of key) h = (h * 31 + ch.codePointAt(0)) >>> 0
  return h % AVATAR_TONES.length
}
export const avatarTone = user => AVATAR_TONES[avatarToneIndex(user)]

// Una sola lettera, grande e chiara.
export function avatarLetter(user) {
  const name = String(user?.displayName || user?.username || user?.email || '?').trim()
  return (Array.from(name)[0] || '?').toUpperCase()
}

// «Quanto tempo fa» come cosa e numero: la pagina sceglie le parole (così restano nel file dei testi).
export function agoParts(date, now = Date.now()) {
  if (!date) return null
  const ms = new Date(date).getTime()
  if (Number.isNaN(ms)) return null
  const mins = Math.max(0, Math.floor((now - ms) / 60000))
  if (mins < 1) return { key: 'now', n: 0 }
  if (mins < 60) return { key: 'minutes', n: mins }
  const hours = Math.floor(mins / 60)
  if (hours < 24) return { key: 'hours', n: hours }
  const startOf = x => { const d = new Date(x); return new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime() }
  const days = Math.round((startOf(now) - startOf(ms)) / 86400000)
  if (days <= 1) return { key: 'yesterday', n: 1 }
  if (days < 7) return { key: 'days', n: days }
  return { key: 'date', n: 0 }
}

// Ore e minuti di una data («6:30»), e giorno per esteso («Domenica 3 gennaio»).
export function clockOf(date, locale = 'it-IT') {
  const d = new Date(date)
  if (Number.isNaN(d.getTime())) return ''
  return d.toLocaleTimeString(locale, { hour: 'numeric', minute: '2-digit' })
}
export function longDayOf(date, locale = 'it-IT') {
  const d = new Date(date)
  if (Number.isNaN(d.getTime())) return ''
  const s = d.toLocaleDateString(locale, { weekday: 'long', day: 'numeric', month: 'long' })
  return s.charAt(0).toUpperCase() + s.slice(1)
}

// L'ora e il giorno dei campi «Giorno» e «Ora» (datetime-local) in una sola stringa, e viceversa.
export function joinDateTime(day, time) { return day ? `${day}T${time || '00:00'}` : '' }
export function splitDateTime(value) {
  const m = /^(\d{4}-\d{2}-\d{2})(?:T(\d{2}:\d{2}))?/.exec(String(value || ''))
  return { day: m?.[1] || '', time: m?.[2] || '' }
}

// Persone che vengono: quanti «Vengo» e quanti ospiti in più.
export function goingTotals(attendees = []) {
  const going = attendees.filter(a => a.status === 'going')
  return { going: going.length, guests: going.reduce((s, a) => s + (Number(a.guests) || 0), 0) }
}

// Messaggio con l'ora e, se l'ho scritto io e l'hanno letto, «letto».
export function bubbleMeta({ time, mine, read }) { return { time, read: !!(mine && read) } }
