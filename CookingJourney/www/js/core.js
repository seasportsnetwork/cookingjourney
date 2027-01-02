'use strict';
/* save data, native bridge, image loading, sound */
const native = m => { try{ window.webkit.messageHandlers.cj.postMessage(m) }catch(e){} };
const haptic = k => { if(S.haptics&&!(G&&G.auto)) native({t:'haptic',k}) };
const FRESH = () => ({v:1,coins:0,gems:5,stars:{},ups:{},open:[1,0,0,0,0,0],boost:{cookie:2,bolt:2,x2:1},music:true,sfx:true,haptics:true,seen:{},day:0,dayN:0,last:Date.now(),served:0,bonus:{},found:{},decor:{},friends:{},rep:{},st:{},aw:{},mis:null,gusPal:0});
let S = FRESH();
function load(){ let raw=window.__SAVE||null; try{ raw=raw||localStorage.getItem('cj') }catch(e){} if(raw) try{ S=Object.assign(FRESH(),typeof raw==='string'?JSON.parse(raw):raw) }catch(e){}
  Object.keys(S.ups).forEach(vi=>{ const d=S.ups[vi].decor; if(d){ S.decor[vi]=DECOR.slice(0,d).map(x=>x.id); delete S.ups[vi].decor } }); if(!S.st.served&&S.served) S.st.served=S.served }
function save(){ S.last=Date.now(); const j=JSON.stringify(S); try{ localStorage.setItem('cj',j) }catch(e){} native({t:'save',j}) }
// lifetime stats + today's missions
function track(k,n=1){ const mx=k==='combo', f=(o,key)=>{ o[key]=mx?Math.max(o[key]||0,n):(o[key]||0)+n }; f(S.st,k); missions().list.forEach(m=>{ if(m.k===k) m.v=mx?Math.max(m.v,n):m.v+n }) }
function missions(){ const d=Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5); if(!S.mis||S.mis.day!==d){ const r=rng(d*13+7), p=MISSIONS.filter(m=>m.k!=='fix'||(S.stars[0]||[])[3]); for(let i=p.length-1;i>0;i--){ const j=Math.floor(r()*(i+1)); [p[i],p[j]]=[p[j],p[i]] } S.mis={day:d,all:0,list:p.slice(0,3).map(m=>({k:m.k,n:m.n,v:0,got:0}))} } return S.mis }
const upCost = (vi,id) => { const u=UPS.find(x=>x.id===id), l=up(vi,id); return l>=u.max(VENUES[vi])?0:Math.round(u.c[l]*VENUES[vi].m/10)*10 };
const decorOf = vi => S.decor[vi]||[];
const up = (vi,id) => (S.ups[vi]||{})[id]||0;
const vStars = vi => (S.stars[vi]||[]).reduce((a,b)=>a+(b||0),0);
const allStars = () => VENUES.reduce((a,_,i)=>a+vStars(i),0);
const fmt = n => n>=1e6?(n/1e6).toFixed(1)+'M':n>=1e4?(n/1e3).toFixed(1).replace('.0','')+'K':Math.floor(n).toLocaleString('en-US');

const IMG = {};
function loadImages(names, prog){ let d=0; return Promise.all(names.map(n=>IMG[n]?(prog&&prog(++d/names.length)):new Promise(r=>{ const i=new Image(); i.onload=i.onerror=()=>{ IMG[n]=i; prog&&prog(++d/names.length); r() }; i.src='img/'+n+'.webp' }))) }

