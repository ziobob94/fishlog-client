import sys
from PIL import Image
ids=sys.argv[2:]; ims=[Image.open(f'shots/{i}.png').convert('RGB') for i in ids]
W=sum(i.width for i in ims)+14*(len(ims)-1); H=max(i.height for i in ims)
c=Image.new('RGB',(W,H),(90,90,90)); x=0
for i in ims: c.paste(i,(x,0)); x+=i.width+14
c.save(sys.argv[1])
