# Prove con tocchi veri delle Gare (API finta con stato): python3 prove_tocchi_gare.py [nome] (serve vite preview sulla 4601)
# Ogni prova fa i gesti di una persona (tocca, scrive, conferma) e poi guarda che cosa è arrivato all'API e che cosa si vede.
import sys, json, re, os, copy
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dati_finti
from dati_finti import me
from urllib.parse import urlparse, parse_qs
from playwright.sync_api import sync_playwright
CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'}
ST = {}
def nuovo():
    ST.clear(); ST.update(off=False, log=[], prova={k: copy.deepcopy(v) for k, v in (('f1', dati_finti.FPROVA), ('f2', dati_finti.FPROVA2))},
                          conc=copy.deepcopy(dati_finti.FCONC), cl=copy.deepcopy(dati_finti.FCL), extra=[])
def api(r):
    u = urlparse(r.request.url); m = r.request.method; p = u.path[4:]
    if m == 'OPTIONS': return r.fulfill(status=204, headers=CORS)
    if ST['off']: return r.abort()
    def ok(b, s=200): r.fulfill(status=s, content_type='application/json', headers=CORS, body=json.dumps(b))
    body = json.loads(r.request.post_data) if r.request.post_data else None
    if m != 'GET': ST['log'].append((m, p, body))
    if p == '/public/fipsas/non-esiste': return r.fulfill(status=404, content_type='application/json', headers=CORS, body='{"error":"no"}')
    if p == '/fipsas' and m == 'POST':
        n = {**dati_finti.FPROVA2, '_id': 'f9', 'manifestazione': body['manifestazione'], 'provaNumero': body['provaNumero'], 'campoDiGara': body.get('campoDiGara', ''), 'slug': None, 'isPublic': False, 'giudiciElenco': []}; ST['prova']['f9'] = n; return ok(n, 201)
    if p == '/fipsas/f2/duplica' and m == 'POST': return ok({**ST['prova']['f2'], '_id': 'f8'}, 201)
    mm = re.match(r'^/fipsas/(f\d)$', p)
    if mm and m == 'PATCH':
        pr = ST['prova'][mm.group(1)]
        for k, v in body.items():
            if k == 'regole': pr['regole'].update({a: b for a, b in v.items() if b is not None})
            else: pr[k] = v
        return ok(pr)
    if mm and m == 'GET' and mm.group(1) in ST['prova']: return ok(ST['prova'][mm.group(1)])
    if re.match(r'^/fipsas/f\d/giudici$', p) and m == 'PUT': ST['prova']['f2']['giudiciElenco'] = [x for x in ST['extra'] + [{'_id': 'u3', 'displayName': 'Paola'}] if x['_id'] in body['userIds']]; return ok({})
    if p == '/users': return ok({'data': [{'_id': 'u7', 'displayName': 'Luigi Verdi'}], 'pagination': dati_finti.pg})
    if re.match(r'^/fipsas/f\d/concorrenti$', p) and m == 'POST': return ok({'_id': 'cNEW'}, 201)
    if re.match(r'^/fipsas/f\d/concorrenti/import$', p): return ok({'validi': 2, 'errori': [{'riga': 3, 'errore': 'Cognome mancante'}]} if body['dryRun'] else {'importati': 2})
    mc = re.match(r'^/fipsas/f\d/concorrenti/(c\d+)$', p)
    if mc and m == 'PATCH':
        for c in ST['conc']:
            if c['_id'] == mc.group(1): c.update(body)
        return ok({})
    if mc and m == 'DELETE': ST['conc'][:] = [c for c in ST['conc'] if c['_id'] != mc.group(1)]; return ok({})
    if re.match(r'^/fipsas/f\d/sorteggio$', p) and m == 'POST':
        ST['prova']['f2']['sorteggio'] = {'confirmedAt': '2026-12-29T09:00:00.000Z'}; return ok({'ok': True, 'settori': 3, 'conflittiSquadra': 1, 'settoreTecnico': None})
    mp = re.match(r'^/fipsas/f\d/pesate/(c\d+)$', p)
    if mp and m == 'PUT':
        for s in ST['cl']['settori']:
            for x in s['righe']:
                if x['id'] == mp.group(1): x.update(pesato=True, catture=body['catture'], catturaValide=body['catturaValide'], grammi=body['grammi'], conversione=body['grammi'], bonus=body['bonus'], punteggio=body['grammi'] + body['bonus']); s['pesati'] = sum(1 for y in s['righe'] if y['pesato'])
        return ok({})
    if mp and m == 'DELETE':
        for s in ST['cl']['settori']:
            for x in s['righe']:
                if x['id'] == mp.group(1): x.update(pesato=False, catture=0, grammi=0, punteggio=0, bonus=0, conversione=0); s['pesati'] = sum(1 for y in s['righe'] if y['pesato'])
        return ok({})
    ms = re.match(r'^/fipsas/f\d/settori/(\w)/(chiudi|riapri)$', p)
    if ms:
        for s in ST['cl']['settori']:
            if s['lettera'] == ms.group(1): s['chiuso'] = ms.group(2) == 'chiudi'
        return ok({})
    if re.match(r'^/fipsas/f\d/pdf$', p): ST['log'].append(('GET', p + '?' + u.query, None)); return r.fulfill(status=200, content_type='application/pdf', headers=CORS, body=b'%PDF-1.4\n1 0 obj<<>>endobj\ntrailer<<>>\n%%EOF')
    if re.match(r'^/fipsas/f\d/concorrenti$', p): return ok({'concorrenti': ST['conc'], 'squadreCompleteN': 7, 'societa': 4, 'senzaSquadra': 1, 'squadreIncomplete': []})
    if re.match(r'^/fipsas/f\d/classifiche$', p): return ok(ST['cl'])
    return ok(dati_finti.reply(m, p, 0))
