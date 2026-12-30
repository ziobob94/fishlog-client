import json, itertools
ROB=json.load(open('/home/claude/work/v2/robot.json'))
_id=itertools.count(1)
LIGHT='--bg:#fff8ef;--sf:#ffffff;--sf2:#fdeedd;--bd:#f0dcc4;--bd2:#d3b48d;--fg:#2b1d14;--fg2:#4a3426;--mu:#6d5847;--pb:#c8431b;--onp:#ffffff;--ac:#0f6b72;--sun:#f2a900;--sunt:#7d5100;--sunb:#fff1c9;--ok:#2a7135;--okb:#e2f3df;--dg:#b3261e;--dgb:#fdeae6;--hi:#fbe3d8;--sky:#cdeff0;--b-casa:#cdeff0;--b-pesca:#ffdcb3;--b-gior:#c6e9e2;--b-pesci:#cfe6f5;--b-amici:#ffd6c9;--b-merc:#ffe6a1;--b-gare:#dcebc4;--b-io:#f3dfc8;--sk:#cdeff0;--su:#ffc93c;--w1:#6cc5c1;--w2:#3aa29f;--w3:#1f7f83;--shade:rgba(43,29,20,.55);--lip:rgba(80,20,0,.28)'
DARK='--bg:#1d1612;--sf:#2a201a;--sf2:#382b22;--bd:#4a3a2e;--bd2:#7d6652;--fg:#fff4e6;--fg2:#ead9c4;--mu:#c7b199;--pb:#ff8a5b;--onp:#2b1208;--ac:#5cd0d6;--sun:#f2a900;--sunt:#ffc857;--sunb:#3a2c10;--ok:#8fd99a;--okb:#1f3323;--dg:#ffb4ab;--dgb:#43201b;--hi:#4a2a1c;--sky:#1f3a3c;--b-casa:#1d3436;--b-pesca:#44291a;--b-gior:#1b3a36;--b-pesci:#1c3242;--b-amici:#4a261d;--b-merc:#40310f;--b-gare:#2a3820;--b-io:#3a2b20;--sk:#1a2c33;--su:#ffe3a3;--w1:#24555a;--w2:#1c464b;--w3:#15363b;--shade:rgba(8,5,3,.7);--lip:rgba(0,0,0,.4)'
CSS='body{margin:0}\n.a{'+LIGHT+'}\n.a.dk{'+DARK+'}\n'+'''.a{color:var(--fg);background:var(--bg);font-family:'Nunito',system-ui,sans-serif;font-size:17px;line-height:1.35;font-weight:600;width:390px;box-sizing:border-box;display:flex;flex-direction:column;overflow:hidden;position:relative}
.a *{box-sizing:border-box}
.a button,.a input,.a textarea{font-family:inherit;color:inherit;cursor:pointer}
.a a{color:inherit;text-decoration:none}
.a h1,.a h2,.a .f{font-family:'Fraunces',Georgia,serif;font-weight:800;font-variation-settings:"SOFT" 100;letter-spacing:-.01em;margin:0;line-height:1.1}
.i{fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;flex:none}
.a a:focus-visible,.a button:focus-visible{outline:3px solid var(--ac);outline-offset:3px}
.b1,.b2,.b3{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;border:0;text-align:center;line-height:1.15}
.b1{min-height:68px;border-radius:24px;background:var(--pb);color:var(--onp)!important;font-size:21px;font-weight:900;padding:10px 18px;box-shadow:0 5px 0 var(--lip)}
.b2{min-height:58px;border-radius:20px;background:var(--sf);border:2px solid var(--bd2);font-size:18px;font-weight:800;padding:8px 14px}
.b3{min-height:52px;background:transparent;color:var(--ac)!important;font-size:18px;font-weight:800;text-decoration:underline!important;text-underline-offset:4px}
.c{background:var(--sf);border:2px solid var(--bd);border-radius:24px;padding:16px}
.l{background:var(--sf);border:2px solid var(--bd);border-radius:24px;overflow:hidden}
.a .l>*+*{border-top:2px solid var(--bd)}
.r{display:flex;align-items:center;gap:14px;padding:12px 14px;min-height:76px;width:100%;text-align:left;background:transparent;border:0}
.r b{display:block;font-size:19px;font-weight:800;line-height:1.2}
.r .s{display:block;font-size:16px;color:var(--mu);font-weight:600;line-height:1.3}
.o{border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}
.ch{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:0 18px;border-radius:24px;border:2px solid var(--bd2);background:var(--sf);font-size:17px;font-weight:800;white-space:nowrap}
.ch.on{background:var(--fg);border-color:var(--fg);color:var(--bg)}
.lb{font-size:18px;font-weight:800;display:block;margin:0 0 8px}
.in{display:flex;align-items:center;gap:10px;min-height:60px;border-radius:18px;border:2px solid var(--bd2);background:var(--sf);padding:0 16px;font-size:19px;font-weight:700;width:100%}
.ph{color:var(--mu);font-weight:600}
.n{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));align-items:end;padding:8px 4px 16px;background:var(--sf);border-top:2px solid var(--bd);margin-top:auto}
.n a{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:62px;font-size:15px;font-weight:800;color:var(--fg2);border-radius:18px}
.n a.on{background:var(--hi);color:var(--fg)}
.n .o{width:66px;height:66px;background:var(--pb);color:var(--onp);margin-top:-32px;border:4px solid var(--sf);box-shadow:0 4px 0 var(--lip)}
.k{padding:12px 16px 20px;background:var(--sf);border-top:2px solid var(--bd);display:flex;flex-direction:column;gap:12px;margin-top:auto}
.m{padding:16px;display:flex;flex-direction:column;gap:16px}
.bn a{font-size:13px}
.sm{font-size:16px;color:var(--mu);font-weight:600}
.g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
@keyframes nuoto{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-5px) rotate(-2deg)}}
@keyframes eco{0%,100%{transform:scale(.88)}50%{transform:scale(1)}}
@media (prefers-reduced-motion:no-preference){.sw{animation:nuoto 3.2s ease-in-out infinite}.ec{animation:eco 1.8s ease-out infinite}}
'''
FONTS='''<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,800&family=Nunito:wght@600;700;800;900&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,700..800,0..100&display=swap" rel="stylesheet">'''
IC={'home':'M3 11.500 12 4l9 7.500M5.500 10v10h4.500v-6h4v6h4.500V10','cal':'M4 6h16v14H4zM4 10.500h16M8.500 3v4M15.500 3v4','fish':'M3 12c3-5 8-6 12-3l5.500-3v12L15 15c-4 3-9 2-12-3zM8 11.200h.01','sun':'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2.500v2M12 19.500v2M2.500 12h2M19.500 12h2M5.300 5.300l1.400 1.400M17.300 17.300l1.400 1.400M5.300 18.700l1.400-1.400M17.300 6.700l1.400-1.400',
'plus':'M12 5v14M5 12h14','minus':'M5 12h14','mic':'M12 3a3 3 0 0 1 3 3v6a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5 11a7 7 0 0 0 14 0M12 18v3','flag':'M5 21V4M5 5h13l-2.500 4L18 13H5','back':'m15 5-7 7 7 7','chev':'m9 5 7 7-7 7','down':'m5 9 7 7 7-7','users':'M9 11a3.200 3.200 0 1 0 0-6.400A3.200 3.200 0 0 0 9 11zM2.500 20c0-3.300 3-5.500 6.500-5.500s6.500 2.200 6.500 5.500M16 4.900a3.200 3.200 0 0 1 0 5.900M18 15c2.200.7 3.500 2.600 3.500 5','bag':'M5 8h14l-1 12H6zM9 8V7a3 3 0 0 1 6 0v1','check':'m5 12.500 5 5 9-11','x':'M6 6l12 12M18 6 6 18','camera':'M3.500 8H7l2-3h6l2 3h3.500v11.500h-17zM12 17a3.700 3.700 0 1 0 0-7.400 3.700 3.700 0 0 0 0 7.400z','wave':'M2 9c3-3 5 3 8 0s5 3 8 0 3-1 4-1M2 15c3-3 5 3 8 0s5 3 8 0 3-1 4-1','pencil':'M4 20h4L19 9l-4-4L4 16zM13 7l4 4','note':'M5 3.500h14v17H5zM8.500 8h7M8.500 12h7M8.500 16h4','search':'M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13zM20 20l-4.800-4.800','bell':'M6 16V11a6 6 0 0 1 12 0v5l1.500 2h-15zM10 21h4','gear':'M12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM12 2.500v3M12 18.500v3M2.500 12h3M18.500 12h3M5.300 5.300l2.100 2.100M16.600 16.600l2.100 2.100M5.300 18.700l2.100-2.100M16.600 7.400l2.100-2.100','heart':'M12 20S4 15 4 9.300A4.300 4.300 0 0 1 12 7a4.300 4.300 0 0 1 8 2.300C20 15 12 20 12 20z','chat':'M4 5h16v11H10l-5 4v-4H4z','pin':'M12 21s-7-6.300-7-11.500a7 7 0 0 1 14 0C19 14.700 12 21 12 21zM12 12a2.500 2.500 0 1 0 0-5 2.500 2.500 0 0 0 0 5z','phone':'M6 3.500h3.500l1.500 4.500-2 1.500a11 11 0 0 0 5.500 5.500l1.500-2 4.500 1.500V18c0 1.500-1 2.500-2.500 2.500C10.500 20.500 3.500 13.500 3.500 6 3.500 4.500 4.500 3.500 6 3.500z','lock':'M5.500 11h13v9.500h-13zM8 11V8a4 4 0 0 1 8 0v3','eye':'M2.500 12S6 5.500 12 5.500 21.500 12 21.500 12 18 18.500 12 18.500 2.500 12 2.500 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z','trash':'M4 7h16M9 7V4h6v3M6 7l1 13.500h10L18 7','share':'M12 15V3.500M7.500 7.500 12 3l4.500 4.500M5 12v8.500h14V12','image':'M3.500 5h17v14h-17zM3.500 16l5-5 4 4 3-3 5 5M15.500 9.500h.01','cup':'M7 4h10v6a5 5 0 0 1-10 0zM7 6H3.500c0 3 1.500 4.500 3.500 4.500M17 6h3.500c0 3-1.500 4.500-3.500 4.500M12 15v4M8 20.500h8','book':'M4 5c3-1.200 6-.8 8 1 2-1.800 5-2.200 8-1v14c-3-1.200-6-.8-8 1-2-1.800-5-2.200-8-1zM12 6v14','chart':'M5 20V12M12 20V5M19 20v-6','moon':'M20 14.500A8.500 8.500 0 0 1 9.500 4a8.500 8.500 0 1 0 10.500 10.500z','aa':'M3 19 8.500 5 14 19M5 14.500h7M20.500 19v-7M20.500 15.500a3 3 0 1 1-6 0 3 3 0 0 1 6 0z','wind':'M3 9h11a3 3 0 1 0-3-3M3 13h15a3 3 0 1 1-3 3M3 17h7a2 2 0 1 1-2 2','drop':'M12 3s6.500 7 6.500 11.500a6.500 6.500 0 0 1-13 0C5.500 10 12 3 12 3z','clock':'M12 3.500a8.500 8.500 0 1 0 0 17 8.500 8.500 0 0 0 0-17zM12 7.500V12l3 2.500','star':'m12 3.500 2.700 5.600 6.100.8-4.500 4.200 1.100 6.100L12 17.300l-5.400 2.900 1.100-6.100-4.500-4.200 6.100-.8z','hook':'M14 3v10a4.500 4.500 0 1 1-9 0v-2l3 2.500M14 3a1.500 1.500 0 1 0 .01 0','send':'M4 12 20.500 4 15 20.500l-3-7zM12 13.500 20.500 4','keys':'M3 6.500h18v11H3zM7 10.500h.01M11 10.500h.01M15 10.500h.01M8 14h8','print':'M7 8V3.500h10V8M7 17H3.500V8h17v9H17M7 14h10v6.500H7z','scale':'M4 20.500h16L18 9H6zM12 9V5M8.500 5h7M12 13v3','dice':'M4 4h16v16H4zM8.500 8.500h.01M15.500 8.500h.01M12 12h.01M8.500 15.500h.01M15.500 15.500h.01','link':'M10 14a4 4 0 0 0 5.700 0l3-3A4 4 0 0 0 13 5.300l-1 1M14 10a4 4 0 0 0-5.700 0l-3 3A4 4 0 0 0 11 18.700l1-1','store':'M4 10v10h16V10M3 9l2-5h14l2 5a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0zM10 20v-6h4v6','out':'M10 4H4.500v16H10M9 12h11.500M16.500 7.500 21 12l-4.500 4.500','wifi':'M3 3l18 18M5 12.500a10 10 0 0 1 4-2.300M2 9a15 15 0 0 1 4-2.600M19 12.500a10 10 0 0 0-3-2M22 9a15 15 0 0 0-11-3.700M12 19h.01M8.500 16a5 5 0 0 1 6 0','undo':'M8 5 4 9l4 4M4 9h10a5.500 5.500 0 0 1 0 11h-3','globe':'M12 3.500a8.500 8.500 0 1 0 0 17 8.500 8.500 0 0 0 0-17zM3.500 12h17M12 3.500c5 5 5 12 0 17M12 3.500c-5 5-5 12 0 17','up':'m5 15 7-7 7 7','key':'M8 11a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM11 12.500 20 4M16 8l3 3','reply':'M9 6 4 11l5 5M4 11h9a7 7 0 0 1 7 7','tag':'M3.500 12.500 12 4h8v8l-8.500 8.500zM16 8h.01','filter':'M4 7h16M7 12h10M10 17h4','thumb':'M7 11v9H4v-9zM7 11l4-7c1.500 0 2.500 1 2.500 2.500V10H19a2 2 0 0 1 2 2.300l-1.200 6A2 2 0 0 1 17.800 20H7','laugh':'M12 3.500a8.500 8.500 0 1 0 0 17 8.500 8.500 0 0 0 0-17zM8 9.500l2 1M16 9.500l-2 1M7.500 13.500h9a4.500 4.500 0 0 1-9 0z','wow':'M12 3.500a8.500 8.500 0 1 0 0 17 8.500 8.500 0 0 0 0-17zM8.800 9.500h.01M15.200 9.500h.01M12 13.500a2 2 0 1 0 0 4 2 2 0 0 0 0-4z','file':'M6 3.500h8l4.500 4.500v12.500H6zM14 3.500V8h4.500','video':'M3.500 6.500h12v11h-12zM15.500 11l5-3v8l-5-3','save':'M6 3.500h12v17l-6-4.500-6 4.500z','qr':'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 14h2v2h-2zM14 18h2v2h-2zM18 18h2v2h-2z','shield':'M12 3l7.500 3v5.500c0 4.500-3 8-7.500 9.500-4.500-1.500-7.500-5-7.500-9.500V6z','grid':'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z','list':'M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01','refresh':'M20 11a8 8 0 0 0-14.500-4L4 9M4 4v5h5M4 13a8 8 0 0 0 14.500 4L20 15M20 20v-5h-5','gauge':'M4 18a9 9 0 1 1 16 0M12 14l4-5','copy':'M8 8h12v12H8zM16 8V4H4v12h4','help':'M12 3.500a8.500 8.500 0 1 0 0 17 8.500 8.500 0 0 0 0-17zM9.500 9.500a2.500 2.500 0 1 1 3.700 2.200c-.8.500-1.200 1-1.200 2M12 16.800h.01'}
def ic(n,s=26,x=''): return f'<svg class="i" viewBox="0 0 24 24" width="{s}" height="{s}" style="{x}" aria-hidden="true"><path d="{IC[n]}"/></svg>'
def rob(e='riposo',s=96,cls=''): 
    v=ROB[e].replace('{S}',str(s)); return v.replace('<svg ',f'<svg class="{cls}" ',1) if cls else v
