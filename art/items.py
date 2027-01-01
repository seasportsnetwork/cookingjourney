"""Single pieces that ride the conveyor in Belt Rush."""
from food import *
from food import F as FOOD
I = {}
def f(fn): I[fn.__name__] = fn; return fn
def ricebed(s=1.0):
    m = mat('#ffffff', .5, .3); ball(.5, m, (0, 0, .3), (.95, 1.55, .62))
    for i in range(150): a, b = u(0, 6.28), math.asin(u(-.3, 1)); ball(.075, m, (.47*math.cos(b)*math.cos(a), .76*math.cos(b)*math.sin(a), .3+.31*math.sin(b)), (1.6, .8, .8), (u(0, 180), 0, u(0, 180)), seg=8)['noline'] = 1
def topping(c, c2, lines=True, th=.16, w=.5):
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=10, y_segments=20, size=1)
    for v in bm.verts: y = v.co.y; x = v.co.x; v.co = Vector((x*w, y*.92, .62-.2*y*y-.13*x*x))
    o = add(bm, mat(c, .25, .7, sss=.1)); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = th; s.offset = 1; b = o.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 3
    if lines:
        for k in range(-3, 4): y = k*.23; tube([(t*w*.97, y-.1*abs(t), .665+th-.23*(y-.1*abs(t))**2-.13*t*t) for t in (-1, -.5, 0, .5, 1)], .028, mat(c2, .4, .4))
@f
def nig_salmon(): ricebed(); topping('#ff7d3a', '#ffcfa6')
@f
def nig_tuna(): ricebed(); topping('#e0283f', '#ff8a92')
@f
def nig_tamago(): ricebed(); topping('#ffd23a', '#fff', False, .26, .48); torus(.54, .05, mat('#1f3a2a', .6), (0, 0, .42), (90, 0, 0), (1.02, 1.18, 3.0))
@f
def nig_ebi():
    ricebed(); topping('#fff1e6', '#ff8a5a', False, .2, .44)
    for k in range(5): y = -.62+k*.3; tube([(t*.47, y+.06*abs(t), .84-.23*y*y-.13*t*t) for t in (-1, -.5, 0, .5, 1)], .075, mat('#ff7a45', .3, .6))
    for s in (-1, 1): ball(.22, mat('#f4511e', .3, .7), (s*.16, 1.08, .5), (.6, 1.3, .35), (0, 0, -s*24))
@f
def nig_octo():
    ricebed(); topping('#f7c9c4', '#c8405a', False, .14, .46); tube([(-.43, -.88, .5), (-.45, -.3, .7), (-.45, .3, .7), (-.43, .88, .5)], .09, mat('#c93f5c', .3, .6))
    for k in range(5): torus(.1, .04, mat('#fff0ec', .4), (.12, -.64+k*.32, .79-.2*(-.64+k*.32)**2), seg=14, tseg=6)
@f
def onigiri():
    pts = [(0, 1.0), (.3, .85), (.95, -.35), (.85, -.68), (-.85, -.68), (-.95, -.35), (-.3, .85)]; m = mat('#ffffff', .6, .2); slab(pts, .7, m, (0, .35, .68), (90, 0, 0), .2, 2)
    for i in range(70):
        x, z = u(-.75, .75), u(-.55, .8)
        if abs(x) < .78-.55*(z+.4): ball(.07, m, (x, -.35, .68+z), (1.5, .6, .8), (0, u(0, 180), 0), seg=8)['noline'] = 1
    box(.72, .84, .72, mat('#1f3a2a', .6, bump=.3), (0, 0, .32), bevel=.05)
@f
def gunkan():
    lathe([(.0, .02), (.62, .02), (.66, .1), (.66, .72), (.6, .74), (0, .6)], mat('#1f3a2a', .55, bump=.3), scale=(.95, 1.3, 1)); 
    for i in range(46): a = i*2.4; q = math.sqrt(i/46)*.52; ball(.135, mat('#ff5a1f', .12, 1), (q*math.cos(a)*.95, q*math.sin(a)*1.3, .78+.16*(1-q*q*3)), seg=14)
    tag = ball(.3, mat('#6cc24a', .4), (.35, .75, .8), (1, .5, .9), (20, 0, 30))
