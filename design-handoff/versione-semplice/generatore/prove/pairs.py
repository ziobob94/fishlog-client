import sys
from PIL import Image
d,out,*names=sys.argv[1:]
ims=[Image.open(f'{d}/coppia-{n}.png').convert('RGB') for n in names]
h=max(i.height for i in ims); w=sum(i.width+40 for i in ims); c=Image.new('RGB',(w,h),(30,30,30)); x=0
for i in ims: c.paste(i,(x,0)); x+=i.width+40
k=min(1,1900/h,2300/w); c.resize((int(w*k),int(h*k)),Image.LANCZOS).save(out)
