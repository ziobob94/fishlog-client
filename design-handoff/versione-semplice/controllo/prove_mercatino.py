# Prove con tocchi veri sul mercatino: python3 prove_mercatino.py [nome] [--offline]  (serve vite preview sulla 4601)
import sys, json, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dati_finti
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
CORS={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
OFF='--offline' in sys.argv
ST={'req':[],'off':False,'me':None}
def api(r):
    u=urlparse(r.request.url); m=r.request.method; p=u.path[4:]
    if m=='OPTIONS': return r.fulfill(status=204,headers=CORS)
    if ST['off']: return r.abort()
    def ok(b,s=200): r.fulfill(status=s,content_type='application/json',headers=CORS,body=json.dumps(b))
    body=r.request.post_data
    if m in('POST','PATCH','PUT','DELETE'):
        ST['req'].append((m,p,body if body and len(body)<2000 else '[file]'))
        if p=='/listings' and m=='POST': return ok({**dati_finti.LI[0],'_id':'l9'},201)
        if p.startswith('/listings/') and m in('PATCH','DELETE'): return ok({**dati_finti.LI[0],**(json.loads(body) if body and body[0]=='{' else {})})
        if p=='/seller/register' or p.startswith('/seller') or p.startswith('/listings/') or p.startswith('/media'): return ok({'ok':True,'media':[],'url':'x'})
    if p=='/auth/me' and ST['me']: return ok(ST['me'])
    return ok(dati_finti.reply(m,p,0))
def run(nome,f,me=None):
    ST.update(req=[],off=False,me=me)
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox']) if os.environ.get('CHROMIUM') else pw.chromium.launch()
        c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,locale='it-IT',timezone_id='Europe/Rome',service_workers='block')
        u=me or dati_finti.me
        ls={'fl_token':'x','fl_user':json.dumps(u),'fishlog_theme':'light','fishlog_storage_notice_dismissed':'1','fl-market-survey-done':'1'}
        c.add_init_script('if(!sessionStorage.getItem("i")){sessionStorage.setItem("i","1");for(const [k,v] of Object.entries(%s))localStorage.setItem(k,v)}'%json.dumps(ls))
        def rete(r):
            if urlparse(r.request.url).path.startswith('/api'): return api(r)
            if urlparse(r.request.url).hostname=='localhost': return r.continue_()
            return r.abort()
        c.route('**/*',rete); g=c.new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)[:150]))
        try: f(g,c); print('OK  ',nome+(' (offline)' if OFF else ''),'errori JS:',errs[:2])
        except Exception as e:
            g.screenshot(path=f'/tmp/mtap-{nome}.png'); print('FAIL',nome,str(e).split('\n')[0][:220],errs[:2],g.url)
        b.close()
def go(g,p): g.goto('http://localhost:4601'+p,wait_until='load'); g.wait_for_timeout(1000)
def tap(g,name,exact=False):
    l=g.get_by_role('button',name=name,exact=exact).or_(g.get_by_role('link',name=name,exact=exact)); l.first.click(); g.wait_for_timeout(500)
def txt(g,t): g.get_by_text(t).first.wait_for(timeout=4000)
def cut(c):
    if OFF: ST['off']=True; c.set_offline(True)
PNG=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','public','icons')
def t_pubblica(g,c):
    go(g,'/market/new'); txt(g,'Che cosa vendi')
    g.locator('#lf-title').fill('Canna da surf 4,20 m'); tap(g,'Avanti')
    txt(g,'Quanto costa'); tap(g,'Più'); tap(g,'Più'); g.get_by_role('radio',name='Canne').click()
    g.get_by_placeholder(re.compile('Genova|Città|posto|Dove',re.I)).first.fill('Fano') if g.get_by_placeholder(re.compile('Genova|Città|posto|Dove',re.I)).count() else None
    tap(g,'Avanti'); txt(g,'Va bene così')
    cut(g.context)
    tap(g,'Metti in vendita'); g.wait_for_timeout(900)
    if OFF:
        txt(g,'Non c')
        assert not ST['req'], ST['req']
        tap(g,'Torna a correggere'); g.get_by_text('Canna da surf').first.wait_for() if False else None
    else:
        post=[x for x in ST['req'] if x[0]=='POST' and x[1]=='/listings']; assert post, ST['req']
        d=json.loads(post[0][2]); assert d['title']=='Canna da surf 4,20 m' and d['price']>0, d
def t_indietro(g,c):
    go(g,'/market/new'); g.locator('#lf-title').fill('Mulinello'); tap(g,'Avanti'); txt(g,'Quanto costa'); g.go_back(); g.wait_for_timeout(700); txt(g,'Che cosa vendi')
    assert g.locator('#lf-title').input_value()=='Mulinello'
def t_senza_titolo(g,c):
    go(g,'/market/new'); tap(g,'Avanti'); txt(g,'Scrivi che cosa vendi')
def t_filtro(g,c):
    go(g,'/market'); txt(g,'Mercatino'); g.get_by_placeholder(re.compile('cerchi',re.I)).first.fill('canna'); g.keyboard.press('Enter'); g.wait_for_timeout(700)
    cut(c); tap(g,re.compile('Altre scelte')); txt(g,'Mostra')
def t_stato(g,c):
    go(g,'/market/l5'); txt(g,'Disponibile'); cut(c)
    g.get_by_role('radio',name=re.compile('Venduto')).first.click(); g.wait_for_timeout(900)
    if not OFF:
        p=[x for x in ST['req'] if x[0]=='PATCH']; assert p and 'sold' in p[0][2], ST['req']
    else: assert not ST['req']
def t_togli(g,c):
    go(g,'/market/l5'); txt(g,'Togli l'); cut(c); tap(g,re.compile("Togli l'annuncio")); g.wait_for_timeout(500)
    g.get_by_role('button',name=re.compile('^(Sì|Togli|Conferma|Elimina)',re.I)).last.click(); g.wait_for_timeout(900)
    if not OFF:
        assert any(x[0]=='DELETE' for x in ST['req']), ST['req']; assert '/market' in g.url
    else: assert not any(x[0]=='DELETE' for x in ST['req'])
def t_negozio(g,c):
    go(g,'/market?v=negozi'); txt(g,'Negozi su FishLog'); g.get_by_text('Pesca Rossi').first.click(); g.wait_for_timeout(900); txt(g,'dal 1985'); txt(g,'Scrivi')
def t_richiesta(g,c):
    me={**dati_finti.me,'sellerStatus':'none','shop':{'canPublish':False}}
    go(g,'/market/sell'); g.wait_for_timeout(500); g.get_by_text('Ho un negozio').first.click(); g.wait_for_timeout(300); tap(g,re.compile('Inizia a vendere')); g.wait_for_timeout(600)
    tap(g,re.compile('Manda la richiesta')); g.wait_for_timeout(500)
    assert g.locator('.fs-err,[role=alert]').count()>0 and not ST['req'], (ST['req'])
TESTS={k[2:]:v for k,v in globals().items() if k.startswith('t_')}
if __name__=='__main__':
    for n,f in TESTS.items():
        if len(sys.argv)>1 and not sys.argv[1].startswith('--') and sys.argv[1]!=n: continue
        run(n,f,dati_finti.me_for(2) if n=='richiesta' else None)
