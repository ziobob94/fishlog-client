import { watch, onBeforeUnmount } from 'vue'

// UNA SOLA REGOLA per nascondere la barra in basso (versione semplice):
//  1. una pagina senza barra per sua natura (moduli, passi): `meta.hideBottomNav` nel router (App.vue non la mostra);
//  2. una barra fissa con un'azione (`.fs-bar`: «Salva», «Pubblica», «Manda»…) nasconde la barra comune da sola:
//     lo dice il CSS in main.css (`html:has(.fs-bar) .bottom-nav`), senza che la pagina faccia niente;
//  3. uno stato che cambia a pagina aperta (filtri aperti, scelta del mese…) usa useNoBottomNav(() => condizione).
// Il conteggio evita che due pagine in uscita e in entrata si cancellino la classe a vicenda.
let count = 0
function apply() { document.documentElement.classList.toggle('no-bottom-nav', count > 0) }

export function useNoBottomNav(isOn) {
  let on = false
  watch(isOn, v => {
    v = !!v
    if (v === on) return
    on = v; count += v ? 1 : -1; apply()
  }, { immediate: true })
  onBeforeUnmount(() => { if (on) { on = false; count -= 1; apply() } })
}
