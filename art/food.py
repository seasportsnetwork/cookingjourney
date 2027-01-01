from lib import *
rnd = random.random
def u(a, b): return a+(b-a)*rnd()
def ruff(n, amp, zamp=0): return lambda a, r, z: (amp*math.sin(n*a+r*3)*min(1, r*2), zamp*math.sin(n*a*1.0+1+r*4)*min(1, r*2))
def disk(r=.85): 
    a, q = u(0, 6.283), math.sqrt(rnd())*r; return q*math.cos(a), q*math.sin(a)
F = {}
def f(fn): F[fn.__name__] = fn; return fn

BUN = lambda: mat('#d9822b', .35, .5, color2='#f0a94a', scale=2.5, bump=.05)
CRUMB = lambda: mat('#ffe2ae', .8, bump=.3, bscale=40)
# ---------- plates ----------
@f
def plate():
    lathe([(0, 0), (.72, 0), (.8, .03), (1.17, .13), (1.2, .16), (1.17, .175), (.8, .07), (.7, .045), (0, .045)], mat('#ffffff', .15, 1))
    torus(1.0, .018, mat('#4aa3df', .3, 1), (0, 0, .125))
@f
def plate_gold():
    lathe([(0, 0), (.72, 0), (.8, .03), (1.17, .13), (1.2, .16), (1.17, .175), (.8, .07), (.7, .045), (0, .045)], mat('#fffaf0', .15, 1))
    torus(1.17, .025, mat('#ffc53d', .25, metal=1), (0, 0, .165)); torus(.8, .012, mat('#ffc53d', .25, metal=1), (0, 0, .07))
@f
def paper():
    pts = [(-1.02, -.9), (1.02, -.9), (1.02, .9), (-1.02, .9)]
    slab(pts, .03, mat('#fff6e6', .7), bevel=.02, rot=(0, 0, 3))
    for i in range(-3, 4):
        box(.13, 1.72, .012, mat('#ff5a4f', .7), (i*.28, 0, .034), (0, 0, 3), 0.001)
@f
def basket():
    m = mat('#e8453c', .35, .6)
    lathe([(0, 0), (.86, 0), (.95, .05), (1.14, .3), (1.18, .3), (1.18, .34), (1.1, .34), (.9, .08), (0, .06)], m, scale=(1.05, .92, 1))
    lathe([(0, .08), (.9, .09), (1.08, .33), (1.16, .38), (1.05, .36), (.86, .12), (0, .1)], mat('#fff8ec', .7), wob=ruff(9, .06, .05), scale=(1.05, .92, 1))
@f
def bowl():
    lathe([(0, 0), (.5, 0), (.6, .02), (.95, .2), (1.18, .42), (1.21, .46), (1.16, .46), (.9, .26), (.55, .1), (0, .08)], mat('#ffffff', .15, 1))
    torus(1.17, .025, mat('#2f9e5b', .3, 1), (0, 0, .455))
@f
def geta():
    m = mat('#f3d6a0', .45, .3, color2='#e2b978', scale=3)
    box(2.3, 1.5, .1, m, (0, 0, .12), bevel=.04); box(.14, 1.4, .14, m, (-.7, 0, .03)); box(.14, 1.4, .14, m, (.7, 0, .03))
# ---------- burger ----------
@f
def bun_bottom():
    lathe([(0, 0), (.7, 0), (.84, .06), (.88, .16), (.84, .24), (.8, .25), (0, .25)], BUN())
    cyl(.8, .02, CRUMB(), (0, 0, .255), bevel=.01)
@f
def bun_top():
    lathe([(0, 0), (.8, 0), (.88, .05), (.9, .16), (.8, .37), (.58, .52), (.3, .59), (0, .61)], BUN())
    for i in range(46):
        a, q = u(0, 6.28), math.sqrt(rnd())*.68; z = .6*math.sqrt(max(0, 1-(q/.93)**2.3))+.015
        ball(.045, mat('#fff3cf', .4, .3), (q*math.cos(a), q*math.sin(a), z), (1, .6, .45), (0, math.degrees(q)*.8*math.cos(a), u(0, 180)), seg=10)
