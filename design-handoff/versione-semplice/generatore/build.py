import os,json,re,shutil,sys
import lib
from lib import *
import screens3 as S
import screens6 as Z
from copertura import COP
def SS(l,*t):
    out=[]
    for k,x in enumerate(t,1):
        i=f'{l}{k}'; f=getattr(Z,i+'_',None) if (l=='H') else getattr(Z,i); f=f or getattr(Z,i); out.append((i,x,f))
    return out
SEC=[('A','Casa e mare','b-casa',SS('A','Casa','Casa, mentre peschi','Che tempo fa','Un altro giorno','I miei posti','Quale posto?','Il mare','Il vento','Altri numeri','Prossimi giorni','Ora per ora','I pesci oggi','Metti in ordine','La storia dei venti','Casa, mare agitato')),
('B','A pesca','b-pesca',SS('B','Dove peschi?','Appena iniziato','Giornata in corso','Che pesce hai preso?','Cerca un pesce','Quanto è grande?','Bravo!','Altri particolari','Com\'è andata?','Bella giornata!','Amo, piombo e filo','L\'ora non torna','Manca un pesce?')),
('C','Fishy','b-pesca',SS('C','Ti ascolto','Ci penso','Fatto!','Non ho capito','Scrivimi qui','Senza internet','Quale dici?','Dove peschi?','Annuncio pronto','Sono stanco','Annullato')),
('D','Le mie giornate','b-gior',SS('D','Le mie giornate','Una giornata','Un pesce','Cambia i dati','Quando e dove','Mare e tempo','Chi la vede?','Manda la giornata','Cancello?','Scegli le giornate','Tutti i numeri','Altro sul posto','Numeri precisi','Appunti','Quali gruppi?','Cosa vede chi la riceve','Foto e video','Esci senza salvare?','Foto grande')),
('E','I miei pesci','b-pesci',SS('E','I miei pesci','I miei numeri','Pesci del mare','La spigola','Classifica','Dove ho pescato','Dal più grande','Che mese?','Pesce protetto')),
('F','Amici','b-amici',SS('F','Amici','Cosa vuoi raccontare?','Il tuo racconto','Le risposte','La storia di Giulia','La tua storia','Messaggi','Parlo con Luca','I miei amici','Gruppi','A pesca insieme','Il profilo di Giulia','Cerca i racconti','Altro su un racconto','Chi viene?','La tua storia, dopo','Il tuo messaggio','Un gruppo di pesca','Nuovo gruppo di pesca','Nuova chat di gruppo','Gestisci la chat')),
('G','Mercatino','b-merc',SS('G','Mercatino','Un annuncio','Negozi vicini','La vetrina di un negozio','Vendi: che cosa?','Vendi: quanto costa?','Vendi: va bene così?','Quello che vendo','Registra il negozio','Trova quello giusto','Il mio annuncio','Negozi su FishLog','Su eBay','Come vuoi vendere?','La tua richiesta','La mia vetrina','Cosa ti interessa?')),
('H','Gare','b-gare',SS('H','Gare','Una gara, passo per passo','Chi partecipa','Sorteggio dei posti','Pesatura di una persona','Classifica','Dati della gara','Regole e punteggio','Giudici','Aggiungi persone','C\'è o non c\'è?','Pesatura del settore','Stampa','Link per tutti','La pagina per tutti')),
('I','Io e impostazioni','b-io',SS('I','Io','Scritte e colori','Avvisi','Chi vede le mie cose','Foto, nome e luogo','Entra','Crea il tuo profilo','Il mio profilo','Quali avvisi?','Password ed email','I miei dati e le regole','Cancello il profilo?','Password dimenticata?','Nuova password','Sul telefono','Vedi tutto')),
('M','Se qualcosa non va','b-merc',SS('M','Senza internet','Posizione spenta','Non si carica','Ancora niente','Stai ancora pescando?','Da sistemare','La prima volta')),
('N','Per chi gestisce','b-io',SS('N','Menu','Persone','Giornate','Negozi da controllare','Impostazioni del server','Leggi sulla pesca','Una legge')),
('P','Sul computer','b-casa',SS('P','Casa','Le mie giornate','Mercatino','Classifica completa'))]
import unicodedata
def slug(t):
    t=unicodedata.normalize('NFD',t).encode('ascii','ignore').decode(); return re.sub(r'[^A-Za-z0-9]+','-',t).strip('-')
