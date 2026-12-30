# Prove con tocchi veri del lotto Amici (API finta che registra le chiamate): python3 prove_tocchi_amici.py [nome] [--offline]
# Serve `vite` sulla 4601. Ogni prova tocca i pulsanti come un dito e controlla la chiamata che parte verso il server.
import sys, json, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dati_finti
from dati_finti import me
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'}
ST = {'calls': [], 'off': False}
def api(r):
    u = urlparse(r.request.url); m = r.request.method; p = u.path[4:]
    if m == 'OPTIONS': return r.fulfill(status=204, headers=CORS)
    def ok(b, s=200): r.fulfill(status=s, content_type='application/json', headers=CORS, body=json.dumps(b))
    if m != 'GET':
        if ST['off']: return r.abort()
        body = r.request.post_data
        try: body = json.loads(body) if body and body.strip().startswith('{') else (body[:40] if body else None)
        except Exception: body = '...'
        ST['calls'].append((m, p, body))
        if p == '/posts' and m == 'POST': return ok({'_id': 'p9', 'type': (body or {}).get('type', 'post'), 'body': (body or {}).get('body', ''), 'author': me, 'media': [], 'likes': [], 'comments': [], 'createdAt': '2026-12-30T08:00:00.000Z'}, 201)
        if p == '/groups' and m == 'POST': return ok({'_id': 'g9', 'name': (body or {}).get('name'), 'members': [me], 'owner': me}, 201)
        if p == '/chat/groups' and m == 'POST': return ok({'_id': 'v9', 'isGroup': True, 'name': (body or {}).get('name'), 'members': [me], 'owner': me, 'isOwner': True}, 201)
        if re.match(r'^/chat/v\d/messages$', p) and m == 'POST': return ok({'_id': 'm9', 'body': (body or {}).get('body'), 'sender': me, 'createdAt': '2026-12-30T09:00:00.000Z', 'type': 'text'}, 201)
        if m == 'PATCH' and '/chat/messages/' in p: return ok({'_id': p.split('/')[-1], 'body': (body or {}).get('body'), 'sender': me, 'createdAt': '2026-12-30T09:00:00.000Z', 'type': 'text', 'edited': True})
        if '/stories' in p and m == 'POST' and not p.endswith(('media', 'view', 'like')): return ok({'_id': 'st9'}, 201)
        return ok({'ok': True, 'liked': True, 'saved': True})
    if p == '/users' and 'nino%40esempio.it' in r.request.url: return ok({'data': [{'_id': 'u3', 'email': 'nino@esempio.it', 'displayName': 'Nino'}], 'pagination': {}})
    if p == '/friends/u3/status': return ok({'status': 'none', 'requestId': None})
    try: return ok(dati_finti.reply(m, p, 0))
    except Exception: return ok({})
def run(nome, f):
    ST.update(calls=[], off=False)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None, args=['--no-sandbox']); c = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='it-IT', timezone_id='Europe/Rome', service_workers='block', reduced_motion='reduce')
        ls = {'fl_token': 'x', 'fl_user': json.dumps(me), 'fishlog_theme': 'light', 'fishlog_storage_notice_dismissed': '1'}
        c.add_init_script('if(!sessionStorage.getItem("i")){sessionStorage.setItem("i","1");for(const [k,v] of Object.entries(%s))localStorage.setItem(k,v)}' % json.dumps(ls))
        def rete(r):
            u = urlparse(r.request.url)
            if u.path.startswith('/api'): return api(r)
            if u.hostname in ('localhost', '127.0.0.1'): return r.continue_()
            return r.abort()
        c.route('**/*', rete); g = c.new_page(); errs = []; g.on('pageerror', lambda e: errs.append(str(e)[:150]))
        try:
            f(g, c); print('OK  ', nome, '| errori JS:', errs[:2])
        except Exception as e:
            g.screenshot(path=f'/tmp/tap-{nome}.png'); print('FAIL', nome, str(e).split('\n')[0][:220], errs[:2], g.url)
        b.close()
