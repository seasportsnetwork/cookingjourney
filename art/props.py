from lib import *
from food import u, glass, F as FOOD, ruff
P = {}
NEW = 'flame extinguisher wrench crate bulb gus gus_fly gus_hat flowers cat opensign palm trophy clipboard flask spatula'.split()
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
# ---- trouble, decor and menu props
@f
def flame():
    for s, c, z in ((1, '#ff5a1f', 0), (.7, '#ffa01f', -.08), (.42, '#ffe45a', -.16)):
        for x, h in ((-.5, 1.1), (0, 1.75), (.5, 1.25)): lathe([(0, 0), (.3*s, .08), (.42*s, .35*s), (.28*s, .75*h*s), (.1*s, h*s), (0, h*s*1.12)], mat(c, .5, emit=1.1), (x*s, z*3, 0))
@f
def extinguisher():
    lathe([(0, 0), (.42, 0), (.46, .08), (.46, 1.2), (.3, 1.45), (.14, 1.5), (0, 1.5)], mat('#e8323c', .25, .8)); box(.5, .18, .16, DARK(), (0, 0, 1.62)); tube([(.2, 0, 1.55), (.7, 0, 1.5), (.72, 0, .9), (.66, -.1, .6)], .07, DARK()); cyl(.47, .4, mat('#ffffff', .5), (0, 0, .7))
@f
def wrench():
    box(.3, .16, 1.5, STEEL(), (0, 0, .8), (0, 32, 0), .06); torus(.34, .13, STEEL(), (.5, 0, 1.55), (90, 0, 0), arc=285); torus(.3, .13, STEEL(), (-.5, 0, .1), (90, 0, 0))
@f
def crate():
    m = mat('#d99a55', .7, color2='#c8854a', scale=3); [box(1.7, 1.2, .3, m, (0, 0, .2+k*.38), bevel=.04) for k in range(3)]; [box(.16, 1.3, 1.2, mat('#a86a38', .7), (x, 0, .58), bevel=.03) for x in (-.75, .75)]
    for i, c in enumerate(('#5cc934', '#e8291f', '#ffb81c', '#5cc934', '#ff8a1f')): ball(.3, mat(c, .3, .6), (-.6+i*.3, -.1+(i % 2)*.3, 1.3))
@f
def bulb():
    ball(.62, mat('#ffe45a', .2, .8, emit=.5), (0, 0, 1.15)); cyl(.34, .5, STEEL(), (0, 0, .42), r2=.42); [torus(.36, .05, DARK(), (0, 0, z)) for z in (.3, .45, .6)]; ball(.14, DARK(), (0, 0, .15))
def _gus(fly):
    b = mat('#8f9bb0', .6); d = mat('#5f6a82', .6); ball(.72, b, (0, 0, .7), (1, 1.15, .9)); ball(.45, mat('#5fa890', .35, .6, color2='#8a6ab8', scale=2), (0, -.45, 1.25), (1, .9, 1.1)); ball(.43, b, (0, -.55, 1.68))
    for s in (-1, 1): ball(.15, mat('#ffffff', .2, .6), (s*.24, -.88, 1.78), (1, .5, 1.1)); ball(.075, mat('#1a1216', .1, 1), (s*.24, -.96, 1.77)); ball(.1, mat('#ffb0b8', .5), (s*.1, -.98, 1.62), (1, .8, .7))
    lathe([(0, .42), (.1, .1), (.13, 0), (0, 0)], mat('#ffb02e', .4, .5), (0, -.94, 1.55), rot=(100, 0, 0)); tube([(-.3, -.86, 1.98), (-.14, -.93, 1.92)], .035, '#3a3040'); tube([(.3, -.86, 1.98), (.14, -.93, 1.92)], .035, '#3a3040')
    for s in (-1, 1):
        if fly: [tag_(ball(.5-.07*k, d if k % 2 else b, (s*(.75+.34*k), .1, 1.05+.2*k), (1.1, .5, .28), (0, -s*28, 0)), 'w%d' % k) for k in range(4)]
        else: ball(.52, d, (s*.55, .12, .75), (.4, 1.2, .8))
        tube([(s*.2, -.1, .2), (s*.22, -.15, 0)], .05, '#ff8a6a'); [tube([(s*.22, -.15, .02), (s*.22+k*.12, -.38, .0)], .035, '#ff8a6a') for k in (-1, 0, 1)]
def tag_(o, k): o['lid'] = k; return o
@f
def gus(): _gus(0)
@f
def gus_fly(): _gus(1)
@f
def gus_hat():
    _gus(0); w = mat('#ffffff', .8); cyl(.34, .26, w, (0, -.5, 2.1)); [ball(.2, w, (.22*math.cos(a), -.5+.2*math.sin(a), 2.34)) for a in [k*1.047 for k in range(6)]]; ball(.24, w, (0, -.5, 2.42)); torus(.44, .09, mat('#ff5a3c', .6), (0, -.48, 1.34))
@f
def flowers():
    lathe([(0, 0), (.45, 0), (.62, .7), (.68, .72), (.66, .85), (0, .8)], mat('#e07a4a', .6)); [ball(.24, mat('#4fae3f', .6), (.4*math.cos(k), .35*math.sin(k), .95), wob=.2, seed=k) for k in range(7)]
    for i, c in enumerate(('#ff6f9f', '#ffd23d', '#ffffff', '#b07ae8', '#ff8a4a')): x, y, z = .42*math.cos(i*1.3), -.25+.25*math.sin(i*1.3), 1.25+.14*(i % 3); [ball(.12, mat(c, .5), (x+.13*math.cos(a), y-.05, z+.13*math.sin(a)), (1, .6, 1)) for a in [k*1.257 for k in range(5)]]; ball(.08, mat('#ffb81c', .4), (x, y-.14, z))
