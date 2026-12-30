import { reactive, shallowRef, watch, effectScope } from 'vue'
import { saveListingDraft, loadListingDraft, clearListingDraft } from '../utils/marketFlow.js'

// Quello che stai scrivendo per un annuncio (G5–G7). I tre passi sono la stessa rotta con ?passo=: la pagina si rimonta
// a ogni passo, ma la bozza no. Per un annuncio nuovo il testo resta anche sul telefono (si ritrova dopo aver chiuso l'app).
const drafts = new Map()

export function emptyForm(initial = {}, categories = []) {
  return {
    title: initial.title || '',
    description: initial.description || '',
    category: initial.category || categories[0] || 'altro',
    condition: initial.condition || 'usato',
    price: initial.price ?? null,
    location: { name: initial.location?.name || '', coords: { lat: initial.location?.coords?.lat ?? null, lng: initial.location?.coords?.lng ?? null } },
    visibility: initial.visibility || 'all',
    allowedGroups: (initial.allowedGroups || []).map(g => g._id || g)
  }
}

// key: 'new' oppure l'id dell'annuncio che si modifica.
export function useListingDraft(key, { initial = {}, categories = [], persist = false } = {}) {
  let d = drafts.get(key)
  if (!d) {
    const saved = persist ? loadListingDraft(window.localStorage) : null
    const form = reactive(emptyForm(saved ? { ...initial, ...saved } : initial, categories))
    d = { form, files: shallowRef([]), previews: shallowRef([]), snapshot: JSON.stringify(emptyForm(initial, categories)), persist }
    // Fuori dalla pagina: i passi rimontano la pagina, il salvataggio sul telefono no.
    if (persist) effectScope(true).run(() => watch(form, f => saveListingDraft(window.localStorage, f), { deep: true }))
    drafts.set(key, d)
  }
  return d
}

export function addFiles(d, list) {
  d.files.value = [...d.files.value, ...list]
  d.previews.value = [...d.previews.value, ...list.map(f => URL.createObjectURL(f))]
}
export function removeFile(d, i) {
  URL.revokeObjectURL(d.previews.value[i])
  d.files.value = d.files.value.filter((_, k) => k !== i)
  d.previews.value = d.previews.value.filter((_, k) => k !== i)
}
export function isDirty(d) { return JSON.stringify(emptyForm(d.form)) !== d.snapshot || d.files.value.length > 0 }

// Si butta la bozza: dopo aver pubblicato o salvato, o uscendo da una modifica.
export function dropListingDraft(key) {
  const d = drafts.get(key)
  if (!d) return
  d.previews.value.forEach(u => URL.revokeObjectURL(u))
  drafts.delete(key)
  if (key === 'new') clearListingDraft(window.localStorage)
}
// Applica la bozza di Fishy (o altro) sul modulo.
export function applyToForm(d, src = {}) {
  const f = emptyForm({ ...d.form, ...src })
  Object.assign(d.form, f)
}
