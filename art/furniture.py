"""Furniture and kitchen pieces for My Restaurant. Camera: 40 degrees, orthographic, 1 floor tile = 2 units."""
from lib import *
from food import ruff, u
I = {}
def f(w, h, z=0):
    def d(fn): I[fn.__name__] = (fn, w, h, z); return fn
    return d
WD = lambda: mat('#c8854a', .5, .3, color2='#b06f38', scale=3)
ST = lambda: mat('#c8d0da', .3, .2, metal=.6)
DK = lambda: mat('#3a4250', .4, .3)
def cloth(r, c, z=1.35): lathe([(0, z+.05), (r, z+.05), (r*1.03, z), (r*1.08, z-.45), (r*1.04, z-.45), (r*.96, z-.05)], mat(c, .7), wob=ruff(9, .05)); cyl(.14, z, WD(), (0, 0, z/2)); cyl(.5, .1, WD(), (0, 0, .05))
@f(3, 3, .7)
def t_table2(): cloth(.98, '#ffffff'); torus(.99, .03, mat('#e8453c', .6), (0, 0, 1.3)); lathe([(0, 0), (.1, 0), (.14, .22), (.09, .3)], mat('#4aa8f0', .2, .8), (0, 0, 1.4)); ball(.13, mat('#ff6f9f', .5), (0, 0, 1.82)); tube([(0, 0, 1.6), (0, 0, 1.8)], .025, '#3f9a3a')
@f(4.6, 3.4, .7)
def t_table4(): box(3.4, 1.7, .16, WD(), (0, 0, 1.35), bevel=.07); [box(.18, .18, 1.3, WD(), (x, y, .65)) for x in (-1.5, 1.5) for y in (-.65, .65)]; box(.7, 1.74, .03, mat('#3fa88f', .7), (0, 0, 1.45)); cyl(.12, .3, mat('#e8323c', .3, .6), (-.1, 0, 1.6)); cyl(.1, .24, '#ffffff', (.16, .05, 1.57))
@f(3.6, 4.8, 1.6)
def t_patio(): cyl(.95, .1, mat('#ffffff', .4, .4), (0, 0, 1.3)); cyl(.07, 3.2, '#ffffff', (0, 0, 1.6)); [slab([(0, 0), (1.5*math.cos(a), 1.5*math.sin(a)), (1.5*math.cos(a+.785), 1.5*math.sin(a+.785))], .02, mat('#ff6f5a' if k % 2 else '#fff6e6', .7), (0, 0, 2.9), (0, 0, 0), .005) for k, a in enumerate([i*.785 for i in range(8)])]; [ball(.1, '#ffffff', (1.5*math.cos(i*.785), 1.5*math.sin(i*.785), 2.88)) for i in range(8)]
@f(3.6, 3.4, .8)
def t_vip(): cloth(1.1, '#6a35a8'); torus(1.12, .04, mat('#ffc53d', .25, metal=.7), (0, 0, 1.3)); cyl(.05, .5, mat('#ffc53d', .25, metal=.7), (0, 0, 1.65)); [(cyl(.04, .3, '#fff8e8', (x, 0, 1.95)), ball(.06, mat('#ffcf5a', .5, emit=4), (x, 0, 2.15), (1, 1, 1.5))) for x in (-.2, 0, .2)]; tube([(-.2, 0, 1.8), (0, 0, 1.72), (.2, 0, 1.8)], .03, mat('#ffc53d', .25, metal=.7))
def chair(c): 
    box(1.0, .95, .16, mat(c, .6), (0, 0, .85), bevel=.07); [box(.13, .13, .8, WD(), (x, y, .4)) for x in (-.4, .4) for y in (-.38, .38)]; box(1.0, .14, .95, WD(), (0, .45, 1.35), bevel=.06)
@f(2, 2.4, .8)
def t_chair(): chair('#e8453c')
@f(2, 2.4, .8)
def t_chairv(): chair('#8a4fd0')
@f(2.6, 3, 1)
def k_stove():
    box(1.9, 1.7, 1.7, mat('#e8ecf0', .3, .6), (0, 0, .85), bevel=.08); box(1.94, 1.74, .12, DK(), (0, 0, 1.72)); box(1.4, .06, .8, DK(), (0, -.87, .75), bevel=.05); box(1.1, .04, .45, mat('#ffb04a', .4, emit=.8), (0, -.9, .78)); [ball(.08, mat('#e8323c', .3, .6), (x, -.9, 1.45)) for x in (-.6, -.2, .2, .6)]; [torus(.3, .05, mat('#ff7a2a', .5, emit=1.5), (x, .05, 1.8)) for x in (-.45, .45)]
