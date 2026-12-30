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
 'nuova': ('/new', 0, 'B1-Dove-peschi'), 'in-corso': ('/session/s9/edit', 1, 'B3-Giornata-in-corso'), 'cattura': ('/session/s9/catch/0', 1, 'B6-Quanto-e-grande'),
 'chiudi': ('/session/s9/close', 1, 'B9-Com-e-andata'), 'giornate': ('/sessions', 0, 'D1-Le-mie-giornate'), 'giornata': ('/session/s1', 0, 'D2-Una-giornata'),
 'numeri': ('/stats', 0, 'E2-I-miei-numeri'), 'specie': ('/species', 0, 'E3-Pesci-del-mare'), 'classifica': ('/classifica', 0, 'E5-Classifica'),
 'amici': ('/feed', 0, 'F1-Amici'), 'racconto': ('/post/p1', 0, 'F4-Le-risposte'), 'messaggi': ('/chat', 0, 'F7-Messaggi'), 'persone': ('/friends', 0, 'F9-I-miei-amici'), 'gruppi': ('/groups', 0, 'F10-Gruppi'),
 'mercatino': ('/market', 0, 'G1-Mercatino'), 'annuncio': ('/market/l1', 0, 'G2-Un-annuncio'), 'gare': ('/gare', 0, 'H1-Gare'),
 'impostazioni': ('/profile', 0, 'I1-Io'), 'io-aspetto': ('/profile?section=aspetto', 0, 'I2-Scritte-e-colori'), 'io-privacy': ('/profile?section=privacy', 0, 'I4-Chi-vede-le-mie-cose'), 'io-avvisi': ('/profile?section=notifications', 0, 'I9-Quali-avvisi'), 'io-accesso': ('/profile?section=accesso', 0, 'I10-Password-ed-email'), 'io-dati': ('/profile?section=dati', 0, 'I11-I-miei-dati-e-le-regole'), 'io-telefono': ('/profile?section=telefono', 0, 'I15-Sul-telefono'), 'io-tutto': ('/profile?section=tutto', 0, 'I16-Vedi-tutto'), 'io-negozio': ('/profile?section=negozio', 0, ''), 'io-gusti': ('/profile?section=gusti', 0, ''), 'entra': ('/login', 0, 'I6-Entra'), 'crea': ('/register', 0, 'I7-Crea-il-tuo-profilo'), 'password-persa': ('/forgot-password', 0, 'I13-Password-dimenticata'), 'password-nuova': ('/reset-password?token=x', 0, 'I14-Nuova-password'), 'email-ok': ('/confirm-email?status=ok', 0, ''), 'legale-privacy': ('/privacy-policy', 0, ''), 'legale-termini': ('/termini', 0, ''), 'legale-cookie': ('/cookie-policy', 0, ''), 'ge-persone': ('/admin?parte=persone', 0, 'N2-Persone'), 'ge-giornate': ('/admin?parte=giornate', 0, 'N3-Giornate'), 'ge-negozi': ('/admin?parte=negozi', 0, 'N4-Negozi-da-controllare'), 'ge-server': ('/admin?parte=server', 0, 'N5-Impostazioni-del-server'), 'ge-leggi': ('/admin?parte=leggi', 0, 'N6-Leggi-sulla-pesca'), 'ge-legge': ('/admin?parte=legge', 0, 'N7-Una-legge'), 'profilo': ('/board', 0, 'I8-Il-mio-profilo'), 'dati': ('/profile/edit', 0, 'I5-Foto-nome-e-luogo'), 'avvisi': ('/notifications', 0, 'I3-Avvisi'), 'gestione': ('/admin', 0, 'N1-Menu'),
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

def coppia(foto, disegno, out):
    if not os.path.exists(disegno): return
    d, f = Image.open(disegno).convert('RGB'), Image.open(foto).convert('RGB')
    h = max(d.height, f.height); c = Image.new('RGB', (d.width + f.width + 24, h), (90, 90, 90)); c.paste(d, (0, 0)); c.paste(f, (d.width + 24, 0)); c.save(out)

rap = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for modo in A.modi.split(','):
        tema, _, testo = modo.partition('+')
        for corso in (0, 1):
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
                    return r.fulfill(status=200, content_type='application/json', headers=CORS, body=json.dumps(reply(r.request.method, u.path[4:], corso)))
                if h == 'localhost': return r.continue_()
                if 'googleapis' in h and '/css' in u.path: return r.fulfill(status=200, content_type='text/css', body=CSS) if A.font else r.continue_()
                if A.font and u.path in FONT: return r.fulfill(status=200, content_type='font/woff2', headers=CORS, body=open(os.path.join(A.font, FONT[u.path]), 'rb').read())
                return r.continue_() if 'gstatic' in h else r.abort()
            c.route('**/*', rete)
            for n in lista:
                g = c.new_page(); g.clock.set_fixed_time(ADESSO); err = []; g.on('pageerror', lambda e: err.append(str(e)[:200]))
                g.goto(f'http://localhost:{A.porta}{PAGINE[n][0]}', wait_until='load'); g.wait_for_timeout(1300)
                x = g.evaluate(open(os.path.join(QUI, 'verifiche.js')).read()); x['errori'] = err; rap[f'{modo}/{n}'] = x
                foto = f'{A.uscita}/{modo}-{n}.png'; g.screenshot(path=foto)
                g.set_viewport_size({'width': A.larghezza, 'height': max(844, g.evaluate('document.documentElement.scrollHeight'))}); g.wait_for_timeout(250); g.screenshot(path=foto.replace('.png', '-intera.png')); g.close()
                coppia(foto.replace('.png', '-intera.png'), f'{DIS}/{PAGINE[n][2]}.png', f'{A.uscita}/coppia-{modo}-{n}.png')
            c.close()
    b.close()
json.dump(rap, open(f'{A.uscita}/rapporto.json', 'w'), ensure_ascii=False, indent=1)
for k, x in rap.items(): print(k, '| COPERTI', x['coperti'][:4], '| TAGLIATI', x['tagliati'][:4], '| SPEZZATI', x['spezzati'][:4], '| parola doppia', x['doppi'][:3], '| di lato', x['ov'], '| sotto 15 px', len(x['small']), '| sotto 48 px', len(x['tap']), '| icone mute', len(x['icon']), '| contrasto', x['con'][:3], '| errori', x['errori'][:1])
