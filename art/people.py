from lib import *
from food import u
SK = ['#ffd9bd', '#f6bf94', '#d99a6a', '#a9683d', '#7a4526']
def person(skin, hair, hcol, top, top2, mood, extra=(), iris='#5a3a1e', lips=None):
    sk = mat(skin, .45, .15, sss=.12); hm = mat(hcol, .45, .3); W = mat('#ffffff', .1, 1)
    # body
    tm = mat(top, .6); lathe([(0, -2.5), (.95, -2.5), (.98, -1.9), (.95, -1.45), (.72, -1.12), (.34, -.98), (0, -.95)], tm, scale=(1, .68, 1))
    for s in (-1, 1): tube([(s*.72, 0, -1.3), (s*1.05, -.05, -1.6), (s*1.12, -.2, -2.1), (s*.98, -.5, -2.45)], .24, tm); ball(.24, sk, (s*.95, -.58, -2.5))
    cyl(.27, .5, sk, (0, 0, -.95)); torus(.36, .07, mat(top2, .6), (0, -.03, -1.03), scale=(1, .8, 1))
    # head
    ball(1, sk, (0, 0, 0), (.98, .88, .95)); ball(.7, sk, (0, -.18, -.38), (1.08, .88, .74))
    for s in (-1, 1): ball(.2, sk, (s*.96, .05, -.12), (.55, .8, 1.1))
    ball(.115, sk, (0, -.93, -.2), (1, .9, .85))
    ang, hap = mood == 'angry', mood == 'happy'
    for s in (-1, 1):
        x = s*.36
        if hap and 'wink' in extra: torus(.17, .035, mat('#2a1a14', .4), (x, -.86, -.02), (90, 0, 0), arc=180)
        else:
            ball(.235, W, (x, -.72, .06), (.9, .5, 1.12 if not ang else .92), (0, 0, s*14)); ball(.15, mat(iris, .2, 1), (x-s*.03, -.822, .04), (.92, .32, 1.05), (0, 0, s*14)); ball(.09, mat('#120a08', .1, 1), (x-s*.035, -.862, .04), (.9, .3, 1), (0, 0, s*14)); ball(.042, mat('#ffffff', .1, emit=1), (x-s*.035-.05, -.888, .11), (1, .4, 1))
            if 'lash' in extra: torus(.235, .028, mat('#2a1a14', .4), (x, -.8, .07), (90, 0, s*14), (.95, 1.05, 1), arc=180)
        bz = .43 if not ang else .3
        tube([(x-s*.2, -.86, bz+(-.1 if ang else .02)), (x, -.86, bz+(.02 if ang else .1 if hap else .05)), (x+s*.2, -.76, bz+(.1 if ang else 0))], .048, hm if hair != 'bald' else mat('#4a3020', .5))
        ball(.16, mat('#ff8f7a' if not ang else '#f0452f', .6, alpha=.45), (s*.58, -.68, -.25), (1, .35, .7), (0, 0, s*35))
    if hap: ball(.25, mat('#7a1a1c', .4), (0, -.83, -.46), (1.05, .3, .72)); ball(.2, W, (0, -.875, -.37), (1.05, .22, .3)); ball(.13, mat('#ff6f7a', .3), (0, -.87, -.56), (1.1, .25, .45))
    elif ang: tube([(-.2, -.84, -.56), (-.08, -.9, -.46), (.08, -.9, -.46), (.2, -.84, -.56)], .042, mat('#7a1a1c', .4))
    else: tube([(-.2, -.86, -.42), (-.08, -.9, -.5), (.08, -.9, -.5), (.2, -.86, -.42)], .038, mat(lips or '#a8443a', .4))
    # hair
    cap = lambda k=1.05, y=.1, z=.12: ball(k, hm, (0, y, z), (1.0, .93, .97))
    if hair == 'short': cap(1.04, .16, .16); [ball(.32, hm, (x, -.62+abs(x)*.25, .74-abs(x)*.25), (1.2, .8, .6), (0, x*50, 0)) for x in (-.5, -.15, .2, .52)]
    if hair == 'quiff': cap(1.03, .18, .14); [ball(.36, hm, (x, -.5, .92-abs(x)*.3), (.9, 1, .75), (20, x*40, 0)) for x in (-.35, 0, .35)]; ball(.36, hm, (.12, -.62, 1.1), (1.3, .9, .7), (0, -14, 0))
    if hair == 'bob': cap(1.07, .15, .13); [ball(.42, hm, (s*.85, .02, -.3), (.62, 1, 1.35)) for s in (-1, 1)]; [ball(.3, hm, (x, -.72+abs(x)*.22, .62-abs(x)*.08), (.9, .5, .75)) for x in (-.55, -.2, .15, .5)]
    if hair == 'long':
        cap(1.07, .15, .13); [tube([(s*.78, .1, .5), (s*1.02, 0, -.2), (s*.98, -.08, -.9), (s*.86, -.25, -1.45)], .28, hm, taper=True) for s in (-1, 1)]; ball(.9, hm, (0, .45, -.6), (1, .5, 1.1))
        ball(.45, hm, (-.35, -.6, .68), (1.35, .55, .55), (0, -28, 0)); ball(.4, hm, (.42, -.56, .68), (1.1, .55, .55), (0, 34, 0))
    if hair == 'bun': cap(1.05, .15, .14); ball(.42, hm, (0, .15, 1.28)); torus(.27, .07, mat(top, .4), (0, .13, 1.05)); [ball(.36, hm, (s*.42, -.58, .64), (1.25, .5, .5), (0, s*32, 0)) for s in (-1, 1)]
    if hair == 'curly':
        for i in range(70):
            z = 1-i/70*1.25; a = i*2.4; r = math.sqrt(max(0, 1-z*z)); x, y = r*math.cos(a), r*math.sin(a)
            if y < -.45 and z < .55: continue
            ball(.29, hm, (x*1.0, y*.92+.08, z*.98+.1), seg=14, wob=.15, seed=i)
    if hair == 'afro': 
        for i in range(120):
            z = 1-i/120*1.35; a = i*2.4; r = math.sqrt(max(0, 1-z*z)); x, y = r*math.cos(a), r*math.sin(a)
            if y < -.3 and z < .5: continue
            ball(.3, hm, (x*1.18, y*1.0+.15, z*1.15+.2), seg=12, wob=.2, seed=i)
    if hair == 'pig': cap(1.05, .15, .14); [(ball(.38, hm, (s*1.2, .1, .25), (.85, .85, 1.1)), ball(.28, hm, (s*1.32, .08, -.25), (.8, .8, 1.2)), torus(.16, .06, mat(top, .4), (s*.98, .1, .42), (0, 60*s, 0))) for s in (-1, 1)]; [ball(.3, hm, (x, -.7+abs(x)*.22, .64-abs(x)*.08), (.9, .5, .65)) for x in (-.5, -.17, .17, .5)]
    if hair == 'bald': [ball(.3, mat(hcol, .6), (s*.86, .22, -.05), (.5, .9, 1.1)) for s in (-1, 1)]
    # extras
    if 'glasses' in extra:
        g = mat('#22242c', .2, .8); [torus(.27, .035, g, (s*.36, -.92, .05), (90, 0, s*10)) for s in (-1, 1)]; cyl(.03, .2, g, (0, -.97, .08), (0, 90, 0))
    if 'shades' in extra:
        g = mat('#15161c', .08, 1); [ball(.29, g, (s*.36, -.86, .05), (1.1, .3, .85), (0, 0, s*10)) for s in (-1, 1)]; box(.3, .06, .07, g, (0, -.95, .12))
    if 'beard' in extra: [ball(.27, hm, (.72*math.sin(R(a)), -.66*math.cos(R(a))-.05, -.62-.2*math.cos(R(a))), (1, .7, .95), seg=16, wob=.1, seed=a) for a in range(-75, 80, 19)]
    if 'stache' in extra: [ball(.2, hm if hair != 'bald' else mat(hcol, .5), (s*.15, -.93, -.32), (1.15, .4, .5), (0, s*18, 0)) for s in (-1, 1)]
    if 'cap' in extra: c = mat(top2, .5); ball(1.06, c, (0, .2, .5), (1, .92, .68)); ball(.7, c, (0, -.8, .58), (1, .8, .12), (-14, 0, 0)); ball(.1, c, (0, .2, 1.22))
    if 'crown' in extra: g = mat('#ffc53d', .2, metal=.8); torus(.62, .1, g, (0, .02, 1.02), scale=(1, .9, 1)); [(ball(.14, g, (.62*math.cos(R(a)), .56*math.sin(R(a))+.02, 1.25), (.8, .8, 1.9)), ball(.08, mat('#ff3f5f', .1, 1), (.62*math.cos(R(a)), .56*math.sin(R(a))+.02, 1.5))) for a in range(0, 360, 45)]
    if 'tie' in extra: slab([(-.1, 0), (.1, 0), (.17, -.75), (0, -.95), (-.17, -.75)], .06, mat(top2, .4), (0, -.62, -1.15), (80, 0, 0)); ball(.12, mat(top2, .4), (0, -.5, -1.12))
    if 'bow' in extra: [ball(.2, mat(top2, .4), (s*.2, -.48, -1.12), (1.1, .5, .8), (0, s*20, 0)) for s in (-1, 1)]; ball(.09, mat(top2, .4), (0, -.55, -1.12))
    if 'earr' in extra: [ball(.09, mat('#ffc53d', .2, metal=.8), (s*1.02, 0, -.42)) for s in (-1, 1)]
    if 'flower' in extra: [ball(.14, mat('#ff6fa8', .4), (.8+.15*math.cos(k*1.257), -.35, .72+.15*math.sin(k*1.257)), (1, .5, 1)) for k in range(5)]; ball(.1, mat('#ffd23d', .4), (.8, -.45, .72))
    if 'chef' in extra:
        w = mat('#ffffff', .6); lathe([(0, .5), (.93, .5), (.98, 1.0), (.95, 1.02), (0, 1.02)], w, scale=(1, .92, 1), loc=(0, .06, .1)); [ball(.46, w, (.56*math.cos(R(a)), .5*math.sin(R(a))+.06, 1.42), wob=.06, seed=a) for a in range(0, 360, 60)]; ball(.62, w, (0, .06, 1.6))
        for s in (-1, 1): [ball(.075, mat('#ff5a3c', .3, .6), (s*.24, -.66, z), (1, .5, 1)) for z in (-1.45, -1.75, -2.05)]
        slab([(-.42, .1), (.42, .1), (0, -.42)], .08, mat('#ff5a3c', .5), (0, -.5, -1.05), (72, 0, 0))