def run(nome, f, off_dopo=False):
    nuovo()
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None, args=['--no-sandbox']); c = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='it-IT', timezone_id='Europe/Rome', service_workers='block')
        ls = {'fl_token': 'x', 'fl_user': json.dumps(me), 'fishlog_theme': 'light', 'fishlog_storage_notice_dismissed': '1'}
        c.add_init_script('if(!sessionStorage.getItem("i")){sessionStorage.setItem("i","1");for(const [k,v] of Object.entries(%s))localStorage.setItem(k,v)}' % json.dumps(ls))
        def rete(r):
            u = urlparse(r.request.url)
            if u.path.startswith('/api'): return api(r)
            return r.continue_() if u.hostname == 'localhost' else r.abort()
        c.route('**/*', rete); g = c.new_page(); errs = []; g.on('pageerror', lambda e: errs.append(str(e)[:150]))
        try: f(g, c); print('OK  ', nome, 'errori JS:', errs[:2])
        except Exception as e: g.screenshot(path=f'/tmp/tapg-{nome}.png'); print('FAIL', nome, str(e).split('\n')[0][:220], errs[:2], g.url)
        b.close()
def go(g, path): g.goto('http://localhost:4601' + path, wait_until='load'); g.wait_for_timeout(900)
def tap(g, name, exact=False):
    l = g.get_by_role('button', name=name, exact=exact).or_(g.get_by_role('link', name=name, exact=exact)).or_(g.get_by_role('radio', name=name, exact=exact)).or_(g.get_by_role('checkbox', name=name, exact=exact)); l.first.click(); g.wait_for_timeout(450)
def conferma(g, nome): g.locator('[aria-modal=true]').get_by_role('button', name=nome).click(); g.wait_for_timeout(500)
def txt(g, t): g.get_by_text(t).first.wait_for(timeout=4000)
def vedo(g, t): assert g.get_by_text(t).count() > 0, 'non vedo «%s»' % t
def inviato(m, rx): return [x for x in ST['log'] if x[0] == m and re.search(rx, x[1])]
def uno(m, rx): l = inviato(m, rx); assert l, 'non è partito %s %s: %s' % (m, rx, [(a, b) for a, b, _ in ST['log']]); return l[-1][2]

def t_crea(g, c):
    go(g, '/gare'); tap(g, 'Prepara una gara'); g.get_by_label('Manifestazione').fill('Coppa Primavera'); g.get_by_label('Prova nr.').fill('1'); tap(g, 'Crea la gara'); g.wait_for_timeout(600)
    b = uno('POST', r'^/fipsas$'); assert b['manifestazione'] == 'Coppa Primavera' and b['provaNumero'] == 1, b
    assert g.url.endswith('/gare/f9'), g.url; vedo(g, 'Coppa Primavera'); vedo(g, 'Cinque cose da fare')
