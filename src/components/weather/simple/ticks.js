// Scritte sotto il grafico: «Ora» all'inizio, poi ogni 6 ore (0 si scrive 24). `rows` hanno `time` ISO locale.
export function hourTicks(rows, nowLabel = '') {
  const out = []
  rows.forEach((r, i) => {
    const m = typeof r.time === 'string' && r.time.match(/T(\d{2})/)
    if (!m) return
    const h = Number(m[1])
    if (i === 0) out.push({ i, text: nowLabel || String(h) })
    else if (h % 6 === 0 && i < rows.length - 1 - 1) out.push({ i, text: String(h === 0 ? 24 : h) })
  })
  const last = rows.length - 1, m = typeof rows[last]?.time === 'string' && rows[last].time.match(/T(\d{2})/)
  if (m && last > 0 && !out.some(o => o.i === last)) out.push({ i: last, text: String(Number(m[1]) === 0 ? 24 : Number(m[1])) })
  return out
}
