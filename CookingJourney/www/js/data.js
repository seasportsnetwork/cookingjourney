'use strict';
/* All tunable content lives here: food, venues, levels, upgrades, prices. */
// layer info: z = height it sits at (when not stacked), h = thickness, k = scale, dx/dy = plate offset
const ING = {
  bacon:{n:'Bacon',h:.1,o:3.5,p:5}, onion:{n:'Red onion',h:.09,o:4.5,p:3}, jalapeno:{n:'Jalapeño',z:.42,k:.9,o:6,p:4}, olives:{n:'Olives',z:.72,k:.9,o:3.5,p:4}, carrots:{n:'Carrots',z:.07,k:1.1,dx:.04,dy:-.02,o:1.1,p:5}, banana:{n:'Banana',z:.52,k:1,o:4.2,p:5},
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
   cook:[{st:'grill',n:'Grill',start:2,max:4,items:['patty'],t:5,b:7}],tops:['cheese','lettuce','tomato','bacon','onion'],side:{id:'fries',st:'fryer',t:5},drink:'lemonade',
   rec:[['patty'],['patty','cheese',1],['patty','lettuce',2],['patty','cheese','lettuce',4],['patty','lettuce','tomato',5],['patty','cheese','lettuce','tomato',7],['patty','cheese','bacon',10],['patty','bacon','onion',13],['patty','lettuce','onion',16],['patty','cheese','lettuce','bacon',21]],col:'#e8453c'},
  {id:2,name:'Taco Truck',title:'Food Trucker',place:'Sunset Beach',m:1.6,cost:1500,need:14,plate:'basket',base:'tortilla',
   cook:[{st:'pan',n:'Pans',start:2,max:4,items:['beef','chicken'],t:5,b:7}],tops:['shredlettuce','salsa','guac','jalapeno'],side:{id:'churros',st:'fryer',t:5.5},drink:'limeade',
   rec:[['beef','shredlettuce'],['beef','salsa',1],['chicken','shredlettuce',2],['chicken','guac',3],['beef','shredlettuce','salsa',4],['chicken','shredlettuce','salsa',6],['beef','shredlettuce','guac',7],['chicken','salsa','guac',8],['beef','jalapeno',10],['chicken','salsa','jalapeno',14],['beef','guac','jalapeno',20]],col:'#1fa39a'},
  {id:3,name:'Pasta Trattoria',title:'Restaurateur',place:'Olive Square',pace:1.08,m:2.5,cost:4000,need:32,plate:'bowl',base:'pasta',
   cook:[{st:'pot',n:'Pots',start:1,max:2,items:['pasta'],t:6,b:8},{st:'pan',n:'Pans',start:1,max:2,items:['meatballs'],t:5,b:7}],tops:['redsauce','pesto','parmesan','basil','olives'],side:{id:'garlicbread',st:'oven',t:5.5},drink:'icedtea',
   rec:[['redsauce'],['redsauce','basil',1],['redsauce','meatballs',2],['pesto',3],['pesto','parmesan',4],['redsauce','meatballs','parmesan',5],['pesto','basil','parmesan',7],['redsauce','meatballs','basil',8],['redsauce','olives',10],['pesto','meatballs',12],['redsauce','olives','basil',14],['redsauce','meatballs','olives',20]],col:'#2f9e5b'},
  {id:4,name:'Sushi House',title:'Sushi Master',place:'Lantern Lane',pace:.84,hard:1.1,m:4,cost:9000,need:50,plate:'geta',base:'rice',
   cook:[{st:'fryer',n:'Fryers',start:2,max:2,items:['tempura'],t:5,b:7}],tops:['salmon','tuna','avocado','nori','roe'],side:{id:'miso',st:'pan',t:6},drink:'tea',
   rec:[['salmon'],['tuna',1],['salmon','nori',2],['tempura',3],['tuna','roe',4],['tempura','nori',5],['salmon','avocado',6],['tuna','nori','roe',7],['salmon','avocado','roe',8],['tempura','avocado',10],['salmon','roe',13],['tuna','avocado',16],['tempura','nori','roe',20]],col:'#c8202c'},
  {id:5,name:'Garden Catering',title:'Event Caterer',place:'Rose Garden',pace:.9,hard:1.08,m:6.5,cost:20000,need:70,plate:'plate',base:'steak',
   cook:[{st:'grill',n:'Grills',start:2,max:4,items:['steak'],t:6,b:6.5}],tops:['potatoes','asparagus','mushroom','carrots'],side:{id:'cupcake',st:'oven',t:6.5},drink:'punch',big:1,
   rec:[['potatoes'],['asparagus',1],['mushroom',2],['potatoes','asparagus',3],['potatoes','mushroom',5],['asparagus','mushroom',6],['carrots',10],['carrots','mushroom',15]],col:'#ff5f8f'},
  {id:6,name:'Sky Hotel',title:'Hotel Tycoon',place:'City Heights',pace:.95,hard:1.06,m:10,cost:45000,need:90,plate:'plate_gold',base:'pancake',
   cook:[{st:'griddle',n:'Griddles',start:2,max:4,items:['pancake'],t:5.5,b:6}],tops:['syrup','butter','strawberries','blueberries','cream','banana'],side:{id:'croissant',st:'oven',t:6},drink:'coffee',big:1,
   rec:[['syrup'],['syrup','butter',1],['strawberries','cream',2],['blueberries','cream',3],['syrup','butter','blueberries',4],['strawberries','blueberries',6],['syrup','strawberries','cream',7],['strawberries','blueberries','cream',8],['syrup','banana',10],['cream','banana',13],['strawberries','banana',16],['strawberries','cream','banana',20]],col:'#8a4fe0'}
];
VENUES.forEach(v => v.rec = v.rec.map(r => { const lv = typeof r[r.length-1] === 'number' ? r.pop() : 0; return {parts:[v.base,...r], lv}; }));
const UPS = [
  {id:'cook',n:v=>v.cook.map(c=>c.n).join(' & '),d:'Cook more at the same time',ic:v=>'st_'+v.cook[0].st,max:v=>v.cook[0].max-v.cook[0].start,c:[80,300]},
  {id:'speed',n:()=>'Turbo burners',d:'Food cooks 14% faster',ic:()=>'bolt',max:()=>3,c:[150,350,800]},
  {id:'guard',n:()=>'Burn guard',d:'Food takes longer to burn',ic:v=>v.cook[0].items[0],max:()=>3,c:[120,280,600]},
  {id:'plates',n:()=>'Extra plates',d:'Prep more dishes at once',ic:v=>v.plate,max:()=>2,c:[60,240]},
  {id:'glass',n:()=>'Drink station',d:'More glasses, faster pours',ic:v=>v.drink,max:()=>2,c:[70,220]},
  {id:'side',n:v=>ING[v.side.id].n+' station',d:'Make two sides at once',ic:v=>v.side.id,max:()=>1,c:[140]},
  {id:'quality',n:()=>'Premium ingredients',d:'Every dish sells for 12% more',ic:v=>v.tops[0],max:()=>3,c:[220,520,1100]},
  {id:'bar',n:()=>'Hire a drinks server',d:'Hands out drinks for you',ic:()=>'c14_ok',max:()=>1,c:[650],late:1},
  {id:'serve',n:()=>'Hire a waiter',d:'Serves finished food. Also grabs coins from level 2',ic:()=>'waiter1_a',max:()=>3,c:[600,1300,2600],late:1},
  {id:'prep',n:()=>'Hire a prep cook',d:'Puts ingredients together. Also plates cooked food from level 2',ic:()=>'chef2_a',max:()=>3,c:[750,1500,2800],late:1},
  {id:'hand',n:()=>'Hire a line cook',d:'Flips food on the heat for you',ic:()=>'c16_ok',max:()=>1,c:[950],late:1}
];
const BOOST = [
  {id:'cookie',n:'Free cookies',d:'Refills everyone\'s patience',coins:150},
  {id:'bolt',n:'Flash cook',d:'Finishes everything on the heat',coins:180},
  {id:'x2',n:'Double coins',d:'Double pay for 20 seconds',coins:220}
];
const LEVELS = 40, GUESTS = 26;
// Four areas of ten levels per kitchen. Each area after the first has its own twist.
const AWAY = {7:'Big Game Stadium',8:'Night Market',9:'Snowy Peak Lodge'}, AWAYS = [7,8,9,8,9,7];
const TWIST = {
  sunset:{n:'Golden hour',d:'Evening guests are relaxed and tip more'}, crowd:{n:'Halftime crowd',d:'Guests arrive in groups'}, night:{n:'Shaky power',d:'More things go wrong, and fixing them pays double'},
  cold:{n:'Brrr!',d:'Cold guests pay extra for drinks and sides'}, carnival:{n:'Carnival chaos',d:'The Chaos meter fills twice as fast'}
};
const areaOf = (vi,a) => { const v=VENUES[vi], w=AWAYS[vi]; return [{n:v.place,bg:v.id},{n:v.place+' at sunset',s:'Sunset',bg:v.id,dusk:1,tw:'sunset'},{n:AWAY[w],bg:w,tw:{7:'crowd',8:'night',9:'cold'}[w]},{n:'Town Carnival',bg:10,tw:'carnival'}][a] };
// n guests, gap seconds between arrivals, slots at counter, rule
const LV = [
  {n:7,gap:6.6,slots:3},{n:9,gap:6.2,slots:3},{n:11,gap:6,slots:4},{n:12,gap:6,slots:4,rule:'burn',lim:3},{n:16,gap:4,slots:4,rush:1},
  {n:14,gap:5.6,slots:4},{n:15,gap:5.4,slots:4,rule:'lost',lim:2},{n:16,gap:5.2,slots:4,rule:'combo',lim:4},{n:18,gap:4.9,slots:4,rule:'burn',lim:4},{n:20,gap:4.6,slots:4,rule:'critic',lim:1}
];
const lvDef = li => { if(li<10) return LV[li]; const a=Math.floor(li/10), k=li%10, d={n:15+a*2+Math.floor(k*.5),gap:5.1-a*.2-k*.05,slots:4};
  return Object.assign(d,[{},{rule:'perfect',lim:4+a*2},{rule:'lost',lim:3},{rush:1,n:18+a*2,gap:4},{rule:'trouble',lim:2},{n:d.n+2},{rule:'combo',lim:5+(a>2)},{rule:'frenzy',lim:1},{rule:'burn',lim:4},{rule:'critic',lim:1,n:d.n+2}][k]) };