for _,_,_,ss in SEC:
    for i,t,f in ss: lib.NAMES[i]=f'{i}-{slug(t)}.dc.html'
TIT={i:t for _,_,_,ss in SEC for i,t,f in ss}; FN={i:f for _,_,_,ss in SEC for i,t,f in ss}
# ---------------------------------------------------------------- tavole larghe
def W(inner,pad=56): return f'<div style="padding:{pad}px;display:flex;flex-direction:column;gap:36px">{inner}</div>'
def Mappa():
    hd=f'<div style="display:flex;align-items:center;gap:32px"><span style="flex:none">{rob("contento",190)}</span><div><div style="margin-bottom:18px">{S.logo(76)}</div><div style="font-size:28px;font-weight:700;max-width:30ch;line-height:1.3">Semplice per un bambino, comoda per un nonno. Qui trovi tutte le schermate, in ordine.</div></div></div>'
    def card(l,n,b,ss):
        rows=''.join(f'<a href="{lib.NAMES[i]}" style="display:flex;gap:12px;align-items:center;min-height:44px;font-size:19px;line-height:1.2;font-weight:700"><b style="width:46px;flex:none;font-weight:900;color:var(--fg2)">{i}</b>{t}</a>' for i,t,f in ss)
        return f'<section style="background:var(--{b});border-radius:32px;padding:22px 24px 24px"><div style="display:flex;align-items:center;gap:14px;margin-bottom:10px"><span class="o f" style="width:60px;height:60px;background:var(--sf);font-size:34px">{l}</span><h2 style="font-size:32px">{n}</h2></div>{rows}</section>'
    cols=[[0,2,7],[1,4,8],[3,6],[5]]
    order=[['A','B','C'],['D','E','M'],['F','H','P'],['G','I','N']]
    D={l:(l,n,b,ss) for l,n,b,ss in SEC}
    extra=f'<section style="background:#2a201a;color:#fff4e6;border-radius:32px;padding:22px 24px 24px"><div style="display:flex;align-items:center;gap:14px;margin-bottom:8px"><span class="o f" style="width:60px;height:60px;background:#ff8a5b;color:#2b1208;font-size:34px">L</span><h2 style="font-size:32px">Sera e scritte grandi</h2></div><div style="font-size:20px">Le schermate più usate con i colori della sera e con le scritte grandi.</div></section>'
    g=''.join('<div style="display:flex;flex-direction:column;gap:20px;min-width:0">'+''.join(card(*D[x]) for x in col)+(extra if k==1 else '')+'</div>' for k,col in enumerate(order))
    return W(hd+f'<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;align-items:start">{g}</div>')
def Stile():
    def sw(n,c,u,d=False): return f'<div style="display:flex;flex-direction:column;gap:8px"><span style="height:110px;border-radius:24px;background:{c};border:2px solid rgba(43,29,20,.14)"></span><b style="font-size:20px;font-weight:900">{n}</b><span style="font-size:17px;line-height:1.3">{c}<br>{u}</span></div>'
    base=''.join(sw(*x) for x in (('Crema','#fff8ef','Sfondo'),('Corallo','#c8431b','Il bottone da toccare'),('Verde mare','#0f6b72','Collegamenti e acqua'),('Sole','#f2a900','Cose nuove, avvisi'),('Bruno','#2b1d14','Le scritte'),('Azzurro Fishy','#0ea5e9','Solo Fishy e i pesci')))
    sec=''.join(sw(*x) for x in (('Casa','#cdeff0','Cielo'),('A pesca, Fishy','#ffdcb3','Alba'),('Giornate','#c6e9e2','Acqua'),('Amici','#ffd6c9','Corallo chiaro'),('Mercatino','#ffe6a1','Sole'),('Gare','#dcebc4','Erba')))
    ty='<div style="display:flex;flex-direction:column;gap:14px"><div><div class="f" style="font-size:44px;line-height:1.15;margin-bottom:6px">Che pesce hai preso?</div><div class="sm">Titoli: Fraunces 800, da 31 a 38</div></div><div><b style="font-size:21px;font-weight:900">Ho preso un pesce</b><div class="sm">Bottoni: Nunito 900, 21</div></div><div><span style="font-size:19px;font-weight:800">Spigola, 58 cm</span><div class="sm">Voci degli elenchi: Nunito 800, 19</div></div><div><span style="font-size:17px">Il gambero funzionava, mare calmo.</span><div class="sm">Testo: Nunito 600, 17. Mai sotto 15.</div></div></div>'
    bt=f'<div style="display:flex;flex-direction:column;gap:16px">{b1("Ho preso un pesce","plus")}{b2("Cambia i dati","pencil")}{b3("Salva senza foto")}{bd("Sì, cancella")}</div>'
    pz=f'<div style="display:flex;flex-direction:column;gap:16px">{chips(["Oggi","Quest\'anno","Tutto"],0)}<div class="l">{sino("Rimesso in acqua?",True)}</div>{dice("Dimmi cosa hai preso e lo scrivo io.")}</div>'
    fs=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px;font-size:19px;font-weight:900">{fish(k,128)}{k}</div>' for k in SP)
    ex=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px;font-size:18px;font-weight:800;text-align:center">{rob(e,118)}{t}</div>' for e,t in (('riposo','Ti aspetta'),('ascolta','Ti ascolta'),('pensa','Pensa'),('contento','È contento'),('perplesso','Non ha capito'),('offline','Senza internet'),('limite','È stanco')))
    s=lambda t,x: f'<section style="display:flex;flex-direction:column;gap:18px"><h2 style="font-size:36px">{t}</h2>{x}</section>'
    six=lambda x,n=6: f'<div style="display:grid;grid-template-columns:repeat({n},minmax(0,1fr));gap:18px">{x}</div>'
    return W(s('Colori di base',six(base))+s('Ogni parte dell\'app ha il suo colore',six(sec))+f'<div style="display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:44px;align-items:start">{s("Scritte",ty)}{s("Bottoni",bt)}{s("Scelte",pz)}</div>'+s('I pesci si riconoscono dal disegno',six(fs,8))+s('Fishy fa capire come sta',six(ex,7)))
