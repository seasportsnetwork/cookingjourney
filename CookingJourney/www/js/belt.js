'use strict';
/* Belt Rush: tap a column to send its front food onto the conveyor; guests grab what they ordered as it goes round. */
const BELT_SETS=[
  {n:'Sushi bar',bg:4,items:['nig_salmon','nig_tuna','nig_ebi','onigiri','nig_tamago','gunkan','maki','nig_octo'],table:['#f2d19c','#dcae70'],belt:'#c8323c'},
  {n:'Street food',bg:1,items:['miniburger','taco','hotdog','pizza','pretzel','skewer','fries','lemonade'],table:['#ffdf9a','#f0b85a'],belt:'#2fa8a0'},
  {n:'Sweet shop',bg:5,items:['donut','strawb','icecream','cakeslice','macaron','croissant','cookie','cupcake'],table:['#ffe3ec','#f5b9cf'],belt:'#e85f92'}
];
// Build a level and prove it can be finished: a simple bot plays it, and the belt is sized from the fullest it ever got.
const beltCache={};
function makeBelt(n){ if(!beltCache[n]){ // of a few candidates, keep the one where planning helps most
    const all=[]; for(let s=0;s<14;s++) all.push(beltTry(n,s)); all.sort((a,b)=>(b.sloppy-b.peak)-(a.sloppy-a.peak)); const B=all[Math.min(all.length-1,Math.max(0,8-n))];
    const k=Math.max(.15,.95-n*.05); B.cap=clamp(Math.round(B.peak+Math.max(3,(B.sloppy-B.peak)*k)),12,40); beltCache[n]=B }
  const B=beltCache[n]; return {...B,cols:B.cols.map(c=>c.slice()),orders:B.orders.map(o=>({...o}))} }
// play a level on paper; returns the fullest the belt ever got
function beltPeak(cols,orders,pick){ const C=cols.map(c=>c.slice()), Q=orders.map(o=>({...o})), act=Q.splice(0,4), belt={}; let on=0, peak=0;
  while(C.some(c=>c.length)){ const c=pick(C.filter(c=>c.length),act,belt), t=c[0]; do{ c.shift(); belt[t]=(belt[t]||0)+1; on++ }while(c[0]===t); peak=Math.max(peak,on);
    for(let ch=true;ch;){ ch=false; for(let i=0;i<act.length;i++){ const a=act[i], k=Math.min(a.need,belt[a.type]||0); if(k){ a.need-=k; belt[a.type]-=k; on-=k; ch=true } if(!a.need){ const q=Q.shift(); q?act[i]=q:act.splice(i,1); ch=true; break } } } }
  return peak }
function beltTry(n,seed){ const set=BELT_SETS[n%3], r=rng(7000+n*31+seed*977), T=Math.min(8,4+Math.floor(n/2)), pool=set.items.slice(); for(let i=pool.length-1;i>0;i--){ const j=Math.floor(r()*(i+1)); [pool[i],pool[j]]=[pool[j],pool[i]] } const types=pool.slice(0,T);
    const G0=Math.min(22,7+Math.round(n*1.1)), orders=[]; let last=[];
    for(let i=0;i<G0;i++){ let t; do t=types[Math.floor(r()*T)]; while(last.includes(t)&&T>3); last=[t,...last].slice(0,T>5?3:2); orders.push({type:t,need:2+Math.floor(r()*Math.min(5,2.5+n*.3))}) }
    const chunks=[]; orders.forEach(o=>{ let k=o.need; while(k>0){ const c=Math.min(k,1+Math.floor(r()*3)); chunks.push([o.type,c]); k-=c } });
    const w=3+Math.min(17,Math.floor(n*1.2)); for(let i=0;i<chunks.length;i++){ const j=Math.min(chunks.length-1,i+Math.floor(r()*w)); [chunks[i],chunks[j]]=[chunks[j],chunks[i]] }
    const cols=[[],[],[],[],[]]; chunks.forEach(c=>{ const o=cols.map((q,i)=>[q.length+r()*5,i]).sort((a,b)=>a[0]-b[0])[0][1]; for(let k=0;k<c[1];k++) cols[o].push(c[0]) });
    const wise=(C,act)=>{ let best=C[0],bs=1e9; C.forEach(c=>{ const d=c.findIndex(t=>act.some(a=>a.type===t)), s=d<0?900:d; if(s<bs){ bs=s; best=c } }); return best };
    const peak=beltPeak(cols,orders,wise), runs=[0,1,2,3,4].map(()=>beltPeak(cols,orders,C=>C[Math.floor(r()*C.length)])).sort((a,b)=>a-b);
    return {n,set,cols,orders,types,peak,sloppy:runs[2],total:orders.reduce((a,o)=>a+o.need,0)} }
