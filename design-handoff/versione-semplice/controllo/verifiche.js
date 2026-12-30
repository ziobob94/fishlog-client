()=>{
 const vis=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>1&&r.height>1&&s.visibility!=='hidden'&&s.opacity!=='0'&&s.display!=='none'&&r.right>0&&r.left<innerWidth};
 const lum=c=>{const f=c.map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
 const rgb=s=>{const m=s.match(/[\d.]+/g);return m?m.map(Number):[0,0,0,0]};
 const bg=e=>{let L=[];while(e){const s=getComputedStyle(e);if(s.backgroundImage!=='none')return null;const c=rgb(s.backgroundColor);if(c.length<4||c[3]>0){L.push(c);if(c.length<4||c[3]===1)break}e=e.parentElement}let o=[255,255,255];for(const c of L.reverse()){const a=c.length<4?1:c[3];o=o.map((v,i)=>v*(1-a)+c[i]*a)}return o};
 const small=new Map(),con=new Map(),tap=new Map(),spez=new Set();
 // spezzati: una parola divisa su due righe (senza trattino). Con le scritte grandi una colonna troppo stretta va una lettera per riga
 const rotta=n=>{const re=/[^\s\-–\/·]{2,}/g;let m;while((m=re.exec(n.textContent))){const g=document.createRange();g.setStart(n,m.index);g.setEnd(n,m.index+m[0].length);const q=[...g.getClientRects()].filter(r=>r.width>0).map(r=>Math.round(r.top));if(q.length>1&&Math.max(...q)-Math.min(...q)>6)return m[0]}return ''};
 const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
 while(w.nextNode()){const t=w.currentNode.textContent.trim();if(!t)continue;const e=w.currentNode.parentElement;if(!e||!vis(e)||e.closest('[aria-hidden=true],[inert],option,script,style'))continue;const s=getComputedStyle(e),fs=parseFloat(s.fontSize);
  if(!e.closest('svg')){const x=rotta(w.currentNode);if(x)spez.add(x+' in '+t.slice(0,24))}
  if(fs<14.9)small.set(t.slice(0,22),fs.toFixed(1));
  const b=bg(e);if(b){const f=rgb(s.color);const a=f.length<4?1:f[3];const ff=[0,1,2].map(i=>f[i]*a+b[i]*(1-a));const x=lum(ff),y=lum(b),r=(Math.max(x,y)+.05)/(Math.min(x,y)+.05);const big=fs>=24||(fs>=18.66&&+s.fontWeight>=700);if(r<(big?3:4.5)&&!e.closest(':disabled'))con.set(t.slice(0,22),r.toFixed(2))}}
 for(const e of document.querySelectorAll('a,button,[role=button],[role=tab],input:not([type=hidden]),select')){if(!vis(e)||e.closest('[inert]'))continue;const r=e.getBoundingClientRect();if(getComputedStyle(e).display==='inline')continue;if(r.height<47.5||r.width<47.5)tap.set((e.getAttribute('aria-label')||e.textContent.trim()||e.tagName).slice(0,24),Math.round(r.width)+'x'+Math.round(r.height))}
 const nome=e=>(e.getAttribute('aria-label')||e.innerText||e.tagName).trim().replace(/\s+/g,' ').slice(0,30);
 const dopo=e=>{const c=getComputedStyle(e,'::after').content;return c&&c!=='none'&&c!=='normal'&&c.length>3};
 // coperti: al centro del bottone c'è un altro elemento fisso, e scorrendo non si libera · tagliati: escono dallo schermo
 const cop=[],tag=[],doppi=[],st=e=>{while(e&&e!==document.body){const p=getComputedStyle(e).position;if(p==='fixed'||p==='sticky')return e;e=e.parentElement}return null};
 const modale=document.querySelector('[role=dialog][aria-modal=true]');
 for(const e of document.querySelectorAll('a,button,input,select')){if(!vis(e)||e.closest('[inert]')||(modale&&!modale.contains(e)))continue;const r=e.getBoundingClientRect();if(r.bottom<=0||r.top>=innerHeight)continue;
  const x=r.left+r.width/2,y=r.top+r.height/2;if(x>0&&x<innerWidth&&y>0&&y<innerHeight*.5){const t=document.elementFromPoint(x,y);if(t&&!e.contains(t)&&!t.contains(e)&&st(t)&&st(t)!==st(e))cop.push(nome(e)+' sotto '+nome(t.closest('a,button')||t))}
  if(r.top<-1)tag.push(nome(e)+' in alto '+Math.round(r.top));
  let q=e.parentElement,sc=false;while(q&&q!==document.body){if(/auto|scroll/.test(getComputedStyle(q).overflowX)&&q.scrollWidth>q.clientWidth+1){sc=true;break}q=q.parentElement}
  if(r.right>innerWidth+1&&r.left<innerWidth&&!sc)tag.push(nome(e)+' a destra '+Math.round(r.right));
  if(e.innerText?.trim()&&e.hasAttribute('aria-label')&&dopo(e)&&!/^\d+$/.test(e.innerText.trim()))doppi.push(nome(e))}
 for(const h of document.querySelectorAll('h1')){if(!vis(h))continue;const r=h.getBoundingClientRect();if(r.right>innerWidth+1||h.scrollWidth>h.clientWidth+2||r.top<-1)tag.push('TITOLO '+h.innerText.slice(0,24))}
 const icon=[...document.querySelectorAll('a,button')].filter(e=>vis(e)&&!e.innerText.trim()&&!dopo(e)).map(e=>(e.getAttribute('aria-label')||e.className||'?').slice(0,26));
 const fonts=[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family);
 return {spezzati:[...spez],coperti:cop,tagliati:tag,doppi,ov:document.documentElement.scrollWidth-innerWidth,small:[...small].map(x=>x.join(' ')),con:[...con].map(x=>x.join(' ')),tap:[...tap].map(x=>x.join(' ')),icon,fonts:[...new Set(fonts)],h1:document.querySelector('h1')?.innerText||''}}
