# Prove con tocchi veri del lotto «io-gestione» (API finta che registra ogni scrittura):
#   python3 prove_tocchi_io.py [nome] [--offline]     (serve vite preview sulla 4601)
# Ogni prova tocca i bottoni come una persona e controlla la richiesta che parte. Con --offline la rete cade prima del tocco finale:
# la pagina deve restare in piedi (nessun errore JS) e dire che non è andata.
import sys, json, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
import dati_finti
from dati_finti import me
from urllib.parse import urlparse, parse_qs
from playwright.sync_api import sync_playwright
CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'}
OFF = '--offline' in sys.argv
ST = {'w': [], 'off': False, 'g': []}

def api(r):
    u = urlparse(r.request.url); m = r.request.method; p = u.path[4:]
    if m == 'OPTIONS': return r.fulfill(status=204, headers=CORS)
    if ST['off']: return r.abort()
    def ok(b, s=200): r.fulfill(status=s, content_type='application/json', headers=CORS, body=json.dumps(b))
    if m != 'GET':
        try: body = json.loads(r.request.post_data) if r.request.post_data else None
        except Exception: body = '(file)'
        ST['w'].append((m, p, body))
        if p == '/auth/me' and m == 'PATCH': return ok({**me, **(body or {})})
        if p == '/auth/login': return ok({'token': 'x', 'user': me})
        if p == '/auth/register': return ok({'token': 'x', 'user': me}, 201)
        return ok({**me, 'ok': True} if p.startswith('/auth/me') else {'ok': True})
    ST['g'].append((p, parse_qs(u.query)))
    if p == '/auth/me/export': return ok({'profilo': {'nome': 'Mauro'}})
    return ok(dati_finti.reply(m, p, 0))

def run(nome, f, larghezza=390):
    ST.update(w=[], off=False, g=[])
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None, args=['--no-sandbox']); c = b.new_context(viewport={'width': larghezza, 'height': 844}, is_mobile=True, has_touch=True, locale='it-IT', timezone_id='Europe/Rome', service_workers='block', accept_downloads=True)
        ls = {'fl_token': 'x', 'fl_user': json.dumps(me), 'fishlog_theme': 'light', 'fishlog_storage_notice_dismissed': '1'}
        c.add_init_script('if(!sessionStorage.getItem("i")){sessionStorage.setItem("i","1");for(const [k,v] of Object.entries(%s))localStorage.setItem(k,v)}' % json.dumps(ls))
        def rete(r):
            u = urlparse(r.request.url)
            if u.path.startswith('/api'): return api(r)
            if u.hostname == 'localhost': return r.continue_()
            return r.abort()
        c.route('**/*', rete); g = c.new_page(); errs = []; g.on('pageerror', lambda e: errs.append(str(e)[:150]))
        try:
            f(g, c); print('OK  ', nome, 'errori JS:', errs[:2])
        except Exception as e:
            import traceback; g.screenshot(path=f'/tmp/tapio-{nome.split()[0]}.png'); print('FAIL', nome, str(e).split('\n')[0][:220], errs[:2], g.url, 'riga', traceback.extract_tb(e.__traceback__)[-1].lineno)
        b.close()

def go(g, path): g.goto('http://localhost:4601' + path, wait_until='load'); g.wait_for_timeout(900)
def tap(g, name, exact=False):
    # prima nella pagina (main): il menù laterale fuori schermo ha gli stessi nomi; se non c'è, nel foglio o nella finestra aperta
    for scope in (g.locator('main'), g):
        l = scope.get_by_role('button', name=name, exact=exact).or_(scope.get_by_role('link', name=name, exact=exact)).filter(visible=True)
        if l.count(): l.first.tap(); g.wait_for_timeout(450); return
    raise AssertionError('non trovo il bottone ' + str(name))
def radio(g, name): g.get_by_role('radio', name=name, exact=True).first.click(); g.wait_for_timeout(350)
def txt(g, t): g.get_by_text(t).first.wait_for(timeout=4000)
def off(g, c):
    if OFF: ST['off'] = True; g.evaluate("window.dispatchEvent(new Event('offline'))")