class Belt{
  constructor(n,done){ Object.assign(this,makeBelt(n)); this.done=done; this.t=0; this.paused=true; this.slots=Array(this.cap).fill(null); this.off=0; this.fly=[]; this.fx=[]; this.pops=[]; this.served=0; this.earned=0; this.combo=0; this.ct=0; this.best=0; this.shk={}; this.queue=this.orders.slice(); this.seats=[null,null,null,null]; this.nextG=.2; this.par=this.total*.68+12; this.m=VENUES[Math.max(0,S.open.lastIndexOf(1))].m; this.v={id:this.set.bg};
    const r=rng(n*13+3), ids=[...Array(GUESTS)].map((_,i)=>'c'+(i+1)); for(let i=ids.length-1;i>0;i--){ const j=Math.floor(r()*(i+1)); [ids[i],ids[j]]=[ids[j],ids[i]] } this.cast=ids.slice(0,8); this.ci=0; this.place() }
  place(){ const p=P;
    this.geo=p?{cx:360,cy:570,hw:268,hh:212,r:92}:{cx:485,cy:412,hw:292,hh:162,r:80};
    this.spots=p?[[104,268],[616,268],[108,884],[612,884]]:[[180,158],[790,158],[185,626],[785,626]];
    this.bub=p?[[240,238],[480,238],[240,900],[480,900]]:[[318,124],[652,124],[322,658],[648,658]]; this.gw=p?164:150;
    this.cx=i=>p?72+144*i:990+102*i; this.ct0=p?1112:150; this.step=p?60:54; this.cw=p?130:94; this.iw=p?96:82; this.cbot=p?1560:720;
    const g=this.geo, a=2*(g.hw-g.r), b=2*(g.hh-g.r), q=Math.PI*g.r/2; this.L=2*a+2*b+4*q;
    // where along the belt each guest reaches in
    this.reach=this.spots.map(([x,y])=>this.near(x,y)) }
  at(s){ const g=this.geo, a=2*(g.hw-g.r), b=2*(g.hh-g.r), q=Math.PI*g.r/2; let d=((s%1)+1)%1*this.L; const arc=(cx,cy,a0,t)=>[cx+g.r*Math.cos(a0+t/g.r),cy+g.r*Math.sin(a0+t/g.r),a0+t/g.r+Math.PI/2], {cx,cy,hw,hh,r}=g;
    if(d<a) return [cx-hw+r+d,cy-hh,0]; d-=a; if(d<q) return arc(cx+hw-r,cy-hh+r,-Math.PI/2,d); d-=q; if(d<b) return [cx+hw,cy-hh+r+d,Math.PI/2]; d-=b; if(d<q) return arc(cx+hw-r,cy+hh-r,0,d); d-=q;
    if(d<a) return [cx+hw-r-d,cy+hh,Math.PI]; d-=a; if(d<q) return arc(cx-hw+r,cy+hh-r,Math.PI/2,d); d-=q; if(d<b) return [cx-hw,cy+hh-r-d,-Math.PI/2]; d-=b; return arc(cx-hw+r,cy-hh+r,Math.PI,d) }
  near(x,y){ let b=0,bd=1e9; for(let i=0;i<200;i++){ const [X,Y]=this.at(i/200), d=Math.hypot(X-x,Y-y); if(d<bd){ bd=d; b=i/200 } } return b }
  get on(){ return this.slots.filter(Boolean).length }
  hits(){ const h=this.cols.map((c,i)=>({key:'col'+i,x:this.cx(i),y:(this.ct0-50+this.cbot)/2,w:P?144:102,h:this.cbot-this.ct0+50})); h.push({key:'pause',x:LY.pause[0]+28,y:LY.pause[1]+26,w:90,h:66}); return h }
  press(x,y){ if(this.over||this.paused) return; const h=this.hits().find(h=>Math.abs(x-h.x)<=h.w/2&&Math.abs(y-h.y)<=h.h/2); if(h) this.act(h.key) }
  act(k){ if(k==='pause'){ UI.pause(); return } const i=+k[3], c=this.cols[i]; if(!c.length) return; const type=c[0]; let n=0; const [X,Y]=[this.cx(i),this.ct0], e=this.near(X,Y);
    while(c[0]===type){ let j=-1,bd=9; this.slots.forEach((s,q)=>{ if(s) return; const d=((e-.05-(q/this.cap+this.off))%1+2)%1, D=Math.min(d,1-d); if(D<bd){ bd=D; j=q } }); if(j<0) break; c.shift(); this.slots[j]={type,x:X,y:Y+n*this.step,X,Y:Y+n*this.step,t:-n*.06}; n++ }
    if(!n){ this.shk[i]=this.t; Snd.play('bad'); return } this.slide=this.slide||{}; this.slide[i]={t:this.t,d:n*this.step}; Snd.play('put'); haptic('light'); S.seen.belt=1 }
  say(t,x,y,c,s=34){ this.pops.push({t,x,y,c,s,a:0}) }
  wanted(type){ return this.seats.some(s=>s&&s.st!=='out'&&s.type===type&&s.need>0) }
  suggest(){ const C=this.cols; let b=-1,bs=1e9; C.forEach((c,i)=>{ if(!c.length) return; const have=t=>this.slots.filter(s=>s&&s.type===t).length, d=c.findIndex(t=>this.seats.some(a=>a&&a.type===t&&a.need>have(t))); const s=d<0?900+i:d; if(s<bs){ bs=s; b=i } }); return b<0||bs>=900?null:'col'+b }
  update(dt){ if(this.paused) return; this.t+=dt; this.off+=dt*(P?250:235)/this.L; if((this.ct-=dt)<=0) this.combo=0; this.nextG-=dt;
    if(this.nextG<=0&&this.queue.length){ const i=[0,1,3,2].find(i=>!this.seats[i]); if(i!==undefined){ const o=this.queue.shift(); let who; do who=this.cast[this.ci++%this.cast.length]; while(this.seats.some(s=>s&&s.kind===who)); this.seats[i]={kind:who,type:o.type,need:o.need,n:o.need,at:this.t,st:'in'}; Snd.play('hello'); this.nextG=.25 } }
    this.slots.forEach((s,q)=>{ if(!s) return; s.t+=dt/.34; if(s.t<1) return; const pos=((q/this.cap+this.off)%1+1)%1;
      for(let i=0;i<4;i++){ const g=this.seats[i]; if(!g||g.st!=='wait'||g.type!==s.type||g.need<1) continue; const d=Math.abs(pos-this.reach[i]); if(Math.min(d,1-d)<.022){ g.need--; g.hop=this.t; this.slots[q]=null; const [x,y]=this.at(pos); this.fly.push({n:s.type,x,y,X:this.spots[i][0],Y:this.spots[i][1]+20,t:0}); this.served++; this.combo++; this.ct=1.5; this.best=Math.max(this.best,this.combo); const c=Math.round((2+Math.min(this.combo,10)*.3)*this.m); this.earned+=c; Snd.play('serve',Math.min(8,this.combo-1)); haptic('light'); S.served++;
          if(this.combo%5===0) this.say(`Combo ×${this.combo}`,this.geo.cx,this.geo.cy-this.geo.hh+(P?100:86),'#ffe14a',44);
          if(!g.need){ g.st='happy'; g.at=this.t; for(let k=0;k<5;k++) this.fx.push({n:'heart',x:this.spots[i][0],y:this.spots[i][1]-40,vx:(Math.random()-.5)*240,vy:-130-Math.random()*160,t:0}); Snd.play('coin') } break } } });
    this.seats.forEach((g,i)=>{ if(!g) return; const e=this.t-g.at; if(g.st==='in'&&e>.35) g.st='wait'; else if(g.st==='happy'&&e>.7){ g.st='out'; g.at=this.t } else if(g.st==='out'&&e>.3){ this.seats[i]=null; this.nextG=Math.min(this.nextG,.05) } });
    this.fx=this.fx.filter(f=>{ f.t+=dt; f.x+=f.vx*dt; f.y+=f.vy*dt; f.vy+=420*dt; return f.t<.9 }); this.fly=this.fly.filter(f=>(f.t+=dt/.24)<1); this.pops=this.pops.filter(p=>(p.a+=dt)<1);
    if(!this.over){ if(this.served>=this.total) this.fin(true); else if(this.on>=this.cap&&this.slots.every(s=>s.t>=1)&&this.seats.filter(Boolean).length>=Math.min(4,this.seats.filter(Boolean).length+this.queue.length)&&this.seats.every(g=>!g||g.st==='wait')&&!this.slots.some(s=>this.wanted(s.type))) this.fin(false) }
    else if(this.t-this.over>1&&!this.ended){ this.ended=1; this.done({win:this.win,stars:this.win?this.stars():0,earned:this.win?this.earned:Math.round(this.earned*.4),best:this.best,time:Math.round(this.over),served:this.served,total:this.total}) } }
  fin(w){ this.over=this.t; this.win=w; if(w){ this.end=this.t; Snd.play('rush') } else { this.say('Belt jammed!',this.geo.cx,this.geo.cy,'#ff8a7a',70); Snd.play('burnt'); haptic('error') } }
  stars(){ const t=this.end||this.t; return t<this.par?3:t<this.par*1.5?2:1 }
  path(k=0){ const {cx,cy,hw,hh,r}=this.geo; rr(cx-hw-k,cy-hh-k,2*(hw+k),2*(hh+k),Math.max(8,r+k)) }
  draw(){ const INK='#3e1c1a', {cx,cy,hw,hh}=this.geo, T=this.set.table, t=this.t; if(P) g.drawImage(IMG['bg'+this.set.bg],W/2-700,0,1400,646); else g.drawImage(IMG['bg'+this.set.bg],0,0,W,H);
    const ty=P?420:300; let gr=g.createLinearGradient(0,ty,0,H); gr.addColorStop(0,T[0]); gr.addColorStop(1,T[1]); g.fillStyle=gr; g.fillRect(0,ty,W,H-ty); g.fillStyle=INK; g.fillRect(0,ty-3,W,4); g.fillStyle='rgba(255,255,255,.35)'; g.fillRect(0,ty+1,W,8); g.strokeStyle='rgba(90,40,10,.12)'; g.lineWidth=3; for(let y=ty+70;y<H;y+=78){ g.beginPath(); g.moveTo(0,y); g.lineTo(W,y); g.stroke() }
    this.seats.forEach((s,i)=>i<2&&s&&this.guest(s,i));
    // belt body
    g.fillStyle='rgba(60,25,10,.28)'; g.beginPath(); g.ellipse(cx,cy+hh+66,hw+40,40,0,0,7); g.fill();
    g.save(); g.translate(0,40); this.path(58); g.fillStyle=this.set.belt; g.fill(); g.lineWidth=6; g.strokeStyle=INK; g.stroke(); g.fillStyle='rgba(0,0,0,.16)'; g.fill(); g.restore(); g.save(); g.translate(0,20); this.path(58); g.fillStyle=this.set.belt; g.fill(); g.restore();
    this.path(58); gr=g.createLinearGradient(0,cy-hh-60,0,cy+hh+60); gr.addColorStop(0,'#f4f6f8'); gr.addColorStop(1,'#cdd3da'); g.fillStyle=gr; g.fill(); g.lineWidth=5; g.strokeStyle=INK; g.stroke(); this.path(47); g.fillStyle='#a3abb5'; g.fill(); g.lineWidth=3; g.stroke();
    g.strokeStyle='rgba(60,70,85,.28)'; g.lineWidth=4; const N=Math.round(this.L/46); for(let i=0;i<N;i++){ const [x,y,a]=this.at(i/N+this.off), nx=-Math.sin(a), ny=Math.cos(a); g.beginPath(); g.moveTo(x+nx*44,y+ny*44); g.lineTo(x-nx*44,y-ny*44); g.stroke() }
    this.path(-47); g.fillStyle='#e6eaee'; g.fill(); g.lineWidth=3; g.strokeStyle=INK; g.stroke(); this.path(-60); gr=g.createLinearGradient(0,cy-hh,0,cy+hh); gr.addColorStop(0,'#4a4f78'); gr.addColorStop(1,'#6a7099'); g.fillStyle=gr; g.fill(); g.lineWidth=4; g.stroke();
    // chef's station in the middle
    g.save(); this.path(-62); g.clip(); g.fillStyle=this.set.belt; g.fillRect(cx-hw,cy-hh,2*hw,hh*.72); g.fillStyle='rgba(0,0,0,.14)'; g.fillRect(cx-hw,cy-hh*.3,2*hw,8); const ch=P?270:190, bob=Math.sin(t*3)*3; spr(this.combo>2||this.win?'chef_happy':'chef_ok',cx,cy-(P?6:14)+bob,ch*.79); const by=cy+hh-(P?104:96); g.fillStyle='#e8b878'; rr(cx-120,by,240,70,14); g.fill(); g.lineWidth=4; g.strokeStyle=INK; g.stroke(); g.fillStyle='#c98f4e'; g.fillRect(cx-118,by+44,236,24); this.types.slice(0,4).forEach((n,i)=>fit(n,cx-84+i*56,by+14,54,50)); g.restore();
    // food on the belt, back to front
    const list=[]; this.slots.forEach((s,q)=>{ if(!s) return; let [x,y]=this.at(q/this.cap+this.off); const k=clamp(s.t), e=k*k*(3-2*k); if(k<1){ x=lerp(s.X,x,e); y=lerp(s.Y,y,e)-Math.sin(e*Math.PI)*70 } list.push([x,y,s.type,k]) }); const IW=P?84:76; list.filter(o=>o[3]>=1).sort((a,b)=>a[1]-b[1]).forEach(([x,y,n])=>{ shadow(x,y+22,28,9,.25); fit(n,x,y-8,IW,IW*.86) });
    this.seats.forEach((s,i)=>i>1&&s&&this.guest(s,i)); this.seats.forEach((s,i)=>s&&this.bubble(s,i));
    // columns
    const top=this.ct0-(P?44:38); this.cols.forEach((c,i)=>{ const sh=this.shk[i], x=this.cx(i)+(sh!==undefined&&t-sh<.3?Math.sin((t-sh)*60)*6:0); g.fillStyle='#a8713f'; rr(x-this.cw/2,top,this.cw,this.cbot-top+40,20); g.fill(); g.lineWidth=5; g.strokeStyle=INK; g.stroke(); g.fillStyle='rgba(50,20,5,.2)'; rr(x-this.cw/2+6,top+5,this.cw-12,18,9); g.fill();
      const sl=this.slide&&this.slide[i], so=sl&&t-sl.t<.18?sl.d*(1-(t-sl.t)/.18):0; g.save(); g.beginPath(); g.rect(x-this.cw/2-8,top-40,this.cw+16,this.cbot-top+40); g.clip(); let run=1; while(c[run]===c[0]&&c[run]) run++; for(let k=Math.min(c.length,Math.ceil((this.cbot-top)/this.step)+2)-1;k>=0;k--){ const y=this.ct0+k*this.step+so; fit(c[k],x,y-(k<run?Math.abs(Math.sin(t*4+i))*3:0),this.iw,this.iw*.84,k<run?1:.93) } g.restore(); if(!c.length) txt('✓',x,top+70,50,'#ffe9b8',null) });
    list.filter(o=>o[3]<1).forEach(([x,y,n])=>fit(n,x,y,this.iw,this.iw*.84)); this.fly.forEach(f=>fit(f.n,lerp(f.x,f.X,f.t),lerp(f.y,f.Y,f.t)-Math.sin(f.t*3.14)*30,70*(1-f.t*.4),60*(1-f.t*.4)));
    this.hud(); this.fx.forEach(f=>fit(f.n,f.x,f.y,30,30,1-f.t/.9)); this.pops.forEach(p=>{ g.save(); g.globalAlpha=clamp((1-p.a)*3); txt(p.t,p.x,p.y-p.a*26,p.s*back(p.a/.2),p.c); g.restore() });
    if(!S.beltN&&!this.over){ const k=this.suggest(), h=k&&this.hits().find(h=>h.key===k); if(h){ const b=Math.abs(Math.sin(t*5))*12, y=top-12-b; g.strokeStyle='#ffe14a'; g.lineWidth=6; g.globalAlpha=.6+.4*Math.sin(t*8); rr(h.x-this.cw/2,top,this.cw,this.cbot-top+30,20); g.stroke(); g.globalAlpha=1; g.fillStyle='#ffd21f'; g.strokeStyle=INK; g.lineWidth=6; g.beginPath(); g.moveTo(h.x,y); g.lineTo(h.x-24,y-26); g.lineTo(h.x-10,y-26); g.lineTo(h.x-10,y-50); g.lineTo(h.x+10,y-50); g.lineTo(h.x+10,y-26); g.lineTo(h.x+24,y-26); g.closePath(); g.stroke(); g.fill() } } }
  guest(s,i){ const e=this.t-s.at; let [x,y]=this.spots[i], o=0; if(s.st==='in') o=(1-clamp(e/.35))**2; if(s.st==='out') o=clamp(e/.3)**2; x+=(i%2?1:-1)*o*260; if(s.st==='happy') y-=Math.abs(Math.sin(e*10))*16; const h=this.t-(s.hop||-9); if(h<.25) y-=Math.sin(h/.25*3.14)*12; spr(`${s.kind}_${s.st==='happy'||s.st==='out'?'happy':this.on/this.cap>.85?'meh':'ok'}`,x,y,this.gw) }
  bubble(s,i){ if(s.st==='out'||s.st==='happy') return; const k=back(clamp((this.t-s.at)/.3)), [x,y]=this.bub[i], d=i%2?1:-1; g.save(); g.translate(x,y); g.scale(k,k); g.fillStyle='#fffdf6'; g.strokeStyle='#3e1c1a'; g.lineWidth=5; g.beginPath(); g.moveTo(d*44,8); g.lineTo(d*76,24); g.lineTo(d*30,32); g.closePath(); g.stroke(); g.beginPath(); g.ellipse(0,0,62,48,0,0,7); g.stroke(); g.fill(); g.beginPath(); g.moveTo(d*42,10); g.lineTo(d*73,23); g.lineTo(d*30,29); g.fill(); fit(s.type,-10,-3,78,70); txt(s.need,34,20,42,'#fff','#3e1c1a'); g.restore() }
  hud(){ const pill=(x,y,w,c='rgba(62,28,26,.82)')=>{ g.fillStyle=c; rr(x,y,w,50,25); g.fill(); g.strokeStyle='rgba(255,255,255,.35)'; g.lineWidth=2.5; g.stroke() }, [px,py]=LY.pause; pill(px,py,56,'#ff8b2e'); g.fillStyle='#fff'; rr(px+18,py+13,7,24,3); g.fill(); rr(px+31,py+13,7,24,3); g.fill();
    const x=P?102:196, y=py; pill(x,y,P?236:220); txt(`${this.served}/${this.total}`,x+(P?130:122),y+27,30,'#fff',null); g.strokeStyle='#8ae05a'; g.lineWidth=7; g.lineCap=g.lineJoin='round'; g.beginPath(); g.moveTo(x+20,y+26); g.lineTo(x+29,y+35); g.lineTo(x+46,y+15); g.stroke();
    const cx=P?354:432; pill(cx,y,P?160:170); fit('coin',cx+28,y+25,40,40); txt(fmt(this.earned),cx+54,y+27,27,'#ffe14a',null,'left'); const sx=P?532:620; pill(sx,y,P?160:170); const n=this.stars(); for(let i=0;i<3;i++) spr(i<n?'star':'star_off',sx+34+i*(P?46:50),y+24,44);
    const c=this.on, f=c/this.cap, [bx,by,bw]=P?[60,1008,600]:[944,60,498], hot=f>.8, col=f>.8?'#ff4a3a':f>.6?'#ff9f2e':'#5ac84a'; g.fillStyle='#fff3dc'; rr(bx-6,by-6,bw+12,48,24); g.fill(); g.lineWidth=5; g.strokeStyle='#3e1c1a'; g.stroke(); g.fillStyle='#5a3224'; rr(bx,by,bw,36,18); g.fill(); if(f>.04){ g.fillStyle=col; g.globalAlpha=hot?.75+.25*Math.sin(this.t*10):1; rr(bx,by,bw*f,36,18); g.fill(); g.globalAlpha=1 } txt(`Belt ${c}/${this.cap}`,bx+bw/2,by+20,28,'#fff','#3e1c1a') }
}