// What a steady player earns on each level, as a multiple of the menu price of every order. Measured by art/balance.py.
const BAL = [[1.99,1.91,1.85,1.82,1.78,1.52,1.51,1.44,1.43,1.49,1.61,1.61,1.67,1.86,1.87,1.87,1.89,1.95,1.86,1.75,1.76,1.76,1.77,1.76,1.79,1.8,1.85,1.85,1.83,1.89,1.9,1.95,1.93,2.01,2.05,2.06,2.08,2.21,2.2,2.23],[1.79,1.82,1.77,1.73,1.77,1.66,1.58,1.59,1.63,1.67,1.78,1.83,1.89,1.88,1.79,1.79,1.93,2.02,2.07,2.09,2.05,1.94,1.9,1.88,1.93,2.0,1.97,1.93,2.04,2.12,2.16,2.33,2.32,2.29,2.21,2.28,2.24,2.32,2.33,2.42],[1.74,1.82,1.78,1.85,1.87,1.85,1.75,1.81,1.81,1.81,1.84,1.91,1.94,1.98,2.04,2.07,2.11,2.08,2.1,2.05,2.19,2.26,2.35,2.43,2.57,2.54,2.6,2.6,2.55,2.51,2.43,2.32,2.33,2.35,2.23,2.29,2.31,2.33,2.31,2.43],[3.16,2.94,2.78,2.69,2.49,2.11,2.23,2.27,2.36,2.39,2.59,2.58,2.54,2.58,2.69,2.76,2.79,3.09,3.05,3.03,2.94,2.93,2.77,2.93,3.0,3.14,3.19,3.16,3.16,3.19,3.29,3.29,3.42,3.36,3.25,3.01,3.01,2.86,2.82,2.88],[1.71,1.78,1.82,1.86,1.86,1.8,1.78,1.76,1.82,1.93,2.06,2.11,2.21,2.17,2.18,2.3,2.35,2.37,2.43,2.48,2.34,2.3,2.3,2.44,2.42,2.51,2.61,2.62,2.54,2.59,2.55,2.53,2.55,2.56,2.58,2.61,2.57,2.6,2.6,2.58],[1.76,1.77,1.71,1.76,1.71,1.74,1.71,1.78,1.83,1.92,2.01,2.1,2.1,2.1,2.14,2.12,2.15,2.23,2.23,2.16,2.21,2.32,2.36,2.41,2.41,2.37,2.26,2.23,2.29,2.3,2.29,2.3,2.39,2.29,2.36,2.44,2.42,2.34,2.39,2.35]];
const RULES = {
  perfect:l=>`Cook ${l} perfect dishes`, trouble:l=>`Fix ${l} kitchen problems`, frenzy:()=>'Use Frenzy at least once',
  burn:l=>`Burn no more than ${l}`, lost:l=>`Lose no more than ${l} guests`, combo:l=>`Reach a ×${l} combo`, critic:()=>'Impress the food critic'
};
const DAILY = [{c:200},{g:2},{b:'cookie',q:2},{c:600},{g:4},{b:'bolt',q:2},{c:1500,g:8}];
function rng(seed){let a=seed>>>0;return()=>{a=(a+0x6D2B79F5)|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const price = (v,id) => Math.round((ING[id].p||0)*v.m);
const itemPrice = (v,it) => it.k==='dish' ? 3*v.m+it.parts.reduce((s,p)=>s+price(v,p),0) : price(v,it.id);
// ---- the people of the town ----
const PERS = { // pat = patience multiplier, pay = pay multiplier, ic = badge
  impatient:{pat:.68,pay:1.25,ic:'bolt',n:'In a hurry'}, generous:{pat:1.1,pay:1.5,ic:'coin',n:'Big tipper'}, confused:{pat:1.35,pay:1.15,ic:'?',n:'Can\'t decide'}, demanding:{pat:1.2,pay:1.35,ic:'!',n:'Picky'},
  influencer:{pat:1,pay:1,ic:'star',n:'Influencer'}, regular:{pat:1.3,pay:1.2,ic:'heart',n:'Regular'}, courier:{pat:.95,pay:1.7,ic:'crate',n:'Delivery'}, inspector:{pat:1.2,pay:1,ic:'clipboard',n:'Inspector'}, vip:{pat:.8,pay:2}, critic:{pat:1,pay:1.5}
};
const SAY = {
  hi:['Smells amazing!','Hi there!','I skipped lunch for this','Feed me!','My diet starts tomorrow','Ooh, what\'s cooking?','Table for one tummy','I heard about you!'],
  happy:['Mmm!','Chef\'s kiss!','Wow, thanks!','I\'ll be back!','So good!','Worth the wait','10 out of 10'], mad:['I\'m out!','Never mind!','My stomach gave up','I\'ll just eat my hat'], late:['Um... hello?','Still hungry!','Any day now','I\'m wilting here'],
  impatient:['Quick quick quick!','My bus leaves soon!','Tick tock!'], generous:['Money\'s no problem!','Keep the change!','You deserve this!'], confused:['Umm... let me see','So many choices...'], swap:['Wait, make that...','Actually...','No, this one!'], demanding:['I want ALL of it','It must be perfect'],
  influencer:['Hi fans, we\'re live!','This is going online!'], viral:['You\'re going viral!'], courier:['Delivery order, hurry!','Phone order for the boss!'], inspector:['Health inspector. Act natural.','Nothing burnt, I hope?'], pass:['Spotless. A plus!','Gold sticker for you!'], fail:['I smell smoke...','We\'ll talk later'],
  vip:['Do you know who I am?','My limo is waiting'], critic:['Hmm. Impress me.','My pen is ready'], perfect:['PERFECT!','Is this heaven?','I\'m telling everyone!'], fire:['Is that... fire?!','Nice barbecue!'], dark:['Who turned out the lights?','Spooky!'], gus:['That pigeon again!','Get him!']
};
const REG = [ // one regular per kitchen, with a story that unfolds as you serve them
  {id:'c4',n:'Walt',fav:['patty','cheese'],s:['Walt says your cheeseburger tastes like the one from his first date, 1968.','Walt taught you his grilling trick: flip once, and never press it.','Walt brought his old paper hat. He ran a burger stand on this very corner.','Walt hung a photo by the cart. It\'s you two. "Best stand since mine," it says.']},
  {id:'c17',n:'Finn',fav:['beef','salsa'],s:['Finn sails in every Friday just for tacos.','Finn is training his parrot to order for him. It only says "extra salsa".','Finn got lost at sea and followed the smell of your truck home.','Finn named his boat The Crunchy Taco. You\'re invited aboard!']},
  {id:'c13',n:'Nonna Rose',fav:['redsauce','basil'],s:['Nonna Rose sniffed your sauce and nodded. That never happens.','Nonna Rose says the basil must be torn, never cut. You\'ve been warned.','Nonna Rose told her whole card club about you. There are forty of them.','Nonna Rose gave you her wooden spoon. She has never given anyone the spoon.']},
  {id:'c24',n:'Mimi',fav:['salmon','nori'],s:['Mimi draws everything she eats. Your nigiri got a whole page.','Mimi\'s comic has a new hero: a chef with very fast hands.','Mimi\'s comic got published! Chapter one is set at your counter.','Mimi signed the wall. The chef in her comic finally has a name: yours.']},
  {id:'c11',n:'Amira',fav:['potatoes','asparagus'],s:['Amira plans weddings and trusts exactly one caterer now.','Amira cried happy tears at a wedding. She blames your potatoes.','Amira sketched her own dream party on a napkin. You\'re doing the food.','Amira\'s big day! You cooked, everyone danced, and Gus caught the bouquet.']},
  {id:'c23',n:'Mr. Hale',fav:['syrup','butter'],s:['Mr. Hale orders pancakes in total silence. He smiled, though.','Mr. Hale used to wash dishes here. He won\'t say when.','Mr. Hale owns the building. All of it. He still counts his own butter.','Mr. Hale handed you the brass key. "Somebody who cares should have it."']}
];
const HEARTS=[3,8,15,25];
const SECRET = [
  [{n:'Smokehouse Stack',p:['patty','cheese','bacon','onion'],c:'Smoky, melty, and it might make you cry'},{n:'Garden Stack',p:['patty','lettuce','tomato','onion'],c:'Everything from the veggie patch, no cheese please'},{n:'Sunrise Burger',p:['patty','tomato','bacon'],c:'Half a BLT. Somebody forgot the L'}],
  [{n:'Firecracker',p:['beef','salsa','jalapeno'],c:'Red, green and very, very hot'},{n:'Green Machine',p:['chicken','shredlettuce','guac'],c:'This bird only likes green things'},{n:'The Volcano',p:['beef','shredlettuce','salsa','jalapeno'],c:'The Firecracker, with something crisp to cool it down'}],
  [{n:'Nonna\'s Secret',p:['redsauce','basil','parmesan'],c:'The flag of Italy: red, green and white'},{n:'Mediterranean',p:['pesto','olives','parmesan'],c:'Green on green, with a little snow on top'},{n:'Grand Festa',p:['redsauce','meatballs','basil','parmesan'],c:'Nonna\'s Secret, for the very hungry'}],
  [{n:'Dragon Bite',p:['tempura','avocado','roe'],c:'Crispy tail, green scales, glowing eggs'},{n:'Ocean Pearl',p:['salmon','nori','roe'],c:'Orange fish, a seaweed belt and tiny pearls'},{n:'Ruby Deluxe',p:['tuna','avocado','nori'],c:'A red gem in a green box, tied with a ribbon'}],
  [{n:'Harvest Plate',p:['potatoes','asparagus','mushroom'],c:'Roots, spears and forest sauce'},{n:'Forest Feast',p:['carrots','asparagus','mushroom'],c:'A rabbit\'s dream, drowned in gravy'},{n:'Garden Gold',p:['carrots','asparagus'],c:'Orange and green, and nothing in between'}],
  [{n:'Golden Stack',p:['syrup','butter','banana'],c:'Three shades of yellow and gold'},{n:'Velvet Cloud',p:['butter','strawberries','cream'],c:'Strawberries and cream, plus something rich'},{n:'Blue Lagoon',p:['syrup','blueberries','cream'],c:'Blue berries floating between sweet and fluffy'}]
];
SECRET.forEach((l,vi)=>l.forEach(x=>{ const b=VENUES[vi].base; if(!x.p.includes(b)) x.p=[b,...x.p] })); REG.forEach((r,vi)=>{ r.parts=[VENUES[vi].base,...r.fav.filter(p=>p!==VENUES[vi].base)] });
const sameSet = (a,b) => a.length===b.length&&a.every(x=>b.includes(x));
const found = (vi,k) => (S.found[vi]||[]).includes(k);
const secretOf = (vi,parts) => SECRET[vi].find(x=>sameSet(x.p,parts));
const TROUBLE = {
  jam:{n:'The drink machine jammed!',d:'Tap it to fix it',ic:'wrench'}, fire:{n:'Something\'s smoking!',d:'Tap the flames',ic:'extinguisher'}, gus:{n:'Gus spotted your food!',d:'Tap to shoo him',ic:'gus'}, supply:{n:'Out of stock!',d:'Tap the empty tray to restock',ic:'crate'},
  delivery:{n:'Surprise delivery order!',d:'Serve the courier fast for big pay',ic:'crate'}, outage:{n:'Power cut!',d:'Tap the bulb to fix it',ic:'bulb'}, inspector:{n:'Health inspector!',d:'Don\'t burn anything while they\'re here',ic:'clipboard'}
};
const FIRST = {jam:3,fire:5,gus:7,supply:10,delivery:11,outage:13,inspector:15};
const DECOR = [{id:'bunting',n:'Party bunting',ic:'heart',c:120},{id:'flowers',n:'Flower pots',ic:'flowers',c:220},{id:'lights',n:'String lights',ic:'bulb',c:350},{id:'palm',n:'Leafy palms',ic:'palm',c:520},{id:'opensign',n:'Neon sign',ic:'opensign',c:780},{id:'cat',n:'Lucky cat',ic:'cat',c:1100}];
const MISSIONS = [
  {k:'served',n:40,t:n=>`Serve ${n} items`},{k:'perfect',n:12,t:n=>`Cook ${n} perfect dishes`},{k:'combo',n:7,t:n=>`Reach a ×${n} combo`,max:1},{k:'frenzy',n:3,t:n=>`Use Frenzy ${n} times`},{k:'special',n:8,t:n=>`Serve ${n} special guests`},
  {k:'fix',n:4,t:n=>`Fix ${n} kitchen problems`},{k:'three',n:2,t:n=>`Earn 3 stars ${n} times`},{k:'belt',n:1,t:()=>'Clear a Belt Rush level'},{k:'porder',n:6,t:n=>`Serve ${n} perfect orders`},{k:'happy',n:25,t:n=>`Make ${n} guests happy`}
];
const AWARDS = [
  {k:'served',n:'Busy Hands',d:'Items served',g:[100,500,2500]},{k:'perfect',n:'Golden Spatula',d:'Perfect dishes',g:[40,250,1200]},{k:'combo',n:'On a Roll',d:'Best combo',g:[6,10,15]},{k:'frenzy',n:'Controlled Chaos',d:'Frenzies used',g:[10,50,200]},
  {k:'fix',n:'Handy Chef',d:'Problems fixed',g:[10,60,250]},{k:'gus',n:'Pigeon Wrangler',d:'Times Gus was shooed',g:[10,20,60]},{k:'special',n:'People Person',d:'Special guests served',g:[25,150,600]},{k:'stars',n:'Star Collector',d:'Stars earned',g:[40,240,720]},
  {k:'secret',n:'Mad Scientist',d:'Secret recipes found',g:[1,6,18]},{k:'hearts',n:'Old Friends',d:'Visits from regulars',g:[10,50,150]},{k:'belt',n:'Belt Master',d:'Belt Rush cleared',g:[3,15,50]},{k:'decor',n:'Interior Designer',d:'Decorations bought',g:[3,15,36]}
];
const REP = [{k:'speed',n:'Speed',t:'lightning-fast service',d:l=>`Combos last ${(l*.12).toFixed(1)}s longer`,c:'#ff9f2e'},{k:'quality',n:'Quality',t:'perfect food',d:l=>`Perfect dishes pay ${l*2}% more`,c:'#3fbf4a'},{k:'heart',n:'Friendliness',t:'the warmest welcome',d:l=>`Guests wait ${(l*1.5).toFixed(0)}% longer`,c:'#ff5f8f'},{k:'style',n:'Style',t:'a glamorous night out',d:l=>`Tips are ${l*2}% bigger`,c:'#8a5ae0'}];
const repLv = k => Math.min(10,Math.floor(Math.sqrt((S.rep[k]||0)/14)));
function makeLevel(vi, li){
  const v=VENUES[vi], L=lvDef(li), A=areaOf(vi,Math.floor(li/10)), tw=A.tw, r=rng(1000*(vi+1)+li*17+5);
  const rec=v.rec.filter(x=>x.lv<=li), secrets=li>=3?SECRET[vi].filter((x,k)=>found(vi,k)).map(x=>({parts:x.p,lv:-1,sec:1})):[], fresh=rec.filter(x=>x.lv===li), hasD=li>=1, hasS=li>=2, guests=[];
  let last=-1, t=.6, recent=[], vipAt=-9;
  for(let i=0;i<L.n;i++){
    let who; do who=1+Math.floor(r()*GUESTS); while(who===last||recent.includes(who)||'c'+who===REG[vi].id); last=who; recent=[who,...recent].slice(0,5);
    let kind='c'+who, p=''; const z=r(), q=r(); if(r()<.14&&li>=5&&i>2&&i-vipAt>5){ kind=p='vip'; vipAt=i } if(L.rule==='critic'&&(i===Math.floor(L.n*.6)||(li>=20&&i===Math.floor(L.n*.3)))) kind=p='critic';
    if(!p&&i>1&&li>=2&&z<Math.min(.5,.2+li*.02)){ const pool=['generous',...(li>=3?['impatient']:[]),...(li>=5?['confused']:[]),...(li>=7?['demanding']:[]),...(li>=8?['influencer']:[])]; p=pool[Math.floor(q*pool.length)] }
    if(li>=3&&i===Math.floor(L.n*.4)&&p!=='critic'){ p='regular'; kind=REG[vi].id }
    const all=[...rec,...secrets], pick=()=>({k:'dish',parts:(p==='demanding'?all.slice().sort((a,b)=>b.parts.length-a.parts.length)[Math.floor(r()*Math.min(3,all.length))]:secrets.length&&r()<.22?secrets[Math.floor(r()*secrets.length)]:fresh.length&&r()<.35?fresh[Math.floor(r()*fresh.length)]:rec[Math.floor(r()*rec.length)]).parts});
    const items=[], x=r(); if(i<2||x<.86||(!hasD&&!hasS)) items.push(pick());
    if(hasD&&r()<(items.length?.42:.9)) items.push({k:'drink',id:v.drink});
    if(hasS&&r()<(items.length?.32:.9)) items.push({k:'side',id:v.side.id});
    if(!items.length) items.push(pick());
    if(((v.big&&li>=2&&r()<.3)||(li>=6&&r()<.16)||kind==='critic')&&items.length<3) items.unshift(pick());
    if(p==='regular'){ items.length=0; items.push({k:'dish',parts:REG[vi].parts}); if(hasD&&r()<.5) items.push({k:'drink',id:v.drink}) }
    guests.push({kind,p,items,t}); t+=L.gap*(v.pace||1)*(.75+.5*r())*(L.rush&&i>4&&i<13?.8:1)*(tw==='crowd'?(i%3===2?1.9:.5):1)*(i<1?.18:i<3?1.1:1);
  }
  // what goes wrong this shift, and when
  const pool=Object.keys(TROUBLE).filter(k=>(vi?li>=1:FIRST[k]<=li)&&(k!=='jam'||hasD)), T=guests[guests.length-1].t, n=!pool.length?0:Math.min(5,(li<10?(vi||li>=8?2:1):2+(li>=20))+(tw==='night'?2:0)+(L.rule==='trouble'?1:0)), trouble=[]; let lastK='';
  for(let i=0;i<n;i++){ let k; do k=pool[Math.floor(r()*pool.length)]; while(k===lastK&&pool.length>1); if(!vi&&i===0){ const f=Object.keys(FIRST).find(q=>FIRST[q]===li); if(f) k=f } lastK=k; trouble.push({k,t:T*(.16+.76*(i+r()*.5)/n)}) }
  const base=guests.reduce((s,g)=>s+g.items.reduce((a,it)=>a+itemPrice(v,it),0)*(PERS[g.p]?PERS[g.p].pay:1),0);
  const f=x=>Math.round(base*x/5)*5;
  const q=(BAL[vi]&&BAL[vi][li]||1.4)*(li<3?.8:1); return {base,vi,li,v,L,A,tw,trouble,rec:[...rec,...secrets],fresh:li?fresh:rec,hasD,hasS,guests,goal:[f(q*.48),f(q*.76),f(q*1.06)]};
}