def o(content,s=52,bg='var(--sunb)',col='var(--fg)',x=''): return f'<span class="o" style="width:{s}px;height:{s}px;background:{bg};color:{col};{x}">{content}</span>'
def oi(n,bg='var(--sunb)',s=52,col='var(--fg)'): return o(ic(n,int(s*.52)),s,bg,col)
# ---- pesci: sagome diverse per specie ------------------------------------------------
SP={ # alto, basso, colore, pancia, coda
 'Spigola':(15,13,'#93a9b8','#f4f1ea','#7f95a5'),'Orata':(23,18,'#b9c3cc','#f7f2e6','#94a0ab'),'Sarago':(24,19,'#c3c9bd','#f6f3ea','#8d9587'),
 'Mormora':(18,14,'#d8c3a0','#fbf5e8','#b79b72'),'Triglia':(15,12,'#ec7d63','#fde0d2','#d35f45'),'Cefalo':(15,14,'#8d9a8f','#f1efe4','#717e74'),
 'Sgombro':(13,11,'#4f93a8','#eef4f1','#3a7788'),'Occhiata':(20,16,'#a7b4c4','#f3f3ee','#7a8798')}
def fish(k,w=84,rot=0):
    a,b,c,p,t=SP[k]; n=next(_id); L='#3a2418'
    body=f'M7 38C20 {38-a*1.42:.0f} 62 {38-a*1.35:.0f} 94 34L94 41C66 {40+b*1.32:.0f} 24 {40+b*1.32:.0f} 7 38Z'
    ex=''
    if k=='Orata': ex='<path d="M19 26q6-5 9-2" stroke="#f2a900" stroke-width="5"/><path d="M39 21q4 5 3 11" stroke="#5d5140" stroke-width="5" opacity=".7"/>'
    if k=='Sarago': ex=''.join(f'<path d="M{x} 10q5 26 0 54" stroke="#4a4f45" stroke-width="{w_}" opacity=".6"/>' for x,w_ in ((44,3.5),(55,3.5),(66,3.5),(77,3.5)))+'<path d="M90 26v22" stroke="#2b2a26" stroke-width="6"/>'
    if k=='Mormora': ex=''.join(f'<path d="M{x} 10v52" stroke="#8a6b3f" stroke-width="2" opacity=".65"/>' for x in range(36,92,7))
    if k=='Triglia': ex='<path d="M24 33C50 28 76 32 92 36" stroke="#f9c04a" stroke-width="3"/>'
    if k=='Sgombro': ex=''.join(f'<path d="M{x} 18q5 6 0 12q-4 4 1 7" stroke="#1e4452" stroke-width="2.600"/>' for x in range(36,90,9))
    if k=='Spigola': ex='<path d="M26 33C50 28 76 32 92 36" stroke="#5c7282" stroke-width="2.200"/>'
    if k=='Occhiata': ex='<path d="M88 26v22" stroke="#2b2a26" stroke-width="7"/>'
    if k=='Cefalo': ex='<path d="M30 30C52 25 76 30 92 35M28 37C52 34 76 36 92 38" stroke="#5d6a60" stroke-width="1.800"/>'
    barb=f'<path d="M15 46q2 8 8 10M19 47q3 6 8 7" fill="none" stroke="{L}" stroke-width="2" stroke-linecap="round"/>' if k=='Triglia' else ''
    top=38-a
    return (f'<svg width="{w}" height="{w*76/120:.0f}" viewBox="0 0 120 76" aria-hidden="true" style="display:block;flex:none;transform:rotate({rot}deg)"><defs><clipPath id="p{n}"><path d="{body}"/></clipPath></defs>'
     f'<path d="M91 37C99 32 106 24 114 18C110 31 110 44 114 57C106 51 99 43 91 38Z" fill="{t}" stroke="{L}" stroke-width="2.800" stroke-linejoin="round"/>'
     f'<path d="M36 {top+3}C44 {top-10} 66 {top-8} 78 {top+7}Z" fill="{t}" stroke="{L}" stroke-width="2.800" stroke-linejoin="round"/><path d="M58 {40+b-3}q4 10 14 9l2-12z" fill="{t}" stroke="{L}" stroke-width="2.800" stroke-linejoin="round"/>'
     f'<path d="{body}" fill="{c}"/><g clip-path="url(#p{n})" fill="none" stroke-linecap="round"><path d="M4 42C30 50 66 48 98 38V72H4Z" fill="{p}"/>{ex}</g>'
     f'<path d="{body}" fill="none" stroke="{L}" stroke-width="2.800" stroke-linejoin="round"/><path d="M31 {38-a*.72:.0f}q7 {a*.7:.0f} 1 {a*.72+b*.72:.0f}" fill="none" stroke="{L}" stroke-width="2" opacity=".45"/>'
     f'<path d="M40 40q10-3 15 4q-8 5-15-4z" fill="{t}" stroke="{L}" stroke-width="2" stroke-linejoin="round"/><circle cx="22" cy="34" r="4.600" fill="#fff" stroke="{L}" stroke-width="1.600"/><circle cx="21.500" cy="34.300" r="2.300" fill="{L}"/><path d="M9 40.500q5 3 9 .5" fill="none" stroke="{L}" stroke-width="2.200" stroke-linecap="round"/>{barb}</svg>')