C = {
 'c1': (SK[0], 'quiff', '#8a4a1f', '#3aa7e8', '#ffffff', (), '#3f8fd0'), 'c2': (SK[3], 'curly', '#2a1812', '#ff8b2e', '#ffe08a', ('lash', 'earr'), '#5a3216'),
 'c3': (SK[1], 'long', '#f0b63a', '#ff5f8f', '#ffffff', ('lash',), '#3aa66a'), 'c4': (SK[1], 'bald', '#d8dbe2', '#4a7a4f', '#e8dcb8', ('stache', 'glasses'), '#4a5a78'),
 'c5': (SK[4], 'short', '#17110f', '#f5c728', '#d9343a', ('cap',), '#4a2a14'), 'c6': (SK[2], 'bun', '#1d1512', '#8f5be8', '#ffd23d', ('lash', 'glasses'), '#4a2c18'),
 'c7': (SK[0], 'pig', '#d8582a', '#2fbf9a', '#ffffff', (), '#3f9fd0'), 'c8': (SK[2], 'short', '#241812', '#2f3f5f', '#e8453c', ('beard', 'tie'), '#4a2c18'),
 'c9': (SK[4], 'afro', '#1c1210', '#e8453c', '#ffd23d', ('lash', 'earr'), '#5a3216'), 'c10': (SK[1], 'bob', '#22202c', '#ffffff', '#ff6fa8', ('lash', 'flower'), '#3a2a1e'),
 'vip': (SK[0], 'quiff', '#f0c04a', '#8a2be0', '#ffc53d', ('crown', 'bow'), '#3f8fd0'), 'critic': (SK[3], 'quiff', '#3a3a42', '#23252e', '#c8202c', ('stache', 'glasses', 'bow'), '#3a2214'),
 'chef': (SK[2], 'short', '#241812', '#ffffff', '#ff5a3c', ('chef',), '#4a2c18')}
if __name__ == '__main__':
    out = sys.argv[1]; pick = sys.argv[2:]
    for n, (sk, h, hc, t, t2, ex, ir) in C.items():
        if pick and n not in pick: continue
        for md in ('happy', 'ok', 'angry') if n != 'chef' else ('happy', 'ok'):
            p = f'{out}/{n}_{md}.png'
            if not pick and os.path.exists(p): continue
            reset(360, 460, 32); area((-5, -7, 6), 900, 4, '#fff1dc'); area((6, -5, 2), 260, 4, '#dbe8ff'); area((3, 6, 5), 700, 3)
            cam(7, 4.6, (0, 0, -.35)) if n != 'chef' else cam(7, 5.4, (0, 0, .05)); person(sk, h, hc, t, t2, md, ex, ir); render(p)