def _patty(c1, c2, marks):
    lathe([(0, 0), (.8, 0), (.9, .06), (.92, .13), (.88, .2), (.75, .23), (0, .22)], mat(c1, .45, .5, color2=c2, scale=5, bump=.7, bscale=9), wob=ruff(11, .02))
    if marks:
        for i in range(-2, 3): box(.07, 1.7*math.sqrt(1-(i*.17)**2)-.25, .02, mat('#2b120a', .6), (i*.28, 0, .225), (0, 0, 0), .01)
@f
def patty_raw(): _patty('#e8606a', '#f28a8a', 0)
@f
def patty(): _patty('#6b3219', '#8b4522', 1)
@f
def lettuce(): lathe([(0, .02), (.5, .03), (.85, .05), (1.02, .06), (1.0, .03), (.8, .0), (0, 0)], mat('#5cc934', .4, .4, color2='#9be84f', scale=3), seg=96, wob=ruff(15, .05, .06))
@f
def tomato():
    for i, (x, y) in enumerate([(-.42, -.3), (.42, -.32), (0, .38)]):
        cyl(.5, .09, mat('#e8291f', .15, 1), (x, y, .05+i*.03)); cyl(.42, .012, mat('#ff6a4d', .15, 1), (x, y, .1+i*.03))
        for k in range(5):
            a = k*1.2566+i; ball(.1, mat('#ffb067', .2, 1), (x+.24*math.cos(a), y+.24*math.sin(a), .105+i*.03), (1, .6, .12), (0, 0, math.degrees(a)))
@f
def cheese():
    m = mat('#ffb81c', .25, .7, sss=.2); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=16, y_segments=16, size=.88)
    for v in bm.verts:
        d = v.co.length; v.co.z = -max(0, d-.78)*.75
    o = add(bm, m, (0, 0, .06), (0, 0, 42)); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .07
def _fries(c, burnt=0):
    lathe([(0, 0), (.42, 0), (.46, .04), (.62, .85), (.58, .85), (.42, .08), (0, .06)], mat('#19a7a0', .4, .4), scale=(1.1, .75, 1))
    lathe([(.5, .22), (.565, .5), (.58, .5), (.515, .22)], mat('#ffffff', .4, .4), scale=(1.12, .78, 1))
    for i in range(30):
        x, y = u(-.42, .42), u(-.24, .24); box(.115, .115, u(.8, 1.05), mat(c, .5, .3, color2='#ffdf70', scale=2), (x, y, .75), (u(-9, 9), x*30, u(0, 90)), .02)
@f
def fries(): _fries('#f9b52c')
@f
def fries_raw():
    for i in range(26): box(.13, .13, u(.9, 1.2), mat('#fff0b0', .5, .3), (u(-.6, .6), u(-.5, .5), .1+i*.018), (90, 0, u(-35, 35)), .02)
# ---------- drinks ----------
def glass(liquid, top=None, h=1.25, r=.42, ice=True, garnish=None, straw='#ff4d6d'):
    lathe([(0, .06), (r*.76, .06), (r*.97, h*.84), (0, h*.84)], mat(liquid, .08, 1, color2=top, scale=1.2) if top else mat(liquid, .08, 1))
    lathe([(0, 0), (r*.84, 0), (r*1.06, h), (r*1.02, h)], mat('#eaf6ff', .03, 1, alpha=.22))
    torus(r*1.04, .022, mat('#ffffff', .05, 1), (0, 0, h))
    if ice:
        for i in range(4): box(.2, .2, .2, mat('#f4fcff', .05, 1, alpha=.7), (u(-.17, .17), u(-.17, .17), h*.86), (u(0, 90), u(0, 90), 0), .04)
    if straw: cyl(.04, 1.25, mat(straw, .3, .5), (.14, .05, h*.95), (0, 16, 0))
    if garnish:
        cyl(.24, .06, mat(garnish[0], .3, .6), (-r*.95, -.1, h), (80, 0, 30)); cyl(.19, .07, mat(garnish[1], .3, .6), (-r*.95, -.1, h), (80, 0, 30))
