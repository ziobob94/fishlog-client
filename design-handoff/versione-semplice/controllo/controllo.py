"""Fotografa l'app vera con dati finti e la mette accanto ai disegni.

  pip install playwright pillow && playwright install chromium
  npm run build && npx vite preview --port 4601 --strictPort &
  python3 controllo.py --porta 4601 --uscita /tmp/fase1
  python3 controllo.py --porta 4601 --uscita /tmp/fase1 --modi light,dark,light+large,light+xlarge --pagine casa,amici

Per ogni pagina: foto a 390 px, foto accanto al disegno (coppia-*.png) e rapporto.json con
bottoni coperti da altro, bottoni e titoli tagliati, parole doppie, testi sotto 15 px, bottoni sotto 48 px, icone senza parola, contrasto sotto 4,5, scorrimento di lato, errori JS.
Il server non serve: le chiamate /api rispondono con dati_finti.py. Aggiungere lì le risposte che mancano.
Falsi allarmi noti: scritte sopra un indicatore che scorre (es. «Cerca un luogo») e la chiave Google Maps assente.
"""
import argparse, json, os, sys
sys.dont_write_bytecode = True
from urllib.parse import urlparse
from PIL import Image
from playwright.sync_api import sync_playwright
import dati_finti
from dati_finti import reply, me, ADESSO