@f
def cat():
    w = mat('#fff8ec', .3, .7); r = mat('#e8323c', .3, .7); ball(.62, w, (0, 0, .6), (1, .85, 1)); ball(.55, w, (0, -.08, 1.45), (1.1, .9, .92))
    for s in (-1, 1): lathe([(0, .34), (.2, 0), (0, 0)], w, (s*.36, -.05, 1.85)); lathe([(0, .2), (.11, 0), (0, 0)], r, (s*.36, -.14, 1.87)); torus(.1, .03, mat('#2a1a18', .5), (s*.22, -.55, 1.48), (90, 0, 0), arc=180); ball(.17, w, (s*.3, -.45, .1)); [tube([(s*.35, -.5, 1.34+.07*k), (s*.62, -.42, 1.32+.11*k)], .015, '#2a1a18') for k in (0, 1)]
    ball(.05, mat('#ff8a9a', .4), (0, -.6, 1.38)); torus(.5, .07, r, (0, -.05, 1.02)); ball(.12, mat('#ffc53d', .2, metal=.7), (0, -.55, .95)); tube([(.5, -.1, .8), (.78, -.2, 1.2), (.74, -.25, 1.75)], .17, w); ball(.2, w, (.74, -.28, 1.85)); cyl(.3, .08, mat('#ffc53d', .2, 1, metal=.5), (-.2, -.6, .5), (80, 0, 0))
@f
def opensign():
    box(2.3, .16, 1.05, mat('#3a2440', .5), (0, 0, .9), bevel=.12); pts = [(1.02*math.copysign(1, math.cos(a))*abs(math.cos(a))**.35, -.12, .9+.4*math.copysign(1, math.sin(a))*abs(math.sin(a))**.35) for a in [k*6.283/40 for k in range(41)]]; tube(pts, .035, mat('#4de0ff', .5, emit=2.5)); text('OPEN', .62, mat('#ff6fa8', .5, emit=2.2), (0, -.12, .9), (90, 0, 0), ext=.03); [cyl(.02, .5, DARK(), (s*.8, 0, 1.65)) for s in (-1, 1)]
@f
def palm():
    lathe([(0, 0), (.42, 0), (.52, .6), (.5, .62), (0, .55)], mat('#3f8fd0', .4, .6)); cyl(.06, .7, mat('#8a5a34', .7), (0, 0, .85))
    for k in range(9): a = k*.698; [ball(.2*(1-.5*t), mat('#4fb84a', .5, color2='#7ed866', scale=2), (math.cos(a)*.95*t, math.sin(a)*.6*t, 1.25+.55*math.sin(t*2.7)-.35*t*t), (1.6, .7, .3), (0, 30*t, math.degrees(a)), seg=12) for t in (0, .2, .4, .6, .8, 1)]
@f
def trophy():
    g = mat('#ffc53d', .2, 1, metal=.5); lathe([(0, .45), (.1, .45), (.12, .75), (.5, 1.0), (.62, 1.65), (.55, 1.65), (.42, 1.1), (0, 1.0)], g); box(.9, .7, .4, mat('#6a3a24', .5), (0, 0, .2)); [torus(.25, .06, g, (s*.68, 0, 1.35), (90, 0, 0)) for s in (-1, 1)]
@f
def clipboard():
    box(1.4, .14, 1.9, mat('#c8854a', .6), (0, 0, .95), bevel=.08); box(1.16, .06, 1.5, '#ffffff', (0, -.1, .88), bevel=.02); box(.55, .16, .24, STEEL(), (0, -.1, 1.82)); [(box(.6, .03, .07, mat('#8a94a4', .6), (.15, -.15, 1.35-k*.38), bevel=.01), tube([(-.42, -.16, 1.36-k*.38), (-.35, -.16, 1.28-k*.38), (-.2, -.16, 1.45-k*.38)], .04, '#3fbf4a')) for k in range(3)]
@f
def flask():
    lathe([(0, 0), (.7, 0), (.75, .1), (.2, 1.1), (.2, 1.5), (.27, 1.55), (.2, 1.55)], mat('#e8f8ff', .05, 1, alpha=.35)); lathe([(0, .05), (.66, .05), (.68, .12), (.42, .62), (0, .62)], mat('#b06af0', .1, 1)); [ball(r, mat('#d8a8ff', .1, 1), (x, -.3, z)) for x, z, r in ((-.2, .75, .09), (.15, .9, .07), (0, 1.7, .11), (.22, 1.95, .08))]
@f
def spatula():
    box(.16, .12, 1.5, mat('#3a4250', .5), (.45, 0, 1.45), (0, 32, 0), .05); box(.75, .08, .85, STEEL(), (-.3, -.02, .42), (0, 32, 0), .05); [box(.07, .1, .5, DARK(), (-.3+dx, -.03, .42+dx*-.6), (0, 32, 0), .01) for dx in (-.18, 0, .18)]
if __name__ == '__main__':
    out = sys.argv[1]; names = sys.argv[2:] or list(P)
    for n in names:
        p = f'{out}/{n}.png'
        if len(sys.argv) == 2 and os.path.exists(p): continue
        reset(320, 320, 40); studio()
        if n.startswith('machine'): cam(26, 3.6, (0, 0, 1.4))
        elif n in ('trash',): cam(40, 2.6, (0, 0, .75))
        elif n in ('coin', 'gem', 'star', 'star_off', 'bolt', 'x2', 'heart'): cam(18, 2.3, (0, 0, .5))
        elif n in NEW: cam(16, 3.1 if n != 'gus_fly' else 4.3, (0, 0, 1.0))
        else: cam(48, 3.0, (0, 0, 0))
        P[n](); render(p, (2.2, .9, .4))