const Snd = {
  ac:null, mus:null, step:0, next:0, tune:0,
  init(){ if(this.ac){ if(this.ac.state!=='running') this.ac.resume(); return }
    const A=window.AudioContext||window.webkitAudioContext; if(!A) return; const a=this.ac=new A();
    const c=a.createDynamicsCompressor(); c.connect(a.destination); this.fx=a.createGain(); this.fx.gain.value=.5; this.fx.connect(c); this.mu=a.createGain(); this.mu.gain.value=S.music?.2:0; this.mu.connect(c);
    const n=this.nb=a.createBuffer(1,a.sampleRate,a.sampleRate), d=n.getChannelData(0); for(let i=0;i<d.length;i++) d[i]=Math.random()*2-1;
    setInterval(()=>this.sched(),90) },
  tone(f,t,d,type='sine',g=.3,to=0,out){ const a=this.ac,o=a.createOscillator(),v=a.createGain(); o.type=type; o.frequency.setValueAtTime(f,t); if(to) o.frequency.exponentialRampToValueAtTime(to,t+d); v.gain.setValueAtTime(0,t); v.gain.linearRampToValueAtTime(g,t+.008); v.gain.exponentialRampToValueAtTime(.0008,t+d); o.connect(v); v.connect(out||this.fx); o.start(t); o.stop(t+d+.02) },
  noise(t,d,g=.2,f=3000,q=.7,type='bandpass',out){ const a=this.ac,s=a.createBufferSource(),b=a.createBiquadFilter(),v=a.createGain(); s.buffer=this.nb; b.type=type; b.frequency.value=f; b.Q.value=q; v.gain.setValueAtTime(g,t); v.gain.exponentialRampToValueAtTime(.0008,t+d); s.connect(b); b.connect(v); v.connect(out||this.fx); s.start(t,Math.random()*.4,d+.02) },
  play(k,x=0){ if(!S.sfx||!this.ac||this.ac.state!=='running') return; const t=this.ac.currentTime, T=(...a)=>this.tone(...a), N=(...a)=>this.noise(...a);
    ({ tap(){T(620,t,.07,'triangle',.25,820)}, put(){T(300,t,.09,'triangle',.35,200);N(t,.05,.12,1800)}, sizzle(){N(t,.7,.22,5200,.6);N(t,.12,.2,2500)}, ready(){T(1320,t,.22,'sine',.22);T(1760,t+.07,.3,'sine',.18)},
      pour(){N(t,.35,.12,1200,2);T(400,t,.3,'sine',.1,900)}, serve(){const b=523*Math.pow(2,Math.min(x,8)*2/12);T(b,t,.14,'triangle',.3);T(b*1.5,t+.07,.2,'triangle',.28)}, coin(){T(988,t,.07,'square',.1);T(1319,t+.06,.25,'square',.1)},
      bad(){T(190,t,.14,'square',.12,140)}, burnt(){N(t,.5,.25,700,.8);T(160,t,.35,'sawtooth',.12,80)}, angry(){T(240,t,.2,'sawtooth',.12,150);T(180,t+.18,.3,'sawtooth',.12,90)}, hello(){const b=500+Math.random()*350;T(b,t,.08,'sine',.16,b*1.2);T(b*1.25,t+.09,.12,'sine',.16,b*1.4)},
      flip(){N(t,.3,.22,4200,.8);T(420,t,.12,'triangle',.25,900)}, perfect(){T(1047,t,.12,'triangle',.25);T(1568,t+.07,.25,'triangle',.25);T(2093,t+.14,.3,'sine',.16)}, alarm(){T(880,t,.12,'square',.09);T(660,t+.14,.12,'square',.09);T(880,t+.28,.12,'square',.09)}, fix(){T(300,t,.06,'square',.12,500);N(t,.06,.2,2600)}, coo(){T(420,t,.14,'sine',.25,330);T(440,t+.16,.22,'sine',.25,300)}, trash(){N(t,.2,.25,900,1);T(140,t,.12,'sine',.3,70)}, star(){[0,4,7,12].forEach((s,i)=>T(660*Math.pow(2,(s+x*2)/12),t+i*.05,.3,'triangle',.22))}, win(){[0,4,7,12,7,12,16].forEach((s,i)=>T(523*Math.pow(2,s/12),t+i*.1,.35,'triangle',.28))}, lose(){[7,5,3,0].forEach((s,i)=>T(330*Math.pow(2,s/12),t+i*.18,.4,'triangle',.25))},
      rush(){for(let i=0;i<8;i++)T(440*Math.pow(2,i*2/12),t+i*.045,.2,'square',.1)}, slice(){N(t,.12,.3,4500+x*300,1.2);T(700+x*90,t,.1,'triangle',.2,1200+x*90)}, whoosh(){N(t,.25,.12,1500,1)}, buy(){T(784,t,.1,'triangle',.3);T(988,t+.08,.1,'triangle',.3);T(1568,t+.16,.35,'triangle',.3)} }[k]||(()=>{}))() },
  sched(){ const a=this.ac; if(!a||a.state!=='running'||!S.music||document.hidden) { this.next=0; return } const tn=this.tune, sp=[.2,.185,.172,.21,.19,.18,.18][tn]*(this.fast?.8:1);
    if(!this.next||this.next<a.currentTime) this.next=a.currentTime+.05;
    const roots=[[0,9,5,7],[0,5,0,7],[0,-3,5,7],[0,3,5,0],[0,-5,-3,5],[0,4,-3,5],[0,-3,-7,-5]][tn], scale=tn===3?[0,3,5,7,10,12]:[0,2,4,7,9,12], key=[262,262,294,220,233,277,247][tn], hz=s=>key*Math.pow(2,s/12);
    const mel=[[0,-1,2,-1,3,2,-1,4,-1,3,-1,2,0,-1,1,-1],[4,-1,-1,3,-1,2,3,-1,4,-1,5,-1,3,-1,-1,2]][(this.step>>5)&1];
    while(this.next<a.currentTime+.25){ const i=this.step%16, bar=(this.step>>4)%4, r=roots[bar], t=this.next+(i%2?sp*.12:0), m=this.mu;
      if(i%4===0) this.tone(hz(r-12-(i%8?5:0)),t,sp*2.6,'triangle',.5,0,m); if(i%4===2) [0,4,7].forEach(s=>this.tone(hz(r+(tn===3&&s===4?3:s)),t,sp*1.1,'triangle',.13,0,m));
      const k=mel[(i+bar*3)%16]; if(k>=0&&(this.step>>6)%3!==2) this.tone(hz(scale[k]+12+(bar%2?0:0)),t,sp*1.7,tn===3?'sine':'square',tn===3?.3:.07,0,m);
      if(i%2===0) this.noise(t,.04,i%4===2?.16:.07,8000,.8,'highpass',m); if(i%8===0) this.tone(120,t,.12,'sine',.6,45,m); if(i%8===4) this.noise(t,.1,.2,1900,.8,'bandpass',m);
      this.next+=sp; this.step++ } }
};