@f
def lemonade(): glass('#ffdf3a', '#fff08a', garnish=('#ffd21f', '#fff3a6'))
@f
def limeade(): glass('#7fe04b', '#c8f58a', garnish=('#49b52c', '#dcffa8'), straw='#ffffff')
@f
def icedtea(): glass('#c8501c', '#f08a35', garnish=('#ffb020', '#ffe29a'), straw='#2f9e5b')
@f
def punch():
    glass('#ff3f7f', '#ff9ab8', h=1.05, r=.4, straw=None, garnish=('#ff9b21', '#ffd08a'))
    for x in (-.1, .12): ball(.1, mat('#d9152d', .2, 1), (x, -.05, 1.0))
@f
def tea():
    lathe([(0, 0), (.38, 0), (.46, .08), (.52, .8), (.47, .8), (.42, .15), (0, .1)], mat('#33565f', .3, 1, color2='#4b7f86', scale=2)); cyl(.46, .03, mat('#9fc94a', .08, 1), (0, 0, .68))
    for i in range(3): torus(.505-.012*i, .014, mat('#d9c79a', .5), (0, 0, .62-i*.1))
@f
def coffee():
    lathe([(0, 0), (.7, 0), (.95, .1), (.93, .13), (.6, .06), (0, .06)], mat('#ffffff', .15, 1))
    lathe([(0, .06), (.34, .06), (.5, .2), (.6, .66), (.56, .66), (.45, .25), (0, .14)], mat('#ffffff', .15, 1)); cyl(.54, .03, mat('#7a3f1c', .2, 1), (0, 0, .57))
    torus(.17, .05, mat('#ffffff', .15, 1), (.68, 0, .4), (90, 0, 0)); ball(.3, mat('#f7dfbd', .4), (0, 0, .59), (1, .9, .08)); ball(.13, mat('#8d5228', .4), (0, -.02, .61), (1, .9, .08))
# ---------- taco ----------
@f
def tortilla(): lathe([(0, .02), (.8, .02), (1.0, .06), (1.05, .13), (1.02, .15), (.95, .11), (.8, .07), (0, .07)], mat('#f7d58c', .6, color2='#d99a45', scale=4.5, thr=(.56, .72), bump=.2), wob=ruff(5, .025, .02))
def pile(n, fn, r=.7, h=.25):
    for i in range(n):
        x, y = disk(r); fn(x, y, h*(1-(math.hypot(x, y)/r)**2)*rnd()+.04)
@f
def beef_raw(): pile(60, lambda x, y, z: ball(.14, mat('#e8606a', .4, .5, color2='#f5a09c', scale=6), (x, y, z), (1, .8, .7), wob=.4, seed=x*9, seg=12), .72, .28)
@f
def beef(): pile(70, lambda x, y, z: ball(.13, mat('#6e3216', .4, .6, color2='#96501f', scale=6), (x, y, z), (1, .8, .75), wob=.5, seed=x*9, seg=12), .7, .28)
@f
def chicken_raw(): pile(17, lambda x, y, z: box(.5, .24, .17, mat('#ffc2b0', .3, .7), (x, y, z), (u(-15, 15), 0, u(0, 180)), .07), .6, .25)
@f
def chicken(): pile(20, lambda x, y, z: box(.48, .22, .17, mat('#e39a3a', .4, .5, color2='#8f4a14', scale=5, thr=(.45, .7)), (x, y, z), (u(-15, 15), 0, u(0, 180)), .06), .58, .25)
@f
def salsa():
    pile(38, lambda x, y, z: box(.15, .15, .13, mat('#ea2a20', .12, 1), (x, y, z), (u(0, 40), u(0, 40), u(0, 90)), .04), .56, .2)
    pile(14, lambda x, y, z: box(.09, .09, .06, mat('#ffffff', .2, 1), (x, y, z+.06), (0, 0, u(0, 90)), .02), .5, .2)
    pile(12, lambda x, y, z: ball(.06, mat('#39a82c', .4), (x, y, z+.08), (1.3, 1, .3), (u(0, 40), 0, u(0, 180)), seg=8), .5, .2)
@f
def shredlettuce(): pile(55, lambda x, y, z: tube([(x-.16, y, z), (x, y+u(-.1, .1), z+.08), (x+.16, y+u(-.15, .15), z)], .032, mat('#56c22e' if rnd() < .5 else '#a4ea5a', .4, .3)), .78, .18)
@f
def guac():
    lathe([(0, 0), (.42, 0), (.5, .07), (.4, .17), (.2, .25), (0, .3)], mat('#7cc23a', .3, .6, color2='#b5e25c', scale=5, bump=.4), wob=ruff(5, .05, .01), loc=(.14, -.12, .05))
    for i in range(6): ball(.05, mat('#e8291f', .2, 1), (.14+u(-.25, .25), -.12+u(-.2, .2), .27), (1, 1, .5), seg=8)