def pic(k,w=76,h=68): return f'<span style="width:{w}px;height:{h}px;border-radius:18px;background:var(--sky);display:flex;align-items:center;justify-content:center;flex:none">{fish(k,w-12)}</span>'
def foto(k,h=200,r=24,cnt=None,w='100%',v=0):
    n=next(_id); sand=['#f0d3a4','#e8c492','#cfe3dc'][v%3]; back=['#8ed0cf','#7cc0c9','#5fb0b4'][v%3]
    c=f'<span style="position:absolute;right:10px;top:10px;background:rgba(43,29,20,.82);color:#fff;border-radius:16px;padding:5px 12px;font-size:15px;font-weight:800">{cnt}</span>' if cnt else ''
    return (f'<div role="img" aria-label="Foto di esempio: {k}" style="position:relative;width:{w};height:{h}px;border-radius:{r}px;overflow:hidden;background:{back};flex:none"><svg width="100%" height="100%" viewBox="0 0 358 200" preserveAspectRatio="xMidYMid slice" style="position:absolute;inset:0" aria-hidden="true"><path d="M0 70q45-14 90 0t90 0 90 0 90 0V200H0Z" fill="{sand}"/><path d="M0 62q45-14 90 0t90 0 90 0 90 0" fill="none" stroke="#fff" stroke-width="7" opacity=".8"/><g fill="#a97b48" opacity=".45"><circle cx="40" cy="170" r="3"/><circle cx="110" cy="184" r="2"/><circle cx="300" cy="120" r="3"/><circle cx="330" cy="176" r="2.500"/><circle cx="220" cy="182" r="2"/></g><ellipse cx="180" cy="158" rx="110" ry="10" fill="#7a5730" opacity=".25"/></svg>'
            f'<span style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;padding-top:{int(h*.12)}px">{fish(k,int(min(h*1.15,240)),-6)}</span>{c}</div>')
