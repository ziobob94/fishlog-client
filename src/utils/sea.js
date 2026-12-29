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

// Frase dell'avviso «Meglio restare a terra» con i motivi, oppure '' se non serve. `t` è la funzione di traduzione.
export function stayText(t, vals) {
  const s = stayAshore(vals)
  if (!s.stay) return ''
  const why = s.reasons.map(r => {
    if (r === 'wind') return t('sea.why.wind', { word: t(`sea.wind.${s.wind}`), n: Math.round(vals.windSpeed) })
    if (r === 'gust') return t('sea.why.gust', { n: Math.round(vals.windGust) })
    return t('sea.why.sea', { sea: t(`sea.state.${s.sea}`).toLowerCase() })
  })
  return t('sea.stayText', { why: why.join(', ') })
}
