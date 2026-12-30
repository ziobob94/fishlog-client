# Prove con tocchi veri (stato finto dell'API): python3 prove_tocchi.py [nome] [--offline]  (serve vite preview sulla 4601)
import sys, json, re, os, copy
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dati_finti
from dati_finti import me
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
CORS={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
OFF = '--offline' in sys.argv
ST={'ong':None,'patches':[],'posts':[]}
def api(r):
    u=urlparse(r.request.url); m=r.request.method; p=u.path[4:]
    if m=='OPTIONS': return r.fulfill(status=204,headers=CORS)
    if ST.get('off'): return r.abort()
    if m in ('POST','PATCH','PUT','DELETE'): ST.setdefault('calls',[]).append((m,p,r.request.post_data))
    def ok(b,s=200): r.fulfill(status=s,content_type='application/json',headers=CORS,body=json.dumps(b))
    if p=='/sessions' and m=='POST':
        b=json.loads(r.request.post_data); ST['posts'].append(b)
        s=dati_finti.s('s9','Senigallia','2026-12-30',[],'ongoing'); s.update(b); s['_id']='s9'; s['catches']=s.get('catches') or []; s['status']=b.get('status','ongoing'); ST['ong']=s; return ok(s,201)
    if re.match(r'^/sessions/s\d$',p) and m=='PATCH' and ST['ong']:
        b=json.loads(r.request.post_data); ST['patches'].append(b)
        for k,v in b.items(): ST['ong'][k]=v
        for i,c in enumerate(ST['ong'].get('catches',[])): c.setdefault('_id','c%d'%i)
        ST['ong']['totalCatches']=len(ST['ong'].get('catches',[]))
        if b.get('status')=='closed' or b.get('endTime'): ST['ong']['status']='closed'
        return ok(ST['ong'])
    if p=='/sessions/ongoing': return ok({'data':ST['ong'] if ST['ong'] and ST['ong']['status']=='ongoing' else None})
    if p=='/sessions/s9' and ST['ong'] and m=='GET': return ok(ST['ong'])
    if p=='/sessions/s9' and m=='DELETE': return ok({})
    if p.startswith('/media'): return ok({'url':'x','_id':'m1','media':[]})
    return ok(dati_finti.reply(m,p,0))
def run(nome, f):
    ST.update(ong=None,patches=[],posts=[],off=False,calls=[])
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None, args=['--no-sandbox']); c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,locale='it-IT',timezone_id='Europe/Rome',service_workers='block')
        ls={'fl_token':'x','fl_user':json.dumps(me),'fishlog_theme':'light','fishlog_storage_notice_dismissed':'1'}
        c.add_init_script('if(!sessionStorage.getItem("i")){sessionStorage.setItem("i","1");for(const [k,v] of Object.entries(%s))localStorage.setItem(k,v)}'%json.dumps(ls))
        def rete(r):
            u=urlparse(r.request.url)
            if u.path.startswith('/api'): return api(r)
            if u.hostname=='localhost': return r.continue_()
            return r.abort()
        c.route('**/*',rete); g=c.new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)[:150]))
        try:
            f(g,c); print('OK  ',nome, 'errori JS:',errs[:2])
        except Exception as e:
            g.screenshot(path=f'/tmp/tap-{nome}.png'); print('FAIL',nome,str(e).split('\n')[0][:200], errs[:2], g.url)
        b.close()
def go(g,path): g.goto('http://localhost:4601'+path,wait_until='load'); g.wait_for_timeout(900)
def tap(g,name,exact=False):
    if g.locator('.sheet').count(): g.wait_for_timeout(900)  # il foglio sta ancora entrando
    l=g.get_by_role('button',name=name,exact=exact).or_(g.get_by_role('link',name=name,exact=exact)); l.first.tap(); g.wait_for_timeout(450)
def txt(g,t): g.get_by_text(t).first.wait_for(timeout=4000)
def avvia(g,c):
    go(g,'/new'); g.get_by_text('Un altro posto').first.click(); g.wait_for_timeout(400); g.get_by_placeholder('Scrivi il nome del posto').fill('Senigallia'); g.wait_for_timeout(400); tap(g,'Inizia adesso'); g.wait_for_timeout(600); txt(g,'Ho preso un pesce')
    if OFF:  # il service worker del telefono ha già in cache le pagine: qui le carico prima di spegnere la rete
        tap(g,'Ho finito'); txt(g,'Com'); g.go_back(); g.wait_for_timeout(500); txt(g,'Ho preso un pesce')
