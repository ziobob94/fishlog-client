import { defineStore } from 'pinia'

const STORAGE_KEY = 'fishlog_theme'
const BIG_KEY = 'fishlog_bigtext'

function applyBigText(on) {
  document.documentElement.classList.toggle('big-text', !!on)
}

function systemPreference() {
  return window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark'
}

function applyTheme(mode) {
  document.documentElement.setAttribute('data-theme', mode)
}

export const useThemeStore = defineStore('theme', {
  state: () => ({
    mode: localStorage.getItem(STORAGE_KEY) || systemPreference(),
    bigText: localStorage.getItem(BIG_KEY) === '1'
  }),
  actions: {
    init() {
      applyTheme(this.mode)
      applyBigText(this.bigText)
    },
    setBigText(on) {
      this.bigText = !!on
      try { localStorage.setItem(BIG_KEY, on ? '1' : '0') } catch { /* modalità privata */ }
      applyBigText(this.bigText)
    },
    setMode(mode) {
      if (mode !== 'light' && mode !== 'dark') return
      this.mode = mode
      localStorage.setItem(STORAGE_KEY, mode)
      applyTheme(mode)
    }
  }
})