def _churro(c1, c2):
    for i, (y, r) in enumerate([(-.42, 8), (-.05, -5), (.32, 6)]):
        for k in range(5):
            a = k*1.2566; tube([(-.8, y+.09*math.cos(a), .16+.09*math.sin(a)), (0, y+.09*math.cos(a+.6)+.05, .2+.09*math.sin(a+.6)), (.8, y+.09*math.cos(a+1.2)+r*.01, .16+.09*math.sin(a+1.2))], .09, mat(c1, .5, .2, color2=c2, scale=9, bump=.4, bscale=40))
@f
def churros():
    _churro('#c8752a', '#e8a350'); 
    for i in range(60): ball(.018, mat('#ffffff', .3), (u(-.75, .75), u(-.5, .45), .33), seg=6)
@f
def churros_raw(): _churro('#ffe7ac', '#fff2cf')
# ---------- pasta ----------
def _nest(c, c2, n=46):
    for i in range(n):
        a0 = u(0, 6.28); r = u(.15, .62); z = .1+.32*(1-r/.7)+u(0, .06); s = u(2.2, 4.2)
        tube([((r+.05*math.sin(k*2))*math.cos(a0+s*k/6), (r+.05*math.sin(k*2))*math.sin(a0+s*k/6), z+.03*math.sin(k*1.7+i)) for k in range(7)], .042, mat(c if i % 3 else c2, .35, .5), res=6)
@f
def pasta():
    _nest('#ffd873', '#ffe79e'); ball(.6, mat('#f5c55a', .5), (0, 0, .05), (1, 1, .4))
@f
def pasta_raw():
    for i in range(44):
        a = i*2.4; q = math.sqrt(i/44)*.2; cyl(.026, 1.9, mat('#ffd35c', .4, .3), (0, q*math.cos(a), .24+q*math.sin(a)), (0, 90, u(-4, 4)), bevel=.004, seg=8)
    torus(.235, .035, mat('#e8352c', .5), (0, 0, .24), (0, 90, 0))
@f
def redsauce():
    lathe([(0, .16), (.28, .15), (.47, .06), (.56, -.03), (.5, -.05), (0, 0)], mat('#d8240f', .15, 1, color2='#f04a22', scale=5, bump=.4), wob=ruff(5, .09, .0))
@f
def pesto():
    lathe([(0, .16), (.28, .15), (.47, .06), (.56, -.03), (.5, -.05), (0, 0)], mat('#4f9a1f', .2, .9, color2='#8ccc3c', scale=8, bump=.6), wob=ruff(5, .09, .0))
def _meatballs(c1, c2):
    for i, (x, y) in enumerate([(-.27, -.12), (.25, -.17), (0, .24)]): ball(.26, mat(c1, .4, .6, color2=c2, scale=6, bump=.7, bscale=9), (x, y, .2), wob=.12, seed=i)
@f
def meatballs_raw(): _meatballs('#e8707a', '#f7a39f')
@f
def meatballs(): _meatballs('#7a3a1a', '#9d5424')
@f
def basil():
    for a in (20, 145, 265):
        o = ball(.24, mat('#2f9e2f', .3, .6, color2='#57c541', scale=4), (.2*math.cos(R(a)), .2*math.sin(R(a)), .08), (1, .55, .16), (0, -18, a)); tube([(.02*math.cos(R(a)), .02*math.sin(R(a)), .1), (.4*math.cos(R(a)), .4*math.sin(R(a)), .18)], .01, '#1d7a22')
@f
def parmesan(): pile(60, lambda x, y, z: box(.2, .06, .02, mat('#fff3bf', .5), (x, y, z), (u(-30, 30), u(-20, 20), u(0, 180)), .005), .52, .12)
def _garlic(c, top):
    for y in (-.3, .3):
        o = ball(.5, mat(c, .5, .3, color2='#f0b45a', scale=3), (0, y, .1), (1.5, .62, .42)); ball(.46, mat(top, .4, .4, bump=.3), (0, y-.02, .17), (1.45, .56, .4))
        for i in range(18): ball(.04, mat('#3aa62c', .5), (u(-.5, .5), y+u(-.13, .13), .345), (1, .7, .4), seg=6)