def go(g, path): g.goto('http://localhost:4601' + path, wait_until='load'); g.wait_for_timeout(900)
def tap(g, name, exact=False, n=0):
    l = g.get_by_role('button', name=name, exact=exact).or_(g.get_by_role('link', name=name, exact=exact)).locator('xpath=self::*[not(ancestor::aside)]'); e = l.nth(n); e.evaluate('el => el.scrollIntoView({block: "center"})'); g.wait_for_timeout(150); b = e.bounding_box(); g.touchscreen.tap(b['x'] + b['width'] / 2, b['y'] + b['height'] / 2); g.wait_for_timeout(450)
def txt(g, t): g.get_by_text(t).first.wait_for(timeout=4000)
def chiamata(m, rx, body=None):
    for c in ST['calls']:
        if c[0] == m and re.search(rx, c[1]) and (body is None or all(str((c[2] or {}).get(k)) == str(v) for k, v in body.items())): return c
    raise AssertionError(f'chiamata mancante {m} {rx} {body}; fatte: {ST["calls"]}')
def conferma(g):
    g.wait_for_timeout(300); e = g.get_by_role('button', name='Conferma').last; b = e.bounding_box(); g.touchscreen.tap(b['x'] + b['width'] / 2, b['y'] + b['height'] / 2); g.wait_for_timeout(500)

def t_accetta(g, c):
    go(g, '/friends'); tap(g, re.compile('Accetta')); chiamata('POST', r'/friends/requests/r1/accept')
def t_rifiuta(g, c):
    go(g, '/friends'); tap(g, re.compile('No, grazie')); chiamata('DELETE', r'/friends/requests/r1')
def t_annulla(g, c):
    go(g, '/friends'); tap(g, re.compile('Annulla')); chiamata('DELETE', r'/friends/requests/r2')
def t_scrivi(g, c):
    go(g, '/chat/u2'); g.get_by_label('Scrivi a Giulia').fill('Ciao Giulia'); tap(g, 'Manda'); g.wait_for_timeout(500); chiamata('POST', r'/chat/v\d/messages$', {'body': 'Ciao Giulia'})
def t_modifica_msg(g, c):
    go(g, '/chat/u2'); tap(g, re.compile('spigola', re.I)); g.wait_for_timeout(500); tap(g, 'Cambialo'); g.get_by_label(re.compile('Scrivi a Giulia|Scrivi')).first.fill('Spigola di 60 cm'); tap(g, re.compile('Salva|Cambia|Manda'), n=-1); g.wait_for_timeout(400); chiamata('PATCH', r'/chat/messages/', {'body': 'Spigola di 60 cm'})
def t_cancella_msg(g, c):
    go(g, '/chat/u2'); tap(g, re.compile('spigola', re.I)); g.wait_for_timeout(500); tap(g, re.compile('Cancellalo')); g.wait_for_timeout(500)
    try: conferma(g)
    except Exception: pass
    chiamata('DELETE', r'/chat/messages/')
def t_preferito(g, c):
    go(g, '/chat/u2'); tap(g, re.compile('Metti tra i preferiti')); chiamata('PATCH', r'/chat/v\d/favorite')
def t_gruppo_nuovo(g, c):
    go(g, '/groups?nuovo=1'); g.get_by_label(re.compile('Come si chiama')).fill('Molo'); tap(g, 'Crea il gruppo'); g.wait_for_timeout(500); chiamata('POST', r'^/groups$', {'name': 'Molo'})
def t_gruppo_elimina(g, c):
    go(g, '/groups?gruppo=g1'); tap(g, re.compile('Cancella il gruppo|Elimina')); g.wait_for_timeout(400); conferma(g); chiamata('DELETE', r'/groups/g1')
def t_gruppo_aggiungi(g, c):
    go(g, '/groups?gruppo=g1'); g.get_by_label(re.compile('Aggiungi una persona|email', re.I)).first.fill('nino@esempio.it'); g.locator('form button[type=submit]').first.tap(); g.wait_for_timeout(500); chiamata('POST', r'/groups/g1/members')
def t_chat_gruppo(g, c):
    go(g, '/chat/group/new'); g.get_by_label(re.compile('Come si chiama')).fill('Uscite'); tap(g, re.compile('Giulia')); tap(g, re.compile('Luca')); tap(g, 'Crea la chat'); g.wait_for_timeout(500); chiamata('POST', r'^/chat/groups$', {'name': 'Uscite'})