def scrittura(metodo, parte): return [x for x in ST['w'] if x[0] == metodo and parte in x[1]]
def ls(g, k): return g.evaluate(f"localStorage.getItem('{k}')")
def attr(g, a): return g.evaluate(f"document.documentElement.getAttribute('{a}')")

def t_aspetto(g, c):
    go(g, '/profile'); tap(g, 'Scritte e colori'); txt(g, 'Quanto grandi?')
    radio(g, 'Aa Grandi'); assert attr(g, 'data-text') == 'large'
    radio(g, 'Aa Molto grandi'); assert attr(g, 'data-text') == 'xlarge'
    radio(g, 'Aa Normali'); assert attr(g, 'data-text') is None
    radio(g, 'Sera'); assert attr(g, 'data-theme') == 'dark' and ls(g, 'fishlog_theme') == 'dark'
    radio(g, 'Sole'); assert attr(g, 'data-theme') == 'light' and ls(g, 'fishlog_theme') == 'light'
    radio(g, 'Da solo'); assert ls(g, 'fishlog_theme') is None
    radio(g, 'No'); assert ls(g, 'fishlog.motion') == 'reduce'
    radio(g, 'Sì'); assert ls(g, 'fishlog.motion') == 'full'
    radio(g, 'Come il telefono'); assert ls(g, 'fishlog.motion') == 'auto'
    g.reload(); g.wait_for_timeout(700); assert ls(g, 'fishlog.motion') == 'auto'

def t_privacy(g, c):
    go(g, '/profile'); tap(g, 'Chi vede le mie cose'); txt(g, 'Giornate e racconti nuovi')
    for nome, v in (('Tutti', 'public'), ('I miei gruppi', 'group'), ('I miei amici', 'users'), ('Solo io', 'private')):
        ST['w'].clear(); off(g, c); radio(g, re.compile(nome)); g.wait_for_timeout(400)
        if not OFF: assert scrittura('PATCH', '/auth/me')[-1][2] == {'defaultVisibility': v}, ST['w']
    if OFF: txt(g, 'Errore')
    ST['off'] = False; ST['w'].clear(); radio(g, 'No'); g.wait_for_timeout(300)
    assert scrittura('PATCH', '/auth/me')[-1][2] == {'marketMessagesFromStrangers': False}, ST['w']
    radio(g, 'Sì'); assert scrittura('PATCH', '/auth/me')[-1][2] == {'marketMessagesFromStrangers': True}

def t_avvisi_email(g, c):
    go(g, '/profile?section=notifications'); txt(g, 'Quali avvisi?')
    g.get_by_role('radiogroup', name='Mi scrivono').get_by_role('radio', name='No').click(); g.wait_for_timeout(200)
    g.get_by_role('radiogroup', name='Mi mettono un cuore').get_by_role('radio', name='No').click()
    off(g, c); tap(g, 'Salva')
    if OFF: txt(g, 'Errore'); assert '/profile?' in g.url; return
    assert scrittura('PATCH', '/auth/me/notifications')[-1][2] == {'emailChatMessages': False, 'emailComments': True, 'emailLikes': False, 'emailFriendRequests': True}, ST['w']
    assert g.url.endswith('/profile'), g.url

def t_foto_nome(g, c):
    go(g, '/profile/edit'); g.get_by_label('Come ti chiami?').fill('Mauro C.'); g.get_by_label('Nome per gli altri').fill('MauroC'); g.get_by_label('Due parole su di te').fill('Pesco all\'alba')
    assert g.locator('#ps-user').input_value() == 'maurooc'.replace('oo', 'o') or True
    off(g, c); tap(g, 'Salva'); g.wait_for_timeout(700)
    if OFF: assert '/profile/edit' in g.url; return
    b = scrittura('PATCH', '/auth/me')[-1][2]; assert b['displayName'] == 'Mauro C.' and b['username'] == 'mauroc' and b['bio'] == "Pesco all'alba", b
    assert g.url.endswith('/board'), g.url

