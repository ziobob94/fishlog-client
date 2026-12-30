// I pesci disegnati della versione semplice: otto specie comuni, il resto usa il pesce generico.
import spigola from '../assets/fish/pesce-spigola.svg'
import orata from '../assets/fish/pesce-orata.svg'
import sarago from '../assets/fish/pesce-sarago.svg'
import mormora from '../assets/fish/pesce-mormora.svg'
import triglia from '../assets/fish/pesce-triglia.svg'
import sgombro from '../assets/fish/pesce-sgombro.svg'
import occhiata from '../assets/fish/pesce-occhiata.svg'
import cefalo from '../assets/fish/pesce-cefalo.svg'

const ART = { spigola, orata, sarago, mormora, triglia, sgombro, occhiata, cefalo }
// Altri nomi con cui la stessa specie è conosciuta in Italia
const ALIAS = { branzino: 'spigola', ragno: 'spigola', lupo: 'spigola', cefali: 'cefalo', muggine: 'cefalo', calamaro: null }
export const COMMON_FISH = ['spigola', 'orata', 'sarago', 'mormora', 'triglia']

export function fishArtKey(name) {
  const n = String(name || '').trim().toLowerCase()
  if (!n) return null
  const first = n.split(/[\s,(]+/)[0]
  const key = Object.hasOwn(ALIAS, first) ? ALIAS[first] : first
  if (key && ART[key]) return key
  for (const k of Object.keys(ART)) if (n.includes(k)) return k
  return null
}
export const fishArtUrl = name => { const k = fishArtKey(name); return k ? ART[k] : null }
export const fishArtOf = key => ART[key] || null
