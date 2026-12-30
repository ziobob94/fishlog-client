import copy
from act7 import *
import dati_finti as D
import act7
with sync_playwright() as p:
    b=p.chromium.launch()
    def prova(n,f):
        try: print(n,'->',f())
        except Exception as e: print(n,'-> FALLITO',str(e)[:260].replace('\n',' '))
    c=ctx(b)
    T=lambda g: g.inner_text('main').replace('\n',' | ')
    def a():
        log.clear(); g=pg(c,'/meteo'); g.get_by_role('button',name='Perché?').or_(g.get_by_role('link',name='Perché?')).first.tap(); g.wait_for_timeout(900); u=g.url; return u,[x[1] for x in log if 'fishing' in x[1]], g.locator('.fp-bars i').count(), 'non è disponibile' in T(g)
    prova('Perché? -> pesci oggi',a)
    def a():
        g=pg(c,'/meteo/pesci'); g.get_by_role('button',name='Come viene calcolata').tap(); g.wait_for_timeout(500); return g.locator('[role=dialog]').inner_text()[:120]
    prova('Come viene calcolata',a)
    def a():
        g=pg(c,'/meteo/ore'); n=g.locator('.hs-row').count(); g.get_by_role('button',name='Mostra le altre ore').tap(); g.wait_for_timeout(300); m=g.locator('.hs-row').count(); g.get_by_role('radio',name='48 ore').tap(); g.wait_for_timeout(300); g.get_by_role('button',name='Mostra le altre ore').tap(); g.wait_for_timeout(300); g.screenshot(path='/tmp/t2/ore48.png',full_page=True); return n,m,g.locator('.hs-row').count(), g.locator('.hs-day').all_inner_texts()
    prova('Ore',a)
    def a():
        g=pg(c,'/meteo/giorni'); g.get_by_role('radio',name='15').tap(); g.wait_for_timeout(300); n=g.locator('a[href*="/meteo/giorno/"]').count(); g.locator('a[href*="/meteo/giorno/"]').nth(2).tap(); g.wait_for_timeout(900); t=g.locator('h1').inner_text(); g.get_by_role('button',name='Tutti i numeri').tap(); g.wait_for_timeout(400); k=len(T(g)); g.screenshot(path='/tmp/t2/giorno-tutti.png',full_page=True); g.get_by_role('button',name='Indietro').tap(); g.wait_for_timeout(500); return n,t,k,g.url
    prova('Giorni',a)
    def a():
        g=pg(c,'/meteo/giorno/2026-12-30'); r=[]
        for n in ('Giovedì','Mercoledì'):
            g.locator('main a, main button').filter(has_text=n).first.tap(); g.wait_for_timeout(700); r.append((g.locator('h1').inner_text(),g.url[-10:]))
        return r
    prova('Giorno dopo e prima',a)
    def a():
        g=pg(c,'/meteo/vento'); g.get_by_role('button',name='SO: Libeccio').tap(); g.wait_for_timeout(200); t=g.locator('h2').first.inner_text(); g.get_by_role('button',name='Mostra anche i venti di mezzo').tap(); g.wait_for_timeout(300); k=g.locator('.ws-chip').count(); g.locator('.ws-chip').first.tap(); t2=g.locator('main h2').all_inner_texts(); g.screenshot(path='/tmp/t2/venti.png',full_page=True); g.get_by_text('La storia dei venti').tap(); g.wait_for_timeout(600); u=g.url; g.get_by_text('Scirocco',exact=True).tap(); g.wait_for_timeout(600); return t,k,t2,u,g.url,g.locator('main h2').all_inner_texts()
    prova('Venti',a)
    for x in ('mare','vento','numeri'):
        def a():
            g=pg(c,f'/meteo/{x}'); n=len(T(g)); g.get_by_role('button',name='Tutti i numeri').tap(); g.wait_for_timeout(500); g.screenshot(path=f'/tmp/t2/tutti-{x}.png',full_page=True); return n,len(T(g)), g.evaluate('document.documentElement.scrollWidth-innerWidth')
        prova(f'Tutti i numeri: {x}',a)
    def a():
        log.clear(); g=pg(c,'/posti/ordine'); g.locator('[data-act=down]').first.tap(); g.wait_for_timeout(600); o=g.locator('.po-name').all_inner_texts(); g.get_by_role('button',name='Rimuovi').or_(g.locator('.po-del')).first.tap(); g.wait_for_timeout(700); o2=g.locator('.po-name').all_inner_texts(); g.screenshot(path='/tmp/t2/tolto.png'); an=g.get_by_role('button',name='Annulla'); k=an.count(); an.first.tap() if k else None; g.wait_for_timeout(600); o3=g.locator('.po-name').all_inner_texts(); g.get_by_role('button',name='Fatto').tap(); g.wait_for_timeout(500); return o,o2,k,o3,g.url,len([x for x in log if x[0]=='PUT'])
    prova('Ordine, togli, annulla, fatto',a)
    def a():
        g=pg(c,'/posti'); g.locator('main').get_by_text('Aggiungi un posto').tap(); g.wait_for_timeout(600); u=g.url; g.get_by_text('Tirreno').tap(); g.wait_for_timeout(900); return u,g.url,g.locator('.ph-sub').inner_text()
    prova('Aggiungi un posto, Tirreno',a)
    def a():
        g=pg(c,'/'); g.get_by_role('button',name='Vedi tutto').tap(); g.wait_for_timeout(600); return [x.strip() for x in g.locator('aside a, nav a, [role=dialog] a').all_inner_texts() if x.strip()][:40]
    prova('Vedi tutto',a)
    # casi difficili
    W=copy.deepcopy(D.W); 
    def rip():
        D.W.clear(); D.W.update(copy.deepcopy(W))
    def a():
        D.W['marine']={'available':False}; r={}
        for u in ('/','/meteo','/meteo/mare','/meteo/giorni','/meteo/giorno/2026-12-30'):
            g=pg(c,u); g.screenshot(path=f'/tmp/t2/nomare{u.replace("/","_")}.png',full_page=True); r[u]=T(g)[:330]
        rip(); return '\n   '.join(f'{k}: {v}' for k,v in r.items())
    prova('Senza mare (lago)',a)
    def a():
        D.W['current'].update(windGust=None); D.W['marine'].update(waveHeight=None); r={}
        for u in ('/','/meteo','/meteo/mare'):
            g=pg(c,u); r[u]=T(g)[:300]
        rip(); return '\n   '.join(f'{k}: {v}' for k,v in r.items())
    prova('Dato onda e raffica mancante',a)
    def a():
        r=[]
        for d in (dict(windSpeed=35,windGust=40),dict(windSpeed=20,windGust=55)):
            D.W['current'].update(d); g=pg(c,'/'); r.append(g.locator('.fc-say').inner_text()); g=pg(c,'/meteo'); r.append(T(g)[:260]); rip()
        return r
    prova('Solo vento, solo raffiche',a)
    c5=ctx(b,posto=False)
    def a():
        r={}
        for u in ('/meteo','/meteo/mare','/meteo/ore','/meteo/pesci'):
            g=pg(c5,u); r[u]=T(g)[:200]
        return r
    prova('Nessun posto scelto',a)
    c6=ctx(b); c6.route('**/api/weather**',lambda r:r.fulfill(status=503,content_type='application/json',headers=CORS,body='{"error":"x"}'))
    def a():
        r={}
        for u in ('/','/meteo','/meteo/mare','/meteo/pesci','/posti'):
            g=pg(c6,u); g.wait_for_timeout(800); r[u]=T(g)[:230]
        return '\n   '.join(f'{k}: {v}' for k,v in r.items())
    prova('Meteo non risponde',a)
    D.FAV.clear()
    def a():
        r={}
        for u in ('/posti','/posti/ordine'):
            g=pg(c,u); r[u]=T(g)[:260]
        return r
    prova('Nessun posto salvato',a)
    b.close()
