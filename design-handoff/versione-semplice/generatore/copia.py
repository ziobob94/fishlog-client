import os,glob,shutil,json,sys
sys.path.insert(0,'.')
from PIL import Image
import lib
from copertura import COP
H='/home/claude/work/handoff/design-handoff/versione-semplice/'
c=json.load(open('pub/project/canvas.json'))
for d in ('schermate','sorgenti'):
    for f in glob.glob(H+d+'/*'):
        if f.endswith(('.png','.dc.html')): os.remove(f)
ids={'Main':'0a','Colori-e-pezzi':'0b','Parole-e-regole':'0c','Niente-e-perso':'0d'}
n=0
for f in glob.glob('pub/project/*.dc.html'):
    b=os.path.basename(f)[:-8]; shutil.copy(f,H+'sorgenti/')
    i=ids.get(b) or b.split('-')[0]
    Image.open(f'shots/{i}.png').convert('RGB').quantize(128).save(H+f'schermate/{b}.png',optimize=True); n+=1
json.dump({k:v for k,v in lib.IC.items()},open(H+'componenti/icone-24px.json','w'),ensure_ascii=False,indent=1)
print(n,len(lib.IC))