def pesce(g,nome='Spigola',len_=None,foto=False):
    tap(g,'Ho preso un pesce'); tap(g,nome); g.wait_for_timeout(300)
    if len_:
        g.get_by_label('Quanto è lungo').fill(str(len_)) if g.get_by_label('Quanto è lungo').count() else None
    tap(g,'Avanti'); 
    tap(g,'Salva')
def t_start(g,c):
    if OFF: pass
    avvia(g,c); assert ST['ong'] or OFF
def t_pesce_senza(g,c):
    avvia(g,c); tap(g,'Ho preso un pesce'); tap(g,'Spigola'); tap(g,'Avanti'); 
    if OFF: ST.update(off=True); c.set_offline(False); g.evaluate("window.dispatchEvent(new Event('offline'))")
    tap(g,'Avanti'); tap(g,'Salva'); g.wait_for_timeout(700); txt(g,'Spigola'); assert ST['ong'] is None or len(ST['ong']['catches'])==1 or OFF
def t_pesce_misure(g,c):
    avvia(g,c); tap(g,'Ho preso un pesce'); tap(g,'Orata'); tap(g,'Avanti')
    g.get_by_label('Quanto è lungo').fill('36'); g.get_by_label('Quanto pesa').fill('0,8')
    if OFF: ST.update(off=True); c.set_offline(False); g.evaluate("window.dispatchEvent(new Event('offline'))")
    tap(g,'Avanti'); tap(g,'Salva'); g.wait_for_timeout(700); txt(g,'Orata'); g.get_by_text('36').first.wait_for(timeout=3000)
def t_modifica(g,c):
    t_pesce_misure(g,c); g.get_by_text('Orata').first.click(); g.wait_for_timeout(600); txt(g,'Cambia misure')
    tap(g,'Cambia misure'); g.get_by_label('Quanto è lungo').fill('40'); tap(g,'Avanti'); tap(g,'Salva'); g.wait_for_timeout(700); g.get_by_text('40').first.wait_for(timeout=3000)
def t_elimina(g,c):
    t_pesce_misure(g,c); g.get_by_text('Orata').first.click(); g.wait_for_timeout(600); tap(g,'Elimina questo pesce'); 
    g.wait_for_timeout(500)
    tap(g,'Elimina',True)
    g.wait_for_timeout(800); txt(g,'Ancora nessun pesce')
def t_chiudi(g,c):
    t_pesce_misure(g,c); tap(g,'Ho finito'); g.wait_for_timeout(500); txt(g,'Com')
    tap(g,re.compile('Ho finito')); g.wait_for_timeout(900); txt(g,'Bella giornata')

def t_esca(g,c):
    avvia(g,c); tap(g,'Ho preso un pesce'); tap(g,'Spigola'); tap(g,'Avanti'); tap(g,'Avanti'); tap(g,'Aggiungi esca, ora e note')
    txt(g,'Esca'); 
    if OFF: ST.update(off=True); c.set_offline(False); g.evaluate("window.dispatchEvent(new Event('offline'))")
    g.get_by_role('button',name=re.compile('Gambero|Verme|Artificiale|Altra',re.I)).first.click(); g.wait_for_timeout(300)
    tap(g,'Salva'); g.wait_for_timeout(800); txt(g,'Spigola')
    if not OFF: assert ST['patches'] and ST['patches'][-1]['catches'][0].get('baitUsed') or ST['patches'][-1]['catches'][0].get('bait'), ST['patches'][-1]
