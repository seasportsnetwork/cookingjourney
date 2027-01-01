"""Plays every kitchen level with a steady-paced bot and writes the star goals (BAL in data.js)."""
import json, re, sys
from playwright.sync_api import sync_playwright
www = sys.argv[1]; R = []
RUN = '''(vi)=>{S.sfx=false;S.boost={};save=()=>{};const out=[];for(let li=0;li<40;li++){let q=0;for(let j=0;j<4;j++){const U={cook:li>1?1:0,plates:li>3?1:0,glass:li>4?1:0,speed:Math.min(3,Math.floor(li/5)),guard:Math.min(3,Math.floor(li/6)),quality:Math.min(3,Math.floor(li/8)),side:li>6?1:0};if(li>12)U.cook=2,U.plates=2,U.glass=2;
S.ups={[vi]:U};S.coins=0;S.rep={};let r=null;const k=new Kitchen(vi,li,x=>r=x);k.paused=false;let a=0,n=0;while(!r&&n++<20000){k.update(1/30);a+=1/30;if(a>.8){const s=k.suggest(j%2?2:1);if(s){k.act(s);a=0}}}q+=r.earned/k.base/4}out.push(q)}return out}'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); pg = b.new_page(viewport={'width': 393, 'height': 852}); pg.goto(f'file://{www}/index.html'); pg.wait_for_function('window.READY', timeout=90000)
    for v in range(6):
        x = pg.evaluate(RUN, v); R.append([round(sum(x[max(0, i-2):i+3])/len(x[max(0, i-2):i+3]), 2) for i in range(40)]); print(v+1, R[-1])
    b.close()
s = open(f'{www}/js/data.js').read(); s = re.sub(r'const BAL = .*;\n', 'const BAL = '+json.dumps(R, separators=(',', ':'))+';\n', s, count=1); open(f'{www}/js/data.js', 'w').write(s)
