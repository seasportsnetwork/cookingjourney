"""The guests. Each row in C is one character: skin, hair style, hair colour, outfit, outfit colours, extras."""
from lib import *
SK = ['#ffdcc2', '#f9c8a0', '#e8ad7c', '#c98a5a', '#a06a42', '#7a4b30']
TAU = 2*math.pi
def tag(o, k): o['lid'] = k; return o
def person(skin, hair, hcol, fit, c1, c2, mood, extra=(), iris='#5a3a1e', face='round', lip=None):
    sk = mat(skin, .6, sss=.1); H = mat(hcol, .55, .15); W = mat('#ffffff', .25, .5); A = mat(c1, .75); B = mat(c2, .7); ink = mat('#3a1c18', .5)
    fx, fz, jw, jz = {'round': (1, .96, 1.06, .72), 'long': (.93, 1.03, .9, .86), 'square': (1.0, .98, 1.2, .74), 'heart': (1.02, .96, .84, .76), 'wide': (1.07, .93, 1.22, .68), 'kid': (1.06, .98, 1.1, .62)}[face]
    kid = face == 'kid'; sh = .82 if kid else 1.1 if fit in ('suit', 'jacket') or face == 'square' else 1
    # ---- body
    lathe([(0, -2.6), (1.0, -2.6), (1.03, -1.95), (.98, -1.5), (.74, -1.16), (.34, -1.0), (0, -.97)], A, scale=(sh, .68, 1))
    for s in (-1, 1): tag(tube([(s*.35*sh, 0, -1.5), (s*.74*sh, 0, -1.42), (s*1.06*sh, -.06, -1.68), (s*1.16*sh, -.16, -2.1), (s*1.1*sh, -.3, -2.7)], .27, A), 'arm')
    cyl(.26, .6, sk, (0, .02, -.95))
    if fit == 'tee': torus(.36, .07, B, (0, -.03, -1.05), scale=(1, .85, 1))
    if fit == 'stripe': [torus(r*sh, .075, B, (0, 0, z), scale=(1, .685, 1)) for r, z in ((.95, -1.42), (1.03, -1.75), (1.06, -2.08), (1.06, -2.4))]; torus(.36, .07, B, (0, -.03, -1.05), scale=(1, .85, 1))
    if fit == 'hoodie': torus(.56, .2, A, (0, .08, -1.08), (14, 0, 0), (1, .85, .8)); [cyl(.03, .5, B, (s*.17, -.62, -1.5), (-12, 0, 0)) for s in (-1, 1)]; [ball(.05, B, (s*.17, -.67, -1.75)) for s in (-1, 1)]
    if fit in ('jacket', 'suit'):
        slab([(-.3, .1), (.3, .1), (.12, -1.4), (-.12, -1.4)], .06, B, (0, -.56, -1.1), (76, 0, 0)); 
        for s in (-1, 1): tag(slab([(s*.1, .16), (s*.46, .1), (s*.5, -.3), (s*.36, -.4), (s*.1, -1.1)], .09, A, (0, -.6, -1.08), (74, 0, 0)), 'lap')
        if fit == 'suit': T = mat('#d8343f', .5); ball(.11, T, (0, -.56, -1.16), (1, .6, .9)); slab([(-.07, 0), (.07, 0), (.14, -.9), (0, -1.05), (-.14, -.9)], .05, T, (0, -.64, -1.18), (78, 0, 0))
    if fit == 'overall': [tag(tube([(s*.42, -.28, -1.1), (s*.44, -.62, -1.35), (s*.42, -.74, -1.8)], .1, B), 'str') for s in (-1, 1)]; box(1.0, .2, 1.1, B, (0, -.68, -2.15), (-4, 0, 0), .1); [ball(.08, mat('#ffd24a', .3), (s*.4, -.82, -1.72)) for s in (-1, 1)]
    if fit == 'dress': torus(.5, .13, B, (0, -.06, -1.13), (8, 0, 0), (1, .85, .6)); [ball(.06, B, (x, -.72, z), (1, .5, 1)) for x, z in ((-.5, -1.55), (.5, -1.6), (0, -1.7), (-.3, -2.0), (.35, -2.05))]
    if fit == 'scarf': torus(.45, .2, B, (0, -.02, -1.02), scale=(1, .9, .85)); tag(tube([(.2, -.5, -1.1), (.28, -.72, -1.5), (.26, -.76, -1.95)], .15, B), 'end')
    if fit == 'collar': [tag(slab([(0, 0), (s*.42, .12), (s*.5, -.16), (s*.14, -.4)], .07, B, (0, -.5, -1.05), (66, 0, 0)), 'c%d' % s) for s in (-1, 1)]; [ball(.045, B, (0, -.72-.01*k, -1.5-.3*k)) for k in range(3)]
    if fit == 'vest': [tag(slab([(s*.14, .1), (s*.62, .1), (s*.74, -1.5), (s*.16, -1.5)], .1, B, (0, -.56, -1.12), (80, 0, 0)), 'v') for s in (-1, 1)]; torus(.36, .07, A, (0, -.03, -1.05), scale=(1, .85, 1))
    # ---- head
    ball(1, sk, (0, 0, .03), (.98*fx, .9, .95*fz)); ball(.7, sk, (0, -.16, -.4), (jw, .9, jz))
    for s in (-1, 1): ball(.2, sk, (s*.97*fx, .06, -.14), (.5, .8, 1.15))
    ball(.1, sk, (0, -.95, -.2), (1.15 if face == 'square' else .95, .8, .8))
    o = ball(.12, mat('#d9705a', .8, alpha=.35), (0, -.93, -.27), (1, .5, .45))
    ang, hap, meh, wow = mood == 'angry', mood == 'happy', mood == 'meh', mood == 'wow'; ez = .0 if not kid else -.06; er = 1.0 if not kid else 1.1
    for s in (-1, 1):
        x = s*.37; rot = (0, 0, s*15)
        if hap: tag(tube([(x-.2, -.84-.03*(s > 0), ez-.04), (x-.08, -.93, ez+.13), (x+.08, -.93, ez+.13), (x+.2, -.84-.03*(s < 0), ez-.04)], .048, ink), 'e')
        else:
            sq = .8 if ang else .9 if meh else 1.14 if wow else 1
            ball(.235*er, W, (x, -.735, ez+.02), (.92, .5, 1.22*sq), rot); ball(.165*er, mat(iris, .3, .6), (x-s*.03, -.845, ez), (.95, .3, 1.12*sq), rot); ball(.1*er, mat('#150b0a', .2, .8), (x-s*.035, -.885, ez), (.9, .3, 1.1*sq), rot)
            g = ball(.052, mat('#ffffff', .1, emit=1), (x-s*.03-.06, -.918, ez+.1), (1, .4, 1.1)); g['noline'] = 1; g = ball(.026, mat('#ffffff', .1, emit=1), (x-s*.03+.06, -.918, ez-.09), (1, .4, 1)); g['noline'] = 1
            tube([(x-s*.23, -.83, ez+.1*sq), (x-s*.1, -.9, ez+.28*sq), (x+s*.1, -.86, ez+.28*sq), (x+s*.26, -.68, ez+.1*sq)], .042 if 'lash' not in extra else .055, ink)
            if 'lash' in extra: [tube([(x+s*.2, -.76, ez+(.15+.06*k)*sq), (x+s*(.31+.02*k), -.72, ez+(.2+.09*k)*sq)], .022, ink) for k in range(2)]
        bz = ez+(.64 if wow else .5 if not ang else .36); th = .065 if 'brow' in extra else .05 if 'lash' not in extra else .036; iy, oy = (-.12, .1) if ang else (.08, -.08) if meh else (.02, -.02)
        tube([(x-s*.2, -.88, bz+iy), (x, -.9, bz+.06), (x+s*.23, -.74, bz+oy)], th, H if hair not in ('bald', 'none') else mat(hcol, .5))
        ck = ball(.19, mat('#ff7f6a' if not ang else '#f0452f', .8, alpha=.3), (s*.58, -.72, -.27), (1, .3, .68), (0, 0, s*36))
    if 'freck' in extra: [ball(.022, mat('#c9743f', .7), (s*(.42+.11*k), -.86+.05*k, -.2-.06*(k % 2)), (1, .4, 1)) for s in (-1, 1) for k in range(3)]
    mz = -.52 if not kid else -.48; M = mat('#7a2422', .6)
    if hap:
        ball(.27, M, (0, -.79, mz+.02), (1.05, .34, .8)); t = ball(.22, W, (0, -.845, mz+.12), (1.05, .22, .34)); ball(.14, mat('#f2717a', .5), (0, -.84, mz-.1), (1.15, .25, .5))
    elif wow: ball(.16, M, (0, -.82, mz-.04), (.9, .36, 1.25)); ball(.09, mat('#f2717a', .5), (0, -.855, mz-.13), (1, .25, .6))
    elif ang: tube([(-.17, -.84, mz-.06), (-.06, -.91, mz+.04), (.06, -.91, mz+.04), (.17, -.84, mz-.06)], .038, M)
    elif meh: tube([(-.13, -.87, mz), (.0, -.9, mz+.015), (.14, -.86, mz-.02)], .034, M)
    else:
        if lip: ball(.13, mat(lip, .4, .5), (0, -.845, mz-.02), (1.1, .3, .5))
        tube([(-.21, -.83, mz+.06), (-.08, -.91, mz-.04), (.08, -.91, mz-.04), (.21, -.83, mz+.06)], .034, M)
    # ---- hair: a cap plus tapered locks that each get their own ink line
    cap = lambda k=1.04, y=.14, z=.13, sx=1.0: ball(k, H, (0, y, z), (fx*sx, .93, .97*fz)); n = [0]
    def lock(p, r, m=None): n[0] += 1; o = tube(p, r, m or H, taper=True); return tag(o, 'k%d' % n[0])
    def fringe(xs, drop, r=.2, lean=0): [lock([(x*.5, -.25, 1.06), (x*.85, -.74, .9), (x+lean*.5, -.97+abs(x)*.3, .66), (x+lean, -.93+abs(x)*.34, drop+abs(x)*.05)], r) for x in xs]
    if hair == 'short': cap(); fringe((-.66, -.36, -.05, .27, .58), .55, .2, .1)
    if hair == 'sidepart': cap(); [lock([(-.35, -.55, 1.0), (x*.4-.1, -.84, .95), (x, -.84+abs(x)*.2, .72), (x+.2, -.6+abs(x)*.1, .42)], .22) for x in (-.15, .2, .5, .72)]; lock([(-.35, -.5, 1.0), (-.68, -.6, .78), (-.9, -.3, .4)], .22)
    if hair == 'spiky': cap(); [lock([(x*.8, y+.1, .7), (x, y-.08, 1.12-abs(x)*.25), (x*1.3+.06, y-.2, 1.5-abs(x)*.45)], .23) for y in (-.45, 0, .4) for x in (-.66, -.33, 0, .33, .66)]
    if hair == 'pomp': cap(); [lock([(x, -.25, .9), (x*.9, -.86, 1.0), (x*.8+.05, -.9, 1.34), (x*.7+.08, -.35, 1.36)], .26) for x in (-.5, -.25, 0, .25, .5)]
    if hair == 'buzz': cap(1.015, .1, .12)
    if hair == 'bald': [ball(.28, mat(hcol, .7), (s*.9*fx, .25, -.02), (.45, .9, 1.15)) for s in (-1, 1)]
    if hair == 'bob': cap(1.07); [lock([(s*.5, -.1, 1.0), (s*1.02, -.15, .45), (s*1.08, -.2, -.2), (s*.84, -.4, -.72)], .3) for s in (-1, 1)]; ball(.9, H, (0, .35, -.25), (1.1, .6, .75)); fringe((-.62, -.32, 0, .32, .62), .5, .19)
    if hair == 'longstraight': cap(1.07); ball(.95, H, (0, .5, -.6), (1.05, .5, 1.3)); [lock([(0, -.45, 1.06), (s*.68, -.74, .66), (s*1.02, -.4, .0), (s*1.02, -.3, -1.0), (s*.88, -.42, -1.75)], .27) for s in (-1, 1)]; [lock([(s*.5, .1, .9), (s*1.12, 0, .2), (s*1.14, .05, -.8), (s*1.05, -.1, -1.6)], .26) for s in (-1, 1)]
    if hair == 'wavy': cap(1.08); ball(.95, H, (0, .5, -.5), (1.1, .5, 1.2)); [lock([(-.1, -.5, 1.05), (s*.7, -.72, .74), (s*1.1, -.3, .25), (s*.96, -.32, -.25), (s*1.2, -.25, -.7), (s*.98, -.4, -1.25)], .3) for s in (-1, 1)]; [lock([(s*.4, .1, 1), (s*1.2, .1, .4), (s*1.1, .1, -.3), (s*1.34, .05, -.85), (s*1.1, 0, -1.4)], .28) for s in (-1, 1)]
    if hair == 'pony': cap(1.05); lock([(.1, .5, .95), (.9, .6, 1.15), (1.4, .4, .5), (1.28, .2, -.35)], .36); torus(.2, .08, mat(c2, .5), (.52, .48, 1.05), (0, 60, 20)); [lock([(0, -.45, 1.04), (s*.5, -.8, .8), (s*.86, -.55, .35)], .24) for s in (-1, 1)]
    if hair == 'topbun': cap(1.04); ball(.4, H, (0, .1, 1.3)); lock([(-.3, -.1, 1.25), (0, -.3, 1.45), (.3, -.05, 1.3)], .1); torus(.27, .07, mat(c2, .5), (0, .1, 1.06)); [lock([(0, -.45, 1.04), (s*.5, -.8, .8), (s*.9, -.45, .3)], .25) for s in (-1, 1)]
    if hair == 'buns': cap(1.05); [(ball(.38, H, (s*.78, .1, 1.02)), lock([(s*.55, -.15, 1.05), (s*.8, -.28, 1.2), (s*1.0, -.1, 1.0)], .08)) for s in (-1, 1)]; fringe((-.55, -.2, .15, .5), .55, .2, .05)
    if hair == 'pigtail': cap(1.05); [(lock([(s*.95, .1, .35), (s*1.45, .05, .35), (s*1.55, 0, -.3), (s*1.3, -.1, -.85)], .34), torus(.17, .07, mat(c2, .5), (s*1.05, .08, .38), (0, 70*s, 0))) for s in (-1, 1)]; fringe((-.55, -.2, .15, .5), .55, .19, .04)
    if hair == 'braids': cap(1.05); [ball(.2-.012*k, H, (s*(1.0+.03*k), -.22-.03*k, -.2-.27*k), (1, .9, .85))and tag(S_last(), 'b%d%d' % (s, k)) for s in (-1, 1) for k in range(6)]; [ball(.1, mat(c2, .4), (s*1.18, -.4, -1.78)) for s in (-1, 1)]; [lock([(0, -.45, 1.04), (s*.5, -.8, .8), (s*.9, -.45, .2)], .25) for s in (-1, 1)]
    if hair in ('curly', 'afro', 'shortcurl'):
        N, rr, gx, gz, lim = {'curly': (95, .28, 1.1, 1.05, 1.5), 'afro': (130, .32, 1.27, 1.22, 1.35), 'shortcurl': (75, .23, 1.0, 1.0, 1.0)}[hair]
        for i in range(N):
            z = 1-i/N*lim; a = i*2.39996; r = math.sqrt(max(0, 1-z*z)); x, y = r*math.cos(a), r*math.sin(a)
            if y < -.3 and z < .56: continue
            tag(ball(rr, H, (x*gx, y*.95+.14, z*gz+.14), seg=14, wob=.12, seed=i), 'q%d' % (i % 5))
    if hair == 'locs': cap(1.06); [lock([(.35*math.cos(a), .1+.3*math.sin(a), 1.08), (1.0*math.cos(a), .12+.9*math.sin(a), .75), (1.14*math.cos(a), .12+.98*math.sin(a), .1), (1.1*math.cos(a), .1+.9*math.sin(a), -.75-.2*math.sin(a*3))], .15) for a in [TAU*k/22 for k in range(22)] if math.sin(a) > -.45]; [lock([(x*.4, -.3, 1.08), (x*.8, -.78, .92), (x*1.1, -.84+abs(x)*.2, .55)], .15) for x in (-.6, -.3, 0, .3, .6)]
    if hair == 'mohawk': cap(1.0, .1, .1); [lock([(0, y, .9), (0, y-.05, 1.35), (.05, y-.1, 1.62-.15*abs(k-2))], .25) for k, y in enumerate((-.6, -.3, 0, .3, .6))]
    # ---- headwear
    Z = mat(c2, .65)
    if 'cap' in extra: ball(1.1, Z, (0, .16, .42), (fx, .94, .76)); tag(ball(.74, Z, (0, -.98, .5), (1.08, .8, .13), (30, 0, 0)), 'brim'); ball(.09, Z, (0, .16, 1.25))
    if 'beanie' in extra: ball(1.1, Z, (0, .14, .42), (fx, .95, .86)); tag(torus(1.0*fx, .17, Z, (0, .07, .5), (7, 0, 0), (1, .93, 1)), 'cuff'); tag(ball(.24, mat('#ffffff', .9), (0, .14, 1.42), wob=.2), 'pom')
    if 'sunhat' in extra: lathe([(0, .0), (1.75, -.12), (1.78, -.06), (.95, .08), (.9, .55), (.6, .78), (0, .84)], mat('#f3d58c', .8, color2='#e8c070', scale=5), (0, .1, .58), rot=(-6, 0, 0), scale=(1, .95, 1)); torus(.97, .09, Z, (0, .08, .72), (-6, 0, 0), (1, .95, 1))
    if 'hijab' in extra: 
        lathe([(0, 1.2), (.5, 1.1), (.95, .68), (1.14, .1), (1.1, -.5), (.95, -1.0), (1.1, -1.5), (0, -1.5)], Z, (0, .3, .02), scale=(1, .88, 1)); torus(.93, .2, Z, (0, -.34, .0), (84, 0, 0), (.99, 1.05, 1)); tag(ball(.8, Z, (0, -.28, -1.08), (1.1, .8, .42)), 'd'); tag(tube([(-.75, -.45, -.85), (0, -.95, -1.15), (.85, -.5, -1.2)], .14, Z), 'f')
    if 'turban' in extra: ball(1.12, Z, (0, .14, .52), (1.04*fx, .95, .82)); [tag(tube([(s*1.02, -.3, .38+.02*k), (s*.5, -.88, .58+.17*k), (-s*.25, -.72+.1*k, 1.02+.14*k), (-s*.5, -.1, 1.34)], .17, Z), 't%d%d' % (s, k)) for k in range(3) for s in (-1, 1)]
    if 'bandana' in extra: ball(1.07, Z, (0, .14, .3), (fx, .94, .86)); [ball(.055, W, (x, -.82+abs(x)*.25, .72+.12*(i % 2)), (1, .4, 1)) for i, x in enumerate((-.6, -.3, 0, .3, .6))]; tag(lock([(.95, .3, .2), (1.35, .3, .1), (1.5, .2, -.25)], .13, Z), 'kn')
    if 'head' in extra: q = mat('#2b2f3a', .4, .4); torus(1.14, .07, q, (0, .1, .1), (90, 0, 0), arc=180); [cyl(.3, .22, Z, (s*1.1, .05, -.1), (0, 90, 0), bevel=.06) for s in (-1, 1)]
    if 'band' in extra: torus(1.03, .09, Z, (0, .08, .56), (12, 0, 0), (fx, .93, 1))
    if 'bow' in extra: [ball(.24, Z, (.35+s*.24, -.35, 1.06), (1.1, .5, .8), (0, s*22, 0)) for s in (-1, 1)]; tag(ball(.1, Z, (.35, -.44, 1.06)), 'm')
    if 'crown' in extra: g = mat('#ffc53d', .25, metal=.6); torus(.66, .1, g, (0, .0, 1.02), scale=(1, .9, 1)); [(ball(.14, g, (.66*math.cos(R(a)), .6*math.sin(R(a)), 1.27), (.8, .8, 1.9)), ball(.08, mat('#ff3f5f', .1, 1), (.66*math.cos(R(a)), .6*math.sin(R(a)), 1.55))) for a in range(0, 360, 45)]
    # ---- face extras
    if 'glasses' in extra: g = mat('#3a2a2a', .3, .6); [torus(.3, .04, g, (s*.38, -.96, ez+.01), (90, 0, s*13)) for s in (-1, 1)]; cyl(.032, .16, g, (0, -1.02, ez+.04), (0, 90, 0)); [cyl(.03, .7, g, (s*.84, -.55, ez+.06), (90, 0, s*33)) for s in (-1, 1)]
    if 'redglasses' in extra: g = mat('#e0344a', .3, .6); [torus(.31, .05, g, (s*.38, -.96, ez+.01), (90, 0, s*13), (1.08, .95, 1)) for s in (-1, 1)]; cyl(.035, .14, g, (0, -1.02, ez+.04), (0, 90, 0))
    BR = mat(hcol, .7)
    if 'beard' in extra: [tag(ball(.27, BR, (.76*jw/1.06*math.sin(R(a)), -.7*math.cos(R(a))-.05, -.66-.22*math.cos(R(a))+.5*abs(math.sin(R(a)))**4), (1, .7, 1.05), seg=16), 'w') for a in range(-84, 85, 14)]; [tag(ball(.17, BR, (s*.15, -.93, -.36), (1.2, .45, .5), (0, s*16, 0)), 'mu') for s in (-1, 1)]
    if 'longbeard' in extra: [tag(ball(.3, BR, (.74*math.sin(R(a)), -.66*math.cos(R(a))-.08, -.72-.2*math.cos(R(a))), (1, .75, 1.1), seg=16), 'w') for a in range(-80, 81, 16)]; [lock([(x, -.72, -.85), (x*.8, -.86, -1.3), (x*.3, -.84, -1.75+abs(x))], .24, BR) for x in (-.4, -.2, 0, .2, .4)]; [tag(ball(.19, BR, (s*.17, -.93, -.37), (1.3, .5, .5), (0, s*16, 0)), 'mu') for s in (-1, 1)]
    if 'stache' in extra: [lock([(0, -.96, -.33), (s*.2, -.98, -.38), (s*.42, -.84, -.32)], .12, BR) for s in (-1, 1)]
    if 'goatee' in extra: tag(ball(.2, BR, (0, -.74, -.88), (1.1, .7, .9)), 'g'); [lock([(0, -.95, -.34), (s*.16, -.96, -.37), (s*.27, -.88, -.46)], .065, BR) for s in (-1, 1)]
    if 'earr' in extra: [torus(.11, .035, mat('#ffc53d', .25, metal=.6), (s*1.02, -.02, -.45), (90, 0, 20)) for s in (-1, 1)]
    if 'wrink' in extra: [tube([(s*.66, -.68, -.02), (s*.74, -.6, -.06)], .016, M) for s in (-1, 1)]; [tube([(s*.3, -.9, -.3), (s*.38, -.84, -.42)], .016, M) for s in (-1, 1)]
    if 'chef' in extra:
        w = mat('#ffffff', .8); lathe([(0, .5), (.95, .5), (1.0, 1.0), (.97, 1.02), (0, 1.02)], w, scale=(1, .92, 1), loc=(0, .08, .1)); [tag(ball(.46, w, (.58*math.cos(R(a)), .52*math.sin(R(a))+.08, 1.42), wob=.06, seed=a), 'p%d' % (a//60)) for a in range(0, 360, 60)]; ball(.62, w, (0, .08, 1.6))
        [ball(.075, mat('#ff5a3c', .4, .4), (s*.24, -.68, z), (1, .5, 1)) for s in (-1, 1) for z in (-1.5, -1.8, -2.1)]; slab([(-.44, .1), (.44, .1), (0, -.44)], .09, mat('#ff5a3c', .6), (0, -.52, -1.05), (72, 0, 0))
def legs(c2, pose, shoe='#4a3028'):
    """Full-body version: trousers and shoes. pose: a / b (walking), sit."""
    m = mat(c2, .75); k = mat(shoe, .5, .3)
    for s in (-1, 1):
        d = {'a': s*.42, 'b': -s*.42, 'stand': 0}.get(pose, 0)
        if pose == 'sit': tag(tube([(s*.42, 0, -2.45), (s*.44, -.6, -2.6), (s*.44, -1.05, -2.7)], .33, m), 'l%d' % s); tag(tube([(s*.44, -1.05, -2.7), (s*.44, -1.1, -3.3)], .28, m), 'm%d' % s); tag(ball(.3, k, (s*.44, -1.28, -3.5), (.95, 1.4, .7)), 'f')
        else: tag(tube([(s*.42, 0, -2.4), (s*.42, -d*.5, -2.95), (s*.42, -d, -3.5)], .33, m), 'l%d' % s); tag(ball(.31, k, (s*.42, -d-.14, -3.72+abs(d)*.18), (.95, 1.45, .7)), 'f')
def S_last(): return bpy.context.scene.objects[-1]
L = 'lash'
C = {
 'c1': (SK[1], 'sidepart', '#7a4526', 'collar', '#4a9fe0', '#ffffff', (), '#3f7fc0', 'long'),
 'c2': (SK[4], 'curly', '#33201a', 'dress', '#ff9a3c', '#fff0c0', (L, 'earr'), '#6a3a18', 'heart', '#d8505a'),
 'c3': (SK[0], 'longstraight', '#f2c04e', 'tee', '#ff7aa8', '#ffffff', (L,), '#3a9a6a', 'heart', '#e8607a'),
 'c4': (SK[1], 'bald', '#e4e4ea', 'vest', '#fff3dc', '#7a8f4a', ('glasses', 'stache', 'wrink'), '#4a6a90', 'round'),
 'c5': (SK[5], 'buzz', '#1c1210', 'hoodie', '#f7c52e', '#ffffff', ('head',), '#4a2a16', 'square'),
 'c6': (SK[2], 'topbun', '#2a1712', 'scarf', '#8f6be0', '#ffcf4a', (L, 'redglasses'), '#5a3218', 'round', '#d8505a'),
 'c7': (SK[0], 'pigtail', '#e0662e', 'overall', '#fff0d0', '#3f86d8', ('freck',), '#3f9a5a', 'kid'),
 'c8': (SK[2], 'short', '#2a1a14', 'suit', '#3d4c74', '#ffffff', ('beard', 'brow'), '#4a2c18', 'square'),
 'c9': (SK[5], 'afro', '#241410', 'tee', '#e84f4f', '#ffd24a', (L, 'earr'), '#5a3216', 'heart', '#c8404a'),
 'c10': (SK[1], 'bob', '#2c2430', 'collar', '#ffffff', '#ff8fb5', (L,), '#3a2a1e', 'round', '#e8607a'),
 'c11': (SK[3], 'none', '#3a2218', 'dress', '#49b8a8', '#2f8f86', (L, 'hijab'), '#5a3a1a', 'heart', '#c85a5a'),
 'c12': (SK[3], 'none', '#241814', 'jacket', '#7a5a3c', '#fff3dc', ('turban', 'longbeard', 'brow'), '#4a2c18', 'square'),
 'c13': (SK[1], 'bob', '#e9e6ee', 'scarf', '#b06ac0', '#ffd0e0', (L, 'glasses', 'wrink'), '#5a80b0', 'round', '#d8606a'),
 'c14': (SK[5], 'locs', '#2c1a14', 'tee', '#58b85a', '#ffe08a', ('goatee',), '#4a2a16', 'long'),
 'c15': (SK[0], 'spiky', '#f0a23a', 'hoodie', '#e8563c', '#ffffff', ('freck',), '#3f8fd0', 'kid'),
 'c16': (SK[2], 'longstraight', '#1f1620', 'jacket', '#d8434f', '#2b2530', (L, 'bow'), '#3a241a', 'round', '#d03a4a'),
 'c17': (SK[1], 'none', '#c0562a', 'overall', '#e8705a', '#5a6f8f', ('beanie', 'beard'), '#3f8a6a', 'wide'),
 'c18': (SK[4], 'braids', '#2c1813', 'stripe', '#fff3dc', '#ff7f5a', (L, 'bandana'), '#5a3216', 'heart', '#c8505a'),
 'c19': (SK[0], 'wavy', '#b0402c', 'dress', '#3f9a78', '#ffe9b0', (L, 'freck'), '#3f9a5a', 'heart', '#d8404a'),
 'c20': (SK[3], 'shortcurl', '#2a1812', 'stripe', '#ffffff', '#3f7fd0', (), '#5a3216', 'kid'),
 'c21': (SK[1], 'pomp', '#2c2026', 'jacket', '#33333f', '#ffffff', ('brow',), '#4a6a3a', 'square'),
 'c22': (SK[2], 'wavy', '#5a3020', 'tee', '#ffd24a', '#ffffff', (L, 'sunhat'), '#6a4020', 'round', '#e8607a'),
 'c23': (SK[4], 'bald', '#d8d4d0', 'suit', '#6a4a78', '#ffe9c0', ('goatee', 'wrink', 'brow'), '#4a2c18', 'long'),
 'c24': (SK[0], 'buns', '#ff8fc0', 'hoodie', '#9ad8f0', '#ffffff', (L,), '#8a5ad0', 'round', '#f0708a'),
 'c25': (SK[2], 'none', '#3a2418', 'tee', '#4a8fe0', '#ff6a4a', ('cap',), '#4a2c18', 'wide'),
 'c26': (SK[1], 'pony', '#8a5a34', 'stripe', '#ffc0d0', '#ffffff', (L, 'band'), '#3f8fb0', 'long', '#e0606a'),
 'inspector': (SK[2], 'topbun', '#3a2a30', 'suit', '#5a7a6a', '#ffffff', (L, 'glasses', 'brow'), '#3f6a5a', 'long', '#c8505a'),
 'courier': (SK[4], 'none', '#241814', 'jacket', '#ff8a2e', '#3f7fd0', ('cap', 'goatee'), '#4a2c18', 'round'),
 'vip': (SK[0], 'sidepart', '#f0c04a', 'suit', '#7a35c8', '#ffe9b0', ('crown',), '#3f8fd0', 'long'),
 'critic': (SK[3], 'pomp', '#55505a', 'suit', '#2b2c38', '#ffffff', ('stache', 'glasses', 'brow'), '#3a2214', 'long'),
 'chef': (SK[2], 'short', '#2a1a14', 'tee', '#ffffff', '#ffffff', ('chef',), '#5a3218', 'round')}
TR = {'suit': None, 'overall': None}
# ---- restaurant staff: role_number
STAFF = {
 'chef1': C['chef'], 'chef2': (SK[4], 'bald', '#2a1a14', 'tee', '#ffffff', '#ffffff', ('chef', 'goatee'), '#4a2c18', 'round'), 'chef3': (SK[0], 'pony', '#c8602a', 'tee', '#ffffff', '#ffffff', (L, 'chef', 'freck'), '#3f8a5a', 'heart', '#d8505a'),
 'waiter1': (SK[1], 'sidepart', '#4a2c1c', 'vest', '#ffffff', '#c8323c', (), '#3f7fc0', 'long'), 'waiter2': (SK[5], 'topbun', '#1f1412', 'vest', '#ffffff', '#c8323c', (L, 'earr'), '#4a2a16', 'heart', '#c8404a'), 'waiter3': (SK[2], 'spiky', '#2a2030', 'vest', '#ffffff', '#c8323c', ('glasses',), '#4a2c18', 'round'),
 'cleaner1': (SK[3], 'bob', '#3a2218', 'overall', '#ffe08a', '#2f9a8f', (L, 'bandana'), '#5a3a1a', 'round', '#c85a5a'), 'cleaner2': (SK[0], 'short', '#d8a04a', 'overall', '#ffe08a', '#2f9a8f', ('cap',), '#3f8fd0', 'wide'), 'cleaner3': (SK[1], 'bald', '#c8c4c0', 'overall', '#ffe08a', '#2f9a8f', ('stache', 'wrink'), '#4a6a90', 'round'),
 'cashier1': (SK[2], 'wavy', '#3a2018', 'collar', '#ff8b3c', '#ffffff', (L,), '#5a3218', 'heart', '#d8505a'), 'cashier2': (SK[4], 'shortcurl', '#241410', 'collar', '#ff8b3c', '#ffffff', ('glasses',), '#4a2c18', 'long'),
 'manager1': (SK[1], 'bob', '#5a3a2a', 'suit', '#4a4f8a', '#ffffff', (L, 'glasses'), '#3f6a90', 'long', '#c8404a'), 'manager2': (SK[3], 'pomp', '#2a2022', 'suit', '#4a4f8a', '#ffffff', ('beard',), '#4a2c18', 'square')}
def body_sprites(out):
    import colorsys
    T = ['#4a5f8f', '#6a4a3a', '#3f4450', '#5a7a5a', '#8a5a6a']
    for i, (n, row) in enumerate(list(STAFF.items())+[(k, v) for k, v in C.items() if k != 'chef']):
        sk, hr, hc, ft, a, b, ex, ir, fc, *lp = row; tr = '#3f4450' if n in STAFF and not n.startswith('cleaner') else b if ft == 'overall' else a if ft == 'suit' else T[i % 5]
        for pose, az in (('a', 28), ('b', 28), ('back', 208), ('sit', 28)):
            p = f'{out}/{n}_{pose}.png'
            if os.path.exists(p): continue
            reset(190, 260, 20, world='#fff0e0', strength=.75); r = R(az-28); rot = lambda x, y, z: (x*math.cos(r)-y*math.sin(r), x*math.sin(r)+y*math.cos(r), z)
            area(rot(-5, -7, 6), 760, 7, '#fff1dc'); area(rot(6, -5, 1), 220, 6, '#ffe0d0'); area(rot(3, 6, 5), 420, 3)
            cam(22, 6.9, (0, 0, -1.12), azim=az); person(sk, hr, hc, ft, a, b, 'ok' if pose != 'sit' else 'happy' if n in STAFF else 'ok', ex, ir, fc, *lp); legs(tr, 'a' if pose == 'back' else pose); render(p, (2.2, .8, .7))
MOODS = ('happy', 'ok', 'meh', 'angry', 'wow')
if __name__ == '__main__' and sys.argv[1] == 'bodies': body_sprites(sys.argv[2])
elif __name__ == '__main__':
    out = sys.argv[1]; pick = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] else []; moods = sys.argv[3].split(',') if len(sys.argv) > 3 else MOODS
    for n, (sk, hr, hc, ft, a, b, ex, ir, fc, *lp) in C.items():
        if pick and n not in pick: continue
        for md in moods if n != 'chef' else ('happy', 'ok'):
            p = f'{out}/{n}_{md}.png'
            if not pick and os.path.exists(p): continue
            reset(360, 460, 32, world='#fff0e0', strength=.72); area((-5, -7, 6), 760, 7, '#fff1dc'); area((6, -5, 1), 220, 6, '#ffe0d0'); area((3, 6, 5), 420, 3)
            cam(6, 4.75, (0, 0, -.28)) if n != 'chef' else cam(6, 5.5, (0, 0, .05)); person(sk, hr, hc, ft, a, b, md, ex, ir, fc, *lp); render(p, (3, 1.1, .8))