@f
def garlicbread(): _garlic('#c8752a', '#ffcf66')
@f
def garlicbread_raw(): _garlic('#f3d9a8', '#fff3cd')
# ---------- sushi ----------
def _rice(x, y):
    m = mat('#ffffff', .4, .4)
    ball(.3, m, (x, y, .2), (.95, 1.75, .62))
    for i in range(95):
        a, b = u(0, 6.28), math.asin(u(0, 1)); ball(.055, m, (x+.285*math.cos(b)*math.cos(a), y+.52*math.cos(b)*math.sin(a), .2+.19*math.sin(b)), (1.6, .8, .8), (u(0, 180), 0, u(0, 180)), seg=8)
SX = (-.62, 0, .62)
@f
def rice(): [_rice(x, 0) for x in SX]
def _fish(c1, c2):
    for x in SX:
        bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=8, y_segments=16, size=1)
        for v in bm.verts:
            v.co.x *= .27; v.co.y *= .66; v.co.z = .1-.28*(v.co.y**2)-.9*(v.co.x**2)
        o = add(bm, mat(c1, .15, 1, sss=.15), (x, 0, 0)); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .1; b = o.modifiers.new('b', 'BEVEL'); b.width = .03; b.segments = 2
        for k in range(-3, 4):
            y = k*.18; tube([(x-.24, y-.07, .1-.28*y*y-.03), (x, y, .125-.28*y*y), (x+.24, y-.07, .1-.28*y*y-.03)], .014, mat(c2, .2, 1))
@f
def salmon(): _fish('#ff7a2f', '#ffd2ac')
@f
def tuna(): _fish('#d81f3c', '#ff7f8c')
def _tempura(c1, c2):
    for x in SX:
        tube([(x, -.5, .12), (x+.03, 0, .22), (x, .42, .12)], .17, mat(c1, .6, .2, color2=c2, scale=8, bump=1, bscale=16))
        for i in range(24): ball(.06, mat(c1, .6), (x+u(-.17, .17), u(-.5, .4), .2+u(-.04, .13)), wob=.6, seed=i, seg=8)
        for s in (-1, 1): ball(.14, mat('#ff4f2e', .3, .8), (x+s*.08, .62, .12), (.55, 1.3, .3), (0, 0, -s*22))
@f
def tempura(): _tempura('#f0a92f', '#ffcf5e')
@f
def tempura_raw():
    for x in SX:
        tube([(x, -.5, .12), (x+.03, 0, .2), (x, .42, .12)], .15, mat('#ffc6b3', .3, .8, color2='#ff9d86', scale=5))
        for s in (-1, 1): ball(.14, mat('#8fa3b5', .3, .8), (x+s*.08, .62, .12), (.55, 1.3, .3), (0, 0, -s*22))
@f
def nori():
    for x in SX: torus(.3, .03, mat('#17402a', .5, .3, bump=.4), (x, -.02, .0), (90, 0, 0), (1.03, .62, 4.2))
@f
def roe():
    for x in SX:
        for i in range(18):
            a = i*2.4; q = math.sqrt(i/18)*.17; ball(.062, mat('#ff5a12', .08, 1), (x+q*math.cos(a), q*math.sin(a)-.02, .08+.05*(1-q*5)), seg=12)
@f
def avocado():
    for x in SX:
        for k in range(3): ball(.2, mat('#b9dd55', .3, .6), (x, -.22+k*.2, .06), (1.15, .5, .22), (18, 0, 0)); ball(.2, mat('#4f8f2a', .4), (x, -.225+k*.2, .045), (1.24, .56, .2), (18, 0, 0))
