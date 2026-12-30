import json,sys
sys.path.insert(0,'/home/claude/work/handoff/design-handoff/versione-semplice/controllo'); sys.dont_write_bytecode=True
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
from dati_finti import reply,me,ADESSO
CORS={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
log=[]
def ctx(b,w=390,h=844,corso=0,tel=True,posto=True,**k):
    c=b.new_context(viewport={'width':w,'height':h},is_mobile=tel,has_touch=tel,locale='it-IT',timezone_id='Europe/Rome',reduced_motion='reduce',service_workers='block',**k)
    ls={'fl_token':'x','fl_user':json.dumps(me),'fishlog_theme':'light','fishlog_storage_notice_dismissed':'1'}
    if posto: ls['fishlog_weather_place']=json.dumps({'name':'Senigallia','lat':43.72,'lng':13.22,'mode':'search'})
    c.add_init_script(f"for(const [k,v] of Object.entries({json.dumps(ls)}))if(!localStorage.getItem(k))localStorage.setItem(k,v)")
    c.add_init_script("""window.__sr=0;class SR{start(){window.__sr++;setTimeout(()=>this.onstart&&this.onstart(),10)}stop(){this.onend&&this.onend()}abort(){}addEventListener(){}};window.SpeechRecognition=SR;window.webkitSpeechRecognition=SR;""")
    def rete(r):
        u=urlparse(r.request.url)
        if u.path.startswith('/api'):
            if r.request.method not in('GET','OPTIONS'): log.append((r.request.method,u.path[4:],(r.request.post_data or '')[:260]))
            elif 'fishing' in u.path: log.append(('GET',u.path[4:]+'?'+u.query,''))
            body='' if r.request.method=='OPTIONS' else json.dumps(json.loads(r.request.post_data) if r.request.method=='PUT' and 'favorite' in u.path else reply(r.request.method,u.path[4:],corso))
            return r.fulfill(status=200,content_type='application/json',headers=CORS,body=body)
        return r.continue_() if u.hostname=='localhost' else r.abort()
    c.route('**/*',rete); return c
def pg(c,url,port=4601):
    g=c.new_page(); g.clock.set_fixed_time(ADESSO); g.on('pageerror',lambda e:print('  ERRORE',str(e)[:200])); g.goto(f'http://localhost:{port}{url}'); g.wait_for_timeout(1300); return g
