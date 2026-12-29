import { ref } from 'vue'

// Foglio «Crea» (CreateSheet): non si apre più dal bottone centrale «Pesca».
// Resta raggiungibile dal menu («Racconta e crea») finché racconto, storia, evento, annuncio, chat e gruppi
// non hanno il loro posto nelle pagine Amici e Mercatino: poi si può togliere.
const open = ref(false)
export function useCreateSheet() {
  return { open, show: () => { open.value = true }, hide: () => { open.value = false } }
}