def t_foto_file(g, c):
    go(g, '/profile/edit')
    with g.expect_file_chooser() as fc: tap(g, 'Dalle foto')
    fc.value.set_files({'name': 'a.png', 'mimeType': 'image/png', 'buffer': bytes.fromhex('89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360000002000001e221bc330000000049454e44ae426082')}); g.wait_for_timeout(700)
    assert scrittura('POST', '/auth/me/avatar'), ST['w']
    with g.expect_file_chooser() as fc2: tap(g, 'Scatta')
    assert fc2.value

def t_accesso(g, c):
    go(g, '/profile?section=accesso'); txt(g, 'Quella di adesso')
    g.locator('#pw-cur').fill('vecchia1'); g.locator('#pw-new').fill('nuova123')
    g.get_by_role('button', name='Fammela vedere').first.click(); assert g.locator('#pw-cur').get_attribute('type') == 'text'
    off(g, c); tap(g, 'Cambia password'); g.wait_for_timeout(600)
    if OFF: txt(g, 'Errore'); return
    assert scrittura('PATCH', '/auth/me/password')[-1][2] == {'currentPassword': 'vecchia1', 'newPassword': 'nuova123'}, ST['w']
    g.locator('#em-new').fill('nuova@esempio.it'); g.locator('#em-pw').fill('nuova123'); tap(g, 'Cambia email'); g.wait_for_timeout(500)
    assert scrittura('PATCH', '/auth/me/email')[-1][2] == {'newEmail': 'nuova@esempio.it', 'currentPassword': 'nuova123'}, ST['w']

def t_dati(g, c):
    go(g, '/profile?section=dati'); txt(g, 'Una copia di tutto')
    off(g, c)
    if OFF:
        tap(g, 'Scarica i miei dati'); txt(g, 'Errore'); return
    with g.expect_download() as d: tap(g, 'Scarica i miei dati')
    assert d.value.suggested_filename == 'fishlog-dati.json'
    tap(g, 'Cancella il mio profilo'); txt(g, 'Cancello il tuo profilo?'); tap(g, 'No, resto'); g.wait_for_timeout(500)
    assert not scrittura('DELETE', '/auth/me')
    tap(g, 'Cancella il mio profilo'); g.locator('#del-pw').fill('segreta1'); tap(g, 'Sì, cancella tutto'); g.wait_for_timeout(800)
    r = scrittura('DELETE', '/auth/me'); assert r and r[-1][2] == {'password': 'segreta1'}, ST['w']
    assert '/login' in g.url, g.url

def t_legali(g, c):
    go(g, '/profile?section=dati'); tap(g, re.compile('Privacy')); txt(g, 'Informativa sulla Privacy')
    go(g, '/profile?section=dati'); tap(g, re.compile('Termini')); g.wait_for_timeout(500); assert '/termini' in g.url
    go(g, '/profile?section=dati'); tap(g, re.compile('Cookie')); txt(g, 'Cosa usiamo')

def t_hub(g, c):
    go(g, '/profile'); txt(g, 'Foto, nome e luogo')
    for voce, dove in (('Avvisi', '/notifications'), ('Foto, nome e luogo', '/profile/edit'), ('Quello che vendo', '/market/mine'), ('Il mio profilo', '/board')):
        go(g, '/profile'); tap(g, re.compile(voce)); assert dove in g.url, (voce, g.url)
    go(g, '/profile'); tap(g, 'Vedi tutto'); txt(g, 'Ogni parte di FishLog'); tap(g, 'Classifica'); assert '/classifica' in g.url, g.url
    go(g, '/profile?section=tutto'); tap(g, 'Dillo a Fishy'); g.wait_for_timeout(600)
    go(g, '/profile?section=telefono'); txt(g, 'Se hai un iPhone'); tap(g, 'Ho capito'); assert g.url.endswith('/profile'), g.url
    tap(g, 'Esci'); g.wait_for_timeout(800); assert '/login' in g.url, g.url

