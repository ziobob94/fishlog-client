import { reactive } from 'vue'

// Quello che stai scrivendo per registrare il negozio (G9). «Come vuoi vendere» e «Registra il negozio» sono la stessa
// rotta con ?passo=negozio: la pagina si rimonta, quello che hai scritto no.
let reg = null
export function useSellerReg(s0 = {}) {
  if (!reg) {
    reg = reactive({
      form: {
        sellerType: s0.enabled ? (s0.sellerType || 'privato') : 'privato', legalName: s0.legalName || '', vatNumber: s0.vatNumber || '',
        city: s0.city || '', phone: s0.phone || ''
      },
      confirmed: false,
      docFile: null
    })
  }
  return reg
}
export function dropSellerReg() { reg = null }