QUI = os.path.dirname(os.path.abspath(__file__)); DIS = os.path.join(QUI, '..', 'schermate')
# nome: (percorso, giornata in corso, disegno)
PAGINE = {
 'casa': ('/', 0, 'A1-Casa'), 'casa-in-corso': ('/', 1, 'A2-Casa-mentre-peschi'), 'meteo': ('/meteo', 0, 'A3-Che-tempo-fa'),
 'meteo-giorno': ('/meteo/giorno/2026-12-30', 0, 'A4-Un-altro-giorno'), 'posti': ('/posti', 0, 'A5-I-miei-posti'), 'meteo-cerca': ('/meteo/posto', 0, 'A6-Quale-posto'), 'meteo-mare': ('/meteo/mare', 0, 'A7-Il-mare'), 'meteo-vento': ('/meteo/vento', 0, 'A8-Il-vento'),
 'meteo-numeri': ('/meteo/numeri', 0, 'A9-Altri-numeri'), 'meteo-giorni': ('/meteo/giorni', 0, 'A10-Prossimi-giorni'), 'meteo-ore': ('/meteo/ore', 0, 'A11-Ora-per-ora'), 'meteo-pesci': ('/meteo/pesci', 0, 'A12-I-pesci-oggi'), 'dove': ('/dove-ho-pescato', 0, 'E6-Dove-ho-pescato'),
 'posti-ordine': ('/posti/ordine', 0, 'A13-Metti-in-ordine'), 'meteo-storia': ('/meteo/storia', 0, 'A14-La-storia-dei-venti'),
 'nuova': ('/new', 0, 'B1-Dove-peschi'), 'in-corso': ('/session/s9/edit', 1, 'B3-Giornata-in-corso'), 'cattura': ('/session/s9/catch/0?passo=misure', 1, 'B6-Quanto-e-grande'),
 'chiudi': ('/session/s9/close', 1, 'B9-Com-e-andata'), 'giornate': ('/sessions', 0, 'D1-Le-mie-giornate'), 'giornata': ('/session/s1', 0, 'D2-Una-giornata'),
 'in-corso-vuota': ('/session/s9/edit', 2, 'B2-Appena-iniziato'), 'pesce-quale': ('/session/s9/catch/new', 1, 'B4-Che-pesce-hai-preso'), 'pesce-cerca': ('/session/s9/catch/new?passo=cerca', 1, 'B5-Cerca-un-pesce'),
 'pesce-bravo': ('/session/s9/catch/0?passo=foto', 1, 'B7-Bravo'), 'pesce-altro': ('/session/s9/catch/0?passo=altro', 1, 'B8-Altri-particolari'), 'pesce-amo': ('/session/s9/catch/0?passo=amo', 1, 'B11-Amo-piombo-e-filo'),
 'pesce-manca': ('/session/s9/catch/new?passo=manca', 1, 'B13-Manca-un-pesce'),
 'pesce-ora': ('/session/s1/catch/0?passo=ora', 0, 'B12-L-ora-non-torna', {'fl-catch-draft:s1:0': {'species': 'Spigola', 'time': '13:10'}}), 'chiusa': ('/session/s1/close?fatto=1', 0, 'B10-Bella-giornata'), 'giornate': ('/sessions', 0, 'D1-Le-mie-giornate'), 'giornata': ('/session/s1', 0, 'D2-Una-giornata'),
 'fishy-ascolto': ('/meteo', 1, 'C1-Ti-ascolto', None, 'ascolto'), 'fishy-pensa': ('/meteo', 1, 'C2-Ci-penso', None, 'pensa'), 'fishy-fatto': ('/meteo', 1, 'C3-Fatto', None, 'fatto'), 'fishy-capito': ('/meteo', 1, 'C4-Non-ho-capito', None, 'non_capito'),
 'fishy-scrivo': ('/meteo', 1, 'C5-Scrivimi-qui', None, 'scrivo'), 'fishy-rete': ('/meteo', 1, 'C6-Senza-internet', None, 'senza_internet'), 'fishy-quale': ('/meteo', 1, 'C7-Quale-dici', None, 'quale'), 'fishy-dove': ('/meteo', 1, 'C8-Dove-peschi', None, 'dove'),
 'fishy-annuncio': ('/meteo', 1, 'C9-Annuncio-pronto', None, 'annuncio'), 'fishy-stanco': ('/meteo', 1, 'C10-Sono-stanco', None, 'stanco'), 'fishy-annullato': ('/meteo', 1, 'C11-Annullato', None, 'annullato'),
 'numeri': ('/stats', 0, 'E2-I-miei-numeri'), 'specie': ('/species', 0, 'E3-Pesci-del-mare'), 'classifica': ('/classifica', 0, 'E5-Classifica'),
 'amici': ('/feed', 0, 'F1-Amici'), 'racconto': ('/post/p1', 0, 'F4-Le-risposte'), 'messaggi': ('/chat', 0, 'F7-Messaggi'), 'persone': ('/friends', 0, 'F9-I-miei-amici'), 'gruppi': ('/groups', 0, 'F10-Gruppi'),
 'amici-cerca': ('/feed', 0, 'F13-Cerca-i-racconti', None, '', [('tocca', 'Cerca tra i racconti')]),
 'amici-altro': ('/feed', 0, 'F14-Altro-su-un-racconto', None, '', [('tocca', 'Altro')]),
 'racconta': ('/post/new', 0, 'F2-Cosa-vuoi-raccontare'), 'racconto-nuovo': ('/post/new?type=post', 0, 'F3-Il-tuo-racconto'), 'uscita-insieme': ('/post/new?type=event', 0, 'F11-A-pesca-insieme'),
 'evento': ('/post/p2', 0, 'F15-Chi-viene'), 'storia-altra': ('/stories/u2', 0, 'F5-La-storia-di-Giulia'), 'storia-nuova': ('/story/new', 0, 'F6-La-tua-storia'), 'storia-mia': ('/stories/u1', 0, 'F16-La-tua-storia-dopo'),
 'chat-luca': ('/chat/u3', 0, 'F8-Parlo-con-Luca'), 'chat-messaggio': ('/chat/u3', 0, 'F17-Il-tuo-messaggio', None, '', [('tocca', 'Una spigola di 58')]),
 'persona': ('/users/u2', 0, 'F12-Il-profilo-di-Giulia'), 'gruppo': ('/groups', 0, 'F18-Un-gruppo-di-pesca', None, '', [('link', 'Pescatori del molo')]), 'gruppo-nuovo': ('/groups', 0, 'F19-Nuovo-gruppo-di-pesca', None, '', [('link', 'Crea un gruppo di pesca')]),
 'chat-gruppo-nuova': ('/chat/group/new', 0, 'F20-Nuova-chat-di-gruppo'), 'chat-gruppo': ('/chat/group/v5', 0, 'F21-Gestisci-la-chat', None, '', [('tocca', 'Gestisci la chat')]),
 'mercatino': ('/market', 0, 'G1-Mercatino'), 'annuncio': ('/market/l1', 0, 'G2-Un-annuncio'), 'gare': ('/gare', 0, 'H1-Gare'),
 'impostazioni': ('/profile', 0, 'I2-Scritte-e-colori'), 'profilo': ('/board', 0, 'I8-Il-mio-profilo'), 'dati': ('/profile/edit', 0, 'I5-Foto-nome-e-luogo'), 'avvisi': ('/notifications', 0, 'I3-Avvisi'), 'gestione': ('/admin', 0, 'N1-Menu'),
}
a = argparse.ArgumentParser(); a.add_argument('--porta', default='4601'); a.add_argument('--uscita', default='controllo-uscita'); a.add_argument('--modi', default='light,dark'); a.add_argument('--pagine', default=''); a.add_argument('--larghezza', type=int, default=390)
a.add_argument('--font', default=os.environ.get('FONT_LOCALI', ''), help='node_modules/@fontsource-variable, se Google Fonts non si raggiunge')
a.add_argument('--scena', default='', help='burrasca: vento 55, raffiche 75, onde 3 metri')
A = a.parse_args(); os.makedirs(A.uscita, exist_ok=True)
if A.scena: getattr(dati_finti, A.scena)()
nomi = A.pagine.split(',') if A.pagine else list(PAGINE)
CSS = '@font-face{font-family:Fraunces;src:url(https://fonts.gstatic.com/fr.woff2);font-weight:100 900}@font-face{font-family:Nunito;src:url(https://fonts.gstatic.com/nu.woff2);font-weight:200 1000}'
FONT = {'/fr.woff2': 'fraunces/files/fraunces-latin-full-normal.woff2', '/nu.woff2': 'nunito/files/nunito-latin-wght-normal.woff2'}
CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'}