@f(2.6, 2.8, .9)
def k_counter(): box(2.0, 1.5, 1.5, mat('#3fa88f', .5, .3), (0, 0, .75), bevel=.05); box(2.08, 1.6, .16, mat('#fff3e0', .25, .8), (0, 0, 1.58), bevel=.05); [box(.85, .05, .95, mat('#4fc0a5', .5, .3), (x, -.76, .75), bevel=.04) for x in (-.48, .48)]
@f(2.4, 4, 1.7)
def k_fridge(): box(1.7, 1.5, 3.2, mat('#8fd0f0', .25, .8), (0, 0, 1.6), bevel=.16); box(1.72, .05, .05, DK(), (0, -.76, 2.1)); [box(.1, .14, .6, ST(), (-.6, -.82, z), bevel=.04) for z in (1.6, 2.6)]
@f(2.6, 3, 1)
def k_sink(): box(2.0, 1.5, 1.5, mat('#3fa88f', .5, .3), (0, 0, .75), bevel=.05); box(2.08, 1.6, .16, ST(), (0, 0, 1.58)); box(1.3, .9, .05, mat('#6fc8e8', .1, 1), (0, -.1, 1.67)); tube([(0, .5, 1.6), (0, .5, 2.3), (0, .1, 2.35), (0, -.05, 2.1)], .08, ST()); [ball(.14, mat('#ffffff', .1, 1, alpha=.7), (-.3+.2*k, -.15+.1*(k % 2), 1.75)) for k in range(4)]
@f(2.8, 3.8, 1.3)
def k_register(): box(2.1, 1.4, 1.7, mat('#ffb02e', .5, .3), (0, 0, .85), bevel=.06); box(2.2, 1.5, .14, WD(), (0, 0, 1.76)); box(.9, .7, .4, DK(), (0, .05, 2.02), bevel=.08); box(.8, .1, .55, mat('#4a5a70', .4, .4), (0, .3, 2.45), (-14, 0, 0), .05); box(.64, .04, .38, mat('#8af0c0', .4, emit=.9), (0, .23, 2.46), (-14, 0, 0), .02)
@f(2.6, 3.2, 1.2)
def k_drinks(): box(1.7, 1.3, 1.5, mat('#3fa88f', .5, .3), (0, 0, .75), bevel=.05); [(cyl(.3, .9, mat(c, .1, 1), (x, 0, 2.0)), cyl(.33, .14, DK(), (x, 0, 2.5))) for x, c in ((-.5, '#ffb52e'), (.15, '#ff5a7a'), (.68, '#7be05a'))]
@f(2.2, 3.2, 1.2)
def d_lamp(): cyl(.45, .1, DK(), (0, 0, .05)); cyl(.06, 2.4, DK(), (0, 0, 1.2)); lathe([(.35, .8), (.75, 0), (.7, 0), (.3, .78)], mat('#ffd98a', .7, emit=1.3), (0, 0, 2.1))
@f(4.4, 3, 0)
def d_rug(): lathe([(0, .03), (1.0, .03), (1.0, 0), (0, 0)], mat('#e8604a', .9), scale=(1.95, 1.5, 1), seg=40); [torus(r, .05, mat(c, .9), (0, 0, .035), scale=(1.95, 1.5, .4)) for r, c in ((.86, '#ffe0a0'), (.58, '#ffffff'), (.3, '#ffc24a'))]
@f(2.6, 3.4, 1.2)
def d_jukebox(): box(1.5, 1.0, 2.0, mat('#c8323c', .3, .8), (0, 0, 1.0), bevel=.12); cyl(.75, 1.0, mat('#c8323c', .3, .8), (0, 0, 2.0), (90, 0, 0)); torus(.72, .09, mat('#ffe04a', .4, emit=1.6), (0, -.5, 2.0), (90, 0, 0), arc=180); [box(.09, .1, 1.4, mat('#4de0ff', .4, emit=1.6), (s*.68, -.5, 1.2)) for s in (-1, 1)]; cyl(.42, .05, mat('#2a2030', .3, .8), (0, -.52, 2.0), (90, 0, 0)); cyl(.14, .07, mat('#ffb02e', .4), (0, -.53, 2.0), (90, 0, 0)); box(1.0, .06, .5, mat('#ffe9b0', .5, emit=.5), (0, -.5, 1.0))
@f(3.4, 2.8, .9)
def d_aquarium():
    box(2.4, 1.0, .8, WD(), (0, 0, .4)); box(2.3, .9, 1.0, mat('#5ac8f0', .05, 1, color2='#8ae0ff', scale=1), (0, 0, 1.3)); box(2.4, 1.0, .1, DK(), (0, 0, 1.85))
    for x, z, c in ((-.7, 1.45, '#ff8a2e'), (.2, 1.2, '#ffd23d'), (.75, 1.55, '#ff5f8f')): ball(.17, mat(c, .3, .6), (x, -.47, z), (1.4, .4, .9)); ball(.12, mat(c, .3, .6), (x-.27, -.47, z), (.7, .3, 1.2))
