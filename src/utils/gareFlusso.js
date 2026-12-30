// Pezzi di logica delle pagine Gare (H1–H15), senza grafica, così si provano da soli.

/** Il passo da fare adesso nel «passo per passo» (H2): 1 = persone, 2 = sorteggio, 3 = pesatura, 4 = classifica. Il passo 0 (dati) è sempre fatto. */
export function passoCorrente({ persone = 0, sorteggiata = false, tuttiPesati = false } = {}) {
  if (!persone) return 1
  if (!sorteggiata) return 2
  if (!tuttiPesati) return 3
  return 4
}

/** Una gara è «finita» se il suo giorno è già passato (H1). `oggi` e `data` sono aaaa-mm-gg. */
export const gareFinita = (data, oggi) => String(data).slice(0, 10) < String(oggi).slice(0, 10)

/** Persone raggruppate per società e squadra (H3); chi non ha squadra (`*`) sta in fondo, in «Da soli». */
export function raggruppaPerSquadra(concorrenti, filtro = '', etichette = {}) {
  const q = String(filtro).trim().toLowerCase()
  const daSoli = etichette.daSoli || 'Da soli'
  const squadra = etichette.squadra || ((societa, sq) => `${societa}, squadra ${sq}`)
  const m = new Map()
  for (const c of concorrenti) {
    if (q && !`${c.cognome} ${c.nome} ${c.societa}`.toLowerCase().includes(q)) continue
    const solo = c.squadra === '*'
    const chiave = solo ? '*' : `${c.societa}|${c.squadra}`
    if (!m.has(chiave)) m.set(chiave, { chiave, ordine: solo ? 'zzz' : chiave, titolo: solo ? daSoli : squadra(c.societa || '–', c.squadra), righe: [] })
    m.get(chiave).righe.push(c)
  }
  return [...m.values()].sort((a, b) => a.ordine.localeCompare(b.ordine))
}

const daPesare = (r) => r.stato === 'presente' && !r.pesato

/** Il primo presente senza pesata, in ordine di numero di gara (il «prossimo» di H12). */
export const prossimoInElenco = (righe) => righe.find(daPesare)?.id || null

/** Dopo aver salvato la persona `id`: la prossima da pesare nel settore, ripartendo dall'inizio se in fondo non c'è nessuno. Null se sono tutte pesate. */
export function prossimoDopo(righe, id) {
  const i = righe.findIndex((r) => r.id === id)
  return [...righe.slice(i + 1), ...righe.slice(0, Math.max(i, 0))].find(daPesare)?.id || null
}

/** «Torna alla persona prima» (H5): la persona presente che viene subito prima nel settore. Null alla prima. */
export function precedenteDi(righe, id) {
  const i = righe.findIndex((r) => r.id === id)
  return righe.slice(0, Math.max(i, 0)).reverse().find((r) => r.stato === 'presente')?.id || null
}

/** Colore del cerchio con l'iniziale: sempre lo stesso per lo stesso nome (0–5). */
export const tonoAvatar = (nome = '') => [...String(nome)].reduce((s, c) => s + c.charCodeAt(0), 0) % 6
