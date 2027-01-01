from lib import *
from food import u, glass, F as FOOD, ruff
P = {}
def f(fn): P[fn.__name__] = fn; return fn
STEEL = lambda: mat('#c3ccd6', .28, metal=.85)
DARK = lambda: mat('#3a4250', .4, .3)
def base(c='#dfe5ec'): box(2.5, 2.5, .22, mat(c, .3, .5), (0, 0, -.12), bevel=.1)
@f
def st_grill():
    base('#e4572e'); box(2.2, 2.2, .1, mat('#1e2026', .6), (0, 0, 0), bevel=.03)
    for i in range(60): ball(.13, mat('#ff5a14', .8, emit=2.2) if u(0, 1) < .45 else mat('#3a2320', .9), (u(-1, 1), u(-1, 1), .04), wob=.4, seed=i, seg=10)
    for i in range(-4, 5): cyl(.045, 2.2, mat('#59616e', .35, metal=.7), (i*.25, 0, .16), (90, 0, 0))
    for y in (-1.02, 1.02): cyl(.05, 2.2, mat('#59616e', .35, metal=.7), (0, y, .16), (0, 90, 0))
@f
def st_fryer():
    base('#c9d2dc'); box(2.2, 2.2, .1, mat('#6b7684', .3, metal=.7), (0, 0, 0), bevel=.03); box(2.0, 2.0, .06, mat('#f0a61e', .05, 1, color2='#ffc84a', scale=2, bump=.3, bscale=4), (0, 0, .08), bevel=.02)
    for i in range(24): ball(u(.04, .1), mat('#ffe08a', .05, 1), (u(-.85, .85), u(-.85, .85), .11), seg=12)
    m = mat('#8d98a6', .3, metal=.8)
    for i in range(-4, 5): cyl(.018, 1.9, m, (i*.22, 0, .13), (90, 0, 0), bevel=.004); cyl(.018, 1.9, m, (0, i*.22, .13), (0, 90, 0), bevel=.004)
@f
def st_pot():
    base('#3f4754'); torus(1.0, .05, mat('#ff6a1f', .6, emit=2), (0, 0, .02))
    lathe([(0, .02), (.9, .02), (1.0, .08), (1.04, .6), (1.1, .64), (1.04, .67), (.97, .6), (.95, .1)], STEEL()); cyl(.97, .03, mat('#9fdcf0', .05, 1, color2='#d3f3fb', scale=2.5, bump=.3, bscale=5), (0, 0, .5))
    for i in range(26): a, q = u(0, 6.28), math.sqrt(u(0, 1))*.85; ball(u(.03, .09), mat('#eefbff', .05, 1), (q*math.cos(a), q*math.sin(a), .52), seg=12)
    for s in (-1, 1): torus(.2, .05, DARK(), (s*1.08, 0, .5), (0, 0, 0))
@f
def st_pan():
    base('#3f4754'); torus(1.0, .05, mat('#ff6a1f', .6, emit=2), (0, 0, .02))
    lathe([(0, .06), (.85, .06), (1.08, .26), (1.12, .28), (1.08, .3), (.84, .12), (0, .1)], mat('#2b2f38', .3, .6)); cyl(.78, .01, mat('#4a4f5a', .15, .9), (0, 0, .11))
@f
def st_griddle():
    base('#e9eef3'); box(2.24, 2.24, .12, mat('#454c59', .25, .5, metal=.4), (0, 0, .02), bevel=.05); box(2.0, 2.0, .02, mat('#5b6472', .18, .8), (0, 0, .085), bevel=.01)
    for i in range(10): ball(.05, mat('#ffe27a', .1, 1), (u(-.9, .9), u(-.9, .9), .1), (1.5, 1, .2))
@f
def st_oven():
    base('#b4452f'); box(2.2, 2.2, .1, mat('#8e2d1d', .7), (0, 0, 0), bevel=.03)
    for i in range(3):
        for j in range(3): box(.7, .7, .05, mat('#f0b27a' if (i+j) % 2 else '#e59c60', .7, bump=.2), ((i-1)*.73, (j-1)*.73, .07), bevel=.02)
    for x in (-1.05, 1.05): cyl(.04, 2.1, mat('#ff7a1f', .5, emit=3), (x, 0, .12), (90, 0, 0))
@f
def tray():
    m = STEEL(); box(2.5, 1.9, .08, m, (0, 0, -.45), bevel=.03)
    for s in (-1, 1): box(2.5, .09, .55, m, (0, s*.95, -.2), bevel=.03); box(.09, 1.9, .55, m, (s*1.22, 0, -.2), bevel=.03)
    for s in (-1, 1): box(2.7, .16, .06, m, (0, s*1.0, .08), bevel=.03); box(.16, 2.1, .06, m, (s*1.28, 0, .08), bevel=.03)
@f
def slot(): 
    lathe([(0, 0), (1.0, 0), (1.05, .03), (1.0, .05), (0, .05)], mat('#ffffff', .4, .4, alpha=.35))
