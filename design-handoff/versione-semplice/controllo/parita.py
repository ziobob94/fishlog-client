"""«Niente si perde»: confronta bottoni, link e campi di ogni pagina fra il master e il branch.

  master:  npm run build && npx vite preview --port 4602 --strictPort   (in un secondo worktree)
  branch:  npm run build && npx vite preview --port 4601 --strictPort
  python3 parita.py --prima 4602 --dopo 4601

Stampa ciò che c'era e non si trova più con lo stesso nome, e ciò che è nuovo. Ogni voce di «NON TROVATO» va spiegata:
ha cambiato nome, è stata spostata in un'altra pagina (dire quale) oppure è una perdita da correggere.
Le voci in RINOMI sono cambi di nome già approvati.
"""
import pickle
import argparse, json, os, re, sys
sys.dont_write_bytecode = True
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
from dati_finti import reply, me, ADESSO
from spiegazioni import SPIEGAZIONI, FALLBACK, TOPBAR, DATI
IT = {}
def _w(o, k=''):
    if isinstance(o, dict):
        for a, v in o.items(): _w(v, k + a + '.')
    elif isinstance(o, str): IT.setdefault(re.sub(r'\{[^}]*\}', '#', o).lower().strip(), k[:-1])
_w(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../src/i18n/locales/it.json'))))
RINOMI = {'home': 'casa', 'uscite': 'giornate', 'social': 'amici', 'market': 'mercatino', '← indietro': 'indietro', 'condividi uscita': 'condividi', 'chiaro': 'sole', 'scuro': 'sera', 'più grande': 'grandi', 'submit': 'crea nuovo', 'crea nuovo': 'pesca', 'fishlog': 'casa'}
PAGINE = ['/', '/meteo', '/meteo/giorno/2026-12-30', '/new', '/sessions', '/session/s1', '/session/s9/edit', '/session/s9/catch/0', '/session/s9/catch/new', '/session/s9/close', '/session/s1/edit', '/stats', '/species', '/species/Spigola', '/classifica', '/feed', '/post/p1', '/post/new', '/story/new', '/chat', '/chat/u2', '/friends', '/groups', '/market', '/market/l1', '/market/l5', '/market/mine', '/market/sell', '/market/shop/u10', '/market/new', '/profile', '/board', '/profile/edit', '/notifications', '/gare', '/admin', '/users/u2', '/utenti/u1/catture', '/seller']
# pagine che nella versione semplice si dividono in più pagine: si confronta la vecchia con la somma delle nuove
GRUPPI = {'/profile': ['/profile', '/profile?section=aspetto', '/profile?section=notifications', '/profile?section=privacy', '/profile?section=accesso', '/profile?section=dati', '/profile?section=telefono', '/profile?section=tutto', '/profile?section=negozio', '/profile?section=gusti', '/profile/edit', '/notifications'], '/admin': ['/admin', '/admin?parte=persone', '/admin?parte=giornate', '/admin?parte=negozi', '/admin?parte=server', '/admin?parte=leggi', '/admin?parte=legge'], '/market': ['/market', '/market?v=scelte', '/market?v=negozi', '/market?v=vicini', '/market?v=ebay'], '/market/new': ['/market/new', '/market/new?passo=prezzo', '/market/new?passo=riepilogo'], '/': ['/', '/meteo', '/meteo/posto', '/posti', '/posti/ordine', '/dove-ho-pescato'], '/meteo': ['/meteo', '/meteo/mare', '/meteo/vento', '/meteo/numeri', '/meteo/ore', '/meteo/giorni', '/meteo/pesci', '/meteo/posto', '/meteo/storia', '/posti/ordine'],
 '/gare': ['/gare'], '/gare/f1/prova': ['/gare/f1', '/gare/f1/prova', '/gare/f1/regole', '/gare/f1/giudici'], '/gare/f2/iscritti': ['/gare/f2/iscritti', '/gare/f2/aggiungi', '/gare/f2/iscritti?c=c2'], '/gare/f1/sorteggio': ['/gare/f1/sorteggio'],
 '/gare/f1/pesatura': ['/gare/f1/pesatura', '/gare/f1/pesatura?c=c12'], '/gare/f1/classifiche': ['/gare/f1/classifiche'], '/gare/f1/stampa': ['/gare/f1/stampa', '/gare/f1/link'], '/gare/p/trofeo-inverno': ['/gare/p/trofeo-inverno']}
JS = r"""()=>{const o=new Set();for(const e of document.querySelectorAll('a,button,input,select,textarea,[role=button],[role=tab],[role=switch],summary')){const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(r.width<2||r.height<2||s.visibility==='hidden'||s.display==='none'||r.right<=0)continue;const n=(e.getAttribute('aria-label')||e.innerText||e.placeholder||e.name||e.type||e.tagName).trim().replace(/\s+/g,' ').replace(/\d+([.,:]\d+)*/g,'#').slice(0,60);o.add(n)}return [...o]}"""
CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'}
a = argparse.ArgumentParser(); a.add_argument('--prima', default='4602'); a.add_argument('--dopo', default='4601'); a.add_argument('--pagine', default=''); A = a.parse_args()
pagine = A.pagine.split(',') if A.pagine else PAGINE; R = {}
CACHE = os.environ.get('PARITA_CACHE', '')
if CACHE and os.path.exists(CACHE): R = pickle.load(open(CACHE, 'rb'))
else:
  with sync_playwright() as p:
      b = p.chromium.launch(executable_path=os.environ['CHROMIUM'], args=['--no-sandbox']) if os.environ.get('CHROMIUM') else p.chromium.launch()
      for porta in (A.prima, A.dopo):
          for w, h, tel in ((390, 844, True), (1280, 860, False)):
              for pa in (pagine if porta == A.prima else list(dict.fromkeys(y for x in pagine for y in GRUPPI.get(x, [x])))):
                  c = b.new_context(viewport={'width': w, 'height': h}, is_mobile=tel, has_touch=tel, locale='it-IT', timezone_id='Europe/Rome', reduced_motion='reduce', service_workers='block')
                  ls = {'fl_token': 'x', 'fl_user': json.dumps(me), 'fishlog_theme': 'light', 'fishlog_storage_notice_dismissed': '1', 'fishlog_weather_place': json.dumps({'name': 'Senigallia', 'lat': 43.72, 'lng': 13.22, 'mode': 'search'})}
                  c.add_init_script(f'for(const [k,v] of Object.entries({json.dumps(ls)}))localStorage.setItem(k,v)')
                  def rete(r, corso=1 if 's9' in pa else 0):
                      u = urlparse(r.request.url)
                      if u.path.startswith('/api'): return r.fulfill(status=200, content_type='application/json', headers=CORS, body='' if r.request.method == 'OPTIONS' else json.dumps(reply('GET', u.path[4:], corso)))
                      return r.continue_() if u.hostname == 'localhost' else r.abort()
                  c.route('**/*', rete); g = c.new_page(); g.clock.set_fixed_time(ADESSO); g.goto(f'http://localhost:{porta}{pa}'); g.wait_for_timeout(1100)
                  R[porta, tel, pa] = {x.lower() for x in g.evaluate(JS)}; vuota = len(g.locator('main').first.inner_text().strip()) < 5
                  if vuota: print('PAGINA VUOTA, mancano dati finti:', porta, pa)
                  c.close()
      b.close()
  if os.environ.get('PARITA_CACHE'): pickle.dump(R, open(os.environ['PARITA_CACHE'], 'wb'))
perse = 0; spostate = {}; restano = {}
ovunque = {}
for (porta, tel, pa), v in R.items():
    if porta == A.dopo:
        for x in v: ovunque.setdefault((tel, x), set()).add(pa)
for tel in (True, False):
    for pa in pagine:
        prima, dopo = R[A.prima, tel, pa], set().union(*(R[A.dopo, tel, y] for y in GRUPPI.get(pa, [pa])))
        via = sorted(x for x in prima if x not in dopo and RINOMI.get(x) not in dopo)
        for x in via:
            if x in SPIEGAZIONI or x in FALLBACK or x in TOPBAR or any(r.search(x) for r in DATI) or x in IT: spostate.setdefault(x, set()).add(pa); continue
            dove = ovunque.get((tel, x)) or ovunque.get((tel, RINOMI.get(x)))
            if dove: spostate.setdefault(x, set()).update(dove); continue
            perse += 1; restano.setdefault(x, set()).add(pa)
for x, pp in sorted(restano.items()): print('NON TROVATO:', repr(x), '| in', sorted(pp)[:4])
print('voci rinominate o spostate (spiegate da spiegazioni.py, da it.json o trovate in un\'altra pagina):', len(spostate))
print('voci non trovate:', len(restano))