# ---- pezzi ------------------------------------------------------------------------------
def A(href): return f' href="{href}"' if href else ''
def b1(t,i=None,h=None): return f'<a class="b1"{A(h)}>{ic(i,30,"stroke-width:2.800") if i else ""}{t}</a>'
def b2(t,i=None,h=None,x=''): return f'<a class="b2" style="{x}"{A(h)}>{ic(i,24) if i else ""}{t}</a>'
def b3(t,h=None): return f'<a class="b3"{A(h)}>{t}</a>'
def bd(t,i='trash',h=None): return f'<a class="b2" style="color:var(--dg);border-color:var(--dg)"{A(h)}>{ic(i,24)}{t}</a>'
def row(left,t,s='',h=None,right='chev',x=''):
    rr=ic(right,24,'color:var(--mu)') if right in IC else right
    ss=f'<span class="s">{s}</span>' if s else ''
    tg='div' if '<a' in rr or '<button' in rr else 'a'
    return f'<{tg} class="r" style="{x}"{A(h) if tg=="a" else ""}>{left}<span style="flex:1;min-width:0"><b>{t}</b>{ss}</span>{rr}</{tg}>'
def L(*rows): return f'<div class="l">{"".join(rows)}</div>'
def C(*x,st=''): return f'<div class="c" style="{st}">{"".join(x)}</div>'
def M(*x,g=16): return f'<main class="m" style="gap:{g}px">{"".join(x)}</main>'
def K(*x): return f'<div class="k">{"".join(x)}</div>'
def H2(t,extra=''): return f'<div style="display:flex;align-items:baseline;justify-content:space-between;gap:10px"><h2 style="font-size:24px">{t}</h2>{extra}</div>'
def chips(items,on=0,wrap=True,links=None):
    return f'<div style="display:flex;gap:8px;{"flex-wrap:wrap" if wrap else "overflow:hidden"}">'+''.join(f'<a class="ch{" on" if k==on else ""}"{A(links[k] if links else None)}>{t}</a>' for k,t in enumerate(items))+'</div>'
