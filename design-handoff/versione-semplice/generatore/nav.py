import re,glob,os
D='pub/project/'; F={os.path.basename(f):open(f).read() for f in glob.glob(D+'*.dc.html')}
seen=set(); q=[f for f in F if f.startswith('A1-')]
while q:
    f=q.pop()
    if f in seen: continue
    seen.add(f); q+= [h for h in re.findall(r'href="([^"#]+)"',F[f]) if h in F]
print(len(seen),'raggiungibili da Casa; non raggiungibili:',sorted(x.split('-')[0] for x in F if x not in seen and x[0] in 'ABCDEFGHIMNP' and x[1].isdigit()))
for f,s in F.items():
    d=0
    for m in re.finditer(r'<a[\s>]|</a>',s):
        d+= 1 if m.group()!='</a>' else -1
        if d>1: print('A annidato',f); break
