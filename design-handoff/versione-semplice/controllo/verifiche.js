()=>{
 const vis=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>1&&r.height>1&&s.visibility!=='hidden'&&s.opacity!=='0'&&s.display!=='none'&&r.right>0&&r.left<innerWidth};
 const lum=c=>{const f=c.map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
 const rgb=s=>{const m=s.match(/[\d.]+/g);return m?m.map(Number):[0,0,0,0]};
 const bg=e=>{let L=[];while(e){const s=getComputedStyle(e);if(s.backgroundImage!=='none')return null;const c=rgb(s.backgroundColor);if(c.length<4||c[3]>0){L.push(c);if(c.length<4||c[3]===1)break}e=e.parentElement}let o=[255,255,255];for(const c of L.reverse()){const a=c.length<4?1:c[3];o=o.map((v,i)=>v*(1-a)+c[i]*a)}return o};
 const small=new Map(),con=new Map(),tap=new Map();
 const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
 while(w.nextNode()){const t=w.currentNode.textContent.trim();if(!t)continue;const e=w.currentNode.parentElement;if(!e||!vis(e)||e.closest('[aria-hidden=true],option,script,style'))continue;const s=getComputedStyle(e),fs=parseFloat(s.fontSize);
  if(fs<14.9)small.set(t.slice(0,22),fs.toFixed(1));
  const b=bg(e);if(b){const f=rgb(s.color);const a=f.length<4?1:f[3];const ff=[0,1,2].map(i=>f[i]*a+b[i]*(1-a));const x=lum(ff),y=lum(b),r=(Math.max(x,y)+.05)/(Math.min(x,y)+.05);const big=fs>=24||(fs>=18.66&&+s.fontWeight>=700);if(r<(big?3:4.5)&&!e.closest(':disabled'))con.set(t.slice(0,22),r.toFixed(2))}}
 for(const e of document.querySelectorAll('a,button,[role=button],[role=tab],input:not([type=hidden]),select')){if(!vis(e))continue;const r=e.getBoundingClientRect();if(getComputedStyle(e).display==='inline')continue;if(r.height<47.5||r.width<47.5)tap.set((e.getAttribute('aria-label')||e.textContent.trim()||e.tagName).slice(0,24),Math.round(r.width)+'x'+Math.round(r.height))}
 const icon=[...document.querySelectorAll('a,button')].filter(e=>vis(e)&&!e.innerText.trim()).map(e=>(e.getAttribute('aria-label')||e.className||'?').slice(0,26));
 const fonts=[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family);
 return {ov:document.documentElement.scrollWidth-innerWidth,small:[...small].map(x=>x.join(' ')),con:[...con].map(x=>x.join(' ')),tap:[...tap].map(x=>x.join(' ')),icon,fonts:[...new Set(fonts)],h1:document.querySelector('h1')?.innerText||''}}