def field(label,val='',ph='',icon=None,hint=''):
    v=val or f'<span class="ph">{ph}</span>'
    i=ic(icon,24,'color:var(--ac)') if icon else ''
    hh=f'<div class="sm" style="margin-top:6px">{hint}</div>' if hint else ''
    return f'<div><span class="lb">{label}</span><div class="in">{i}<span style="flex:1;min-width:0">{v}</span></div>{hh}</div>'
def sino(label,on=True,sub=''):
    s=f'<span class="s">{sub}</span>' if sub else ''
    a='background:var(--fg);color:var(--bg)'; b='color:var(--mu)'
    return f'<div class="r"><span style="flex:1;min-width:0"><b>{label}</b>{s}</span><span role="group" aria-label="{label}" style="display:flex;border:2px solid var(--bd2);border-radius:22px;overflow:hidden;flex:none;font-weight:900;font-size:17px"><button style="border:0;background:none;min-width:50px;min-height:48px;font-size:17px;font-weight:900;{a if on else b}">Sì</button><button style="border:0;background:none;min-width:50px;min-height:48px;font-size:17px;font-weight:900;{b if on else a}">No</button></span></div>'
def note(t,i='help',kind='sun'):
    bg,cl={'sun':('var(--sunb)','var(--sunt)'),'ok':('var(--okb)','var(--ok)'),'dg':('var(--dgb)','var(--dg)'),'sky':('var(--sky)','var(--ac)')}[kind]
    return f'<div style="display:flex;gap:12px;align-items:flex-start;background:{bg};border-radius:20px;padding:14px 16px;font-size:17px;font-weight:700;line-height:1.35"><span style="color:{cl};display:flex">{ic(i,26)}</span><span style="flex:1;min-width:0">{t}</span></div>'
