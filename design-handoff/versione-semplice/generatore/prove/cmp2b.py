from PIL import Image
from playwright.sync_api import sync_playwright
X='/tmp/f3/light+xlarge-'
for n,b in (('meteo-ore',(0,205,390,960)),('posti',(0,205,390,960))): Image.open(X+n+'-intera.png').convert('RGB').crop(b).save(f'/tmp/k-{n}.png')
Image.open('/tmp/f3/light-meteo-intera.png').convert('RGB').crop((0,955,390,1290)).save('/tmp/k-ore5.png')
Image.open('/tmp/f3/light-meteo-numeri-intera.png').convert('RGB').crop((0,440,390,575)).save('/tmp/k-luna.png')
F='file:///home/claude/work/fonts/node_modules/@fontsource-variable/'
f=lambda n,t,s,i: f'<section><header><b class=n>{n}</b><div><h2>{t}</h2><p>{s}</p></div></header><img src="file:///tmp/k-{i}.png"></section>'
h=f(1,'Ora per ora','Scritte grandi: il vento va una lettera per riga.','meteo-ore')+f(2,'I miei posti','Scritte grandi: «Bagno Corallo» si spezza.','posti')+f(3,'Che tempo fa','Scritte normali: la quinta ora finisce da sola sotto.','ore5')+f(4,'Altri numeri','La luna sembra al contrario: il chiaro è la parte in ombra.','luna')
open('/tmp/cmp.html','w').write(f'<meta charset=utf-8><style>@font-face{{font-family:Fr;src:url({F}fraunces/files/fraunces-latin-full-normal.woff2);font-weight:100 900}}@font-face{{font-family:Nu;src:url({F}nunito/files/nunito-latin-wght-normal.woff2);font-weight:200 1000}}body{{margin:0;padding:28px;width:836px;background:#fff8ef;color:#2b1d14;font:600 20px/1.3 Nu;display:grid;grid-template-columns:1fr 1fr;gap:34px 36px;align-items:start}}header{{display:flex;gap:12px;align-items:flex-start;margin-bottom:12px;min-height:92px}}.n{{flex:none;width:42px;height:42px;border-radius:50%;background:#c8431b;color:#fff;font:900 23px/42px Nu;text-align:center}}h2{{margin:0;font:800 27px/1.15 Fr}}p{{margin:3px 0 0}}img{{display:block;width:396px;border:2px solid #d3b48d;border-radius:14px}}</style>{h}')
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':892,'height':900}); g.goto('file:///tmp/cmp.html'); g.wait_for_timeout(500); g.screenshot(path='/home/claude/work/handoff/design-handoff/versione-semplice/controllo/confronto-fase-2b.png',full_page=True); b.close()