def t_cuore_tieni(g, c):
    go(g, '/feed'); tap(g, re.compile('cuor'), n=0); chiamata('POST', r'/posts/p\d/like'); tap(g, re.compile('^Tieni$|Tieni'), n=0); chiamata('POST', r'/posts/p\d/save')
def t_cancella_racconto(g, c):
    go(g, '/feed'); tap(g, re.compile('Altro'), n=-1); g.wait_for_timeout(500); tap(g, 'Cancella il racconto'); g.wait_for_timeout(400); conferma(g); chiamata('DELETE', r'/posts/p\d')
def t_risposta(g, c):
    go(g, '/post/p1'); g.get_by_placeholder(re.compile('Scrivi una risposta')).fill('Bravo!'); tap(g, 'Manda'); chiamata('POST', r'/posts/p1/comments', {'message': 'Bravo!'})
def t_reagisci(g, c):
    go(g, '/post/p1'); tap(g, 'Reagisci', n=0); tap(g, re.compile('Bravo')); chiamata('POST', r'/comments/.*/reactions')
def t_vengo(g, c):
    go(g, '/post/p2'); tap(g, 'Vengo', exact=True); chiamata('POST', r'/posts/p2/attendance', {'status': 'going'})
def t_chiudi_iscrizioni(g, c):
    go(g, '/post/p2'); tap(g, re.compile('Chiudi le iscrizioni')); g.wait_for_timeout(300); chiamata('PATCH', r'/posts/p2/status', {'status': 'closed'})
def t_nuovo_racconto(g, c):
    go(g, '/post/new'); tap(g, re.compile('Una foto o un pensiero')); g.get_by_label('Cosa vuoi dire?').fill('Che mattina! #spigola'); tap(g, 'Pubblica'); g.wait_for_timeout(600); chiamata('POST', r'^/posts$', {'body': 'Che mattina! #spigola'})
def t_nuova_uscita(g, c):
    go(g, '/post/new?type=event'); g.get_by_label('Che cosa si fa?').fill('Alba al molo'); g.get_by_label('Giorno').fill('2027-01-03'); g.get_by_label('Ora').fill('06:30'); tap(g, 'Invita'); g.wait_for_timeout(600); chiamata('POST', r'^/posts$', {'title': 'Alba al molo', 'type': 'event'})
def t_storia_cancella(g, c):
    go(g, '/stories/u1'); tap(g, 'Cancella la storia'); g.wait_for_timeout(400); conferma(g); chiamata('DELETE', r'/stories/')
def t_storia_mipiace(g, c):
    go(g, '/stories/u2'); tap(g, re.compile('Mi piace')); chiamata('POST', r'/stories/.*/like')
def t_storia_pubblica(g, c):
    go(g, '/story/new'); g.locator('input[type=file]').set_input_files({'name': 's.jpg', 'mimeType': 'image/jpeg', 'buffer': bytes.fromhex('ffd8ffe000104a46494600010100000100010000ffdb004300080606070605080707070909080a0c140d0c0b0b0c1912130f141d1a1f1e1d1a1c1c20242e2720222c231c1c2837292c30313434341f27393d38323c2e333432ffc0000b080001000101011100ffc4001f0000010501010101010100000000000000000102030405060708090a0bffda0008010100003f00d2cf20ffd9')}); g.wait_for_timeout(500); tap(g, 'Pubblica la storia'); g.wait_for_timeout(800); chiamata('POST', r'^/stories$')
def t_profilo_aggiungi(g, c):
    go(g, '/users/u3'); tap(g, 'Diventiamo amici', exact=True); chiamata('POST', r'^/friends/requests$')
def t_profilo_togli(g, c):
    go(g, '/users/u2'); tap(g, re.compile('Togli dagli amici')); g.wait_for_timeout(400); conferma(g); chiamata('DELETE', r'^/friends/u2')
def t_offline(g, c):
    go(g, '/feed'); ST['off'] = True; tap(g, re.compile('cuor'), n=0); g.wait_for_timeout(500); assert g.get_by_role('button', name=re.compile('cuor')).count() > 0
PROVE = {k[2:]: v for k, v in dict(globals()).items() if k.startswith('t_')}
if __name__ == '__main__':
    sel = [a for a in sys.argv[1:] if not a.startswith('--')]
    for n, f in PROVE.items():
        if not sel or n in sel: run(n, f)