def t_dati(g, c):
    go(g, '/gare/f2'); tap(g, 'Dati della gara'); g.get_by_label('Come si chiama?').fill('Trofeo Nuovo'); g.get_by_label('Quale società?').fill('Surf Club'); tap(g, 'Salva', True)
    b = uno('PATCH', r'^/fipsas/f2$'); assert b['manifestazione'] == 'Trofeo Nuovo' and b['societaOrganizzatrice'] == 'Surf Club', b
    assert g.url.endswith('/gare/f2'), g.url; vedo(g, 'Trofeo Nuovo')
def t_regole(g, c):
    go(g, '/gare/f2/regole'); g.get_by_role('button', name='Più uno').first.click(); g.get_by_role('button', name='Più uno').nth(1).click(); g.get_by_label('Punti per pesce').fill('60'); tap(g, 'Vedi le 7 regole'); vedo(g, 'ambiguo'); tap(g, 'Salva', True)
    b = uno('PATCH', r'^/fipsas/f2$'); r = b['regole']; assert r['concorrentiPerSettore'] == 9 and r['componentiPerSquadra'] == 4 and r['bonusPerCattura'] == 60, r
def t_regole_sorteggiata(g, c):
    go(g, '/gare/f1/regole'); assert g.get_by_role('button', name='Più uno').first.is_disabled(); vedo(g, 'Dopo il sorteggio non si cambia'); g.get_by_role('button', name='Più uno').nth(1).click(); tap(g, 'Salva', True)
    r = uno('PATCH', r'^/fipsas/f1$')['regole']; assert r.get('concorrentiPerSettore') is None and r['componentiPerSquadra'] == 4, r
def t_giudici(g, c):
    go(g, '/gare/f2/giudici'); vedo(g, 'Paola'); g.get_by_placeholder('Nome o email').fill('Lui'); g.wait_for_timeout(700); ST['extra'].append({'_id': 'u7', 'displayName': 'Luigi Verdi'}); tap(g, 'Aggiungi Luigi')
    assert 'u7' in uno('PUT', r'giudici$')['userIds']; vedo(g, 'Luigi Verdi'); tap(g, 'Togli Paola'); assert uno('PUT', r'giudici$')['userIds'] == ['u7']
def t_aggiungi(g, c):
    go(g, '/gare/f2/aggiungi'); g.get_by_label('Cognome').fill('Rossi'); g.get_by_label('Nome', exact=True).fill('Mario'); g.get_by_label('Società').fill('Molo'); tap(g, 'B', True); tap(g, 'Aggiungi', True)
    b = uno('POST', r'concorrenti$'); assert b['cognome'] == 'Rossi' and b['squadra'] == 'B' and b['societa'] == 'Molo', b
    g.get_by_label('Contenuto CSV').fill('Rossi, Mario, Molo, A\nBianchi, Anna, Molo, B\nVerdi, , Lenza, A'); g.wait_for_timeout(600); vedo(g, '2 righe vanno bene'); vedo(g, 'Cognome mancante')
    assert inviato('POST', r'import$')[-1][2]['dryRun'] is True; tap(g, 'Aggiungi queste 2 persone'); g.wait_for_timeout(500)
    assert inviato('POST', r'import$')[-1][2]['dryRun'] is False; assert g.url.endswith('/gare/f2/iscritti'), g.url
def t_aggiungi_bloccato(g, c):
    go(g, '/gare/f1/aggiungi'); vedo(g, 'Il sorteggio è confermato'); assert g.get_by_label('Cognome').count() == 0
def t_persona(g, c):
    go(g, '/gare/f2/iscritti'); tap(g, 'Mostra le altre'); vedo(g, 'Da soli'); tap(g, 'Paola'); vedo(g, 'Penalità più 5'); tap(g, 'Retrocesso'); tap(g, 'Salva', True)
    b = uno('PATCH', r'concorrenti/c2$'); assert b == {'stato': 'retrocesso'}, b; assert g.url.endswith('/iscritti'), g.url; g.get_by_placeholder('Cerca per nome').fill('Paola'); vedo(g, 'Retrocesso')
    tap(g, 'Paola'); tap(g, 'Togli dalla gara'); conferma(g, 'Togli dalla gara'); g.wait_for_timeout(500); assert inviato('DELETE', r'concorrenti/c2$')
def t_cerca(g, c):
    go(g, '/gare/f2/iscritti'); g.get_by_placeholder('Cerca per nome').fill('Sergio'); g.wait_for_timeout(300); vedo(g, 'Sergio'); assert g.get_by_text('Giulia').count() == 0
    g.get_by_placeholder('Cerca per nome').fill('zzz'); g.wait_for_timeout(300); vedo(g, 'Nessuno con questo nome')
