'use strict';
/* All tunable content lives here: food, venues, levels, upgrades, prices. */
// layer info: z = height it sits at (when not stacked), h = thickness, k = scale, dx/dy = plate offset
const ING = {
  bun_bottom:{n:'Bun',h:.25,o:1}, patty:{n:'Patty',h:.23,o:2,p:9}, cheese:{n:'Cheese',h:.1,o:3,p:3}, tomato:{n:'Tomato',h:.13,o:4,p:3}, lettuce:{n:'Lettuce',h:.08,o:5,p:3},
  tortilla:{n:'Tortilla',h:.07,o:1}, beef:{n:'Beef',z:.07,k:1.15,o:2,p:9}, chicken:{n:'Chicken',z:.07,k:1.2,o:2,p:10}, shredlettuce:{n:'Lettuce',z:.3,k:.95,o:3,p:3}, salsa:{n:'Salsa',z:.36,k:1,dx:-.18,dy:.12,o:4,p:4}, guac:{n:'Guacamole',z:.38,k:1.35,dx:.2,dy:-.05,o:5,p:5},
  pasta:{n:'Pasta',z:.1,k:1.28,o:1,p:8}, redsauce:{n:'Tomato sauce',z:.52,k:1.05,o:2,p:4}, pesto:{n:'Pesto',z:.52,k:1.05,o:2,p:5}, meatballs:{n:'Meatballs',z:.56,k:.95,o:3,p:8}, parmesan:{n:'Parmesan',z:.7,k:.95,o:4,p:3}, basil:{n:'Basil',z:.84,k:1.1,o:5,p:3},
  rice:{n:'Rice',z:.17,o:1}, salmon:{n:'Salmon',z:.55,o:2,p:9}, tuna:{n:'Tuna',z:.55,o:2,p:10}, tempura:{n:'Tempura',z:.45,o:2,p:12}, avocado:{n:'Avocado',z:.62,k:1,o:3,p:4}, nori:{n:'Nori',z:.42,o:4,p:3}, roe:{n:'Roe',z:.68,k:1,o:5,p:5},
  potatoes:{n:'Potatoes',z:.07,dy:.02,k:1.08,o:1.1,p:5}, asparagus:{n:'Asparagus',z:.07,k:1.08,o:1.2,p:5}, steak:{n:'Steak',z:.08,dy:-.26,k:1.08,o:2,p:14}, mushroom:{n:'Mushroom sauce',z:.3,dy:-.26,k:1.25,o:3,p:6},
  pancake:{n:'Pancakes',h:.51,o:1,p:12}, syrup:{n:'Syrup',z:.52,k:.92,o:2,p:4}, strawberries:{n:'Strawberries',z:.52,k:1,o:4,p:6}, blueberries:{n:'Blueberries',z:.52,k:1,o:4.1,p:5}, cream:{n:'Cream',z:.52,k:1.2,o:5,p:4,dy:.05}, butter:{n:'Butter',z:.54,k:1.1,o:3,p:3},
  fries:{n:'Fries',p:8}, churros:{n:'Churros',p:8}, garlicbread:{n:'Garlic bread',p:8}, miso:{n:'Miso soup',p:9}, cupcake:{n:'Cupcake',p:11}, croissant:{n:'Croissant',p:10},
  lemonade:{n:'Lemonade',p:5}, limeade:{n:'Limeade',p:5}, icedtea:{n:'Iced tea',p:6}, tea:{n:'Green tea',p:6}, punch:{n:'Party punch',p:7}, coffee:{n:'Coffee',p:7}
};
const VENUES = [
  {id:1,name:'Burger Cart',title:'Street Vendor',place:'Main Street',m:1,cost:0,need:0,plate:'paper',base:'bun_bottom',top:'bun_top',
   cook:[{st:'grill',n:'Grill',start:2,max:4,items:['patty'],t:5,b:7}],tops:['cheese','lettuce','tomato'],side:{id:'fries',st:'fryer',t:5},drink:'lemonade',
   rec:[['patty'],['patty','cheese',1],['patty','lettuce',2],['patty','cheese','lettuce',4],['patty','lettuce','tomato',5],['patty','cheese','lettuce','tomato',7]],col:'#e8453c'},
  {id:2,name:'Taco Truck',title:'Food Trucker',place:'Sunset Beach',m:1.6,cost:1500,need:14,plate:'basket',base:'tortilla',
   cook:[{st:'pan',n:'Pans',start:2,max:4,items:['beef','chicken'],t:5,b:7}],tops:['shredlettuce','salsa','guac'],side:{id:'churros',st:'fryer',t:5.5},drink:'limeade',
   rec:[['beef','shredlettuce'],['beef','salsa',1],['chicken','shredlettuce',2],['chicken','guac',3],['beef','shredlettuce','salsa',4],['chicken','shredlettuce','salsa',6],['beef','shredlettuce','guac',7],['chicken','salsa','guac',8]],col:'#1fa39a'},
  {id:3,name:'Pasta Trattoria',title:'Restaurateur',place:'Olive Square',pace:1.08,m:2.5,cost:4000,need:32,plate:'bowl',base:'pasta',
   cook:[{st:'pot',n:'Pots',start:1,max:2,items:['pasta'],t:6,b:8},{st:'pan',n:'Pans',start:1,max:2,items:['meatballs'],t:5,b:7}],tops:['redsauce','pesto','parmesan','basil'],side:{id:'garlicbread',st:'oven',t:5.5},drink:'icedtea',
   rec:[['redsauce'],['redsauce','basil',1],['redsauce','meatballs',2],['pesto',3],['pesto','parmesan',4],['redsauce','meatballs','parmesan',5],['pesto','basil','parmesan',7],['redsauce','meatballs','basil',8]],col:'#2f9e5b'},
  {id:4,name:'Sushi House',title:'Sushi Master',place:'Lantern Lane',pace:.84,hard:1.1,m:4,cost:9000,need:50,plate:'geta',base:'rice',
   cook:[{st:'fryer',n:'Fryers',start:2,max:2,items:['tempura'],t:5,b:7}],tops:['salmon','tuna','avocado','nori','roe'],side:{id:'miso',st:'pan',t:6},drink:'tea',
   rec:[['salmon'],['tuna',1],['salmon','nori',2],['tempura',3],['tuna','roe',4],['tempura','nori',5],['salmon','avocado',6],['tuna','nori','roe',7],['salmon','avocado','roe',8]],col:'#c8202c'},
  {id:5,name:'Garden Catering',title:'Event Caterer',place:'Rose Garden',pace:.9,hard:1.08,m:6.5,cost:20000,need:70,plate:'plate',base:'steak',
   cook:[{st:'grill',n:'Grills',start:2,max:4,items:['steak'],t:6,b:6.5}],tops:['potatoes','asparagus','mushroom'],side:{id:'cupcake',st:'oven',t:6.5},drink:'punch',big:1,
   rec:[['potatoes'],['asparagus',1],['mushroom',2],['potatoes','asparagus',3],['potatoes','mushroom',5],['asparagus','mushroom',6],['potatoes','asparagus','mushroom',7]],col:'#ff5f8f'},
  {id:6,name:'Sky Hotel',title:'Hotel Tycoon',place:'City Heights',pace:.95,hard:1.06,m:10,cost:45000,need:90,plate:'plate_gold',base:'pancake',
   cook:[{st:'griddle',n:'Griddles',start:2,max:4,items:['pancake'],t:5.5,b:6}],tops:['syrup','butter','strawberries','blueberries','cream'],side:{id:'croissant',st:'oven',t:6},drink:'coffee',big:1,
   rec:[['syrup'],['syrup','butter',1],['strawberries','cream',2],['blueberries','cream',3],['syrup','butter','blueberries',4],['strawberries','blueberries',6],['syrup','strawberries','cream',7],['strawberries','blueberries','cream',8]],col:'#8a4fe0'}
];
VENUES.forEach(v => v.rec = v.rec.map(r => { const lv = typeof r[r.length-1] === 'number' ? r.pop() : 0; return {parts:[v.base,...r], lv}; }));
const UPS = [
  {id:'cook',n:v=>v.cook.map(c=>c.n).join(' & '),d:'Cook more at the same time',ic:v=>'st_'+v.cook[0].st,max:v=>v.cook[0].max-v.cook[0].start,c:[180,420]},
  {id:'speed',n:()=>'Turbo burners',d:'Food cooks 14% faster',ic:()=>'bolt',max:()=>3,c:[150,350,800]},
  {id:'guard',n:()=>'Burn guard',d:'Food takes longer to burn',ic:v=>v.cook[0].items[0],max:()=>3,c:[120,280,600]},
  {id:'plates',n:()=>'Extra plates',d:'Prep more dishes at once',ic:v=>v.plate,max:()=>2,c:[160,380]},
  {id:'glass',n:()=>'Drink station',d:'More glasses, faster pours',ic:v=>v.drink,max:()=>2,c:[120,300]},
  {id:'side',n:v=>ING[v.side.id].n+' station',d:'Make two sides at once',ic:v=>v.side.id,max:()=>1,c:[260]},
  {id:'quality',n:()=>'Premium ingredients',d:'Every dish sells for 12% more',ic:v=>v.tops[0],max:()=>3,c:[220,520,1100]},
  {id:'decor',n:()=>'Cozy decor',d:'Guests wait longer and tip more',ic:()=>'heart',max:()=>3,c:[200,480,1000]}
];
const BOOST = [
  {id:'cookie',n:'Free cookies',d:'Refills everyone\'s patience',coins:150},
  {id:'bolt',n:'Flash cook',d:'Finishes everything on the heat',coins:180},
  {id:'x2',n:'Double coins',d:'Double pay for 20 seconds',coins:220}
];
const LEVELS = 10, GUESTS = 26;
// n guests, gap seconds between arrivals, slots at counter, rule
const LV = [
  {n:6,gap:8,slots:2},{n:8,gap:7,slots:3},{n:10,gap:6.4,slots:3},{n:12,gap:6,slots:4,rule:'burn',lim:3},{n:16,gap:4,slots:4,rush:1},
  {n:14,gap:5.6,slots:4},{n:15,gap:5.4,slots:4,rule:'lost',lim:2},{n:16,gap:5.2,slots:4,rule:'combo',lim:4},{n:18,gap:4.9,slots:4,rule:'burn',lim:3},{n:20,gap:4.6,slots:4,rule:'critic',lim:1}
];
const RULES = {
  burn:l=>`Burn no more than ${l}`, lost:l=>`Lose no more than ${l} guests`, combo:l=>`Reach a ×${l} combo`, critic:()=>'Impress the food critic'
};
const DAILY = [{c:200},{g:2},{b:'cookie',q:2},{c:600},{g:4},{b:'bolt',q:2},{c:1500,g:8}];
function rng(seed){let a=seed>>>0;return()=>{a=(a+0x6D2B79F5)|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const price = (v,id) => Math.round((ING[id].p||0)*v.m);
const itemPrice = (v,it) => it.k==='dish' ? 3*v.m+it.parts.reduce((s,p)=>s+price(v,p),0) : price(v,it.id);
function makeLevel(vi, li){
  const v=VENUES[vi], L=LV[li], r=rng(1000*(vi+1)+li*17+5);
  const rec=v.rec.filter(x=>x.lv<=li), fresh=rec.filter(x=>x.lv===li), hasD=li>=1, hasS=li>=2, guests=[];
  let last=-1, t=.6, recent=[];
  for(let i=0;i<L.n;i++){
    let who; do who=1+Math.floor(r()*GUESTS); while(who===last||recent.includes(who)); last=who; recent=[who,...recent].slice(0,5);
    let kind='c'+who; if(li>=5&&i>2&&r()<.12) kind='vip'; if(L.rule==='critic'&&i===Math.floor(L.n*.6)) kind='critic';
    const pick=()=>({k:'dish',parts:(fresh.length&&r()<.35?fresh[Math.floor(r()*fresh.length)]:rec[Math.floor(r()*rec.length)]).parts});
    const items=[], x=r(); if(i<2||x<.86||(!hasD&&!hasS)) items.push(pick());
    if(hasD&&r()<(items.length?.42:.9)) items.push({k:'drink',id:v.drink});
    if(hasS&&r()<(items.length?.32:.9)) items.push({k:'side',id:v.side.id});
    if(!items.length) items.push(pick());
    if(((v.big&&li>=2&&r()<.3)||(li>=6&&r()<.16)||kind==='critic')&&items.length<3) items.unshift(pick());
    guests.push({kind,items,t}); t+=L.gap*(v.pace||1)*(.75+.5*r())*(L.rush&&i>4&&i<13?.8:1)*(i<2?1.25:1);
  }
  const base=guests.reduce((s,g)=>s+g.items.reduce((a,it)=>a+itemPrice(v,it),0)*(g.kind==='vip'?2:g.kind==='critic'?1.5:1),0);
  const f=x=>Math.round(base*x/5)*5;
  return {vi,li,v,L,rec,fresh:li?fresh:rec,hasD,hasS,guests,goal:[f((.6+.02*li)*(v.hard||1)),f((.85+.03*li)*(v.hard||1)),f((1.08+.042*li)*(v.hard||1))]};
}