def dice(t,e='riposo',h=None,s=76):
    return f'<a{A(h)} style="display:flex;align-items:center;gap:10px;background:var(--b-pesca);border-radius:26px 26px 26px 8px;padding:12px 16px 12px 10px"><span style="flex:none;display:flex">{rob(e,s,"sw")}</span><span style="flex:1;min-width:0;font-size:19px;font-weight:800;line-height:1.3">{t}</span></a>'
AVC={'M':('#c8431b','#fff'),'L':('#0f6b72','#fff'),'G':('#ffc93c','#2b1d14'),'S':('#2a7135','#fff'),'P':('#8a4b2a','#fff'),'N':('#f7a48b','#2b1d14')}
def av(name,s=52):
    a,b=AVC.get(name[0],('#6d5847','#fff')); return f'<span class="o" style="width:{s}px;height:{s}px;background:{a};color:{b};font-weight:900;font-size:{int(s*.44)}px">{name[0]}</span>'
def top(title,sub='',band='gior',back=None,fishy=True,extra='',size=34):
    F={'f':None}
    left=f'<a{A(back)} style="display:inline-flex;align-items:center;gap:6px;min-height:50px;padding:0 18px 0 10px;border-radius:25px;background:var(--sf);font-size:17px;font-weight:800;border:2px solid var(--bd2)">{ic("back",24)}Indietro</a>' if back is not None else '<span></span>'
    fb=f'<a{A(LINK("C1"))} style="display:flex;align-items:center;gap:6px;min-height:50px;padding:0 14px 0 4px;border-radius:25px;background:var(--sf);font-size:17px;font-weight:800;border:2px solid var(--bd2)">{rob("riposo",40)}Fishy</a>' if fishy else ''
    s=f'<div style="font-size:18px;font-weight:700;color:var(--fg2);margin-top:4px">{sub}</div>' if sub else ''
    if back is None and fishy:
        head=f'<div style="display:flex;align-items:flex-start;gap:10px"><div style="flex:1;min-width:0"><h1 style="font-size:{size}px;overflow-wrap:break-word">{title}</h1>{s}</div>{fb}</div>'
    else:
        head=(f'<div style="display:flex;justify-content:space-between;align-items:center">{left}{fb}</div>' if (back is not None or fishy) else '')+f'<div><h1 style="font-size:{size}px;overflow-wrap:break-word">{title}</h1>{s}</div>'
    return f'<header><div style="background:var(--b-{band});padding:16px 16px 6px;display:flex;flex-direction:column;gap:12px">{head}{extra}</div>{wave(f"var(--b-{band})")}</header>'
