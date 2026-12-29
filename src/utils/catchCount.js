// Numero di catture di un'uscita: se l'elenco è presente fa fede quello (è ciò che
// vede la Home), altrimenti il contatore salvato. Evita "0 catture" vs "1 cattura".
export function catchCountOf(session) {
  if (!session) return null
  if (Array.isArray(session.catches)) return session.catches.length
  return session.totalCatches ?? null
}
