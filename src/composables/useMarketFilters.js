import { ref } from 'vue'
import { EMPTY_FILTERS } from '../utils/marketFlow.js'

// Le scelte del mercatino (cosa cerchi, nuovo o usato, zona, prezzo, come le vedi) restano mentre si passa da una
// pagina all'altra del mercatino (G1 → G10 → G1): la pagina si rimonta, loro no.
const filters = ref(EMPTY_FILTERS())
const ebayFilters = ref({ search: '', category: '', condition: '', priceMin: '', priceMax: '' })
const shopSearch = ref('')

export function useMarketFilters() { return { filters, ebayFilters, shopSearch } }
