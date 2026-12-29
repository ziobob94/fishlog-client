import axios from 'axios'

const api = axios.create({
  baseURL: `${import.meta.env.VITE_API_BASE_URL || 'http://localhost:3001'}/api`,
  timeout: 30000
})

// Inietta token se presente al momento della creazione
const stored = localStorage.getItem('fl_token')
if (stored) api.defaults.headers.common['Authorization'] = `Bearer ${stored}`

// Endpoint in cui un 401 significa "credenziali/password errata" e non
// "sessione scaduta": l'errore va mostrato dal form, senza disconnettere.
const CREDENTIAL_CHECKS = ['/auth/login', '/auth/register', '/auth/reset-password', '/auth/forgot-password', '/auth/me/password', '/auth/me/email', '/auth/me']
const isCredentialCheck = (cfg) =>
  (cfg?.url || '').split('?')[0] && CREDENTIAL_CHECKS.includes((cfg.url || '').split('?')[0]) &&
  !(cfg.url === '/auth/me' && (cfg.method || 'get').toLowerCase() === 'get')

// 429 (troppe richieste): per le letture si riprova da soli, con attesa crescente
// (e rispettando Retry-After), invece di mostrare subito un errore o una pagina vuota.
const MAX_429_RETRIES = 3
const sleep = (ms) => new Promise(r => setTimeout(r, ms))

// 401 → sessione scaduta: redirect login
api.interceptors.response.use(
  r => r,
  async err => {
    const cfg = err.config
    if (err.response?.status === 429 && cfg && (cfg.method || 'get').toLowerCase() === 'get') {
      cfg.__retry429 = (cfg.__retry429 || 0) + 1
      if (cfg.__retry429 <= MAX_429_RETRIES) {
        const ra = Number(err.response.headers?.['retry-after'])
        const wait = (Number.isFinite(ra) && ra > 0 ? Math.min(ra, 10) * 1000 : 800 * 2 ** (cfg.__retry429 - 1)) + Math.random() * 400
        await sleep(wait)
        return api(cfg)
      }
    }
    if (err.response?.status === 401 && !isCredentialCheck(err.config)) {
      localStorage.removeItem('fl_token')
      localStorage.removeItem('fl_user')
      window.location.href = '/login'
    }
    return Promise.reject(err)
  }
)

export default api