@f
def miso():
    lathe([(0, 0), (.42, 0), (.45, .08), (.75, .3), (.9, .66), (.85, .66), (.7, .35), (0, .15)], mat('#1c1b22', .15, 1)); lathe([(.87, .6), (.92, .66), (.86, .69), (.82, .66), (.84, .6)], mat('#c8202c', .15, 1))
    cyl(.82, .03, mat('#d99a4a', .15, 1, color2='#f0c07a', scale=2), (0, 0, .55))
    for x, y in [(-.3, -.2), (.25, .2), (.05, -.4), (-.2, .35)]: box(.24, .24, .14, mat('#ffffff', .4, .4), (x, y, .59), (0, 0, x*200), .03)
    for i in range(16): x, y = disk(.6); torus(.055, .022, mat('#58b93a', .3), (x, y, .59), seg=10, tseg=6)
@f
def miso_raw():
    lathe([(0, 0), (.42, 0), (.45, .08), (.75, .3), (.9, .66), (.85, .66), (.7, .35), (0, .15)], mat('#1c1b22', .15, 1)); lathe([(.87, .6), (.92, .66), (.86, .69), (.82, .66), (.84, .6)], mat('#c8202c', .15, 1))
    for x, y in [(-.2, -.2), (.25, .15), (-.1, .25), (.2, -.2)]: box(.28, .28, .2, mat('#ffffff', .4, .4), (x, y, .35), (0, 0, x*200), .03)
# ---------- catering ----------
STEAK = [(-.62, -.25), (-.4, -.48), (0, -.5), (.4, -.42), (.68, -.12), (.66, .25), (.35, .45), (.0, .32), (-.35, .42), (-.62, .2)]
def _steak(c1, c2, fat, marks):
    slab(STEAK, .2, mat(c1, .35, .7, color2=c2, scale=4, bump=.4, bscale=8), bevel=.07, sub=2)
    tube([(.62, -.2, .13), (.72, .1, .13), (.55, .38, .13), (.2, .42, .13)], .07, mat(fat, .4, .6))
    if marks:
        for i in range(-2, 3): box(.055, .72-.08*abs(i), .03, mat('#24100a', .6), (i*.22, -.03, .185), (0, 0, 32), .01)
@f
def steak_raw(): _steak('#d3243c', '#ee5a64', '#fff0e8', 0)
@f
def steak(): _steak('#6b2f16', '#8b451f', '#e8b266', 1)
@f
def potatoes():
    for i, (x, y) in enumerate([(-.68, .42), (-.35, .68), (0, .55), (-.72, .08), (-.4, .32)]): ball(.2, mat('#f5b93a', .4, .5, color2='#c87a1d', scale=4), (x, y, .13), (1.2, .85, .75), (0, 0, i*50), wob=.2, seed=i)
    for i in range(18): ball(.025, mat('#2f8f2a', .5), (u(-.8, .1), u(.05, .7), .28), (1.6, .6, .5), (0, 0, u(0, 180)), seg=6)
@f
def asparagus():
    for i in range(5):
        x = .38+i*.11; tube([(x-.12, .02+i*.02, .1+.03*(i % 2)), (x, .4, .12+.03*(i % 2)), (x+.02, .74, .1+.03*(i % 2))], .052, mat('#56a82c', .35, .6)); ball(.075, mat('#3c7d2f', .4, bump=1), (x+.02, .78, .11+.03*(i % 2)), (.9, 1.7, .9), seg=14)
@f
def mushroom():
    lathe([(0, .1), (.3, .09), (.45, .02), (.4, 0), (0, 0)], mat('#7d3f16', .12, 1), wob=ruff(4, .07), loc=(.02, -.05, 0))
    for x, y, a in [(-.2, -.1, 20), (.12, .05, 80), (.2, -.24, 140)]: cyl(.15, .06, mat('#f0dcc0', .4, .4), (x, y, .13), bevel=.02); torus(.15, .022, mat('#a86b38', .4, .5), (x, y, .13), arc=250, rot=(0, 0, a)); box(.09, .16, .06, mat('#f0dcc0', .4, .4), (x+.13*math.cos(R(a-55)), y+.13*math.sin(R(a-55)), .13), (0, 0, a+35), .02)