FALSO_SR = "window.SpeechRecognition=class{start(){setTimeout(()=>this.onaudiostart&&this.onaudiostart(),50)}stop(){this.onend&&this.onend()}abort(){}}"
FRASE = {'fatto': 'Ho preso una spigola da due chili e ora uso il gambero', 'annullato': 'Ho preso una spigola da due chili', 'quale': 'Ho preso una branza', 'dove': 'Inizio a pescare', 'non_capito': 'una spi da due', 'annuncio': 'Vendo un mulinello 4000 usato a sessanta euro', 'pensa': 'Ho preso una spigola da due chili', 'senza_internet': 'Ho preso una spigola da due chili', 'stanco': 'Ho preso una spigola da due chili', 'scrivo': 'Ho preso un\'orata di 36 cm'}
def scena_fishy(g, sc):
    # Apre Fishy con un tocco (l'ascolto parte da solo) e porta la schermata allo stato richiesto, scrivendo la frase
    g.locator('button[aria-label^="Parla con Fishy"]:visible').first.click(); g.wait_for_timeout(500)
    if sc == 'ascolto': return
    g.get_by_role('button', name='Preferisco scrivere').click(); g.wait_for_timeout(250)
    g.fill('#fz-typed', FRASE[sc]); g.wait_for_timeout(150)
    if sc == 'scrivo': return
    g.get_by_role('button', name='Manda a Fishy').click(); g.wait_for_timeout(900)
    if sc == 'annullato': g.get_by_role('button', name='Annulla').first.click(); g.wait_for_timeout(500)

ALTEZZA = "Math.max(document.documentElement.scrollHeight, ...[...document.querySelectorAll('*')].filter(e => e.scrollHeight > e.clientHeight + 20 && ['auto', 'scroll'].includes(getComputedStyle(e).overflowY) && e.getBoundingClientRect().height > 200).map(e => Math.round(e.getBoundingClientRect().top + window.scrollY + e.scrollHeight + 90)))"

def azioni(g, lista):
    # Piccole scene con tocchi veri prima della foto: ('tocca', 'testo del bottone'), ('scrivi', 'selettore', 'testo'), ('attendi', ms)
    for a in lista:
        if a[0] == 'tocca': g.get_by_role('button', name=a[1]).first.click()
        elif a[0] == 'link': g.get_by_role('link', name=a[1]).first.click()
        elif a[0] == 'scrivi': g.fill(a[1], a[2])
        g.wait_for_timeout(a[1] if a[0] == 'attendi' else 450)

def coppia(foto, disegno, out):
    if not os.path.exists(disegno): return
    d, f = Image.open(disegno).convert('RGB'), Image.open(foto).convert('RGB')
    h = max(d.height, f.height); c = Image.new('RGB', (d.width + f.width + 24, h), (90, 90, 90)); c.paste(d, (0, 0)); c.paste(f, (d.width + 24, 0)); c.save(out)