def Parole():
    P=[('Uscita','Giornata'),('Nuova uscita','Inizia a pescare'),('Aggiungi cattura','Ho preso un pesce'),('Chiudi uscita','Ho finito'),('Modifica dati','Cambia i dati'),('Riepilogo','Com\'è andata'),('Statistiche','I miei numeri'),('Specie','Pesci del mare'),('Notifiche','Avvisi'),('Bacheca, Post','Amici, Racconto'),('Market, Annuncio','Mercatino, Vendi'),('Rilasciato','Rimesso in acqua'),('Visibilità','Chi la vede?'),('Impostazioni, Aspetto','Io, Scritte e colori')]
    pr=''.join(f'<div style="display:grid;grid-template-columns:minmax(0,1fr) 40px minmax(0,1.1fr);align-items:center;min-height:58px;border-top:2px solid var(--bd);font-size:20px"><span style="color:var(--mu)">{a}</span><span style="color:var(--pb);display:flex">{ic("chev",26)}</span><b style="font-weight:900">{b}</b></div>' for a,b in P)
    R=[('Una cosa per schermata','Un solo bottone rosso: è sempre quello giusto da toccare.'),('Sempre la parola','Ogni disegno ha la sua scritta accanto.'),('Bottoni grandi','Il principale è alto 68, gli altri almeno 48.'),('Si torna sempre indietro','«Indietro» è scritto, sempre in alto a sinistra.'),('Niente è perso','Resta scritto anche senza internet. Prima di cancellare si chiede.'),('Niente gesti segreti','Non serve trascinare o tenere premuto.'),('Fishy è sempre lì','In alto a destra. In Casa e mentre peschi ha il suo bottone «Dillo a Fishy».'),('Il difficile sta dietro','Esca, montatura, pressione: ci sono, ma dopo e solo se servono.')]
    rr=''.join(f'<div style="display:flex;gap:18px;align-items:flex-start"><span class="o f" style="width:54px;height:54px;background:var(--b-merc);font-size:28px">{k+1}</span><span><b style="font-size:23px;font-weight:900;display:block">{a}</b><span style="font-size:19px">{b}</span></span></div>' for k,(a,b) in enumerate(R))
    return W(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:start"><section><h2 style="font-size:40px;margin-bottom:16px">Le parole di tutti i giorni</h2>{pr}</section><section style="display:flex;flex-direction:column;gap:22px"><h2 style="font-size:40px">Le regole</h2>{rr}</section></div>')
def Perso():
    def link(c): return ' '.join(f'<a href="{lib.NAMES[x.strip()]}" class="o" style="display:inline-flex;min-width:50px;height:36px;padding:0 10px;border-radius:18px;background:var(--b-merc);font-weight:900;font-size:17px">{x.strip()}</a>' for x in c.split(','))
    def blk(t,rows): return f'<section class="c" style="padding:18px 20px;break-inside:avoid"><h2 style="font-size:28px;margin-bottom:8px">{t}</h2>'+''.join(f'<div style="display:flex;align-items:center;gap:12px;min-height:46px;padding:5px 0;border-top:2px solid var(--bd)"><span style="flex:1;font-size:18px;line-height:1.25">{a}</span><span style="display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end;max-width:180px">{link(c)}</span></div>' for a,c in rows)+'</section>'
    cols=[[0,3],[1,2,4],[5,7],[6,8]]
    g=''.join('<div style="display:flex;flex-direction:column;gap:20px;min-width:0">'+''.join(blk(*COP[k]) for k in c)+'</div>' for c in cols)
    n=sum(len(r) for _,r in COP)
    return W(f'<div><h1 style="font-size:52px">Niente è perso</h1><div style="font-size:24px;font-weight:700;margin-top:8px">Le {n} funzioni che l\'app ha oggi, e dove si trovano nella nuova versione.</div></div><div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;align-items:start">{g}</div>')
# ---------------------------------------------------------------- file
def doc(title,inner,h,w=390,theme=LIGHT,extra=''):
    st=f'width:{w}px;height:{h}px'; k='a dk' if theme==DARK else 'a'
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
{CSS}</style>
</helmet>
<div class="{k}" style="{st}">{inner}</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
nolink=lambda x: re.sub(r'<a([^>]*?) href="[^"]*"',r'<a\1',x)
def big(x):
    x=x.replace('class="n"','class="n bn"')
    return f'<div style="zoom:1.2;width:325px;display:flex;flex-direction:column;flex:1">{x}</div>'
BOARDS=[] # id,file,title,page,inner,w,theme
BOARDS+= [('0a','Main.dc.html','Tutte le schermate','inizio',Mappa(),1500,LIGHT),('0b','Colori-e-pezzi.dc.html','Colori, scritte, bottoni','inizio',Stile(),1500,LIGHT),('0c','Parole-e-regole.dc.html','Parole e regole','inizio',Parole(),1500,LIGHT),('0d','Niente-e-perso.dc.html','Niente è perso','inizio',Perso(),1900,LIGHT)]
for l,n,b,ss in SEC:
    for i,t,f in ss: BOARDS.append((i,lib.NAMES[i],f'{i} · {t}',l,f(),1280 if l=='P' else 390,LIGHT))
for k,i in enumerate(('A1','A2','B3','B4','C1','D2','F1','G1')): BOARDS.append((f'L{k+1}',f'L{k+1}-Sera-{slug(TIT[i])}.dc.html',f'L{k+1} · Sera: {TIT[i]}','L',nolink(FN[i]()),390,DARK))
for k,i in enumerate(('A1','B3','B6','C1','I2')): BOARDS.append((f'L{k+9}',f'L{k+9}-Grandi-{slug(TIT[i])}.dc.html',f'L{k+9} · Scritte grandi: {TIT[i]}','L',big(nolink(FN[i](1) if i=='I2' else FN[i]())),390,LIGHT))
PAGES=[('inizio','Inizia da qui')]+[(l,f'{l} · {n}') for l,n,_,_ in SEC]+[('L','L · Sera e scritte grandi')]
if __name__=='__main__':
    F='/home/claude/work/fonts/node_modules/@fontsource-variable/'
    LOC=f'''<style>@font-face{{font-family:Fraunces;src:url(file://{F}fraunces/files/fraunces-latin-full-normal.woff2);font-weight:100 900}}@font-face{{font-family:Nunito;src:url(file://{F}nunito/files/nunito-latin-wght-normal.woff2);font-weight:200 1000}}</style>'''
    from playwright.sync_api import sync_playwright
    H={};rep=[]
    os.makedirs('shots',exist_ok=True)
    JS='''()=>{const a=document.querySelector('.a');const out={h:Math.ceil(a.getBoundingClientRect().height),of:[],small:[],lo:[]};const R=a.getBoundingClientRect();
    const lum=c=>{const f=c.map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
    const P=s=>{const m=s.match(/[\\d.]+/g).map(Number);return m};
    for(const e of a.querySelectorAll('*')){const r=e.getBoundingClientRect();if(e.closest('svg'))continue;
     const own=[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim());
     if(own){const rg=document.createRange();rg.selectNodeContents(e);const q=rg.getBoundingClientRect();if(q.right>R.right+1||q.left<R.left-1)out.of.push('fuori: '+e.textContent.trim().slice(0,40));
      const cs=getComputedStyle(e);if(parseFloat(cs.fontSize)<15)out.small.push(cs.fontSize+' '+e.textContent.trim().slice(0,30));
      let b=e,bg=null;while(b&&b!==a.parentElement){const c=P(getComputedStyle(b).backgroundColor);if(c.length<4||c[3]>.75){bg=c;break}if(getComputedStyle(b).backgroundImage!='none')break;b=b.parentElement}
      if(bg){const x=lum(P(cs.color)),y=lum(bg);const k=(Math.max(x,y)+.05)/(Math.min(x,y)+.05);const big=parseFloat(cs.fontSize)>=24;if(k<(big?3:4.5))out.lo.push(k.toFixed(2)+' '+e.textContent.trim().slice(0,30))}}
     if(e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflow!='visible'&&e.clientWidth>0&&own)out.of.push('taglia: '+e.textContent.trim().slice(0,40));
     if((e.matches('a.b1,a.b2,.ch,button'))&&(r.right>R.right-2))out.of.push('bordo: '+e.textContent.trim().slice(0,40));
     if(e.matches('.b2,.b1,.c,.in')&&e.scrollWidth>e.clientWidth+2)out.of.push('stretto: '+e.textContent.trim().slice(0,40));
    }return out}'''
    only=set(sys.argv[1:])
    with sync_playwright() as p:
        b=p.chromium.launch(); 
        for i,f,t,pg_,inner,w,th in BOARDS:
            if only and i not in only: continue
            pg=b.new_page(viewport={'width':w,'height':844})
            open('_t.html','w').write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{LOC}<body><div class="{"a dk" if th==DARK else "a"}" style="width:{w}px;min-height:{844 if w==390 else 100}px">{inner}</div>')
            pg.goto('file:///home/claude/work/v2/_t.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(60)
            r=pg.evaluate(JS); H[i]=r['h']; 
            if r['of'] or r['small'] or r['lo']: rep.append((i,r['of'][:4],r['small'][:3],r['lo'][:4]))
            pg.set_viewport_size({'width':w,'height':r['h']}); pg.screenshot(path=f'shots/{i}.png'); pg.close()
    old=json.load(open('h.json')) if os.path.exists('h.json') else {}
    old.update(H); json.dump(old,open('h.json','w'))
    for r in rep: print(r)
    print(len(H),'schermate',{k:v for k,v in H.items()})

    # ------------------------------------------------ canvas
    if not only:
        R='/home/claude/work/v2/pub/project/'; shutil.rmtree('/home/claude/work/v2/pub',ignore_errors=True); os.makedirs(R)
        import datetime
        c={"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"FishLog, la versione semplice","launch":{"view":"canvas","page":"inizio"},"pages":[{"id":k,"name":n} for k,n in PAGES],"boards":{},"order":[],"notes":{},"designSystems":[]}
        for pid,pn in PAGES:
            bs=[x for x in BOARDS if x[3]==pid]; x=y=0; row=0; per=1 if pid=='inizio' else (6 if len(bs)==6 else 8 if pid=='L' else 2 if pid=='P' else 5)
            if pid=='inizio': per=2
            wmax=0
            for k,(i,f,t,_,inner,w,th) in enumerate(bs):
                if k and (k%per==0): x=0; y+=row+160; row=0
                h=H[i]+(4 if w==390 else 6)
                open(R+f,'w').write(doc(t,inner,h,w,th))
                e={"x":x,"y":y,"w":w,"h":h,"title":t,"page":pid}
                if 'href="' in inner and '.dc.html"' in inner: e["is_interactive"]=True
                c['boards'][f]=e; c['order'].append(f); x+=w+80; row=max(row,h); wmax=max(wmax,x-80)
            c['notes'][f't-{pid}']={"x":0,"y":-250,"text":pn,"kind":"title1","maxW":wmax,"page":pid}
        json.dump(c,open(R+'canvas.json','w'),ensure_ascii=False,indent=1)
        fs=os.listdir(R); print(len(fs),sum(os.path.getsize(R+f) for f in fs)//1024,'KB')
        import html.parser
        miss=[(f,m) for f in fs if f.endswith('.html') for m in re.findall(r'href="([^"]+\.dc\.html)"',open(R+f).read()) if m not in fs]; print('link rotti',miss[:5])