def _cupcake(ready):
    lathe([(0, 0), (.42, 0), (.6, .5), (.55, .5), (0, .4)], mat('#ff7fae', .5), seg=96, wob=lambda a, r, z: (.025*math.sin(24*a)*min(1, r*3), 0))
    if ready:
        lathe([(0, .45), (.58, .47), (.62, .58), (.4, .68), (0, .7)], mat('#e0a04c', .5))
        for i in range(4): torus(.42-.12*i, .15-.015*i, mat('#fff4f8', .3, .5), (0, 0, .68+.16*i))
        ball(.12, mat('#fff4f8', .3, .5), (0, 0, 1.22)); ball(.13, mat('#e0162d', .1, 1), (0, 0, 1.35)); tube([(0, 0, 1.45), (.05, 0, 1.6), (.14, 0, 1.68)], .014, '#3d8f2c')
        cs = ['#4dc3ff', '#ffd23d', '#7be05a', '#ff5a8a']
        for i in range(26): a = u(0, 6.28); k = u(0, 1); tube([((.52-.36*k)*math.cos(a), (.52-.36*k)*math.sin(a), .75+.5*k), ((.52-.36*k)*math.cos(a+.1), (.52-.36*k)*math.sin(a+.1), .8+.5*k)], .018, mat(cs[i % 4], .3))
    else: ball(.54, mat('#ffeab5', .2, .8), (0, 0, .46), (1, 1, .22))
@f
def cupcake(): _cupcake(1)
@f
def cupcake_raw(): _cupcake(0)
# ---------- brunch ----------
def _pan(c, side, n):
    for i in range(n): lathe([(0, 0), (.78, 0), (.87, .05), (.88, .09), (.82, .15), (.74, .165), (0, .17)], mat(side, .5), loc=(u(-.03, .03), u(-.03, .03), i*.17)); cyl(.79, .012, mat(c, .45, .3, color2='#e39a3f', scale=2.2, bump=.1), (0, 0, .165+i*.17), bevel=.005)
@f
def pancake(): _pan('#c4711f', '#ffd98c', 3)
@f
def pancake_raw(): lathe([(0, 0), (.8, 0), (.86, .04), (.78, .08), (0, .09)], mat('#fff0bd', .2, .7, bump=.3, bscale=6), wob=ruff(4, .03))
@f
def butter(): 
    lathe([(0, .02), (.3, .02), (.38, .0), (0, 0)], mat('#ffe27a', .1, 1), wob=ruff(4, .05)); box(.36, .36, .16, mat('#ffe88a', .3, .6), (0, 0, .1), (0, 0, 25), .04)
@f
def syrup():
    m = mat('#a8480c', .06, 1); lathe([(0, .03), (.5, .03), (.6, .01), (0, 0)], m, wob=ruff(5, .1))
    for a in (200, 250, 290, 335): x, y = math.cos(R(a)), math.sin(R(a)); tube([(.5*x, .5*y, .01), (.82*x, .82*y, 0), (.93*x, .93*y, -.12), (.93*x, .93*y, u(-.3, -.42))], .06, m)
@f
def strawberries():
    for i, (x, y) in enumerate([(-.42, -.15), (-.2, -.42), (-.38, .25)]):
        lathe([(0, 0), (.08, .02), (.2, .18), (.22, .28), (.13, .36), (0, .37)], mat('#ea1d2c', .15, 1), loc=(x, y, .04), rot=(20, 15*i-10, i*40)); 
        for k in range(12): a = k*2.4; z = .08+.02*k; r = .1+.12*min(1, z/.2); ball(.014, mat('#ffe27a', .4), (x+r*math.cos(a), y+r*math.sin(a), z+.06), seg=6)
        for k in range(5): ball(.09, mat('#3fae33', .4), (x+.07*math.cos(k*1.26)-.02, y+.07*math.sin(k*1.26)+.12, .4), (1.4, .5, .2), (0, 0, k*72), seg=10)
@f
def blueberries():
    for i, (x, y, z) in enumerate([(.3, -.3, 0), (.5, -.1, 0), (.28, -.02, 0), (.48, .18, 0), (.22, .24, 0), (.38, .03, .15)]): ball(.13, mat('#3a4fb0', .4, .3, color2='#5a72d6', scale=5), (x, y, .12+z)); torus(.045, .015, mat('#27357c', .5), (x, y-.03, .245+z), (-15, 0, 0), seg=10, tseg=6)
