'use strict';
/* The cooking gameplay: simulation + canvas drawing.
   Logical canvas is 1560 x 720 (landscape) or 720 x 1560 (portrait); setLayout() switches. */
const LAYOUT={
  land:{P:false,W:1560,H:720,CX:[225,552,879,1206],SURF:335,GY:196,GW:236,sayY:62,madY:110,tagY:304,coin:[560,34],bo:[128,72,662],drink:[190,425,560],
    pause:[122,8],info:[196,8,290],cash:[510,8,520],rush:[1050,8,370]},
  port:{P:true,W:720,H:1560,CX:[97,272,447,622],SURF:768,GY:655,GW:192,sayY:548,madY:560,tagY:722,coin:[60,192],bo:[66,74,252],drink:[88,888,1016],
    pause:[28,108],info:[102,108,590],cash:[28,166,664],rush:[268,226,424]}
};
let LY=LAYOUT.land,P=false,W=1560,H=720,CX=LY.CX,SURF=LY.SURF;
function setLayout(port){ LY=port?LAYOUT.port:LAYOUT.land; ({P,W,H,CX,SURF}=LY) }
const cv=document.getElementById('cv'), g=cv.getContext('2d');
const lerp=(a,b,t)=>a+(b-a)*t, clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), back=t=>{t=clamp(t)-1;return 1+2.7*t*t*t+1.7*t*t};
const FONT='"Baloo 2",sans-serif';
let G=null; // current level
const cache={};
function canvas(w,h){ const c=document.createElement('canvas'); c.width=w; c.height=h; return c }
function burnt(n){ return cache['b'+n]||(cache['b'+n]=(()=>{ const i=IMG[n],c=canvas(i.width,i.height),x=c.getContext('2d'); x.drawImage(i,0,0); x.globalCompositeOperation='source-atop'; x.fillStyle='rgba(18,12,10,.8)'; x.fillRect(0,0,c.width,c.height); return c })()) }
// Food layers share one camera, so a dish is just its layers drawn at rising heights.
function dishImg(v,parts,plate=true){
  const key=v.id+[...parts].sort().join()+plate; if(cache[key]) return cache[key];
  const F=320,u=F/2.6,c=canvas(F,F+70),x=c.getContext('2d'); x.shadowColor='rgba(60,25,0,.35)'; x.shadowBlur=7; x.shadowOffsetY=4;
  const put=(n,z,k=1,dx=0,dy=0)=>{ const s=F*k; x.drawImage(IMG[n],F/2+dx*u-s/2,F/2+70-dy*u*.743-z*u*.669-s/2,s,s) };
  if(plate) put(v.plate,0,v.plate==='geta'?1.04:1);
  let z=v.id===1?.04:v.plate==='basket'?.1:v.id===6?.05:0; const base=z;
  [...parts].sort((a,b)=>ING[a].o-ING[b].o).forEach(p=>{ const i=ING[p], k=(i.k||1)*(v.id===1?.86:v.id===2?.86:v.id===6?.84:1); put(p,i.z!==undefined?i.z*(v.id===6?.9:1)+base:z,k,i.dx||0,i.dy||0); if(i.h) z+=i.h*k });
  if(v.top&&parts.length>1) put(v.top,z+.02,.86);
  return cache[key]=c }
function spr(n,x,y,w,o={}){ const i=typeof n==='string'?IMG[n]:n; if(!i||!i.width) return; const h=w*i.height/i.width; g.save(); g.translate(x,y); if(o.r) g.rotate(o.r); if(o.sx||o.sy) g.scale(o.sx||1,o.sy||1); if(o.a!==undefined) g.globalAlpha*=o.a; g.drawImage(i,-w/2,-h/2,w,h); g.restore() }
// draw only the visible part of a sprite, fitted in a w x h box
function fit(n,x,y,w,h,a){ const b=BOX[n], i=IMG[n]; if(!b||!i) return; const s=Math.min(w/b[2],h/b[3]); g.save(); if(a!==undefined) g.globalAlpha*=a; g.drawImage(i,b[0],b[1],b[2],b[3],x-b[2]*s/2,y-b[3]*s/2,b[2]*s,b[3]*s); g.restore() }
function rr(x,y,w,h,r){ g.beginPath(); g.roundRect(x,y,w,h,r) }
function txt(t,x,y,s,c='#fff',st='#5a2412',al='center',f=FONT){ g.font=`800 ${s}px ${f}`; g.textAlign=al; g.textBaseline='middle'; if(st){ g.lineJoin='round'; g.lineWidth=s*.24; g.strokeStyle=st; g.strokeText(t,x,y) } g.fillStyle=c; g.fillText(t,x,y) }
function shadow(x,y,w,h,a=.25){ g.fillStyle=`rgba(40,15,0,${a})`; g.beginPath(); g.ellipse(x,y,w,h,0,0,7); g.fill() }