@f
def trash():
    lathe([(0, 0), (.62, 0), (.8, 1.5), (.74, 1.5), (.58, .1), (0, .1)], mat('#3f8f5a', .4, .4)); torus(.78, .07, mat('#2c6b42', .4, .4), (0, 0, 1.5)); cyl(.72, .02, mat('#16281c', .8), (0, 0, 1.3))
    for a in (200, 270, 340): box(.09, .05, 1.0, mat('#d8ffe4', .4), (.73*math.cos(R(a)), .73*math.sin(R(a)), .75), (0, 0, a+90), .02)
@f
def coin():
    g = mat('#ffc21f', .2, 1, metal=.35); cyl(.95, .26, g, (0, 0, .5), (72, 0, 14), bevel=.07)
    e = Vector((math.sin(R(14))*math.sin(R(72)), -math.cos(R(14))*math.sin(R(72)), math.cos(R(72))))
    torus(.72, .045, mat('#ffe37a', .2, 1), Vector((0, 0, .5))+e*.13, (72, 0, 14))
    text('C', 1.05, mat('#ffe88f', .2, 1), Vector((0, 0, .5))+e*.13, (72, 0, 14), ext=.05)
@f
def gem():
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.02, radius2=.95, depth=.95); add(bm, mat('#21c7ff', .05, 1, color2='#7be8ff', scale=1), (0, 0, .2), smooth=False)
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=.95, radius2=.55, depth=.35); add(bm, mat('#8df0ff', .05, 1), (0, 0, .85), smooth=False)
def _star(m, m2):
    pts = []
    for i in range(10): a = R(90+i*36); r = 1.0 if i % 2 == 0 else .52; pts.append((r*math.cos(a), r*math.sin(a)))
    slab(pts, .34, m, (0, -.1, .4), (76, 0, 0), bevel=.13)
@f
def star(): _star(mat('#ffc81f', .15, 1), None)
@f
def star_off(): _star(mat('#6d7a94', .4, .3), None)
@f
def cookie():
    lathe([(0, 0), (.8, 0), (.95, .1), (.85, .25), (0, .3)], mat('#d99a4a', .6, color2='#efb869', scale=4, bump=.3), rot=(28, 0, 0), wob=ruff(5, .03))
    for i in range(11): a, q = i*2.4, math.sqrt(i/11)*.72; x, y = q*math.cos(a), q*math.sin(a); ball(.12, mat('#4a2411', .3, .8), (x, y*.88-.12, .29+y*.47-.05*q), wob=.3, seed=i, seg=12)
@f
def bolt():
    slab([(.15, 1.05), (-.62, -.1), (-.08, -.1), (-.25, -1.05), (.62, .22), (.08, .22), (.5, 1.05)], .34, mat('#ffb51f', .15, 1), (0, -.1, .4), (76, 0, 0), bevel=.08)
@f
def x2():
    for x, z in ((-.35, .15), (.35, .15), (0, .75)): cyl(.52, .2, mat('#ffc21f', .2, 1, metal=.35), (x, 0, z), (74, 0, 0), bevel=.06)
    text('x2', .85, mat('#ff3f5f', .2, 1), (0, -.45, .35), (72, 0, 0), ext=.08)
@f
def heart():
    m = mat('#ff3f5f', .12, 1)
    pts = [(.062*16*math.sin(t)**3, .062*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in [i/48*6.283 for i in range(48)]]
    slab(pts, .36, m, (0, -.1, .45), (76, 0, 0), bevel=.14)
def machine(liq, body):
    m = mat(body, .3, .7); box(1.5, 1.2, .35, m, (0, .1, .18), bevel=.1); box(1.1, .6, 1.2, m, (0, .4, .75), bevel=.1); box(1.5, 1.2, .3, m, (0, .1, 1.4), bevel=.1)
    cyl(.5, .85, mat(liq, .08, 1), (0, .1, 1.95)); cyl(.55, 1.0, mat('#eaf6ff', .03, 1, alpha=.25), (0, .1, 2.02)); lathe([(0, .3), (.3, .26), (.6, .08), (.62, 0), (0, 0)], m, (0, .1, 2.5)); ball(.1, STEEL(), (0, .1, 2.85))
    cyl(.09, .3, STEEL(), (0, -.4, 1.2)); box(.1, .1, .35, mat('#ffffff', .3, .5), (0, -.55, 1.4), (20, 0, 0)); cyl(.42, .05, DARK(), (0, -.2, .37))
for i, (l, b) in enumerate([('#ffdf3a', '#e8453c'), ('#7fe04b', '#1fa39a'), ('#c8501c', '#2f9e5b'), ('#9fc94a', '#3b2b4f'), ('#ff3f7f', '#f2f4f8'), ('#6b3a1c', '#d6a93a')]):
    P[f'machine{i+1}'] = (lambda l=l, b=b: machine(l, b))
if __name__ == '__main__':
    out = sys.argv[1]; names = sys.argv[2:] or list(P)
    for n in names:
        p = f'{out}/{n}.png'
        if len(sys.argv) == 2 and os.path.exists(p): continue
        reset(320, 320, 40); studio()
        if n.startswith('machine'): cam(26, 3.6, (0, 0, 1.4))
        elif n in ('trash',): cam(40, 2.6, (0, 0, .75))
        elif n in ('coin', 'gem', 'star', 'star_off', 'bolt', 'x2', 'heart'): cam(18, 2.3, (0, 0, .5))
        else: cam(48, 3.0, (0, 0, 0))
        P[n](); render(p, (2.2, .9, .4))