@f
def cream():
    for i in range(4): torus(.24-.07*i, .11-.012*i, mat('#ffffff', .35, .4), (0, 0, .1+.12*i), scale=(1, 1, 1))
    ball(.09, mat('#ffffff', .35, .4), (0, 0, .52), (1, 1, 1.4))
def _croissant(c1, c2):
    n = 9
    for i in range(n):
        t = i/(n-1)*2-1; a = R(90+t*72); w = .34*(1-abs(t)**1.7*.72); ball(w, mat(c1, .3, .6, color2=c2, scale=4), (.68*math.cos(a), .68*math.sin(a)-.4, .22*(1-.4*abs(t))), (.62, 1.0, .95), (0, 0, 90+t*72+90))
@f
def croissant(): _croissant('#c86f1c', '#eda344')
@f
def croissant_raw(): _croissant('#ffe9b8', '#fff3d4')
@f
def juice(): glass('#ff9a1a', '#ffc04d', garnish=('#ff8a00', '#ffd08a'), straw='#ffffff')

@f
def bacon():
    for x, c in ((-.34, 0), (.34, 1)):
        for k, (dx, col) in enumerate(((-.2, '#a8321f'), (-.07, '#ffd9b0'), (.06, '#c8452a'), (.19, '#8f2a1a'))): tube([(x+dx, -1.05+t*.3, .1+.07*math.sin(t*1.8+c)) for t in range(8)], .085, mat(col, .35, .6))
@f
def onion():
    for x, y, r, z in ((-.36, -.28, .42, .05), (.38, -.2, .38, .07), (.02, .36, .44, .09)):
        for q, c in ((1, '#a8408f'), (.74, '#f4d8f0'), (.48, '#c87ab8')): torus(r*q, .055, mat(c, .2, .9), (x, y, z), scale=(1, 1, .8))
@f
def jalapeno():
    for i in range(9): x, y = disk(.62); cyl(.19, .08, mat('#4fae2f', .25, .8), (x, y, .08+.03*(i % 4)), (u(-15, 15), u(-15, 15), 0)); cyl(.13, .09, mat('#c8ea8a', .3, .6), (x, y, .085+.03*(i % 4))); [ball(.03, mat('#fff6d0', .4), (x+.06*math.cos(a), y+.06*math.sin(a), .14+.03*(i % 4)), seg=8) for a in (0, 2.1, 4.2)]
@f
def olives():
    for i in range(11): x, y = disk(.6); torus(.12, .075, mat('#2f2a3a' if i % 2 else '#6f8f2a', .2, .9), (x, y, .09+.03*(i % 3)), (u(-25, 25), u(-25, 25), 0))
@f
def carrots():
    for i, (x, y, a) in enumerate(((-.5, .5, 20), (-.3, .2, -10), (.05, .55, 35), (-.62, .12, 60), (-.1, .72, -30))): o = lathe([(0, 0), (.07, .03), (.17, .75), (.12, .85), (0, .87)], mat('#ff8a1f', .3, .6), loc=(x, y, .12), rot=(90, 0, a)); tube([(x+.8*math.sin(R(a)), y-.8*math.cos(R(a)), .14), (x+1.02*math.sin(R(a)), y-1.02*math.cos(R(a)), .24)], .05, mat('#4fae3f', .5))
@f
def banana():
    for i, (x, y) in enumerate(((.3, -.35), (.55, -.1), (.1, -.12), (.42, .16), (.12, .22), (-.1, -.38))): cyl(.21, .1, mat('#ffe9a0', .35, .5), (x, y, .07+.05*(i % 3)), (u(-8, 8), u(-8, 8), 0)); cyl(.07, .105, mat('#e8c868', .4), (x, y, .072+.05*(i % 3)))
if __name__ == '__main__':
    out = sys.argv[1]; names = sys.argv[2:] or list(F)
    for n in names:
        p = f'{out}/{n}.png'
        if len(sys.argv) == 2 and os.path.exists(p): continue
        reset(320, 320, 36); studio()
        tall = n in ('lemonade', 'limeade', 'icedtea', 'punch', 'juice', 'cupcake', 'fries', 'tea', 'cupcake_raw')
        cam(48 if not tall else 34, 2.6 if not tall else 2.1, (0, 0, 0 if not tall else .62))
        F[n](); render(p, (2.2, .9, .5))
