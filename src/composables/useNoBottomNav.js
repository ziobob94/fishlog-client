import { watch, onBeforeUnmount } from 'vue'

// La classe su <html> che nasconde la barra di navigazione in basso (vedi main.css).
export function setNoBottomNav(on) {
  document.documentElement.classList.toggle('no-bottom-nav', !!on)
}

// Le pagine con una barra fissa in basso (Pubblica, Manda, Mostra…) nascondono la barra di navigazione,
// così non si sovrappongono. Usa la classe che già esiste su <html>, senza toccare layout e router.
export function useNoBottomNav(isOn) {
  watch(isOn, setNoBottomNav, { immediate: true })
  onBeforeUnmount(() => setNoBottomNav(false))
}