@f
def maki():
    cyl(.8, .9, mat('#1f3a2a', .55, bump=.3), (0, 0, .45), bevel=.06); cyl(.7, .06, mat('#ffffff', .5), (0, 0, .91)); [ball(.07, mat('#ffffff', .5), (q*math.cos(a), q*math.sin(a), .94), (1.5, .8, .7), (0, 0, a*99), seg=8).__setitem__('noline', 1) for a, q in [(i*2.4, .36+.3*math.sqrt(i/60)) for i in range(60)]]
    cyl(.34, .08, mat('#8ed060', .35, .5), (-.1, .05, .95)); ball(.2, mat('#ff7d3a', .3, .6), (.2, -.14, .98), (1, 1, .4)); ball(.15, mat('#ffd23a', .3, .6), (-.05, -.26, .98), (1, 1, .4))
@f
def donut():
    torus(.62, .36, mat('#e0a050', .6), (0, 0, .36)); lathe([(.3, .6), (.36, .72), (.62, .79), (.9, .7), (1.02, .5), (.98, .44), (.62, .5)], mat('#ff8fc0', .2, .9), wob=lambda a, r, z: (0, .05*math.sin(7*a)*(r > .9)))
    cs = ['#ffffff', '#ffd23d', '#5ac8ff', '#8ae05a']
    for i in range(34): a, q = u(0, 6.28), u(.42, .84); cyl(.035, .2, mat(cs[i % 4], .4), (q*math.cos(a), q*math.sin(a), .8-.9*(q-.62)**2), (90, 0, u(0, 180)), bevel=.02, seg=10)
@f
def macaron():
    m = mat('#7fd0c0', .5)
    for z, k in ((.22, -1), (.82, 1)): ball(.85, m, (0, 0, z+.0), (1, 1, .42)); torus(.76, .09, mat('#a8e6d8', .8, bump=1, bscale=20), (0, 0, z-k*.12))
    cyl(.76, .2, mat('#fff3d8', .5), (0, 0, .52), bevel=.06)
@f
def cakeslice():
    P0 = [(0, 1.0), (-.72, -.85), (.72, -.85)]
    for z, h, c in ((0, .34, '#f7c47a'), (.34, .14, '#ffffff'), (.48, .34, '#f7c47a'), (.82, .16, '#ff9fc0')): slab(P0 if h > .15 and c != '#ff9fc0' else [(x*1.03, y*1.03) for x, y in P0], h, mat(c, .5, .2), (0, 0, z), bevel=.035)
    [torus(.2-.06*i, .08, mat('#ffffff', .4), (0, -.5, 1.02+.1*i)) for i in range(3)]; ball(.2, mat('#e8203a', .15, 1), (0, -.5, 1.36))
@f
def icecream():
    lathe([(0, -.1), (.08, 0), (.52, 1.0), (.48, 1.0), (0, .6)], mat('#e0a050', .7, bump=1, bscale=10)); ball(.56, mat('#fff0c8', .4, .3), (0, 0, 1.25), wob=.06); ball(.46, mat('#ff9fc0', .4, .3), (0, 0, 1.85), wob=.06, seed=3); ball(.14, mat('#e8203a', .1, 1), (.05, -.1, 2.33))
    [cyl(.028, .16, mat(c, .4), (.44*math.cos(a), .44*math.sin(a), 1.95+.1*math.sin(a*3)), (60, 0, a*57), seg=8) for a, c in zip([i*.6+3.4 for i in range(5)], ['#5ac8ff', '#ffd23d', '#8ae05a', '#ffffff', '#5ac8ff'])]
@f
def strawb():
    lathe([(0, 0), (.15, .03), (.55, .55), (.72, 1.0), (.6, 1.32), (.3, 1.4), (0, 1.38)], mat('#f0283c', .2, .9)); [ball(.04, mat('#ffe07a', .5), ((.16+.5*z/1.1)*math.cos(a)*1.04, (.16+.5*z/1.1)*math.sin(a)*1.04, z+.05), (1, 1, 1.5), seg=8) for a, z in [(i*2.4, .15+i*.022) for i in range(44)]]; [ball(.3, mat('#4fb83f', .5), (.28*math.cos(a), .28*math.sin(a), 1.42), (1.3, .45, .18), (0, 12, math.degrees(a))) for a in [k*1.047 for k in range(6)]]; cyl(.05, .3, mat('#4fb83f', .5), (0, 0, 1.55))