class Kitchen{
  constructor(vi,li,done){
    Object.assign(this,makeLevel(vi,li)); this.done=done; this.t=0; this.earned=0; this.slots=[null,null,null,null]; this.queue=this.guests.slice(); this.piles=[]; this.fx=[]; this.pops=[]; this.fly=[];
    this.combo=0; this.comboT=0; this.best=0; this.meter=0; this.rushT=0; this.x2T=0; this.burns=0; this.lost=0; this.happy=0; this.critic=null; this.over=0; this.paused=true; this.anim={}; this.shown=0; this.log=[];
    const v=this.v,U=id=>up(vi,id), spd=Math.pow(.86,U('speed'));
    this.q=1+.12*U('quality'); this.pat=1+.12*U('decor');
    this.plates=[]; for(let i=0;i<2+U('plates');i++) this.plates.push({parts:[],key:'pl'+i,a:0});
    this.cook=[];
    this.locked=[];
    v.cook.forEach((c,ci)=>{ const twin=v.cook.length>1, items=c.items.filter(i=>this.rec.some(r=>r.parts.includes(i))); if(!items.length) return;
      for(let i=0;i<c.max;i++){ const at={q:twin?ci*2+i:i,twin,ci,i}; if(i<c.start+U('cook')) this.cook.push({st:c.st,items:c.items,T:c.t*spd,B:c.b+2.2*U('guard'),...at,key:`ck${ci}${i}`,id:null,t:0}); else this.locked.push({...at,st:c.st}) } });
    if(this.hasS) for(let i=0;i<2;i++){ if(i<1+U('side')) this.cook.push({st:v.side.st,items:[v.side.id],side:1,T:v.side.t*spd,B:9+2.2*U('guard'),i,key:'sd'+i,id:null,t:0}); else this.locked.push({side:1,i,st:v.side.st}) }
    this.glass=[]; if(this.hasD) for(let i=0;i<1+U('glass');i++) this.glass.push({t:0,T:4.2*Math.pow(.85,U('glass'))});
    const used=p=>this.rec.some(r=>r.parts.includes(p)); this.bins=[];
    if(this.hasS) this.bins.push({k:'raw',id:v.side.id,sd:1});
    const cooked=v.cook.flatMap(c=>c.items); if(!cooked.includes(v.base)) this.bins.push({k:'base',id:v.base});
    v.tops.forEach(t=>{ if(used(t)) this.bins.push({k:'top',id:t}) }); cooked.filter(used).forEach(id=>this.bins.push({k:'raw',id,meat:1}));
    this.bins.forEach(b=>b.key='bin'+b.id); this.place() }
  // screen positions; called again whenever the phone is rotated
  place(){ const cols=[97,272,447,622];
    this.plates.forEach((p,i)=>{ p.x=P?[262,446][i%2]:[695,898][i%2]; p.y=(P?[884,1012]:[428,556])[i>>1] });
    [...this.cook,...this.locked].forEach(c=>{ if(c.side){ c.x=P?630:450; c.y=(P?[884,1012]:[424,552])[c.i] } else if(P){ c.x=cols[c.q]; c.y=1146 } else { c.x=[1140,1300][c.twin?c.ci:c.i%2]; c.y=[424,552][c.twin?c.i:c.i>>1] } });
    if(P){ const n=this.bins.length, rows=n>4?[Math.ceil(n/2),n>>1]:[n]; let k=0; rows.forEach((m,ri)=>{ for(let i=0;i<m;i++){ const b=this.bins[k++]; b.x=360+(i-(m-1)/2)*175; b.y=rows.length>1?[1285,1416][ri]:1330 } }) }
    else { let x=600, m=this.bins.filter(b=>b.meat), q=0; this.bins.forEach(b=>{ b.y=652; if(b.sd) b.x=450; else if(b.meat) b.x=m.length>1?1160+130*q++:this.bins.length>7?1322:1220; else { b.x=x; x+=118 } }) } }
  get openItems(){ const o=[]; this.slots.forEach(c=>{ if(c&&c.st==='wait') c.items.forEach(it=>{ if(!it.done) o.push({c,it}) }) }); return o }
  pop(key){ this.anim[key]=this.t } shake(key){ this.anim['s'+key]=this.t; Snd.play('bad') }
  say(t,x,y,c='#fff',s=34){ g.font=`800 ${s}px ${FONT}`; const hw=g.measureText(t).width/2+14; x=clamp(x,hw,W-hw); this.pops.push({t,x,y,c,s,a:0}) }
  sub(a,b){ return a.every(p=>b.includes(p)) }
  same(a,b){ return a.length===b.length&&this.sub(a,b) }
  // which plate should this part go on? prefers a plate somebody is waiting for
  target(part){ let best=null,bs=0; const dishes=this.openItems.filter(o=>o.it.k==='dish').map(o=>o.it.parts), claimed=this.claims();
    this.plates.forEach((p,i)=>{ if(p.parts.includes(part)) return; const isBase=part===this.v.base; if(isBase!==!p.parts.length) return; const n=[...p.parts,part]; if(!this.rec.some(r=>this.sub(n,r.parts))) return;
      let s=1; if(dishes.some(d=>this.sub(n,d))) s=10+n.length+(claimed[i]&&claimed[i].includes(part)?20:0); if(s>bs){ bs=s; best=p } });
    return [best,bs] }
  claims(){ const res=[], left=this.openItems.filter(o=>o.it.k==='dish').sort((a,b)=>a.c.p/a.c.P-b.c.p/b.c.P).map(o=>o.it.parts); const order=this.plates.map((p,i)=>i).sort((a,b)=>this.plates[b].parts.length-this.plates[a].parts.length);
    order.forEach(i=>{ const p=this.plates[i].parts; if(!p.length) return; const j=left.findIndex(d=>this.sub(p,d)); if(j>=0) res[i]=left.splice(j,1)[0] }); this.unclaimed=left; return res }
  press(x,y){ if(this.over||this.paused) return; const h=this.hits().filter(h=>Math.abs(x-h.x)<=h.w/2&&Math.abs(y-h.y)<=h.h/2).sort((a,b)=>Math.hypot(a.x-x,a.y-y)-Math.hypot(b.x-x,b.y-y))[0]; if(h) this.act(h.key) }
  hits(){ const h=[]; const a=(key,x,y,w,hh)=>h.push({key,x,y,w,h:hh});
    this.piles.forEach(p=>a('pile'+p.s,CX[p.s],SURF-5,170,90)); this.plates.forEach(p=>a(p.key,p.x,p.y,196,130)); this.cook.forEach(c=>a(c.key,c.x,c.y,156,128)); this.bins.forEach(b=>a(b.key,b.x,b.y,P?168:116,P?126:118));
    const [dx,my,gy]=LY.drink, [bx,bs,by]=LY.bo; if(this.hasD) a('drink',dx,(my+gy)/2-12,P?164:200,240); BOOST.forEach((b,i)=>a('bo'+i,bx+i*bs,by,bs,P?66:100)); const R=LY.rush; a('rush',R[0]+R[2]/2,R[1]+25,R[2],P?62:70); a('pause',LY.pause[0]+28,LY.pause[1]+26,90,P?62:70); return h }
  act(key){ const v=this.v, K=key.slice(0,2);
    if(key==='pause'){ UI.pause(); return }
    if(key==='rush'){ if(this.meter>=100&&!this.rushT){ this.meter=0; this.rushT=8; Snd.play('rush'); Snd.fast=true; haptic('success'); this.say('CHEF RUSH!',W/2,P?470:200,'#ffe14a',90) } return }
    if(K==='pi'){ this.collect(+key[4]); return }
    if(K==='bo'){ const b=BOOST[+key[2]]; if(!S.boost[b.id]){ this.shake(key); return } S.boost[b.id]--; save(); this.pop(key); Snd.play('rush'); haptic('medium');
      if(b.id==='cookie') this.slots.forEach((c,i)=>{ if(c&&c.st==='wait'){ c.p=c.P; this.burst(CX[i],LY.GY-16,'heart',6) } }); if(b.id==='bolt') this.cook.forEach(c=>{ if(c.id&&c.t<c.T) c.t=c.T-.01 }); if(b.id==='x2') this.x2T=20; return }
    if(key==='drink'){ const gl=this.glass.find(x=>x.t>=x.T); if(!gl||!this.serve(o=>o.k==='drink',LY.drink[0],LY.drink[2]-12,v.drink)){ this.shake(key); return } gl.t=0; return }
    if(K==='pl'){ const p=this.plates.find(p=>p.key===key); if(!p.parts.length){ return } if(p.last&&this.t-p.last<.36&&!this.wants(p.parts)){ p.parts=[]; p.last=0; Snd.play('trash'); this.puff(p.x,p.y); this.pop('trash'); return }
      if(this.serve(o=>o.k==='dish'&&this.same(o.parts,p.parts),p.x,p.y,p.parts)){ p.parts=[]; return } p.last=this.t; this.shake(key); if(!S.seen.trash){ this.say('Double-tap to throw away',p.x,p.y-70,'#fff',24) } return }
    if(K==='ck'||K==='sd'){ const c=this.cook.find(c=>c.key===key); if(!c.id) return; if(c.t<c.T){ this.shake(key); return }
      if(c.t>=c.T+c.B){ c.id=null; Snd.play('trash'); this.puff(c.x,c.y); this.pop('trash'); return }
      if(c.side){ if(this.serve(o=>o.k==='side',c.x,c.y,c.id)) c.id=null; else this.shake(key); return }
      const [p,s]=this.target(c.id); if(!p){ this.shake(key); return } p.parts.push(c.id); p.a=this.t; c.id=null; this.pop(p.key); Snd.play('put'); haptic('light'); return }
    const b=this.bins.find(b=>b.key===key); if(!b) return; this.pop(key);
    if(b.k==='raw'){ const c=this.cook.find(c=>!c.id&&c.items.includes(b.id)); if(!c){ this.shake(key); return } c.id=b.id; c.t=0; c.rang=0; this.pop(c.key); Snd.play('sizzle'); haptic('light'); return }
    const [p,s]=this.target(b.id); if(!p||(b.k==='top'&&s<10)){ this.shake(key); if(b.k==='base'&&!p) this.say('Plates are full',b.x,b.y-80,'#fff',24); return } p.parts.push(b.id); p.a=this.t; this.pop(p.key); Snd.play('put'); haptic('light') }
  wants(parts){ return this.openItems.some(o=>o.it.k==='dish'&&this.same(o.it.parts,parts)) }
  serve(f,x,y,what){ const o=this.openItems.filter(o=>f(o.it)).sort((a,b)=>a.c.p/a.c.P-b.c.p/b.c.P)[0]; if(!o) return false; o.it.done=true; const c=o.c,v=this.v; 
    this.combo=this.comboT>0?this.combo+1:1; this.comboT=4.2; this.best=Math.max(this.best,this.combo); if(!this.rushT) this.meter=Math.min(100,this.meter+4+Math.min(this.combo,8)*1.6);
    c.p=Math.min(c.P,c.p+c.P*.18); c.hop=this.t; c.pay+=itemPrice(v,o.it)*this.q; S.served++;
    if(this.combo>=3){ const b=Math.round(this.combo*1.2*v.m); c.pay+=b; this.say(`Combo ×${this.combo}`,CX[c.s]+(P?0:20),LY.sayY,['#ffe14a','#ffb52e','#ff8a3d','#ff6a8a'][Math.min(3,(this.combo-3)>>1)],30+Math.min(this.combo,8)*2) }
    this.fly.push({im:Array.isArray(what)?dishImg(v,what):what,x,y,X:CX[c.s],Y:LY.GY+40,t:0}); Snd.play('serve',this.combo-1); haptic('light');
    if(c.items.every(i=>i.done)){ c.st='happy'; c.at=this.t; const tip=.32*c.p/c.P*this.pat, mul=(c.kind==='vip'?2:c.kind==='critic'?1.5:1)*(this.x2T>0?2:1); c.pay=Math.round(c.pay*(1+tip)*mul); this.happy++; if(c.kind==='critic') this.critic=c.p/c.P>.3; this.burst(CX[c.s],LY.GY-46,'heart',5) }
    return true }
  collect(s){ const i=this.piles.findIndex(p=>p.s===s); if(i<0) return; const p=this.piles.splice(i,1)[0]; this.earned+=p.v; Snd.play('coin'); this.say('+'+p.v,CX[s],SURF-50,'#ffe14a',38); for(let k=0;k<Math.min(9,3+p.v/20/this.v.m);k++) this.fx.push({n:'coin',x:CX[s]+(Math.random()-.5)*70,y:SURF-10,X:LY.coin[0],Y:LY.coin[1],t:-k*.045,T:.55,w:36}) }
  burst(x,y,n,k){ for(let i=0;i<k;i++) this.fx.push({n,x,y,vx:(Math.random()-.5)*260,vy:-120-Math.random()*200,t:0,T:.9,w:26+Math.random()*16,grav:420}) }
  puff(x,y){ for(let i=0;i<7;i++) this.fx.push({smoke:1,x:x+(Math.random()-.5)*50,y,vx:(Math.random()-.5)*60,vy:-40-Math.random()*50,t:0,T:.7,w:22,c:'90,80,75'}) }
  update(dt){ if(this.paused) return; this.t+=dt; const v=this.v;
    if(this.comboT>0&&(this.comboT-=dt)<=0) this.combo=0; if(this.x2T>0) this.x2T-=dt; if(this.rushT>0&&(this.rushT-=dt)<=0){ this.rushT=0; Snd.fast=false }
    // guests
    const act=this.slots.filter(Boolean).length; 
    if(this.queue.length&&this.t>=this.queue[0].t&&act<this.L.slots){ const free=[1,2,0,3].filter(s=>!this.slots[s]&&!this.piles.some(p=>p.s===s)); if(free.length){ const q=this.queue.shift(), s=free[Math.floor(Math.random()*free.length)]; const P=(21+7*q.items.length+q.items.filter(i=>i.k==='dish').length*3)*(q.kind==='vip'?.8:1)*(this.li===0?1.6:1)*this.pat*(v.big?1.08:1);
        this.slots[s]={s,kind:q.kind,items:q.items.map(i=>({...i})),st:'in',at:this.t,p:P,P,pay:0,side:s<2?-1:1}; Snd.play('hello'); if(this.queue.length&&this.queue[0].t<this.t+.8) this.queue[0].t=this.t+.8+Math.random() } }
    else if(!act&&this.queue.length&&this.queue[0].t>this.t+1) this.queue[0].t=this.t+1;
    this.slots.forEach((c,i)=>{ if(!c) return; const e=this.t-c.at;
      if(c.st==='in'&&e>.7) c.st='wait'; else if(c.st==='wait'){ if(!this.rushT) c.p-=dt; if(c.p<=0){ c.st='mad'; c.at=this.t; this.lost++; this.combo=0; Snd.play('angry'); haptic('warning'); this.say('Too slow!',CX[i],LY.madY,'#ff8a7a',34); if(c.kind==='critic') this.critic=false; if(c.pay) this.piles.push({s:i,v:Math.round(c.pay*.5),at:this.t}) } }
      else if(c.st==='happy'&&e>.75){ this.piles.push({s:i,v:c.pay,at:this.t}); c.st='out'; c.at=this.t; Snd.play('coin') } else if(c.st==='mad'&&e>.8){ c.st='out'; c.mad=1; c.at=this.t } else if(c.st==='out'&&e>.6) this.slots[i]=null });
    this.piles.filter(p=>this.t-p.at>4.5).forEach(p=>this.collect(p.s));
    // cooking
    this.cook.forEach(c=>{ if(!c.id) return; const was=c.t; c.t+=c.t<c.T?dt*(this.rushT?5:1):(this.rushT?0:dt); if(was<c.T&&c.t>=c.T){ c.t=c.T; this.pop(c.key); Snd.play('ready') } if(was<c.T+c.B&&c.t>=c.T+c.B){ this.burns++; Snd.play('burnt'); haptic('warning'); this.puff(c.x,c.y) }
      if(Math.random()<dt*(c.t>c.T+c.B*.55?9:3.5)) this.fx.push({smoke:1,x:c.x+(Math.random()-.5)*60,y:c.y-20,vx:(Math.random()-.5)*12,vy:-45,t:0,T:1.1,w:12,c:c.t>c.T+c.B*.55?'70,60,60':'255,255,255'}) });
    let pour=this.glass.find(x=>x.t<x.T); if(pour){ const was=pour.t; pour.t+=dt*(this.rushT?5:1); if(pour.t>=pour.T) Snd.play('pour') }
    this.fx=this.fx.filter(f=>{ f.t+=dt; if(f.X===undefined&&f.t>0){ f.x+=f.vx*dt; f.y+=f.vy*dt; if(f.grav) f.vy+=f.grav*dt } return f.t<f.T }); this.fly=this.fly.filter(f=>(f.t+=dt/.32)<1); this.pops=this.pops.filter(p=>(p.a+=dt)<1.1); this.shown=lerp(this.shown,this.earned,Math.min(1,dt*7));
    if(!this.over&&!this.queue.length&&!act){ this.piles.slice().forEach(p=>this.collect(p.s)); this.over=this.t } if(this.over&&this.t-this.over>1.1&&!this.ended){ this.ended=1; Snd.fast=false; this.done(this.result()) } }
  result(){ const L=this.L; let st=this.goal.filter(x=>this.earned>=x).length, ok=true; if(L.rule==='burn') ok=this.burns<=L.lim; if(L.rule==='lost') ok=this.lost<=L.lim; if(L.rule==='combo') ok=this.best>=L.lim; if(L.rule==='critic') ok=!!this.critic; return {stars:ok?st:0,ok,earned:this.earned,happy:this.happy,lost:this.lost,best:this.best,goal:this.goal} }
  // the next sensible move: drives the tutorial hand (and the balance bot)
  suggest(all){ const v=this.v; if(this.meter>=100&&!this.rushT&&all) return 'rush'; const open=this.openItems, dishes=open.filter(o=>o.it.k==='dish'); 
    for(const p of this.plates) if(p.parts.length&&this.wants(p.parts)) return p.key;
    if(this.glass.some(x=>x.t>=x.T)&&open.some(o=>o.it.k==='drink')) return 'drink';
    const ck=this.cook; for(const c of ck) if(c.id&&c.side&&c.t>=c.T&&c.t<c.T+c.B&&open.some(o=>o.it.k==='side')) return c.key;
    for(const c of ck) if(c.id&&c.t>=c.T+c.B) return c.key;
    if(this.piles.length) return 'pile'+this.piles[0].s;
    for(const c of ck) if(c.id&&!c.side&&c.t>=c.T&&(this.target(c.id)[1]>=10||(c.id===v.base&&all&&this.target(c.id)[1]))) return c.key;
    const cl=this.claims(); const cooked=v.cook.flatMap(c=>c.items);
    for(let i=0;i<this.plates.length;i++) if(cl[i]) for(const q of cl[i]) if(!this.plates[i].parts.includes(q)&&!cooked.includes(q)) return 'bin'+q;
    const raw=(id,need)=>{ const have=ck.filter(c=>c.id===id&&c.t<c.T+c.B).length; return have<need&&ck.some(c=>!c.id&&c.items.includes(id)) };
    for(const id of cooked){ let need=0; cl.forEach((d,i)=>{ if(d&&d.includes(id)&&!this.plates[i].parts.includes(id)) need++ }); need+=this.unclaimed.filter(d=>d.includes(id)).length; if(raw(id,need)) return 'bin'+id }
    if(!cooked.includes(v.base)&&this.unclaimed.length&&this.plates.some(p=>!p.parts.length)) return 'bin'+v.base;
    if(this.hasS&&raw(v.side.id,open.filter(o=>o.it.k==='side').length||(all?1:0))) return 'bin'+v.side.id;
    const stuck=this.plates.find((p,i)=>p.parts.length&&!cl[i]&&this.unclaimed.length&&!this.plates.some(q=>!q.parts.length)&&dishes.length); if(stuck&&all) { stuck.last=this.t; return stuck.key }
    return null }
  k(key,base=1){ const a=this.anim[key], t=a===undefined?9:this.t-a; return base*(t<.25?1+.16*Math.sin(t/.25*Math.PI):1) }
  sh(key){ const a=this.anim['s'+key], t=a===undefined?9:this.t-a; return t<.3?Math.sin(t*60)*7*(1-t/.3):0 }
  draw(){ const v=this.v,t=this.t; if(P) g.drawImage(IMG['bg'+v.id],W/2-867,0,1733,800); else g.drawImage(IMG['bg'+v.id],0,0,W,H);
    this.slots.forEach((c,i)=>c&&this.guest(c,i)); if(P) g.drawImage(IMG['pcounter'+v.id],0,740,W,820); else g.drawImage(IMG['counter'+v.id],0,312,W,408);
    this.piles.forEach(p=>{ const e=back((t-p.at)/.3); [[-38,4],[36,5],[0,8],[-18,-12],[20,-10],[2,-26]].slice(0,p.v>60*v.m?6:p.v>28*v.m?4:3).forEach(([x,y])=>spr('coin',CX[p.s]+x,SURF+y-6,46*e)) });
    this.slots.forEach((c,i)=>c&&(c.st==='wait'||c.st==='in')&&this.bubble(c,i));
    if(this.hasD){ const sx=this.sh('drink'), [dx,my,gy]=LY.drink, gp=P?50:66, gw=P?58:70; shadow(dx,my+55,62,16); spr('machine'+v.id,dx+sx,my,P?196:212); this.glass.forEach((q,i)=>{ const n=this.glass.length, x=dx+(i-(n-1)/2)*gp+sx, f=q.t/q.T; shadow(x,gy+42,24,8); if(f>=1) fit(v.drink,x,gy,gw,88); else { fit(v.drink,x,gy,gw,88,.25); const b=BOX[v.drink]; if(f>0){ g.save(); g.beginPath(); g.rect(x-40,gy+44-88*f,80,90); g.clip(); fit(v.drink,x,gy,gw,88); g.restore() } } }) }
    this.locked.forEach(c=>{ spr('st_'+c.st,c.x,c.y,168,{a:.35}); g.fillStyle='rgba(30,20,40,.55)'; g.beginPath(); g.arc(c.x,c.y,24,0,7); g.fill(); this.lock(c.x,c.y) });
    this.cook.forEach(c=>{ const s=this.k(c.key), x=c.x+this.sh(c.key); shadow(c.x,c.y+44,70,20,.3); spr('st_'+c.st,x,c.y,172); if(!c.id) return; const d=c.t>=c.T, b=c.t>=c.T+c.B, im=b?burnt(c.id):d?c.id:c.id+'_raw', wob=!d?Math.sin(t*22+c.x)*1.1:0, tall=c.id==='fries'&&d||c.id==='cupcake';
      if(b) spr(im,x,c.y-6,136*s); else fit(im,x+wob,c.y-(tall?16:8),(tall?96:114)*s,(tall?106:92)*s); 
      if(!d){ if(c.t/c.T>.5){ const n=c.id; g.save(); fit(n,x+wob,c.y-(tall?16:8),(tall?96:114)*s,(tall?106:92)*s,(c.t/c.T-.5)*1.6); g.restore() } this.ring(c.x+60,c.y-46,c.t/c.T,'#5be05a') } else if(!b){ const f=(c.t-c.T)/c.B; this.ring(c.x+60,c.y-46,1-f,f>.55?'#ff4a3a':'#ffc22e',1); if(f>.55&&Math.sin(t*16)>0) txt('!',c.x+60,c.y-46,26,'#fff',null) } else txt('✕',c.x+60,c.y-46,26,'#ff6a5a') });
    this.plates.forEach(p=>{ const s=this.k(p.key), x=p.x+this.sh(p.key); shadow(p.x,p.y+18,80,40,.28); if(!p.parts.length) spr(v.plate,x,p.y,196*s); else { const im=dishImg(v,p.parts); spr(im,x,p.y-20,196*s); if(this.wants(p.parts)){ const b=Math.sin(t*6)*4; g.fillStyle='#3fc84a'; g.strokeStyle='#fff'; g.lineWidth=4; g.beginPath(); g.arc(p.x+66,p.y-48+b,20,0,7); g.fill(); g.stroke(); g.lineWidth=5; g.lineCap='round'; g.beginPath(); g.moveTo(p.x+58,p.y-48+b); g.lineTo(p.x+64,p.y-41+b); g.lineTo(p.x+75,p.y-55+b); g.stroke() } } });
    this.bins.forEach(b=>{ const s=this.k(b.key), x=b.x+this.sh(b.key), n=b.k==='raw'?b.id+'_raw':b.id; shadow(b.x,b.y+38,58,14,.3); g.save(); if(P){ g.translate(x,b.y); g.scale(1.2,1.2); g.translate(-x,-b.y) } spr('tray',x,b.y,134); 
      const big=/lettuce$|cheese|bun|tortilla|tomato|patty|steak|pancake|rice|pasta|salmon|tuna|nori|avocado|tempura|garlic|churros|miso/.test(n)&&n!=='shredlettuce'; g.save(); g.beginPath(); g.rect(x-70,b.y-95,140,134); g.clip();
      if(big) for(let i=0;i<3;i++) fit(n,x+[-7,6,0][i],b.y+4-i*9,98*s,70*s); else [[-24,-6],[24,-8],[0,-14],[-20,10],[22,10],[0,6]].forEach(([dx,dy])=>fit(n,x+dx,b.y+dy-4,62*s,50*s)); g.restore(); g.restore() });
    BOOST.forEach((b,i)=>{ const x=LY.bo[0]+i*LY.bo[1]+this.sh('bo'+i), y=LY.bo[2], n=S.boost[b.id]||0; g.fillStyle='rgba(40,20,60,.55)'; g.beginPath(); g.arc(x,y,32,0,7); g.fill(); g.strokeStyle=n?'#ffe14a':'#ffffff55'; g.lineWidth=3; g.stroke(); fit(b.id,x,y,44*this.k('bo'+i),44*this.k('bo'+i),n?1:.35); if(n){ g.fillStyle='#ff4a5a'; g.beginPath(); g.arc(x+23,y-23,13,0,7); g.fill(); txt(n,x+23,y-22,18,'#fff',null) } });
    if(this.rushT){ g.save(); const a=.22+.08*Math.sin(t*14), gr=g.createRadialGradient(W/2,H/2,300,W/2,H/2,880); gr.addColorStop(0,'rgba(255,180,30,0)'); gr.addColorStop(1,`rgba(255,120,20,${a*2})`); g.fillStyle=gr; g.fillRect(0,0,W,H); g.restore() }
    this.fly.forEach(f=>{ const e=f.t*f.t*(3-2*f.t), x=lerp(f.x,f.X,e), y=lerp(f.y,f.Y,e)-Math.sin(e*Math.PI)*60; typeof f.im==='string'?fit(f.im,x,y,90,90):spr(f.im,x,y,lerp(164,100,e)) });
    this.hud(); 
    this.fx.forEach(f=>{ if(f.t<0) return; const e=f.t/f.T; if(f.smoke){ g.fillStyle=`rgba(${f.c},${.38*(1-e)})`; g.beginPath(); g.arc(f.x,f.y,f.w*(.6+e),0,7); g.fill() } else if(f.X!==undefined) fit(f.n,lerp(f.x,f.X,e*e),lerp(f.y,f.Y,e*e)-Math.sin(e*3.14)*50,f.w,f.w); else fit(f.n,f.x,f.y,f.w,f.w,1-e*e) });
    this.pops.forEach(p=>{ g.save(); g.globalAlpha=clamp((1.1-p.a)*3); txt(p.t,p.x,p.y-p.a*34,p.s*back(p.a/.22),p.c); g.restore() });
    if(this.hintOn&&!this.over){ const k=this.suggest(), h=k&&this.hits().find(h=>h.key===k); if(h){ const b=Math.abs(Math.sin(t*5))*16; g.save(); g.strokeStyle='#ffe14a'; g.lineWidth=5; g.globalAlpha=.55+.45*Math.sin(t*8); rr(h.x-h.w/2+4,h.y-h.h/2+4,h.w-8,h.h-8,22); g.stroke(); g.globalAlpha=1; const up=h.y>(P?820:430), y=up?h.y-h.h/2-16-b:h.y+h.h/2+16+b, d=up?1:-1; g.fillStyle='#ffd21f'; g.strokeStyle='#7a3a10'; g.lineWidth=6; g.lineJoin='round'; g.beginPath(); g.moveTo(h.x,y+d*8); g.lineTo(h.x-24,y-d*18); g.lineTo(h.x-10,y-d*18); g.lineTo(h.x-10,y-d*44); g.lineTo(h.x+10,y-d*44); g.lineTo(h.x+10,y-d*18); g.lineTo(h.x+24,y-d*18); g.closePath(); g.stroke(); g.fill(); g.restore() } } }
  lock(x,y){ g.fillStyle='#ffd23d'; rr(x-11,y-4,22,17,4); g.fill(); g.strokeStyle='#ffd23d'; g.lineWidth=4; g.beginPath(); g.arc(x,y-5,7,Math.PI,0); g.stroke() }
  ring(x,y,f,c,full){ g.fillStyle='rgba(35,20,45,.75)'; g.beginPath(); g.arc(x,y,20,0,7); g.fill(); g.fillStyle=c; g.beginPath(); g.moveTo(x,y); g.arc(x,y,15,-Math.PI/2,-Math.PI/2+f*Math.PI*2); g.closePath(); g.fill(); g.strokeStyle='#fff'; g.lineWidth=3; g.beginPath(); g.arc(x,y,20,0,7); g.stroke() }
  guest(c,i){ const e=this.t-c.at, f=c.p/c.P; let x=CX[i], y=LY.GY, a=1; if(c.st==='in'){ const q=1-Math.pow(1-clamp(e/.7),3); x=lerp(c.side<0?-160:W+160,CX[i],q); y-=Math.abs(Math.sin(e*13))*12 } if(c.st==='out'){ const q=clamp(e/.6); x=lerp(CX[i],c.side<0?-180:W+180,q*q); y-=Math.abs(Math.sin(e*13))*12 }
    if(c.st==='happy') y-=Math.abs(Math.sin(e*9))*24; const h=this.t-(c.hop||-9); if(h<.35) y-=Math.sin(h/.35*3.14)*20; let r=0; if(c.st==='mad'||(c.st==='wait'&&f<.25)) r=Math.sin(this.t*24)*.02;
    const m=c.st==='happy'||(c.st==='out'&&!c.mad)?'happy':c.st==='mad'||c.mad||f<.3?'angry':f>.62?'happy':'ok', br=1+Math.sin(this.t*2.4+i)*.007; spr(`${c.kind}_${m}`,x,y,LY.GW,{r,sy:br}) }
  bubble(c,i){ const k=c.st==='in'?0:back(clamp((this.t-c.at-.7)/.25)); if(k<=0) return; const n=c.items.length, w=P?132:122, h=(P?[0,118,178,246]:[0,132,208,262])[n], x=CX[i]+(P?0:168), y=P?540-h:66+(262-h)/2, f=clamp(c.p/c.P), ih=(h-16)/n, ox=P?x:x-w/2, oy=P?y+h:y+h/2; g.save(); g.translate(ox,oy); g.scale(k,k); g.translate(-ox,-oy);
    g.shadowColor='rgba(40,10,0,.3)'; g.shadowBlur=12; g.shadowOffsetY=4; g.fillStyle='#fffdf6'; rr(x-w/2,y,w,h,20); g.fill(); g.beginPath(); if(P){ g.moveTo(x-15,y+h-2); g.lineTo(x,y+h+17); g.lineTo(x+15,y+h-2) } else { g.moveTo(x-w/2+2,y+h/2-14); g.lineTo(x-w/2-18,y+h/2+4); g.lineTo(x-w/2+2,y+h/2+16) } g.fill(); g.shadowColor='transparent';
    if(c.kind==='vip'||c.kind==='critic'){ g.strokeStyle=c.kind==='vip'?'#ffb81c':'#c8202c'; g.lineWidth=5; rr(x-w/2,y,w,h,20); g.stroke(); txt(c.kind==='vip'?'VIP ×2':'CRITIC',CX[i],LY.tagY,30,c.kind==='vip'?'#ffe14a':'#ffb0a8') }
    c.items.forEach((it,j)=>{ const yy=y+8+ih*(j+.5), xx=x-9; if(it.k==='dish') spr(dishImg(this.v,it.parts),xx,yy-7,Math.min(108,ih*1.2),{a:it.done?.25:1}); else fit(it.id,xx,yy,74,ih-14,it.done?.25:1); if(it.done){ g.strokeStyle='#3fc84a'; g.lineWidth=11; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); g.moveTo(xx-18,yy); g.lineTo(xx-4,yy+15); g.lineTo(xx+22,yy-16); g.stroke() } });
    g.fillStyle='#e9dcc8'; rr(x+w/2-20,y+14,11,h-28,6); g.fill(); g.fillStyle=f>.62?'#4fce4a':f>.3?'#ffb81c':'#ff4a3a'; const hh=(h-28)*f; rr(x+w/2-20,y+14+(h-28)-hh,11,hh,6); g.fill(); g.restore() }
  hud(){ const h=50,L=this.L,pill=(x,y,w,c='rgba(45,22,60,.78)')=>{ g.fillStyle=c; rr(x,y,w,h,25); g.fill(); g.strokeStyle='rgba(255,255,255,.28)'; g.lineWidth=2.5; g.stroke() };
    { const [x,y]=LY.pause; pill(x,y,56,'#ff8b2e'); g.fillStyle='#fff'; rr(x+18,y+13,7,24,3); g.fill(); rr(x+31,y+13,7,24,3); g.fill() }
    { const [x,y,w]=LY.info; pill(x,y,w); txt(`Guests ${this.queue.length+this.slots.filter(c=>c&&c.st!=='out').length}`,x+20,y+26,25,'#fff',null,'left'); let r='';
      if(L.rule==='burn') r=`Burnt ${this.burns}/${L.lim}`; if(L.rule==='lost') r=`Lost ${this.lost}/${L.lim}`; if(L.rule==='combo') r=`Best ×${this.best}/${L.lim}`; if(L.rule==='critic') r=this.critic===null?'Critic!':this.critic?'Critic ✓':'Critic ✕'; if(L.rush&&!r) r='Rush hour';
      const bad=(L.rule==='burn'&&this.burns>L.lim)||(L.rule==='lost'&&this.lost>L.lim)||this.critic===false; if(r) txt(r,x+w-18,y+26,22,bad?'#ff8a7a':'#ffe14a',null,'right') }
    { const [X,y,tw]=LY.cash; pill(X,y,tw); const x0=X+145,w=tw-170,mx=this.goal[2]*1.04; fit('coin',X+30,y+25,42,42); txt(fmt(Math.round(this.shown)),X+58,y+27,27,'#ffe14a',null,'left'); g.fillStyle='rgba(255,255,255,.18)'; rr(x0,y+17,w,17,9); g.fill(); const f=clamp(this.shown/mx); if(f>.03){ g.fillStyle='#ffc22e'; rr(x0,y+17,w*f,17,9); g.fill() }
      this.goal.forEach((q,i)=>{ const on=this.shown>=q-1; if(on&&!this['st'+i]){ this['st'+i]=1; this.pop('star'+i); if(this.t>.1) Snd.play('star',i) } spr(on?'star':'star_off',x0+w*q/mx,y+25,(on?46:38)*this.k('star'+i,1)) }) }
    { const [X,y,tw]=LY.rush, w=this.x2T>0?tw-120:tw, full=this.meter>=100, p=full?1+(P?.025:.05)*Math.sin(this.t*10):1, cx=X+w/2; g.save(); g.translate(cx,y+25); g.scale(p,p); g.translate(-cx,-y-25); g.fillStyle=full?'#ff5a2e':'rgba(45,22,60,.78)'; rr(X,y,w,h,25); g.fill(); g.strokeStyle=full?'#ffe14a':'rgba(255,255,255,.28)'; g.lineWidth=full?4:2.5; g.stroke(); const mw=w-80; fit('bolt',X+30,y+25,36,40); g.fillStyle='rgba(255,255,255,.18)'; rr(X+58,y+16,mw,19,9); g.fill(); const mf=this.rushT?this.rushT/8:this.meter/100; if(mf>.04){ g.fillStyle=this.rushT?'#ffe14a':'#ff8b2e'; rr(X+58,y+16,mw*mf,19,9); g.fill() } txt(full?'TAP: CHEF RUSH!':this.rushT?'RUSH!':'Chef Rush',X+58+mw/2,y+26,full?22:17,'#fff',null); g.restore();
      if(this.x2T>0){ pill(X+tw-110,y,110); fit('x2',X+tw-82,y+25,42,42); txt(Math.ceil(this.x2T)+'s',X+tw-38,y+27,24,'#fff',null) } } }
}
