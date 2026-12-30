// Una sola scala per le parole di mare e di vento, usata in tutta l'app (Casa, meteo, modulo della giornata, avviso di sicurezza).
// Il numero resta sempre accanto alla parola. Se il dato manca si dice che manca: mai «Piatto» per un dato assente.

// Altezza dell'onda in metri → stato del mare (le stesse soglie del modulo della giornata).
export function waveHeightToSeaState(h) {
  if (h == null || h === '' || Number.isNaN(Number(h))) return ''
  const m = Number(h)
  if (m <= 0.1) return 'piatto'
  if (m <= 0.5) return 'poco_mosso'
  if (m <= 1.25) return 'mosso'
  if (m <= 2.5) return 'molto_mosso'
  return 'agitato'
}

// Velocità media del vento in km/h → parola (gradi Beaufort 0-2, 3-4, 5-6, 7 e oltre).
export function windState(kmh) {
  if (kmh == null || kmh === '' || Number.isNaN(Number(kmh))) return ''
  const v = Number(kmh)
  if (v < 12) return 'leggero'
  if (v < 29) return 'medio'
  if (v < 50) return 'molto'
  return 'forte'
}

export const STAY_WIND_KMH = 29   // vento medio da qui
export const STAY_GUST_KMH = 50   // raffiche da qui

// «Meglio restare a terra»: vento da 29 km/h, raffiche da 50 km/h, oppure mare molto mosso o agitato.
// Restituisce i motivi; se un dato manca non lo conta come buono: lo elenca in `missing`.
export function stayAshore({ windSpeed, windGust, waveHeight } = {}) {
  const num = v => (v == null || v === '' || Number.isNaN(Number(v)) ? null : Number(v))
  const w = num(windSpeed), g = num(windGust), h = num(waveHeight)
  const reasons = [], missing = []
  if (w == null) missing.push('wind'); else if (w >= STAY_WIND_KMH) reasons.push('wind')
  if (g == null) missing.push('gust'); else if (g >= STAY_GUST_KMH) reasons.push('gust')
  const sea = waveHeightToSeaState(h)
  if (!sea) missing.push('sea'); else if (sea === 'molto_mosso' || sea === 'agitato') reasons.push('sea')
  return { stay: reasons.length > 0, reasons, missing, sea, wind: windState(w) }
}

// Altezza dell'onda a parole: sotto il metro in centimetri («30 cm»), da un metro in su in metri («1 metro», «1,2 metri», «3 metri»).
export function waveDistance(m) {
  if (m == null || m === '' || Number.isNaN(Number(m))) return ''
  const v = Number(m)
  if (v < 0.995) return `${Math.round(v * 100)} cm`
  const r = Math.round(v * 10) / 10
  return r === 1 ? '1 metro' : `${String(r).replace('.', ',')} metri`
}

const cap = s => (s ? s.charAt(0).toUpperCase() + s.slice(1) : s)

// Frase dell'avviso «Meglio restare a terra» con i motivi, oppure '' se non serve. `t` è la funzione di traduzione.
// I motivi stanno in minuscolo: la maiuscola è solo all'inizio della frase.
export function stayText(t, vals) {
  const s = stayAshore(vals)
  if (!s.stay) return ''
  const why = s.reasons.map(r => {
    if (r === 'wind') return t('sea.why.wind', { word: t(`sea.wind.${s.wind}`).toLowerCase(), n: Math.round(vals.windSpeed) })
    if (r === 'gust') return t('sea.why.gust', { n: Math.round(vals.windGust) })
    return t('sea.why.sea', { sea: t(`sea.state.${s.sea}`).toLowerCase() })
  })
  return cap(t('sea.stayText', { why: why.join(', ') }))
}

// Cosa dice Fishy in Casa quando conviene restare a terra: null se non c'è motivo (allora invita a pescare).
// Prima il mare, poi il vento medio, poi le raffiche. {key, sea|wind} → frase in `home.fishyStay.<key>`.
export function fishyStay(vals) {
  const s = stayAshore(vals)
  if (!s.stay) return null
  if (s.reasons.includes('sea')) return { key: 'sea', sea: s.sea }
  if (s.reasons.includes('wind')) return { key: 'wind', wind: s.wind }
  return { key: 'gust' }
}

// Onda in poche lettere per le liste: «30 cm», «1,2 m».
export function waveShort(m) {
  if (m == null || m === '' || Number.isNaN(Number(m))) return ''
  const v = Number(m)
  if (v < 0.995) return `${Math.round(v * 100)} cm`
  return `${String(Math.round(v * 10) / 10).replace('.', ',')} m`
}
// Per confrontare gli stati del mare: piatto < poco mosso < mosso < molto mosso < agitato.
export const SEA_ORDER = ['piatto', 'poco_mosso', 'mosso', 'molto_mosso', 'agitato']

// Cosa si sa del mare nel posto: 'unknown' (meteo assente o altezza onde mancante), 'land' (lago, fiume, entroterra: il mare non c'è), 'sea'.
export function homeSeaKind(data) {
  if (!data) return 'unknown'
  if (!data.marine?.available) return 'land'
  return data.marine.waveHeight == null || Number.isNaN(Number(data.marine.waveHeight)) ? 'unknown' : 'sea'
}
// Le schede di «I miei posti»: se il meteo non risponde si dice, non si carica per sempre.
export const placesCardsDown = status => status === 'error' || status === 'offline'