def t_ora_fuori(g,c):
    ST['ong']=dati_finti.s('s9','Senigallia','2026-12-28',[],'closed'); ST['ong']['endTime']='12:30'
    go(g,'/session/s9'); go(g,'/session/s9/catch/new'); tap(g,'Spigola'); tap(g,'Avanti'); tap(g,'Avanti'); tap(g,'Aggiungi esca, ora e note')
    g.locator('input[type=time]').first.fill('03:10'); g.wait_for_timeout(300)
    tap(g,'Salva'); g.wait_for_timeout(700); g.screenshot(path='/tmp/ora-%s.png'%('off' if OFF else 'on'))
    assert 'passo=ora' in g.url, g.url
    g.get_by_role('radio').first.click(); g.wait_for_timeout(300); 
    if OFF: ST.update(off=True); c.set_offline(False); g.evaluate("window.dispatchEvent(new Event('offline'))")
    tap(g,'Va bene'); g.wait_for_timeout(1200); print('   dopo Va bene:',g.url)
    if OFF: assert 'passo' not in g.url
    if not OFF: assert ST['patches'][-1].get('startTime')=='03:10', ST['patches'][-1]
def t_passata(g,c):
    go(g,'/new'); g.get_by_text('Un altro posto').first.click(); g.wait_for_timeout(400); g.get_by_placeholder('Scrivi il nome del posto').fill('Senigallia')
    if OFF: ST.update(off=True); c.set_offline(False); g.evaluate("window.dispatchEvent(new Event('offline'))")
    tap(g,'Ci sono già stato'); g.wait_for_timeout(600); g.screenshot(path='/tmp/passata-%s.png'%('off' if OFF else 'on'))
def t_avvio_rete(g,c):
    go(g,'/new'); g.get_by_text('Un altro posto').first.click(); g.wait_for_timeout(400); g.get_by_placeholder('Scrivi il nome del posto').fill('Senigallia')
    if OFF: ST.update(off=True); g.evaluate("window.dispatchEvent(new Event('offline'))")
    tap(g,'Inizia adesso'); g.wait_for_timeout(900); g.screenshot(path='/tmp/avvio-%s.png'%('off' if OFF else 'on')); print('   url',g.url)
def t_fishy(g,c):
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'falsosr.txt')).read(),globals()); g.add_init_script(FALSO_SR); dati_finti.SCENA_FISHY='fatto'
    ST['ong']=dati_finti.s('s9','Senigallia','2026-12-30',[],'ongoing')
    go(g,'/meteo'); g.locator('button[aria-label^="Parla con Fishy"]:not(aside *):visible').first.click(); g.wait_for_timeout(800)
    g.screenshot(path='/tmp/f1-%s.png'%OFF)
    # senza microfono nel browser di prova: deve proporre di scrivere
    g.get_by_role('button',name=re.compile('Preferisco scrivere',re.I)).first.click(); g.wait_for_timeout(400)
    g.locator('#fz-typed').fill("Ho preso una spigola da due chili")
    if OFF: ST.update(off=True); g.evaluate("window.dispatchEvent(new Event('offline'))")
    tap(g,'Manda a Fishy'); g.wait_for_timeout(1200); g.screenshot(path='/tmp/f2-%s.png'%OFF)
    g.get_by_text(re.compile('Fatto|Me lo sono segnato|Non c.è internet|Salvato',re.I)).first.wait_for(timeout=3000)
    tap(g,'Chiudi',True) if g.get_by_role('button',name='Chiudi',exact=True).count() else None
def t_altro(g,c):
    avvia(g,c); tap(g,'Ho preso un pesce'); tap(g,'Spigola'); tap(g,'Avanti'); tap(g,'Avanti'); tap(g,'Aggiungi esca, ora e note')
    g.get_by_role('button',name=re.compile('Gambero',re.I)).first.click(); tap(g,'Naturale')
    for ph,v in (('Ferma sul fondo, a galla...','a fondo'),('metri','40'),('largo, scogli...','largo'),('minuti','5'),("Dove di preciso, com'è andata...",'bella lotta')):
        g.get_by_placeholder(ph).fill(v)
    tap(g,'Salva'); g.wait_for_timeout(900)
    cc=ST['patches'][-1]['catches'][0]; print('   salvato:',{k:v for k,v in cc.items() if v not in (None,'',False)})
    for k in ('baitUsed','baitType','notes'): assert cc.get(k), k

# ── Lotto giornate-pesci ──
def chiamate(m,frag): return [c for c in ST['calls'] if c[0]==m and frag in c[1]]
def t_g_elenco(g,c):
    go(g,'/sessions'); txt(g,'Le mie giornate'); txt(g,'Bagno Corallo')
    tap(g,'Scegli data o tipo di pesca'); txt(g,'Scegli le giornate'); tap(g,'Spinning',True); tap(g,re.compile('Mostra')); g.wait_for_timeout(500)
    txt(g,'Bagno Corallo'); g.get_by_text('Bagno Corallo').first.click(); g.wait_for_timeout(700); assert '/session/s1' in g.url, g.url