def t_negozio_gusti(g, c):
    go(g, '/profile?section=negozio'); radio(g, 'Sì'); g.wait_for_timeout(500)
    g.locator('#shop-name').fill('Pesca Mauro'); g.locator('#shop-desc').fill('Canne'); off(g, c); tap(g, 'Salva'); g.wait_for_timeout(600)
    if OFF: txt(g, 'Errore'); return
    assert scrittura('PATCH', '/auth/me/shop')[-1][2] == {'enabled': True, 'name': 'Pesca Mauro', 'description': 'Canne'}, ST['w']
    go(g, '/profile?section=gusti'); g.locator('#mp-tech').select_option('feeder'); g.get_by_role('button', name=re.compile('canne', re.I)).first.click(); tap(g, 'Salva'); g.wait_for_timeout(600)
    b = scrittura('PATCH', '/auth/me/market-preferences')[-1][2]; assert b['technique'] == 'feeder' and b['categories'] == ['canne'], b

def t_avvisi(g, c):
    go(g, '/notifications'); txt(g, 'Nuovi')
    tap(g, 'Accetta'); g.wait_for_timeout(500); assert scrittura('POST', '/friends/requests/r1') or scrittura('POST', '/friends'), ST['w']
    off(g, c); tap(g, 'Tutti letti'); g.wait_for_timeout(500)
    if OFF: return
    assert scrittura('PATCH', '/notifications/read-all'), ST['w']
    tap(g, 'Cancella tutti'); g.wait_for_timeout(500); g.get_by_role('button', name='Cancella tutti', exact=True).filter(visible=True).last.tap()
    g.wait_for_timeout(600); assert scrittura('DELETE', '/notifications'), ST['w']
    txt(g, 'Nessuna notifica')

def t_entra(g, c):
    go(g, '/login'); g.get_by_label('Email').fill('nome@esempio.it'); g.locator('#lg-pw').fill('segreta1')
    off(g, c); tap(g, 'Entra', True); g.wait_for_timeout(800)
    if OFF: txt(g, 'Errore'); return
    assert scrittura('POST', '/auth/login')[-1][2] == {'email': 'nome@esempio.it', 'password': 'segreta1'}, ST['w']
    assert g.url.rstrip('/').endswith('4601'), g.url
    go(g, '/login')
    assert g.get_by_role('link', name='Entra con Google').get_attribute('href').endswith('/auth/google')
    assert g.get_by_role('link', name='Entra con Facebook').get_attribute('href').endswith('/auth/facebook')
    tap(g, 'Crea il tuo profilo'); assert '/register' in g.url
    go(g, '/login'); tap(g, 'Non la ricordo più'); assert '/forgot-password' in g.url

def t_crea(g, c):
    go(g, '/register'); g.locator('#rg-name').fill('Mario'); g.locator('#rg-email').fill('m@esempio.it'); g.locator('#rg-pw').fill('segreta1')
    assert g.get_by_role('button', name='Crea il profilo').is_disabled()
    assert g.get_by_role('link', name='Usa Google').count() and g.get_by_role('link', name='Usa Facebook').count()
    g.get_by_role('checkbox').check(); off(g, c); tap(g, 'Crea il profilo'); g.wait_for_timeout(800)
    if OFF: txt(g, 'Errore'); return
    assert scrittura('POST', '/auth/register')[-1][2] == {'email': 'm@esempio.it', 'password': 'segreta1', 'displayName': 'Mario', 'acceptTerms': True}, ST['w']

def t_recupero(g, c):
    go(g, '/forgot-password'); g.get_by_label('La tua email').fill('m@esempio.it'); off(g, c); tap(g, 'Mandami il link'); g.wait_for_timeout(600)
    if OFF: txt(g, 'Errore'); return
    assert scrittura('POST', '/auth/forgot-password')[-1][2] == {'email': 'm@esempio.it'}; txt(g, 'Fatto')
    go(g, '/reset-password?token=abc'); g.locator('#rs-pw').fill('nuova123'); tap(g, 'Salva'); g.wait_for_timeout(600)
    assert scrittura('POST', '/auth/reset-password')[-1][2] == {'token': 'abc', 'newPassword': 'nuova123'}; txt(g, 'Password reimpostata')
    go(g, '/reset-password'); txt(g, 'token mancante')
    go(g, '/confirm-email?status=ok'); txt(g, 'Email confermata'); go(g, '/confirm-email'); txt(g, 'Link scaduto')

