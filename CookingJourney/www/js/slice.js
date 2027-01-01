'use strict';
/* Bonus round: swipe to slice food in the air */
class Slice{
  constructor(vi,done){ this.v=VENUES[vi]; this.done=done; this.t=0; this.T=25; this.items=[]; this.halves=[]; this.trail=[]; this.score=0; this.next=1; this.pops=[]; this.combo=0; this.ct=0; this.cuts=0; this.paused=true; this.flash=0;
    this.pool=[...new Set([this.v.base,...this.v.tops,this.v.side.id,...this.v.cook.flatMap(c=>c.items)])] }
  press(x,y){ this.trail=[{x,y,t:this.t}] } move(x,y){ const l=this.trail[this.trail.length-1]; this.trail.push({x,y,t:this.t}); if(l) this.cut(l.x,l.y,x,y) }
  cut(x1,y1,x2,y2){ if(this.paused||this.over) return; const dx=x2-x1,dy=y2-y1,L=dx*dx+dy*dy; if(L<9) return; this.items=this.items.filter(o=>{ const q=clamp(((o.x-x1)*dx+(o.y-y1)*dy)/L), d=Math.hypot(x1+dx*q-o.x,y1+dy*q-o.y); if(d>58) return true;
      const a=Math.atan2(dy,dx); if(o.bad){ this.score=Math.max(0,this.score-Math.round(25*this.v.m)); this.combo=0; this.flash=.35; this.pops.push({t:'Burnt!',x:o.x,y:o.y,a:0,c:'#ff8a7a'}); Snd.play('burnt'); haptic('warning') } else { this.combo=this.ct>0?this.combo+1:1; this.ct=.7; this.cuts++; const p=Math.round((3+Math.min(this.combo,8))*this.v.m*(o.gold?6:1)); this.score+=p; this.pops.push({t:'+'+p+(this.combo>2?` ×${this.combo}`:''),x:o.x,y:o.y-30,a:0,c:o.gold?'#ffe14a':'#fff'}); Snd.play('slice',Math.min(this.combo,8)); haptic('light') }
      [-1,1].forEach(s=>this.halves.push({...o,s,a,vx:o.vx-Math.sin(a)*150*s,vy:o.vy+Math.cos(a)*150*s,vr:s*3})); return false }) }
  update(dt){ if(this.paused) return; this.t+=dt; this.ct-=dt; this.flash-=dt; const go=this.t<this.T;
    if(go&&this.t>this.next){ const n=1+Math.floor(Math.random()*(1.6+this.t/8)); for(let i=0;i<n;i++){ const x=W*(.13+Math.random()*.74), lift=Math.sqrt(H/720), gold=Math.random()<.05, bad=!gold&&Math.random()<.16; this.items.push({id:this.pool[Math.floor(Math.random()*this.pool.length)],x,y:H+80+i*50,vx:(W/2-x)*(.2+Math.random()*.35),vy:(-900-Math.random()*190)*lift,r:0,vr:(Math.random()-.5)*5,bad,gold}) } this.next=this.t+lerp(1.05,.55,this.t/this.T)*(P?1.25:1); Snd.play('whoosh') }
    const mv=o=>{ o.vy+=850*dt; o.x+=o.vx*dt; o.y+=o.vy*dt; o.r+=o.vr*dt; return o.y<H+200 }; this.items=this.items.filter(mv); this.halves=this.halves.filter(mv); this.trail=this.trail.filter(p=>this.t-p.t<.13); this.pops=this.pops.filter(p=>(p.a+=dt)<.9);
    if(!go&&!this.items.length&&!this.over){ this.over=1; this.done({earned:this.score,cuts:this.cuts}) } }
  draw(){ { const s=Math.max(W/1560,H/720); g.drawImage(IMG['bg'+this.v.id],(W-1560*s)/2,0,1560*s,720*s) } g.fillStyle='rgba(40,15,60,.42)'; g.fillRect(0,0,W,H);
    const one=o=>{ if(o.gold){ g.fillStyle='rgba(255,220,60,.35)'; g.beginPath(); g.arc(0,0,82,0,7); g.fill() } if(o.bad){ g.strokeStyle='rgba(255,80,50,.8)'; g.lineWidth=5; g.beginPath(); g.arc(0,0,74,0,7); g.stroke() } const b=BOX[o.id], im=o.bad?burnt(o.id):IMG[o.id], s=138/Math.max(b[2],b[3]); g.drawImage(im,b[0],b[1],b[2],b[3],-b[2]*s/2,-b[3]*s/2,b[2]*s,b[3]*s) };
    this.items.forEach(o=>{ g.save(); g.translate(o.x,o.y); g.rotate(o.r); one(o); g.restore() });
    this.halves.forEach(o=>{ g.save(); g.translate(o.x,o.y); g.rotate(o.a+(o.r*.4)); g.beginPath(); g.rect(-100,o.s>0?0:-100,200,100); g.clip(); g.rotate(-o.a); one({...o,gold:0,bad:o.bad}); g.restore() });
    const T=this.trail; if(T.length>1){ g.lineCap='round'; for(let i=1;i<T.length;i++){ const k=i/T.length; g.strokeStyle=`rgba(255,255,255,${k})`; g.lineWidth=16*k; g.beginPath(); g.moveTo(T[i-1].x,T[i-1].y); g.lineTo(T[i].x,T[i].y); g.stroke() } }
    if(this.flash>0){ g.fillStyle=`rgba(255,50,30,${this.flash})`; g.fillRect(0,0,W,H) } this.pops.forEach(p=>{ g.save(); g.globalAlpha=clamp((.9-p.a)*3); txt(p.t,p.x,p.y-p.a*50,44*back(p.a/.2),p.c); g.restore() });
    const hx=P?60:160, hy=P?145:48; fit('coin',hx,hy,56,56); txt(fmt(this.score),hx+38,hy+4,46,'#ffe14a','#5a2412','left'); txt(Math.ceil(Math.max(0,this.T-this.t)),W-hx,hy+4,52,this.T-this.t<6?'#ff8a7a':'#fff') }
}