rap = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for modo in A.modi.split(','):
        tema, _, testo = modo.partition('+')
        for corso in (0, 1, 2):
            lista = [n for n in nomi if PAGINE[n][1] == corso]
            if not lista: continue
            c = b.new_context(viewport={'width': A.larghezza, 'height': 844}, is_mobile=A.larghezza < 700, has_touch=A.larghezza < 700, locale='it-IT', timezone_id='Europe/Rome', reduced_motion='reduce', service_workers='block')
            ls = {'fl_token': 'x', 'fl_user': json.dumps(me), 'fishlog_theme': tema, 'fishlog_storage_notice_dismissed': '1', 'fishlog_weather_place': json.dumps({'name': 'Senigallia', 'lat': 43.72, 'lng': 13.22, 'mode': 'search'})}
            if testo: ls['fishlog_text_size'] = testo
            c.add_init_script(f'for(const [k,v] of Object.entries({json.dumps(ls)}))localStorage.setItem(k,v)')
            def rete(r):
                u = urlparse(r.request.url); h = u.hostname or ''
                if u.path.startswith('/api'):
                    if r.request.method == 'OPTIONS': return r.fulfill(status=204, headers=CORS)
                    if u.path == '/api/assistant' and dati_finti.SCENA_FISHY == 'senza_internet': return r.abort()
                    if u.path == '/api/assistant' and dati_finti.SCENA_FISHY == 'stanco': return r.fulfill(status=429, content_type='application/json', headers=CORS, body=json.dumps({'code': 'ai_rate_limit', 'retryAfter': 60}))
                    if u.path == '/api/assistant' and dati_finti.SCENA_FISHY == 'pensa': return
                    return r.fulfill(status=200, content_type='application/json', headers=CORS, body=json.dumps(reply(r.request.method, u.path[4:], corso)))
                if h == 'localhost': return r.continue_()
                if 'googleapis' in h and '/css' in u.path: return r.fulfill(status=200, content_type='text/css', body=CSS) if A.font else r.continue_()
                if A.font and u.path in FONT: return r.fulfill(status=200, content_type='font/woff2', headers=CORS, body=open(os.path.join(A.font, FONT[u.path]), 'rb').read())
                return r.continue_() if 'gstatic' in h else r.abort()
            c.route('**/*', rete)
            for n in lista:
                g = c.new_page(); SC = PAGINE[n][4] if len(PAGINE[n]) > 4 else ''; dati_finti.SCENA_FISHY = SC
                if SC: g.add_init_script(FALSO_SR)
                if len(PAGINE[n]) > 3 and PAGINE[n][3]: g.add_init_script('for(const [k,v] of Object.entries(%s))localStorage.setItem(k,JSON.stringify({at:Date.now(),draft:v}))' % json.dumps(PAGINE[n][3]))
                g.clock.set_fixed_time(ADESSO); err = []; g.on('pageerror', lambda e: err.append(str(e)[:200])); g.on('console', lambda m: err.append('console: ' + m.text[:200]) if m.type == 'error' and 'Failed to load resource' not in m.text and 'Google' not in m.text and 'WebSocket' not in m.text else (print('  vue:', m.text[:260]) if os.environ.get('VER') and m.type == 'warning' else None))
                g.goto(f'http://localhost:{A.porta}{PAGINE[n][0]}', wait_until='load'); g.wait_for_timeout(1300)
                if len(PAGINE[n]) > 5:
                    try: azioni(g, PAGINE[n][5])
                    except Exception as e: g.screenshot(path=f'{A.uscita}/errore-{n}.png'); print('AZIONI', n, str(e)[:160])
                if SC:
                    try: scena_fishy(g, SC)
                    except Exception as e: g.screenshot(path=f'{A.uscita}/errore-{n}.png'); print('SCENA', n, str(e)[:160], err[:2])
                x = g.evaluate(open(os.path.join(QUI, 'verifiche.js')).read()); x['errori'] = err; rap[f'{modo}/{n}'] = x
                foto = f'{A.uscita}/{modo}-{n}.png'; g.screenshot(path=foto)
                g.set_viewport_size({'width': A.larghezza, 'height': max(844, g.evaluate(ALTEZZA))}); g.wait_for_timeout(250); g.screenshot(path=foto.replace('.png', '-intera.png'))
                if SC: g.evaluate("localStorage.clear(); indexedDB.databases().then(ds => ds.forEach(d => indexedDB.deleteDatabase(d.name)))"); g.wait_for_timeout(200)   # la frase in coda di una scena non passa alla successiva
                g.close()
                coppia(foto.replace('.png', '-intera.png'), f'{DIS}/{PAGINE[n][2]}.png', f'{A.uscita}/coppia-{modo}-{n}.png')
            c.close()
    b.close()
json.dump(rap, open(f'{A.uscita}/rapporto.json', 'w'), ensure_ascii=False, indent=1)
for k, x in rap.items(): print(k, '| COPERTI', x['coperti'][:4], '| TAGLIATI', x['tagliati'][:4], '| SPEZZATI', x['spezzati'][:4], '| parola doppia', x['doppi'][:3], '| di lato', x['ov'], '| sotto 15 px', len(x['small']), '| sotto 48 px', len(x['tap']), '| icone mute', len(x['icon']), '| contrasto', x['con'][:3], '| errori', x['errori'][:1])
