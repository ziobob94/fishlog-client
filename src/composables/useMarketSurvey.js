import { ref } from 'vue'

// «Cosa ti interessa?» (G17) si apre da solo la prima volta (finestra a tutto schermo in App.vue) e si riapre
// a mano da «Dimmi cosa ti interessa» nella pagina di eBay (G13).
const forced = ref(false)
export function useMarketSurvey() {
  return { forced, show: () => { forced.value = true }, hide: () => { forced.value = false } }
}
