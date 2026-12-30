import { defineStore } from 'pinia'

const STORAGE_KEY = 'fishlog_theme'
const TEXT_KEY = 'fishlog_text_size'

// Colori: Sole (light, predefinito) e Sera (dark). «Da solo» = nessuna scelta salvata: segue il telefono.
function systemPreference() {
  return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'
}

// «Da solo»: nessuna scelta salvata, segue il telefono anche quando cambia.
const hasSavedMode = () => !!localStorage.getItem(STORAGE_KEY)
const THEME_COLOR = { light: '#fff8ef', dark: '#1d1612' }
function applyTheme(mode) {
  document.documentElement.setAttribute('data-theme', mode)
  document.querySelector('meta[name="theme-color"]')?.setAttribute('content', THEME_COLOR[mode] || THEME_COLOR.light)
}

// Scritte: tre misure (17, 20 e 24 px sul testo base). Le righe di sotto leggono il valore salvato.
export const TEXT_SIZES = ['normal', 'large', 'xlarge']
function applyTextSize(size) {
  if (size === 'normal') document.documentElement.removeAttribute('data-text')
  else document.documentElement.setAttribute('data-text', size)
}
function savedTextSize() {
  const v = localStorage.getItem(TEXT_KEY)
  if (TEXT_SIZES.includes(v)) return v
  // Chi aveva acceso «Testo più grande» (fishlog_bigtext) resta su «Grandi»
  return localStorage.getItem('fishlog_bigtext') === '1' ? 'large' : 'normal'
}

export const useThemeStore = defineStore('theme', {
  state: () => ({
    mode: localStorage.getItem(STORAGE_KEY) || systemPreference(),
    auto: !hasSavedMode(),
    textSize: savedTextSize()
  }),
  actions: {
    init() {
      applyTheme(this.mode)
      applyTextSize(this.textSize)
      window.matchMedia?.('(prefers-color-scheme: dark)').addEventListener?.('change', () => {
        if (!this.auto) return
        this.mode = systemPreference()
        applyTheme(this.mode)
      })
    },
    setMode(mode) {
      if (mode !== 'light' && mode !== 'dark') return
      this.mode = mode
      this.auto = false
      localStorage.setItem(STORAGE_KEY, mode)
      applyTheme(mode)
    },
    setAuto() {
      localStorage.removeItem(STORAGE_KEY)
      this.auto = true
      this.mode = systemPreference()
      applyTheme(this.mode)
    },
    setTextSize(size) {
      if (!TEXT_SIZES.includes(size)) return
      this.textSize = size
      localStorage.setItem(TEXT_KEY, size)
      applyTextSize(size)
    }
  }
})