@f
def miniburger():
    z = 0
    for fn, dz in ((bun_bottom, .25), (patty, .23), (cheese, .1), (lettuce, .1), (bun_top, 0)):
        a = set(bpy.context.scene.objects); fn()
        for o in set(bpy.context.scene.objects)-a: o.location.z += z
        z += dz
@f
def taco():
    o = lathe([(0, 0), (.5, .0), (1.0, .0), (1.0, .07), (0, .07)], mat('#f7c65a', .5, color2='#e09a30', scale=5), seg=48, sub=0); import mathutils
    for v in o.data.vertices: x, y, z = v.co; t = abs(y)*1.0; v.co = (x, math.copysign(.16+.34*t, y)+(z*.4 if y > 0 else -z*.4), .95*t+.06)
    for i in range(60): x = u(-.8, .8); ball(.13, mat(['#7a3a1a', '#5cc934', '#e8291f', '#ffc62e'][i % 4], .4, .4), (x, u(-.22, .22), (.35 if i % 4 == 0 else .72)*(1-.35*x*x)+u(0, .16)), wob=.35, seed=i, seg=12)
@f
def hotdog():
    for s in (-1, 1): ball(.42, mat('#e8a24a', .5, .2), (s*.3, 0, .36), (.85, 2.5, .85))
    tube([(0, -1.12, .55), (0, -.5, .62), (0, .5, .62), (0, 1.12, .55)], .24, mat('#c8452a', .3, .7)); tube([((-1)**k*.13, -.9+k*.2, .87) for k in range(10)], .055, mat('#ffd21f', .3, .7))
@f
def pizza():
    slab([(0, -1.15), (.72, .62), (-.72, .62)], .12, mat('#f0c070', .6), (0, 0, .05), bevel=.05); slab([(0, -1.02), (.62, .56), (-.62, .56)], .1, mat('#ffcf4a', .35, .5), (0, 0, .14), bevel=.05); tube([(-.74, .62, .18), (0, .78, .2), (.74, .62, .18)], .19, mat('#d98a3a', .6))
    for x, y in ((0, -.5), (-.26, .12), (.28, .22)): cyl(.19, .06, mat('#d8321f', .3, .6), (x, y, .27)); 
    for x, y in ((.1, -.12), (-.05, .42), (.3, -.1)): ball(.09, mat('#4fae3f', .4), (x, y, .27), (1.5, .8, .35), (0, 0, x*300))
@f
def pretzel():
    m = mat('#b8682a', .4, .5, color2='#d98a3a', scale=3); tube([(-.25, -.75, .2), (.15, -.2, .25), (.75, .35, .2), (.55, .95, .2), (0, .55, .22), (-.55, .95, .2), (-.75, .35, .2), (-.15, -.2, .36), (.25, -.75, .2)], .17, m); tube([(-.72, .3, .2), (-.75, -.45, .2), (0, -.95, .2), (.75, -.45, .2), (.72, .3, .2)], .17, m)
    for i in range(16): a = i*.393; ball(.04, mat('#ffffff', .3), (.72*math.cos(a), .1+.72*math.sin(a), .38), seg=6)
@f
def skewer():
    cyl(.045, 2.7, mat('#e8c890', .6), (0, -.1, .4), (90, 0, 0))
    for y, c, t in ((-.85, '#a8562a', 0), (-.42, '#5cb83a', 1), (0, '#a8562a', 0), (.42, '#f0452f', 1), (.85, '#a8562a', 0)): box(.62, .36 if t == 0 else .2, .58, mat(c, .4, .5, color2='#7a3a1a' if t == 0 else None, scale=4), (0, y, .4), (0, 0, 0), .12)
if __name__ == '__main__':
    out = sys.argv[1]; names = sys.argv[2:] or list(I)
    for n in names:
        p = f'{out}/{n}.png'
        if len(sys.argv) == 2 and os.path.exists(p): continue
        reset(288, 288, 32); studio(); cam(40 if n not in ('icecream', 'onigiri', 'strawb', 'cakeslice') else 22, 2.9 if n != 'icecream' else 3.3, (0, 0, .4 if n not in ('icecream', 'strawb') else 1.15 if n == 'icecream' else .7), azim=0 if n in ('onigiri', 'icecream', 'strawb', 'pizza', 'pretzel') else 35 if n != 'taco' else 20); I[n](); render(p, (2.6, 1.1, .6))
