import i18n from '../i18n/index.js'
import { useToast } from '../components/motion/useToast.js'

// Un gesto veloce (Mi piace, Tieni…) fatto senza internet non deve lasciare un errore non gestito:
// si dice con parole semplici che non è partito, e la schermata resta com'era.
// Ritorna il risultato, oppure undefined se non è riuscito.
export async function senzaErrori(fn) {
  try { return await fn() } catch (e) {
    const toast = useToast()
    toast[e?.response ? 'error' : 'warning'](i18n.global.t(e?.response ? 'common.notDone' : 'common.noNetNotSent'))
    return undefined
  }
}
