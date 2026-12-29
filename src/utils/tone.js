// Colore di intestazione di ogni parte dell'app (--b-casa, --b-pesca, ...), dal percorso della pagina.
export function toneOf(path = '') {
  if (path === '/' || path.startsWith('/meteo') || path === '/posti' || path === '/dove-ho-pescato') return 'casa'
  if (path === '/new') return 'pesca'
  if (path.startsWith('/session') || path.startsWith('/sessions')) return 'gior'
  if (path.startsWith('/stats') || path.startsWith('/species') || path.startsWith('/classifica') || path.startsWith('/utenti')) return 'pesci'
  if (/^\/(feed|board|chat|groups|friends|users|post|story|stories)/.test(path)) return 'amici'
  if (path.startsWith('/market')) return 'merc'
  if (path.startsWith('/gare')) return 'gare'
  return 'io'
}