def t_sorteggio(g, c):
    go(g, '/gare/f2/sorteggio'); tap(g, 'Fai il sorteggio'); g.wait_for_timeout(600); assert inviato('POST', r'sorteggio$')[-1][2] == {'conferma': False}
    vedo(g, 'Settore A'); vedo(g, 'stessa squadra'); tap(g, 'Rifai il sorteggio'); conferma(g, 'Rifai il sorteggio'); g.wait_for_timeout(500); assert inviato('POST', r'sorteggio$')[-1][2] == {'conferma': True}
    tap(g, 'Settore B'); vedo(g, 'Luca'); tap(g, 'Va bene, inizia a pesare'); assert g.url.endswith('/pesatura'), g.url
def t_pesata(g, c):
    go(g, '/gare/f1/pesatura'); tap(g, 'Settore B'); vedo(g, 'Tocca a lui o a lei'); vedo(g, '3 su 8'); tap(g, 'Sergio'); vedo(g, 'persona di 24')
    g.get_by_role('button', name='Più uno').first.click(); g.get_by_role('button', name='Più uno').first.click(); g.get_by_role('button', name='Più uno').first.click()  # 3 presi, 3 valgono
    assert g.get_by_label('Pesci che valgono').input_value() == '3'
    g.get_by_label('Quanto pesano in tutto?').fill('640'); vedo(g, '790'); vedo(g, 'Posto nel settore'); tap(g, 'Salva e vai al prossimo'); g.wait_for_timeout(700)
    b = uno('PUT', r'pesate/c12$'); assert (b['catture'], b['catturaValide'], b['grammi'], b['bonus']) == (3, 3, 640, 150), b
    assert 'c=c13' in g.url, g.url; vedo(g, '13ª persona di 24'); tap(g, 'Torna alla persona prima'); assert 'c=c12' in g.url; vedo(g, 'Annulla pesata')
    tap(g, 'Annulla pesata'); conferma(g, 'Annulla pesata'); g.wait_for_timeout(500); assert inviato('DELETE', r'pesate/c12$'); vedo(g, 'Tocca a lui o a lei')
def t_bonus_a_mano(g, c):
    go(g, '/gare/f1/pesatura?c=c12'); g.get_by_role('button', name='Più uno').first.click(); g.get_by_role('button', name='Più uno').first.click(); vedo(g, 'per ogni pesce che vale')
    g.get_by_label('Punti in più').fill('75'); vedo(g, 'Li hai scritti tu'); tap(g, 'Ricalcola'); assert g.get_by_label('Punti in più').input_value() == '100'
def t_niente_pesci(g, c):
    go(g, '/gare/f1/pesatura?c=c12'); tap(g, 'Niente pesci'); g.wait_for_timeout(600); b = uno('PUT', r'pesate/c12$'); assert (b['catture'], b['grammi'], b['bonus']) == (0, 0, 0), b; assert 'c=c13' in g.url
def t_pesata_offline(g, c):
    go(g, '/gare/f1/pesatura'); tap(g, 'Settore B'); tap(g, 'Sergio'); ST['off'] = True; g.evaluate('window.dispatchEvent(new Event("offline"))'); g.wait_for_timeout(300)
    g.get_by_role('button', name='Più uno').first.click(); g.get_by_label('Quanto pesano in tutto?').fill('500'); tap(g, 'Salva e vai al prossimo'); g.wait_for_timeout(900)
    assert not inviato('PUT', r'pesate'), 'è partita senza rete'; tap(g, 'Indietro'); g.wait_for_timeout(500); vedo(g, '(in attesa)'); vedo(g, 'In attesa: 1')
    ST['off'] = False; g.evaluate('window.dispatchEvent(new Event("online"))'); g.wait_for_timeout(2500)
    b = uno('PUT', r'pesate/c12$'); assert b['grammi'] == 500, b
def t_chiudi(g, c):
    go(g, '/gare/f1/pesatura'); tap(g, 'Settore B'); tap(g, 'Chiudi il settore B'); conferma(g, 'Chiudi il settore'); g.wait_for_timeout(600)
    assert inviato('POST', r'settori/B/chiudi'); vedo(g, 'Pesatura chiusa'); tap(g, 'Riapri il settore'); assert inviato('POST', r'settori/B/riapri'); vedo(g, 'Chiudi il settore B')