@f(3.2, 3.4, 1.1)
def d_fountain(): lathe([(0, 0), (1.35, 0), (1.4, .5), (1.25, .5), (1.2, .2), (0, .2)], mat('#e8e0d8', .5, .3)); cyl(1.22, .05, mat('#5ac8f0', .05, 1), (0, 0, .4)); lathe([(.18, .2), (.14, 1.2), (.6, 1.4), (.62, 1.5), (0, 1.42)], mat('#e8e0d8', .5, .3)); [tube([(.05*math.cos(a), .05*math.sin(a), 1.5), (.3*math.cos(a), .3*math.sin(a), 2.1), (.6*math.cos(a), .6*math.sin(a), 1.5), (.75*math.cos(a), .75*math.sin(a), .5)], .05, mat('#c8f0ff', .05, 1)) for a in [k*.785 for k in range(8)]]
@f(2.4, 3.4, 1.3)
def d_statue(): box(1.3, 1.1, .7, mat('#8a5ae0', .4, .5), (0, 0, .35)); g = mat('#ffc53d', .25, .8, metal=.5); lathe([(0, .7), (.5, .7), (.55, .8), (.16, 1.1), (.14, 1.7), (.6, 2.0), (.72, 2.5), (.6, 2.5), (.5, 2.15), (0, 2.1)], g); ball(.3, g, (0, 0, 2.65))
@f(2.4, 2.4, .6)
def d_bush(): [ball(r, mat('#4fb53f', .7, color2='#7ed352', scale=2), (x, y, z), wob=.15, seed=x) for x, y, z, r in ((0, 0, .6, .7), (-.5, -.1, .45, .48), (.5, 0, .45, .5))]; [ball(.1, mat(c, .5), (x, -.62, z)) for x, z, c in ((-.3, .7, '#ff6f9f'), (.25, .85, '#ffd23d'), (.5, .45, '#ff6f9f'), (-.6, .4, '#ffffff'))]
@f(2.6, 1.6, .2)
def x_dishes(): [cyl(.42, .06, '#ffffff', (-.25, 0, .05+.08*k)) for k in range(3)]; cyl(.16, .35, mat('#bfe8ff', .1, 1), (.45, .1, .18)); ball(.13, mat('#a8623a', .6), (-.2, -.1, .3), (1.4, 1, .4)); tube([(.15, -.3, .05), (.75, -.35, .05)], .04, ST())
@f(2, 1.4, .1)
def x_mess(): lathe([(0, .03), (.5, .03), (.6, 0), (0, 0)], mat('#a8702f', .4, .6), wob=ruff(5, .12)); [ball(.08, mat('#8a5a2a', .5), (x, y, .05), (1, 1, .4)) for x, y in ((.75, .1), (-.72, -.2), (.3, .5))]
@f(6.2, 7.2, 2.5)
def ty_house():
    box(4.6, 3, 2.8, mat('#ffe3b8', .7), (0, 0, 1.4), bevel=.08); box(4.9, 3.3, .3, mat('#e8453c', .5, .4), (0, 0, 2.9), bevel=.1); box(3.2, .3, 1.1, mat('#5a2440', .5), (0, -1.3, 3.8), bevel=.15); text('MY PLACE', .62, mat('#ffd23d', .5, emit=1.2), (0, -1.5, 3.8)); [cyl(.06, 1, DK(), (x, -1.2, 3.2)) for x in (-1.2, 1.2)]
    box(.9, .12, 1.8, mat('#8a4a2a', .5), (0, -1.52, .9)); [(box(1.2, .1, 1.2, mat('#a8e0ff', .2, .8, emit=.2), (x, -1.52, 1.35)), box(1.35, .3, .12, '#ffffff', (x, -1.6, .7))) for x in (-1.45, 1.45)]
    n = 10; [(box(.47, .9, .06, mat('#e8453c' if k % 2 == 0 else '#fff6e6', .6), (-2.1+k*.467, -1.9, 2.2), (26, 0, 0), .01)) for k in range(n)]
    [ball(.3, mat('#4fb53f', .7), (x, -1.8, .3), wob=.2, seed=x) for x in (-2.2, 2.2)]
if __name__ == '__main__':
    out = sys.argv[1]
    for n, (fn, w, h, z) in I.items():
        if len(sys.argv) > 2 and n not in sys.argv[2:]: continue
        px = 72; reset(int(w*px), int(h*px), 32); studio(); S_ = max(w, h); cam(40 if n != 'ty_house' else 28, S_, (0, 0, z), azim=0 if n != 'ty_house' else 24); fn(); render(f'{out}/{n}.png', (2.2, .9, .5))