def t_g_giornata(g,c):
    go(g,'/session/s1'); txt(g,'I pesci'); g.get_by_text('Spigola').first.click(); g.wait_for_timeout(600); assert 'pesce=' in g.url, g.url
    txt(g,'Correggi questo pesce'); tap(g,'Cancella',True); txt(g,'Cancello questo pesce?'); tap(g,'No, tienilo'); g.wait_for_timeout(400)
    assert not chiamate('PATCH','/sessions/'), ST['calls']
    tap(g,'Cancella',True); tap(g,'Sì, cancella'); g.wait_for_timeout(800); assert chiamate('PATCH','/sessions/s1'), ST['calls']
def t_g_numeri(g,c):
    go(g,'/session/s1'); tap(g,'Tutti i numeri'); txt(g,'Mare'); assert 'numeri=1' in g.url
    g.go_back(); g.wait_for_timeout(500); tap(g,'Foto e video della giornata'); txt(g,'Scatta'); assert 'foto=1' in g.url
def t_g_cambia(g,c):
    go(g,'/session/s1/edit'); txt(g,'Cambia i dati'); tap(g,'Appunti'); g.wait_for_timeout(300)
    g.locator('textarea').first.fill('Pesca di prova con le dita'); tap(g,'Salva'); g.wait_for_timeout(900)
    p=chiamate('PATCH','/sessions/s1'); assert p and 'Pesca di prova' in p[-1][2], ST['calls']
def t_g_esci_senza_salvare(g,c):
    go(g,'/session/s1'); tap(g,'Cambia',True); txt(g,'Cambia i dati'); tap(g,'Appunti'); g.locator('textarea').first.fill('xx'); tap(g,'Indietro',True); g.wait_for_timeout(500)
    txt(g,'Esci senza salvare'); assert not chiamate('PATCH','/sessions/s1'); tap(g,'Resta qui'); g.wait_for_timeout(300); txt(g,'Appunti')
def t_g_cancella_giornata(g,c):
    go(g,'/session/s1/edit'); tap(g,'Cancella questa giornata'); g.wait_for_timeout(400); txt(g,'Cancello questa giornata?'); tap(g,'No, tienila'); g.wait_for_timeout(300)
    assert not chiamate('DELETE','/sessions/s1'); tap(g,'Cancella questa giornata'); tap(g,re.compile('Sì, cancella')); g.wait_for_timeout(900); assert chiamate('DELETE','/sessions/s1'), ST['calls']
def t_g_condividi(g,c):
    go(g,'/session/s1'); tap(g,'Manda'); txt(g,'Manda la giornata'); txt(g,'Si vede'); txt(g,'Non si vede')
def t_g_fila(g,c):
    go(g,'/utenti/u1/catture'); txt(g,'I miei pesci'); tap(g,'Mettili in fila'); txt(g,'Dal più grande'); tap(g,'Lunghezza',True); g.wait_for_timeout(400)
    assert g.locator('a.sx-row').first.inner_text().startswith('1'), 'prima riga'
    tap(g,'Orata',True); g.wait_for_timeout(500); assert 'Sarago' not in g.locator('.sx-list').inner_text()
def t_g_mese(g,c):
    go(g,'/species'); txt(g,'A dicembre'); tap(g,'Cambia mese'); txt(g,'Che mese?'); g.get_by_role('radio',name='Marzo').click(); tap(g,'Mostra i pesci'); g.wait_for_timeout(600); txt(g,'A marzo')
def t_g_classifica(g,c):
    go(g,'/classifica'); txt(g,'Classifica'); tap(g,'Sempre',True); g.wait_for_timeout(500); txt(g,'Chi ha pescato di più, da sempre')
TESTS={k[2:]:v for k,v in globals().items() if k.startswith('t_')}
if __name__=='__main__':
    for n,f in TESTS.items():
        if len(sys.argv)>1 and not sys.argv[1].startswith('--') and sys.argv[1]!=n: continue
        run(n+(' (offline)' if OFF else ''),f)