def t_giudice_solo_legge(g, c):
    ST['prova']['f1'].update(ruolo='judge', isJudge=False); go(g, '/gare/f1/pesatura'); tap(g, 'Settore B'); vedo(g, 'Le pesate le scrivono solo i giudici'); assert g.get_by_role('button', name='Sergio').count() == 0 and g.get_by_role('button', name='Chiudi il settore B').count() == 0
    go(g, '/gare/f1/iscritti'); assert g.get_by_role('link', name='Aggiungi persone').count() == 0; go(g, '/gare/f1/regole'); vedo(g, 'Solo chi organizza'); assert g.get_by_role('button', name='Salva', exact=True).count() == 0
    go(g, '/gare/f1'); assert g.get_by_text('Copia per la prossima prova').count() == 0
def t_classifica(g, c):
    go(g, '/gare/f1/classifiche'); vedo(g, 'Giulia Rossi'); tap(g, 'Squadre'); vedo(g, 'Penalità di ogni prova'); tap(g, 'Tutte le prove'); vedo(g, 'Posti:'); tap(g, 'Un settore'); tap(g, 'Settore B'); vedo(g, 'Luca')
    tap(g, 'Settori pieni'); vedo(g, '8/8'); tap(g, 'Oggi'); tap(g, 'Tutte le colonne'); assert g.get_by_role('columnheader', name='Conversione').count() == 0; tap(g, 'Un settore'); assert g.get_by_role('columnheader', name='Conversione').count() == 1
    tap(g, 'Stampa la classifica'); assert g.url.endswith('/stampa'), g.url
def t_stampa(g, c):
    go(g, '/gare/f1/stampa'); tap(g, 'Squadre'); tap(g, 'Aprilo grande'); g.wait_for_timeout(700); assert g.locator('iframe').count() == 1; vedo(g, 'Apri in una scheda')
    g.get_by_label('Direttore di gara').fill('Mario Rossi')
    with g.expect_download() as d: tap(g, 'Scarica il PDF')
    q = [x for x in ST['log'] if x[1].startswith('/fipsas/f1/pdf')][-1][1]; assert 'squadre' not in q.split('docs=')[1].split('&')[0] and 'giornata' in q and 'Mario' in q, q
def t_link(g, c):
    go(g, '/gare/f1/link'); vedo(g, 'Copia il link'); tap(g, 'No', True); g.wait_for_timeout(400); assert uno('PATCH', r'^/fipsas/f1$') == {'isPublic': False}; vedo(g, 'Tocca «Sì»'); tap(g, 'Sì', True); g.wait_for_timeout(400); assert uno('PATCH', r'^/fipsas/f1$') == {'isPublic': True}; vedo(g, 'Guarda la pagina')
def t_duplica(g, c):
    go(g, '/gare/f2'); tap(g, 'Copia per la prossima prova'); g.wait_for_timeout(1500); assert inviato('POST', r'duplica$'), ST['log']
def t_pubblica_senza_rete(g, c):
    go(g, '/gare/p/trofeo-inverno'); vedo(g, 'Giulia Rossi'); ST['off'] = True; g.reload(wait_until='load'); g.wait_for_timeout(1200); vedo(g, 'Giulia Rossi'); vedo(g, 'Offline: dati salvati')
def t_riapri_senza_rete(g, c):
    go(g, '/gare/f1/pesatura'); tap(g, 'Settore B'); vedo(g, 'Sergio'); ST['off'] = True; g.reload(wait_until='load'); g.wait_for_timeout(1500)
    vedo(g, 'Pesatura'); vedo(g, 'Sergio'); tap(g, 'Sergio'); g.get_by_role('button', name='Più uno').first.click(); tap(g, 'Salva e vai al prossimo'); g.wait_for_timeout(900); vedo(g, 'Gina'); assert not inviato('PUT', r'pesate')
    go(g, '/gare/f1'); vedo(g, 'Trofeo d'); vedo(g, 'Continua a pesare')
def t_pubblica_non_valida(g, c):
    go(g, '/gare/p/non-esiste'); vedo(g, 'Link non valido')

PROVE = {k[2:]: v for k, v in globals().items() if k.startswith('t_')}
if __name__ == '__main__':
    scelte = [a for a in sys.argv[1:] if not a.startswith('-')]
    for k, f in PROVE.items():
        if not scelte or k in scelte: run(k, f)