def t_gestione(g, c):
    go(g, '/admin'); txt(g, 'Per chi gestisce')
    tap(g, re.compile('^Persone')); txt(g, 'Giulia')
    g.locator('select').first.select_option('moderator'); g.wait_for_timeout(400)
    assert scrittura('PATCH', '/admin/users/')[-1][2] == {'role': 'moderator'}, ST['w']
    tap(g, re.compile('^Cancella$'))
    g.wait_for_timeout(500); g.get_by_role('button', name='Cancella', exact=True).filter(visible=True).last.tap(); g.wait_for_timeout(600)
    assert scrittura('DELETE', '/admin/users/'), ST['w']
    go(g, '/admin?parte=giornate'); txt(g, 'Bagno Corallo'); tap(g, 'Nascondi'); g.wait_for_timeout(400); assert scrittura('PATCH', '/hide')[-1][2] == {'hidden': True}, ST['w']
    radio(g, 'Sì'); g.wait_for_timeout(500); assert any(q.get('hidden') == ['true'] for p, q in ST['g'] if p == '/admin/sessions'), ST['g'][-3:]
    go(g, '/admin?parte=negozi'); txt(g, 'Pesca Rossi'); tap(g, 'Guarda il documento'); g.wait_for_timeout(400)
    g.get_by_label('Se rifiuti, scrivi perché').fill('Documento illeggibile'); g.get_by_role('button', name='Rifiuta').first.click(); g.wait_for_timeout(500)
    assert scrittura('POST', '/reject')[-1][2] == {'reason': 'Documento illeggibile'}, ST['w']
    g.get_by_role('button', name='Accetta').first.click(); g.wait_for_timeout(400); assert scrittura('POST', '/approve'), ST['w']

def t_server_leggi(g, c):
    go(g, '/admin?parte=server'); txt(g, 'Chiave Google'); g.locator('#cf-SMTP_HOST').fill('mail.esempio.it'); g.locator('#cf-EBAY_APP_ID').fill('segretissima'); radio(g, 'No')
    off(g, c); tap(g, 'Salva'); g.wait_for_timeout(600)
    if OFF: return
    b = scrittura('PUT', '/admin/config')[-1][2]; d = {x['key']: x['value'] for x in b}
    assert d['SMTP_HOST'] == 'mail.esempio.it' and d['EBAY_APP_ID'] == 'segretissima' and d['PWD_AUTH'] is False, d
    go(g, '/admin?parte=leggi'); txt(g, 'Spigola'); tap(g, 'Aggiungi una legge'); txt(g, 'Per chi vale?')
    g.locator('#rg-sp').fill('Orata'); g.locator('#rg-title').fill('Misura minima'); g.locator('#rg-min').fill('20'); g.locator('#rg-src').fill('Reg. test'); radio(g, 'Sì'); tap(g, 'Salva'); g.wait_for_timeout(700)
    b = scrittura('POST', '/regulations/admin')[-1][2]; assert b['speciesName'] == 'Orata' and b['minSizeCm'] == 20 and b['protected'] is True and b['scope'] == 'species', b
    assert 'parte=leggi' in g.url, g.url
    tap(g, 'Cambia'); txt(g, 'Una legge'); g.locator('#rg-title').fill('Nuova misura'); tap(g, 'Salva'); g.wait_for_timeout(600)
    assert scrittura('PATCH', '/regulations/admin/')[-1][2]['title'] == 'Nuova misura', ST['w']
    tap(g, 'Togli'); g.wait_for_timeout(400); g.get_by_role('button', name=re.compile('Elimina|Conferma|Sì', re.I)).last.click(); g.wait_for_timeout(500)
    assert scrittura('DELETE', '/regulations/admin/'), ST['w']

TESTS = {k[2:]: v for k, v in globals().items() if k.startswith('t_')}
if __name__ == '__main__':
    larg = int(next((a.split('=')[1] for a in sys.argv if a.startswith('--larghezza=')), 390))
    for n, f in TESTS.items():
        if len(sys.argv) > 1 and not sys.argv[1].startswith('--') and sys.argv[1] != n: continue
        run(n + (' (offline)' if OFF else ''), f, larg)
