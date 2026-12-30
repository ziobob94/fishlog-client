from act7 import *
with sync_playwright() as p:
    b=p.chromium.launch(); c=ctx(b)
    g=pg(c,'/meteo/giorno/2026-12-30'); r=[]
    for n in ('Giovedì','Domani','Oggi'):
        x=g.locator('main a, main button').filter(has_text=n); r.append(x.count())
        x.first.tap(); g.wait_for_timeout(800); r.append((g.locator('h1').inner_text(),g.url[-22:]))
    print('giorni',r)
    c6=ctx(b); c6.route('**/api/weather**',lambda r:r.fulfill(status=503,content_type='application/json',headers=CORS,body='{"error":"x"}')); c6.route('**/api/weather/**',lambda r:r.fulfill(status=503,content_type='application/json',headers=CORS,body='{"error":"x"}'))
    for port in (4601,4602):
        g=pg(c6,'/posti' if port==4601 else '/',port); g.wait_for_timeout(9000); t=g.inner_text('main').replace('\n',' | '); print(port, t[:700]); g.screenshot(path=f'/tmp/t2/err{port}.png',full_page=True)
    g=pg(c,'/meteo'); print('ore sulla prima riga',g.evaluate("()=>{const e=[...document.querySelectorAll('.wp-hr')];return e.filter(x=>x.offsetTop===e[0].offsetTop).length+' di '+e.length+' larghezza '+document.querySelector('.wp-hours').clientWidth}"))
    # chat raggiungibile da Amici
    g=pg(c,'/feed'); print('chat da Amici',g.locator('a[href="/chat"]:visible, button:visible:has-text("Messaggi"), button:visible:has-text("Chat")').count())
    b.close()