def wave(col): return f'<svg viewBox="0 0 390 20" preserveAspectRatio="none" width="100%" height="20" style="display:block" aria-hidden="true"><path d="M0 0H390V9C357 20 325 20 292 10S228 0 195 10 130 20 97 10 33 0 0 10Z" fill="{col}"/></svg>'
def nav(on='Casa'):
    h=''
    for i,l,t in (('home','Casa','A1'),('cal','Giornate','D1'),('fish','Pesca','B1'),('users','Amici','F1'),('bag','Mercatino','G1')):
        h+=f'<a{A(LINK(t))}><span class="o">{ic("fish",36)}</span>{l}</a>' if l=='Pesca' else f'<a class="{"on" if l==on else ""}"{A(LINK(t))}{" aria-current=page" if False else ""}>{ic(i,28)}{l}</a>'
    return f'<nav class="n" aria-label="Menu principale">{h}</nav>'
def passi(n,tot,back=None):
    seg=''.join(f'<span style="flex:1;height:12px;border-radius:6px;background:{"var(--pb)" if k<n else "var(--bd)"}"></span>' for k in range(tot))
    return f'<div style="display:flex;align-items:center;gap:12px;padding:16px 16px 0"><a{A(back)} style="display:inline-flex;align-items:center;gap:6px;min-height:50px;padding:0 18px 0 10px;border-radius:25px;background:var(--sf);font-size:17px;font-weight:800;border:2px solid var(--bd2)">{ic("back",24)}Indietro</a><span style="flex:1;display:flex;gap:6px">{seg}</span><b style="font-size:17px;white-space:nowrap">{n} di {tot}</b></div>'
def step(label,val,unit,hint=''):
    h=f'<div class="sm" style="text-align:center;margin-top:4px">{hint}</div>' if hint else ''
    b=lambda i,l:f'<button aria-label="{l}: {label}" class="o" style="width:72px;height:72px;border:3px solid var(--pb);background:var(--sf);color:var(--pb)">{ic(i,38,"stroke-width:3.200")}</button>'
    return f'<div class="c" style="padding:14px"><span class="lb" style="margin-left:4px">{label}</span><div style="display:flex;align-items:center;justify-content:space-between;gap:6px">{b("minus","Meno")}<span style="text-align:center;white-space:nowrap"><span class="f" style="font-size:52px;line-height:1">{val}</span> <span style="font-size:22px;font-weight:900">{unit}</span></span>{b("plus","Più")}</div>{h}</div>'
def scelta(t,s,i,on=False,h=None,bg='var(--sunb)'):
    m=o(ic('check',24,'stroke-width:3.200'),38,'var(--pb)','var(--onp)') if on else f'<span class="o" style="width:38px;height:38px;border:3px solid var(--bd2)"></span>'
    return f'<a class="r" role="radio" aria-checked="{"true" if on else "false"}"{A(h)} style="border:{"3px solid var(--pb)" if on else "2px solid var(--bd)"};border-radius:24px;background:{"var(--hi)" if on else "var(--sf)"};min-height:84px">{oi(i,bg) if i else ""}<span style="flex:1;min-width:0"><b>{t}</b><span class="s"{" style=color:var(--fg2)" if on else ""}>{s}</span></span>{m}</a>'
