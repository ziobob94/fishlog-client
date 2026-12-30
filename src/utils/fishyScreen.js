// Fishy a schermo intero (C1–C11): in che stato è la schermata, deciso solo da ciò che Fishy sa.
export const PHASES = ['ascolto', 'pensa', 'fatto', 'non_capito', 'scrivo', 'senza_internet', 'quale', 'dove', 'annuncio', 'stanco', 'annullato']

// info: { busy, listening, typing, noMic, issue, queued, rows: [{state}], notices: [{reason}], listings: [{state}] }
export function fishyPhase(info = {}) {
  const { busy, listening, typing, noMic, issue, queued } = info
  const rows = info.rows || [], notices = info.notices || [], listings = info.listings || []
  if (busy) return 'pensa'
  if (listening) return 'ascolto'
  if (listings.length) return 'annuncio'
  const n = notices[0]
  if (n) {
    if (n.reason === 'place_missing') return 'dove'
    if (n.reason === 'not_understood') return 'non_capito'
    return 'quale'
  }
  if (issue === 'rate_limit' || issue === 'ai_down') return 'stanco'
  if (issue === 'offline' || (queued && !rows.length && issue !== 'mic_denied' && issue !== 'speech_error' && issue !== 'error')) return 'senza_internet'
  if (rows.length) return rows.some(r => r.state === 'done' || r.state === 'failed') ? 'fatto' : 'annullato'
  if (issue === 'error') return 'non_capito'
  if (typing || noMic) return 'scrivo'
  return 'ascolto'
}

// «2 cose scritte» / «1 cosa scritta»
export const doneCount = rows => rows.filter(r => r.state === 'done').length

// Titolo e riga sotto il titolo di ogni stato, come chiavi di traduzione
export const PHASE_KEYS = Object.fromEntries(PHASES.map(p => [p, { title: `fishyScreen.${p}.title`, sub: `fishyScreen.${p}.sub` }]))

// Espressione di Fishy per stato (nomi del disegno)
export const PHASE_FACE = { ascolto: 'ascolta', pensa: 'pensa', fatto: 'contento', non_capito: 'perplesso', scrivo: 'riposo', senza_internet: 'offline', quale: 'perplesso', dove: 'perplesso', annuncio: 'contento', stanco: 'limite', annullato: 'riposo' }

// Che pulsante fa partire l'ascolto: a voce da sola, mai senza microfono
export const canListen = ({ supported, issue }) => !!supported && issue !== 'mic_denied'