def stelle(n,s=40,tot=5):
    return '<span role="img" aria-label="%d stelle su 5" style="display:inline-flex;gap:%dpx">'%(n,4 if s<34 else 8)+''.join(f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true"><path d="{IC["star"]}" fill="{"#f2a900" if k<n else "none"}" stroke="{"#9a6500" if k<n else "var(--bd2)"}" stroke-width="1.800" stroke-linejoin="round"/></svg>' for k in range(tot))+'</span>'
def pescetti(n,s=30):
    p='M2 12c3.500-5.500 9-6.500 13-3l6.500-3.500v13L15 15c-4 3.500-9.500 2.500-13-3z'
    return f'<span role="img" aria-label="{n} pesci su 5" style="display:inline-flex;gap:5px">'+''.join(f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true"><path d="{p}" fill="{"#0ea5e9" if k<n else "none"}" stroke="{"#0b4a73" if k<n else "var(--bd2)"}" stroke-width="1.800" stroke-linejoin="round"/></svg>' for k in range(5))+'</span>'
def mappa(h=190,pins=((195,96,1),),r=24):
    ps=''.join(f'<g transform="translate({x} {y})"><path d="M0 0s-15-13-15-25a15 15 0 0 1 30 0C15-13 0 0 0 0z" fill="{"#c8431b" if m else "#0f6b72"}" stroke="#fff" stroke-width="3"/><circle cy="-25" r="5.500" fill="#fff"/></g>' for x,y,m in pins)
    return f'<div role="img" aria-label="Mappa di esempio" style="height:{h}px;border-radius:{r}px;overflow:hidden;border:2px solid var(--bd2)"><svg width="100%" height="100%" viewBox="0 0 358 190" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="358" height="190" fill="#9fdcdb"/><path d="M0 84C60 70 90 110 150 100s80-40 130-34 60 10 78 4V190H0Z" fill="#f6e3bd"/><path d="M0 100C60 88 92 126 152 116s80-38 130-32 58 8 76 4V190H0Z" fill="#dfeac6"/><path d="M0 150q90-26 180-10t178-14M120 190q10-50 34-74M262 190q-6-60 10-104" fill="none" stroke="#fff" stroke-width="7"/><g stroke="#fff" stroke-width="3" fill="none" opacity=".7" stroke-linecap="round"><path d="M40 34q9-7 18 0t18 0M230 24q9-7 18 0t18 0M130 56q9-7 18 0t18 0"/></g>{ps}</svg></div>'
def sheet(inner,h=640): return f'<div style="position:absolute;inset:0;background:var(--shade)"></div><section role="dialog" style="position:absolute;left:0;right:0;bottom:0;background:var(--bg);border-radius:34px 34px 0 0;padding:18px 16px 26px;display:flex;flex-direction:column;gap:16px">{inner}</section>'
NAMES={}
def LINK(i): return NAMES.get(i)

def righe(*it): # voce / valore, sola lettura
    return '<div class="l">'+''.join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:14px;padding:12px 16px;min-height:50px"><span style="font-size:17px;color:var(--fg2)">{a}</span><b style="font-size:18px;font-weight:800;text-align:right">{b}</b></div>' for a,b in it)+'</div>'
def grp(label,items,on=0): return f'<div><span class="lb">{label}</span>{chips(items,on)}</div>'
def area(label,val='',ph='',h=108): return f'<div><span class="lb">{label}</span><div class="in" style="min-height:{h}px;align-items:flex-start;padding-top:16px;line-height:1.35"><span class="{"" if val else "ph"}">{val or ph}</span></div></div>'
def tab(t,s,bg='var(--sf)'): return f'<div class="c" style="text-align:center;padding:12px 6px;background:{bg}"><div class="f" style="font-size:30px">{t}</div><b style="font-size:16px">{s}</b></div>'
def onda(v,labs,unit,col='var(--w2)',h=120,mark=None,w=326,lbl=''):
    m=max(v); n=len(v); st=w/(n-1); q=min(v)*(1 if min(v)>500 else 0)-(3 if min(v)>500 else 0); P=[(i*st,h-14-((x-q)/(m-q))*(h-46)) for i,x in enumerate(v)]
    d='M%.0f %.0f'%P[0]+''.join(' C%.0f %.0f %.0f %.0f %.0f %.0f'%(P[i-1][0]+st/2,P[i-1][1],p[0]-st/2,p[1],p[0],p[1]) for i,p in enumerate(P) if i)
    k=v.index(m) if mark is None else mark; x=min(max(P[k][0],34),w-34)
    lb=''.join(f'<text x="{0 if i==0 else w if i==len(labs)-1 else i*w/(len(labs)-1):.0f}" y="{h+16}" text-anchor="{'start' if i==0 else 'end' if i==len(labs)-1 else 'middle'}" font-size="15" font-weight="800" fill="var(--mu)">{t}</text>' for i,t in enumerate(labs))
    return f'<svg viewBox="0 0 {w} {h+22}" width="100%" style="overflow:visible" role="img" aria-label="{lbl}"><path d="{d} L{w} {h} L0 {h}Z" fill="{col}" opacity=".35"/><path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/><circle cx="{P[k][0]:.0f}" cy="{P[k][1]:.0f}" r="7" fill="var(--pb)" stroke="var(--sf)" stroke-width="3"/><text x="{x:.0f}" y="{P[k][1]-14:.0f}" text-anchor="middle" font-size="17" font-weight="900" fill="var(--fg)">{str(v[k]).replace(".",",")}{"" if unit=="°" else " "}{unit}</text>{lb}</svg>'
def spunta(t,s='',on=True,left=''):
    m=o(ic('check',22,'stroke-width:3.400'),36,'var(--pb)','var(--onp)') if on else '<span class="o" style="width:36px;height:36px;border:3px solid var(--bd2)"></span>'
    ss=f'<span class="s">{s}</span>' if s else ''
    return f'<a class="r" role="checkbox" aria-checked="{"true" if on else "false"}">{left}<span style="flex:1;min-width:0"><b>{t}</b>{ss}</span>{m}</a>'
def stato(expr,t,s,*b): return M(f'<div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding-top:6px">{rob(expr,160,"sw")}<h2 style="font-size:29px">{t}</h2><div style="font-size:18px;max-width:30ch">{s}</div></div>',*b)
