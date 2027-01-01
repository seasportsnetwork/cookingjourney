from lib import *
from food import u, ruff
import json
class _S:
    def __getattr__(s, k): return getattr(bpy.context.scene, k)
S = _S()
W, H = 1950, 900
def tree(x, y, s=1, c='#4fb53f', z=0):
    cyl(.12*s, 1*s, '#8a5a34' and mat('#8a5a34', .8), (x, y, z+.5*s)); 
    for dx, dy, dz, r in [(0, 0, 1.5, .62), (.4, .1, 1.25, .45), (-.4, -.05, 1.3, .45), (.05, -.3, 1.2, .42)]: ball(r*s, mat(c, .7, color2='#7ed352', scale=2), (x+dx*s, y+dy*s, z+dz*s), wob=.15, seed=x+dx)
def cloud(x, y, z, s=1):
    for dx, dz, r in [(0, 0, .8), (.8, -.1, .6), (-.8, -.1, .6), (.35, .35, .6), (-1.3, -.2, .4), (1.35, -.2, .4)]: ball(r*s, mat('#ffffff', .9, emit=.35), (x+dx*s, y, z+dz*s), (1, .6, .8))
def awning(w, x, y, z, c1, c2='#fff8ec', d=.9, n=8, rot=0):
    sw = w/n
    for i in range(n):
        m = mat(c1 if i % 2 == 0 else c2, .6); X = x-w/2+sw*(i+.5); box(sw, d, .06, m, (X, y-d*.42, z), (26, 0, 0), .01); cyl(sw/2, .05, m, (X, y-d*.87, z-.24), (90, 0, 0), bevel=.01, seg=24)
def house(x, y, w, h, c, roof, awn=None, z=0, d=2):
    m = mat(c, .7); box(w, d, h, m, (x, y, z+h/2), bevel=.06); box(w+.25, d+.25, .22, mat(roof, .6), (x, y, z+h+.1), bevel=.08)
    fy = y-d/2; rows = int((h-1.6)//1.15)
    for r in range(rows):
        for k in range(max(1, int(w//.95))):
            n = max(1, int(w//.95)); X = x+(k-(n-1)/2)*(w/n); Z = z+2.35+r*1.15
            box(.62, .1, .8, '#ffffff', (X, fy, Z), bevel=.03); box(.48, .12, .66, mat('#8fd6f5', .1, 1), (X, fy-.01, Z), bevel=.02); box(.72, .22, .08, '#ffffff', (X, fy-.06, Z-.42), bevel=.02)
            if (r+k) % 2: box(.6, .2, .14, mat('#a8623a', .7), (X, fy-.14, Z-.32), bevel=.03); [ball(.1, mat(['#ff5f8f', '#ffd23d', '#ff8b2e'][j % 3], .5), (X-.22+j*.15, fy-.16, Z-.2), seg=10) for j in range(4)]
    box(w*.75, .1, 1.1, mat('#8fd6f5', .1, 1), (x-.1*w*0, fy-.02, z+.85), bevel=.03); box(.6, .14, 1.35, mat(roof, .5), (x+w*.25, fy-.03, z+.68), bevel=.03); ball(.05, mat('#ffd23d', .2, metal=1), (x+w*.25-.2, fy-.14, z+.68))
    if awn: awning(w*.95, x, fy+.1, z+1.72, awn, n=max(4, int(w*2.2)))
def bulbs(x0, x1, y, z, sag=.6, n=14, c='#ffd98a'):
    tube([(x0+(x1-x0)*t/8, y, z-sag*4*(t/8)*(1-t/8)) for t in range(9)], .015, mat('#333333', .6))
    for i in range(n): t = (i+.5)/n; ball(.08, mat(c, .4, emit=4), (x0+(x1-x0)*t, y, z-sag*4*t*(1-t)-.1), seg=12)
def lamp(x, y, z, L, c, r=.45): cyl(.015, L, mat('#2a2a30', .5), (x, y, z+L/2)); lathe([(0, .42), (.1, .42), (.16, .3), (r, 0), (r-.03, 0), (.12, .27), (0, .36)], mat(c, .3, .6), (x, y, z-.3)); ball(.13, mat('#ffe0a0', .4, emit=6), (x, y, z-.24)); 
def bottle(x, y, z, c, s=1): lathe([(0, 0), (.13, 0), (.14, .05), (.14, .42), (.05, .58), (.05, .78), (0, .78)], mat(c, .1, 1), (x, y, z), scale=s)
def room(wall, floor, trim, h=6, w=20, y=5): box(w, .2, h, wall, (0, y, h/2), bevel=.01); box(w, 14, .1, floor, (0, y-7, -.05), bevel=.01); box(w, .3, .4, trim, (0, y-.1, .2), bevel=.04)
def table(x, y, cloth, z=0): cyl(.75, .08, mat(cloth, .6), (x, y, z+1.0)); lathe([(.75, 1.02), (.8, .7), (.86, .5), (.84, .5), (.74, .98)], mat(cloth, .7), (x, y, z), wob=ruff(10, .05)); cyl(.1, 1, mat('#5a4030', .6), (x, y, z+.5)); bottle(x, y, z+1.04, '#2f7a3f', .5); [box(.5, .5, .62, mat('#a8623a', .6), (x+s*1.15, y, z+.31)) or box(.1, .5, .9, mat('#a8623a', .6), (x+s*1.38, y, z+1.0)) for s in (-1, 1)]
def bgcam(): pcam((0, -11, 2.6), (0, 5, 1.95), 34)
def bg1():
    box(60, 40, .1, mat('#e8d6b8', .9), (0, 10, -.06)); box(60, 3.2, .12, mat('#7f8896', .9), (0, .6, -.03)); 
    cs = [('#ff9f7a', '#c8452e', '#e8453c'), ('#ffd97a', '#d98a1f', '#2fa8a0'), ('#8fd8c8', '#2f8f80', '#ff7f3f'), ('#ffb3c4', '#c84f78', '#4f8fe8'), ('#a8c8ff', '#4a6fc0', '#ffb51f'), ('#ffe9c0', '#b8763a', '#4fb04a')]
    x = -10.2
    for i, (c, r, a) in enumerate(cs): w = [3.3, 2.9, 3.6, 3.2, 3.4, 3.2][i]; house(x+w/2, 6, w, [5.0, 3.9, 5.2, 4.2, 5.4, 4.4][i], c, r, a); x += w+.12
    for X in (-7.2, -2.3, 3.0, 7.4): tree(X, 3.2, 1.05)
    for X in (-4.8, .4, 5.4): cyl(.06, 3.1, mat('#2c3440', .4), (X, 2.9, 1.55)); ball(.24, mat('#fff0c0', .3, emit=1.6), (X, 2.9, 3.2)); cyl(.2, .06, mat('#2c3440', .4), (X, 2.9, 3.0))
    for X, Z, s in [(-7, 8.4, .9), (1.2, 8.9, 1.1), (8, 8.2, .8)]: cloud(X, 16, Z, s)
def bg2():
    box(80, 60, .1, mat('#ffe2a6', .9, color2='#f7d08a', scale=.6), (0, -20, -.05)); box(90, 60, .1, mat('#1fb9d8', .12, .8, color2='#37d3dd', scale=.25, bump=.3, bscale=1.2), (0, 38, -.1)); box(90, .5, .06, mat('#ffffff', .8), (0, 8.1, -.02)); ball(2.2, mat('#fff1b0', .5, emit=2.2), (4, 60, 6))
    def palm(x, y, s, lean):
        tube([(x, y, 0), (x+lean*.3, y, 1.4*s), (x+lean, y, 2.9*s)], .15*s, mat('#a8743f', .8, bump=.8, bscale=6))
        for k in range(9):
            a = k*.698; cx, sx = math.cos(a), math.sin(a); L = 1.9*s
            for j in range(7): t = j/6; ball(.3*s*(1-.55*t), mat('#38ab4a', .5, color2='#6fd158', scale=2), (x+lean+cx*L*t, y+sx*L*t*.7, 2.95*s+.5*s*math.sin(t*2.6)-.9*s*t*t), (1.9, .75, .2), (0, 40*t, math.degrees(a)), seg=12)
        for k in range(3): ball(.17*s, mat('#6b4020', .6), (x+lean+.2*math.cos(k*2), y-.2, 2.75*s), seg=12)
    palm(-7.6, 4, 1.25, .9); palm(7.9, 4.4, 1.3, -1.0); palm(3.4, 6.6, .95, .5); palm(-3.2, 7, .85, -.4)
    for X, Y, c in [(-5, 5, '#ff5f6f'), (.4, 5.6, '#ffb51f'), (5.5, 5.2, '#3f8fe8')]:
        cyl(.05, 2.3, '#ffffff', (X, Y, 1.1)); lathe([(0, .55), (.6, .42), (1.25, 0), (1.2, 0), (0, .45)], mat(c, .6), (X, Y, 2.0), seg=8, sub=0); box(1.5, .6, .14, mat('#ffffff', .6), (X+1.2, Y, .35), (0, -8, 0))
    for X, c in [(-1.6, '#ff8b2e'), (-1.05, '#2fc0b0'), (-.5, '#ff5f8f')]: ball(.3, mat(c, .3, .7), (X, 5, 1.25), (.75, .22, 4.2), (6, 0, 0))
    for X, Z, s in [(-8, 9, 1), (-1, 10, 1.1), (9, 9.3, .9)]: cloud(X, 30, Z, s)
    bulbs(-9, 0, 1.6, 4.7, .5, 13); bulbs(0, 9, 1.6, 4.7, .5, 13)
def bg3():
    room(mat('#f0bf8f', .9, color2='#e8ab78', scale=.8, bump=.3), mat('#c8744a', .5, .2), mat('#8a4a2a', .6))
    random.seed(3)
    for i in range(70): X, Z = u(-9.5, 9.5), u(.5, 5.5); box(.55, .08, .22, mat(['#c8693f', '#d98052', '#b85a34'][i % 3], .8), (X, 4.88, Z), bevel=.03)
    for X in (-5.6, 0, 5.6):
        box(2.5, .2, 2.5, '#7a4a2a' and mat('#7a4a2a', .6), (X, 4.85, 2.2), bevel=.05); cyl(1.25, .2, mat('#7a4a2a', .6), (X, 4.85, 3.45), (90, 0, 0)); box(2.2, .22, 2.4, mat('#a8e0ff', .4, emit=.75), (X, 4.83, 2.2), bevel=.01); cyl(1.1, .22, mat('#a8e0ff', .4, emit=.75), (X, 4.83, 3.4), (90, 0, 0), bevel=.01)
        ball(.9, mat('#6fbf4a', .8), (X-.5, 4.78, 1.1), (1.2, .06, .9)); ball(.8, mat('#4f9f3f', .8), (X+.6, 4.76, 1.0), (1.1, .06, .8)); [ball(.16, mat('#2f7a3a', .8), (X+.3+k*.22, 4.72, 1.75-.05*k), (.7, .2, 2.4)) for k in range(3)]
        box(.08, .28, 3.4, mat('#7a4a2a', .6), (X, 4.8, 2.7)); box(2.2, .28, .08, mat('#7a4a2a', .6), (X, 4.8, 2.9)); box(2.7, .4, .14, mat('#a8623a', .6), (X, 4.7, .95)); [ball(.16, mat('#3f9f3a', .7), (X-1+k*.4, 4.55, 1.12), wob=.3, seed=k) for k in range(6)]; [ball(.08, mat('#e8291f', .4), (X-1+k*.4, 4.42, 1.2), seg=10) for k in range(6)]
    for X in (-2.8, 2.8):
        for Z in (1.9, 3.1): box(1.6, .4, .1, mat('#8a5230', .6), (X, 4.65, Z)); [bottle(X-.6+k*.3, 4.6, Z+.05, ['#2f7a3f', '#d99a1f', '#8a1f2f', '#c8d060', '#2f7a3f'][k]) for k in range(5)]
    for X in (-7, -2.4, 2.4, 7): table(X, 2.8, '#e8453c' if X in (-7, 2.4) else '#fff3e0'); lamp(X, 2.6, 4.0, 3, '#2f9e5b')
    for k in range(26): ball(.18, mat('#4fae3f', .7), (-9.5+k*.76, 4.4, 5.2+.18*math.sin(k)), wob=.3, seed=k, seg=12)
    area((0, -1, 7), 900, 6, '#ffd9a0', (0, 4, 1))
def bg4():
    room(mat('#5a3622', .6), mat('#8a5a38', .4, .3), mat('#2f1c14', .5))
    for i in range(70): box(.12, .12, 6, mat('#8f5a34' if i % 2 else '#7a4a2a', .6), (-9.6+i*.28, 4.85, 3), bevel=.02)
    for X in (-5.8, 5.8):
        box(3.4, .16, 3.3, mat('#2a1a14', .5), (X, 4.7, 2.5)); box(3.2, .18, 3.1, mat('#fff3d8', .8, emit=.7), (X, 4.68, 2.5)); [box(.07, .22, 3.1, mat('#2a1a14', .5), (X-1.05+k*.7, 4.65, 2.5)) for k in range(4)]; [box(3.2, .22, .07, mat('#2a1a14', .5), (X, 4.65, 1.45+k*.7)) for k in range(4)]
    cyl(1.35, .1, mat('#e8352c', .5, emit=.25), (0, 4.7, 3.0), (90, 0, 0)); 
    for r, z in ((.95, 2.62), (.7, 2.8), (.45, 2.98)): torus(r, .05, mat('#fff3e0', .5, emit=.3), (0, 4.6, z), (90, 0, 0), arc=180)
    for k in range(5): torus(.42, .05, mat('#fff3e0', .5, emit=.3), (-.84+k*.42, 4.58, 2.45), (90, 0, 0), (.5, .5, 1), arc=180)
    for X in (-2.9, 2.9):
        for Z in (1.5, 2.5, 3.5): box(1.9, .4, .1, mat('#3a2218', .5), (X, 4.55, Z)); [bottle(X-.7+k*.35, 4.5, Z+.05, ['#ffffff', '#3f6fb0', '#c8202c', '#2f7a4f', '#e8e0c8'][(k+int(Z)) % 5], .85) for k in range(5)]
    for X in (-8, -4.8, -1.6, 1.6, 4.8, 8):
        cyl(.012, 2, '#22222a', (X, 2.4, 5.0)); ball(.52, mat('#ff4a34' if int(X*10) % 3 else '#fff0c8', .7, emit=.9), (X, 2.4, 3.85), (.95, .95, 1)); [torus(.5*math.sin(math.acos(z/.55)), .014, mat('#b82a1c', .7), (X, 2.4, 3.85+z)) for z in (-.36, -.18, 0, .18, .36)]; cyl(.2, .1, '#22222a', (X, 2.4, 4.36)); cyl(.2, .1, '#22222a', (X, 2.4, 3.34))
    for X in (-9, 9):
        for k in range(5): xx = X+(k-2)*.22; cyl(.07, 4.2, mat('#6fae4a', .4, .3), (xx, 3.6, 2.1)); [ball(.28, mat('#4fa83f', .6), (xx+u(-.3, .3), 3.4, 2+j*.55), (1.5, .2, .3), (0, u(-40, 40), 0), seg=10) for j in range(4)]
    area((0, -1, 7), 750, 6, '#ffcf90', (0, 4, 1))
def bg5():
    box(80, 60, .1, mat('#7fd057', .95, color2='#66bd45', scale=.5), (0, 10, -.05)); 
    for i in range(16): tree(-14+i*1.9, 12+u(-1, 1), 2.0+u(-.2, .5), ['#4fb53f', '#3f9f46', '#6cc24a'][i % 3])
    for X, Z, s in [(-9, 11, 1.3), (2, 12, 1.2), (11, 11, 1.2)]: cloud(X, 32, Z, s)
    for X in (-5.8, 5.8):
        for dx in (-2, 2):
            for dy in (-1, 1): cyl(.07, 2.7, '#ffffff', (X+dx, 5.5+dy, 1.35))
        lathe([(0, 1.7), (.12, 1.5), (.9, .7), (1.75, .15), (1.8, 0), (1.72, 0), (0, 1.3)], mat('#ffffff', .8), (X, 5.5, 2.6), seg=8, sub=0, scale=(1.55, .95, 1), rot=(0, 0, 22.5)); [ball(.2, mat('#ffc0d4' if k % 2 else '#ffffff', .6), (X-2.3+k*.46, 4.2, 2.6), (1, .5, 1), seg=12) for k in range(11)]
    for k in range(34):
        a = math.pi*k/33; x, z = 1.55*math.cos(a), 1.6+1.5*math.sin(a)
        for j in range(2): ball(u(.16, .26), mat(['#ff8fb5', '#ffffff', '#ffc9dc', '#7cc95a', '#ff6f9f'][(k+j) % 5], .6), (x+u(-.1, .1), 6.4-j*.2, z+u(-.1, .1)), wob=.25, seed=k, seg=12)
    for s in (-1, 1): 
        for k in range(8): ball(u(.16, .24), mat(['#ff8fb5', '#ffffff', '#7cc95a'][k % 3], .6), (s*1.55, 6.3, .2+k*.2), wob=.25, seed=k, seg=12)
    box(1.5, 12, .03, mat('#fff3f6', .9), (0, 3, .01))
    for X, Y in [(-7.6, 2.8), (-3.6, 3.1), (3.6, 3.1), (7.6, 2.8)]:
        table(X, Y, '#ffffff'); [ball(.13, mat(['#ff8fb5', '#ffd23d', '#ffffff'][k % 3], .6), (X+.2*math.cos(k*1.26), Y-.25+.1*math.sin(k*1.26), 1.35), seg=10) for k in range(6)]
    bulbs(-10, -3.4, 2.2, 5.1, .55, 11); bulbs(-3.4, 3.4, 2.2, 5.1, .55, 11); bulbs(3.4, 10, 2.2, 5.1, .55, 11)
def bg6():
    random.seed(5); box(24, 14, .1, mat('#e8e0d8', .1, .8, color2='#c8bcb4', scale=.5), (0, -2, -.05))
    box(60, .2, 26, mat('#2b2a6a', .9, emit=.8), (0, 30, 8)); ball(1.5, mat('#fff3c8', .6, emit=2), (-9, 28, 10.5))
    for i in range(40): ball(.05, mat('#ffffff', .5, emit=5), (u(-20, 20), 27, u(7, 15)), seg=6)
    for i in range(24):
        x = -17+i*1.5; h = u(2.5, 8.2); w = u(1.1, 1.8); y = u(16, 22); box(w, 1, h, mat(['#3a3f8a', '#4a3f8f', '#2f4a8f'][i % 3], .8, emit=.25), (x, y, h/2-1), bevel=.02)
        for a in range(3):
            for b in range(int(h/.55)):
                if u(0, 1) < .6: box(.2, .05, .26, mat(['#ffd97a', '#ffe9b0', '#8fe0ff'][int(u(0, 3))], .5, emit=2.2), (x+(a-1)*w*.29, y-.55, b*.5-.6), bevel=.005)
    g = mat('#e0b04a', .25, metal=.8)
    for k in range(9): box(.1, .16, 6, g, (-9+k*2.25, 5, 3), bevel=.02)
    for z in (.1, 3.6, 5.4): box(20, .16, .1, g, (0, 5, z), bevel=.02)
    for X in (-7.9, -3.4, 3.4, 7.9): cyl(.34, 5.6, mat('#fff8f0', .15, .8, color2='#e0d0c8', scale=1.6), (X, 4, 2.8)); cyl(.48, .3, g, (X, 4, .15)); cyl(.48, .3, g, (X, 4, 5.2)); 
    for X in (-8.8, 8.8, 0): [box(.9, .2, 5.2, mat('#8a1f4a', .8), (X+(j-.5)*.0, 4.6, 2.7), bevel=.1) for j in range(1)] if X else None
    for X in (-5.6, 0, 5.6):
        cyl(.03, 1.6, g, (X, 2.4, 5.1))
        for r, z, n in ((.95, 4.0, 14), (.62, 4.3, 10), (.3, 4.55, 6)):
            torus(r, .035, g, (X, 2.4, z)); [(ball(.075, mat('#fff0c0', .3, emit=5), (X+r*math.cos(6.283*k/n), 2.4+r*math.sin(6.283*k/n), z+.12), seg=10), ball(.06, mat('#eaf8ff', .03, 1), (X+r*math.cos(6.283*k/n), 2.4+r*math.sin(6.283*k/n), z-.13), (.7, .7, 1.7), seg=8)) for k in range(n)]
    for X in (-5.7, -1.9, 1.9, 5.7): table(X, 2.9, '#fff3f6')
    area((0, -1, 7), 700, 6, '#ffe0b0', (0, 4, 1))
def crowd(y, z0, rows, dz, dy, n=30, w=22):
    for r in range(rows):
        for k in range(n): x = -w/2+w*(k+.5*(r % 2))/n; c = ['#ff6a5a', '#ffd23d', '#4aa8f0', '#ffffff', '#5cc86a', '#ff9f3d'][(k*7+r*3) % 6]; ball(.24, mat(['#ffdcc2', '#c98a5a', '#7a4b30', '#e8ad7c'][(k*5+r) % 4], .7), (x, y+r*dy, z0+r*dz+.42), seg=12); ball(.32, mat(c, .8), (x, y+r*dy, z0+r*dz), (1, .7, 1), seg=12)
def bg7():  # stadium
    box(60, 30, .1, mat('#8f97a6', .9), (0, 0, -.05)); [box(26, 1.1, .75, mat('#b8c0cc' if r % 2 else '#a4adbb', .8), (0, 6+r*1.0, .6+r*.7)) for r in range(8)]; crowd(5.9, 1.35, 8, .7, 1.0, 34, 24)
    for X in (-8, 8): cyl(.14, 9, mat('#5a6474', .5), (X, 14.5, 4.5)); [[ball(.3, mat('#fffbe0', .3, emit=4), (X-1+i*.66, 14, 8.2+j*.6)) for i in range(4)] for j in range(3)]
    box(6, .3, 2.2, mat('#2a3040', .5), (0, 14, 8.2)); text('GO TEAM!', 1.0, mat('#ffd23d', .5, emit=2), (0, 13.8, 8.2)); [[slab([(-.35, 0), (.35, 0), (0, -.9)], .04, mat(['#ff5a4f', '#ffd23d', '#4aa8f0'][k % 3], .7), (-10+k*.9, 4.6, 4.9-.5*abs(math.sin(k*.45))), (90, 0, 0), .01) for k in range(23)]]
    box(26, .3, 1.1, mat('#e8453c', .5), (0, 5.2, .55)); [text(t, .6, mat('#ffffff', .6), (X, 5.0, .6)) for X, t in ((-7, 'HOT FOOD'), (0, 'COOKING JOURNEY'), (7, 'HOT FOOD'))]
def bg8():  # night market
    random.seed(4); box(60, 40, .1, mat('#6a5a7a', .6, .3), (0, 10, -.05)); cs = ['#e8453c', '#ffb02e', '#2fa8a0', '#8a5ae0', '#ff6f9f', '#4aa8f0']
    for i in range(6): X = -9.2+i*3.7; box(3.0, 1.6, 1.1, mat('#8a5a3a', .7), (X, 5.4, .55)); [cyl(.06, 3, '#4a3428', (X+s*1.4, 4.7, 1.5)) for s in (-1, 1)]; awning(3.3, X, 4.9, 3.0, cs[i], n=7, d=1.1); box(2.8, .1, 1.3, mat('#ffcf80', .6, emit=1.1), (X, 6.2, 1.9)); [ball(.17, mat(cs[(i+k) % 6], .5), (X-1.1+k*.37, 4.9, 1.25)) for k in range(7)]
    for i in range(7): house(-10.5+i*3.5, 11, 3.2, u(5, 8), ['#5a4a8a', '#4a5a9a', '#6a4a8a'][i % 3], '#3a2f5a')
    for r, (y, z) in enumerate(((3.4, 4.4), (2.6, 5.1))): [ (ball(.3, mat(['#ff5a3a', '#ffc23d', '#ff7fb0'][(k+r) % 3], .6, emit=1.5), (-9.5+k*1.45+r*.7, y, z-.4*abs(math.sin(k*.9))), (1, 1, .85))) for k in range(14)]
    ball(1.1, mat('#fff3c8', .6, emit=2), (7.5, 30, 12))
def bg9():  # ski resort
    random.seed(6); box(80, 60, .1, mat('#f4f8ff', .9, color2='#dfe9fa', scale=.5), (0, 10, -.05))
    for X, Y, h, r in ((-9, 34, 13, 10), (2, 38, 17, 13), (13, 34, 12, 10)): lathe([(r, 0), (r*.55, h*.45), (r*.2, h*.85), (0, h)], mat('#8fa4c8', .9), (X, Y, -1), seg=9, sub=0); lathe([(r*.37, h*.64), (r*.2, h*.86), (0, h+.1)], mat('#ffffff', .9), (X, Y-.1, -1), seg=9, sub=0)
    for X, c in ((-6.5, '#a8623a'), (6.2, '#8f5230')):
        box(5, 3, 2.6, mat(c, .8, color2='#7a4528', scale=2), (X, 8, 1.3)); [box(5.9, 2.6, .25, mat('#ffffff', .9), (X, 8+s*1.0, 3.5), (s*-38, 0, 0), .1) for s in (-1, 1)]; [box(.9, .1, .9, mat('#ffdf8a', .5, emit=1.2), (X+dx, 6.45, 1.5)) for dx in (-1.5, 0, 1.5)]; cyl(.25, 1.2, mat('#7a5a4a', .8), (X+1.5, 8.6, 4.4))
    for i in range(13):
        X = -11+i*1.85; Y = 5+u(0, 7); s = u(.8, 1.3)
        if 2 < abs(X) < 9 and Y > 5.6: Y = 4.6
        cyl(.1*s, .5*s, mat('#7a5034', .8), (X, Y, .25*s)); [(lathe([(0, 1.0*s), (.35*s, .5*s), (.85*s-k*.2*s, 0), (0, 0)], mat('#3f8a5a', .8), (X, Y, .4*s+k*.55*s), seg=12), lathe([(0, 1.04*s), (.22*s, .7*s), (.4*s-k*.08*s, .45*s), (0, .5*s)], mat('#ffffff', .9), (X, Y, .42*s+k*.55*s), seg=12)) for k in range(3)]
    [ball(r, mat('#ffffff', .9), (0, 5, z)) for r, z in ((.7, .6), (.5, 1.5), (.36, 2.2))]; lathe([(0, .5), (.06, .1), (.07, 0), (0, 0)], mat('#ff8a1f', .5), (0, 4.65, 2.2), rot=(90, 0, 0)); [ball(.05, '#22222a', (s*.13, 4.67, 2.32)) for s in (-1, 1)]; torus(.38, .1, mat('#e8323c', .7), (0, 5, 1.88)); bulbs(-10, 10, 3, 5.0, .5, 24)
def bg10():  # carnival
    random.seed(8); box(80, 60, .1, mat('#e8c890', .9), (0, 10, -.05)); cx, cz, Rr = -4.6, 5.2, 4.1
    torus(Rr, .12, mat('#ff6f9f', .5), (cx, 12, cz), (90, 0, 0)); torus(Rr*.72, .07, mat('#ffffff', .5), (cx, 12, cz), (90, 0, 0)); 
    for k in range(12): a = k*math.pi/6; X, Z = cx+Rr*math.cos(a), cz+Rr*math.sin(a); cyl(.05, Rr, mat('#ffffff', .5), ((cx+X)/2, 12, (cz+Z)/2), (0, 90-math.degrees(a), 0)); c = ['#e8453c', '#ffb02e', '#2fa8a0', '#8a5ae0'][k % 4]; ball(.5, mat(c, .4, .5), (X, 11.8, Z-.4), (1, .8, .7)); ball(.1, mat('#fff3a0', .5, emit=4), (X, 11.7, Z))
    [cyl(.13, 6.2, mat('#4a8fe0', .5), (cx+s*1.3, 11.6, 2.5), (0, s*-24, 0)) for s in (-1, 1)]
    X = 5.6; cyl(3.2, 2.4, mat('#fff3dc', .7), (X, 11, 1.2)); 
    for k in range(16): a = k*math.pi/8; box(1.26, .1, 2.42, mat('#e8453c' if k % 2 else '#fff3dc', .7), (X+3.22*math.cos(a), 11+3.22*math.sin(a), 1.2), (0, 0, math.degrees(a)+90), .01)
    for k in range(16): 
        a0, a1 = k*math.pi/8-.2, k*math.pi/8+.2; bm = bmesh.new(); vs = [bm.verts.new(p) for p in ((3.7*math.cos(a0), 3.7*math.sin(a0), 2.3), (3.7*math.cos(a1), 3.7*math.sin(a1), 2.3), (0, 0, 5.4))]; bm.faces.new(vs); add(bm, mat('#e8453c' if k % 2 else '#fff3dc', .7), (X, 11, 0), smooth=False)
    cyl(.05, 1, '#ffffff', (X, 11, 5.8)); slab([(0, 0), (1, .25), (0, .5)], .04, mat('#ffd23d', .6), (X, 11, 5.8), (90, 0, 0), .01)
    for i in range(5): Xb = -9+i*4.5; box(2.6, 1.3, 1, mat(['#4aa8f0', '#ffb02e', '#ff6f9f', '#5cc86a', '#8a5ae0'][i], .6), (Xb, 6, .5)); awning(3, Xb, 5.6, 2.6, ['#4aa8f0', '#e8453c', '#ff6f9f', '#2fa8a0', '#8a5ae0'][i], n=7, d=1); [cyl(.05, 2.6, '#ffffff', (Xb+s*1.25, 5.4, 1.3)) for s in (-1, 1)]
    for X0, Y0 in ((-7, 4.2), (1.2, 4.6), (8.6, 4.2)):
        for k in range(6): c = ['#ff5a5a', '#ffd23d', '#4aa8f0', '#5cc86a', '#ff8fc0', '#a87ae8'][k]; x, z = X0+.5*math.cos(k*1.05), 3.3+.45*math.sin(k*1.05); ball(.36, mat(c, .2, .9), (x, Y0, z), (1, 1, 1.15)); tube([(x, Y0, z-.4), (X0, Y0, 1.2)], .01, '#8a7a6a')
    bulbs(-10, 0, 3, 5.4, .5, 14); bulbs(0, 10, 3, 5.4, .5, 14)
SKY = {7: '#8fc8ff', 8: '#3a2f6a', 9: '#a8d4ff', 10: '#ffc89a', 1: '#7fd0ff', 2: '#8fdcff', 3: '#ffe6c8', 4: '#ffcf9f', 5: '#8fd8ff', 6: '#8f8fe0'}
def counter(i, rows=9):
    """worktop seen from the cook's side. World y=0 is screen centre."""
    tops = {1: ('#d99a5a', '#c8854a'), 2: ('#39c0b8', '#2fb0a8'), 3: ('#f3e6d3', '#dcc6ac'), 4: ('#a8683c', '#8f5430'), 5: ('#f2dfe6', '#dcc3cf'), 6: ('#3f3b58', '#5a5478')}
    ledge = {1: '#e8453c', 2: '#ffb93f', 3: '#2f8f5b', 4: '#26202a', 5: '#ffb0c8', 6: '#e0b04a'}
    fr = {1: '#ffffff', 2: '#ff7f5f', 3: '#a8522f', 4: '#c8202c', 5: '#ffffff', 6: '#8a2f5a'}
    c1, c2 = tops[i]
    if i in (1, 4):
        for k in range(9-rows, 9): box(26, 1.02, .4, mat(c1 if k % 2 else c2, .4, .35, color2=c2 if k % 2 else c1, scale=.9), (0, -4.6+k*1.03, -.2), bevel=.03)
    elif i in (2, 3):
        for a in range(26):
            for b in range(9-rows, 9): box(1, 1, .4, mat(c1 if (a+b) % 2 else c2, .25, .7), (-12.5+a*1.02, -4.6+b*1.03, -.2), bevel=.035)
    else: box(26, 9.4+(rows-9)*1.03, .4, mat(c1, .12, .9, color2=c2, scale=.7, thr=(.35, .75)), (0, -.5-(rows-9)*.515, -.2), bevel=.05)
    box(26, .8, .75, mat(fr[i], .35, .6), (0, 4.45, .1), bevel=.05); box(26.2, 1.15, .16, mat(ledge[i], .3, .7), (0, 4.4, .55), bevel=.06)
    for k in range(26): box(.5, .05, .3, mat(ledge[i], .4, .4), (-12.5+k, 4.03, .15), bevel=.02) if i in (1, 5) else ball(.12, mat(ledge[i], .3, .7), (-12.5+k, 4.04, .15), (1, .4, 1), seg=12)
# ---- buildings for map / cards ----
def wheel(x, y, r=.42): cyl(r, .16, mat('#2b2f38', .6), (x, y, r), (90, 0, 0)); cyl(r*.55, .2, mat('#ffd23d', .4, .5), (x, y, r), (90, 0, 0))
def b1():
    box(2.3, 1.3, 1.0, mat('#e8453c', .35, .6), (0, 0, 1.0), bevel=.08); box(2.5, 1.5, .12, mat('#ffe2ae', .4), (0, 0, 1.55), bevel=.04); wheel(-.7, -.75); wheel(.7, -.75)
    for s in (-1, 1): [cyl(.05, 1.5, '#ffffff', (s*1.1, t*.6, 2.3)) for t in (-1, 1)]
    awning(2.7, 0, .1, 3.1, '#e8453c', n=8, d=1.1); box(2.75, 1.0, .1, mat('#e8453c', .5), (0, .45, 3.12), bevel=.03)
    from food import bun_bottom, patty, lettuce, cheese, bun_top
    n0 = len(S.objects); bun_bottom(); z = [.25]; 
    for fn, dz in ((patty, .23), (cheese, .08), (lettuce, .08), (bun_top, .6)):
        a = set(S.objects); fn()
        for o in set(S.objects)-a: o.location.z += z[0]
        z[0] += dz
    for o in list(S.objects)[n0:]: o.location = o.location*.62+Vector((0, -.1, 3.15)); o.scale = o.scale*.62
    for x in (-.6, 0, .6): cyl(.14, .35, mat(['#ffdf3a', '#ff5f4f', '#ffffff'][int(x*1.7)+1], .3, .6), (x, -.45, 1.78))
def b2():
    m = mat('#1fb5aa', .3, .8); box(4.0, 1.9, 2.0, m, (-.3, 0, 1.55), bevel=.18); box(1.3, 1.8, 1.35, m, (2.0, 0, 1.2), bevel=.25); box(.7, 1.6, .7, mat('#a8e8ff', .08, 1), (2.32, -.0, 1.6), bevel=.15); box(.8, 1.86, .6, mat('#a8e8ff', .08, 1), (1.95, 0, 1.6), bevel=.1)
    box(2.4, .1, .95, mat('#4a3020', .7), (-.6, -.95, 1.85)); box(2.6, .5, .1, '#ffffff', (-.6, -1.1, 1.35)); awning(2.8, -.6, -.75, 2.6, '#ff8b2e', n=8); box(4.1, 1.95, .16, mat('#ffd23d', .4, .5), (-.3, 0, .8), bevel=.05)
    for x in (-1.5, 1.6): wheel(x, -.92, .5)
    lathe([(0, .02), (.8, .02), (1.0, .06), (1.0, .14), (0, .1)], mat('#ffcf5e', .5), (-.6, -.1, 3.45), rot=(75, 0, 0)); [ball(.2, mat(['#5cc934', '#e8291f', '#6e3216'][k % 3], .4), (-.6+.75*math.cos(R(20+k*20)), -.25, 3.45+.75*math.sin(R(20+k*20))), seg=12) for k in range(8)]
def _bld(w, d, h, c, trim, roofc): box(w, d, h, mat(c, .7), (0, 0, h/2), bevel=.06); box(w+.3, d+.3, .2, mat(trim, .5), (0, 0, h), bevel=.06)
def b3():
    _bld(4, 2.8, 2.6, '#ffe0b0', '#c8693f', ''); 
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=3.1, radius2=1.0, depth=1.2); add(bm, mat('#d9663a', .6, bump=.5, bscale=3), (0, 0, 3.2), (0, 0, 45), (1, .75, 1), smooth=False)
    box(.8, .2, 1.6, mat('#7a4a2a', .5), (0, -1.4, .8)); [box(.9, .15, 1.0, mat('#ffd97a', .3, emit=.5), (x, -1.4, 1.1)) or box(1.05, .3, .1, mat('#7a4a2a', .5), (x, -1.45, .55)) or [ball(.13, mat(['#ff5f6f', '#4fae3f'][k % 2], .6), (x-.4+k*.16, -1.55, .68), seg=10) for k in range(6)] for x in (-1.3, 1.3)]
    awning(4.1, 0, -1.2, 2.2, '#2f9e5b', n=10); [table(x, -2.6, '#e8453c') for x in (-1.6, 1.6)]
    for a in range(9): pass
    lathe([(0, 0), (.4, 0), (.5, .02), (.85, .2), (1.0, .42), (.95, .42), (.8, .3), (0, .3)], mat('#ffffff', .2, 1), (0, -.3, 4.0)); [torus(.2+.12*k, .08, mat('#ffd873', .4), (0, -.3, 4.62-.09*k)) for k in range(5)]; ball(.3, mat('#d8240f', .2, 1), (0, -.3, 4.72), (1.2, 1.2, .5))
def b4():
    _bld(4, 2.8, 2.4, '#7a4a2a', '#26202a', '')
    for z, k in ((2.5, 1), (3.7, .68)): 
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=3.6*k, radius2=1.7*k, depth=.8); add(bm, mat('#2f3a52', .4, .4), (0, 0, z+.3), (0, 0, 45), (1, .8, 1), smooth=False)
        [ball(.2*k+.05, mat('#e0b04a', .3, metal=.6), (sx*2.5*k, sy*2.0*k, z-.02)) for sx in (-1, 1) for sy in (-1, 1)]
    box(2.3, 1.6, .7, mat('#fff3d8', .7, emit=.4), (0, 0, 3.4)); [box(.8, .12, 1.4, mat('#fff3d8', .7, emit=.7), (x, -1.42, .95)) or box(.05, .2, 1.4, '#2a1a14', (x, -1.42, .95)) or box(.8, .2, .05, '#2a1a14', (x, -1.42, .95)) for x in (-1.45, 1.45)]
    [box(.55, .05, .7, mat('#c8202c', .7), (x, -1.55, 1.7), bevel=.01) for x in (-.58, 0, .58)]; [ball(.27, mat('#ff4a34', .6, emit=1), (x, -1.8, 1.9)) for x in (-1.9, 1.9)]
    x = 0; ball(.42, mat('#ffffff', .5), (0, -.2, 4.75), (1.9, 1, .75)); ball(.44, mat('#ff7a2f', .2, 1), (0, -.2, 5.0), (2.0, 1.05, .5)); torus(.42, .09, mat('#17402a', .5), (0, -.2, 4.85), (0, 90, 0))
def b5():
    for x in (-2, 2):
        for y in (-1.3, 1.3): cyl(.08, 2.2, '#ffffff', (x, y, 1.1))
    lathe([(0, 2.1), (.12, 1.9), (.9, .9), (1.75, .15), (1.8, 0), (1.72, 0), (0, 1.6)], mat('#ffffff', .7), (0, 0, 2.1), seg=8, sub=0, scale=(1.5, 1.1, 1), rot=(0, 0, 22.5)); cyl(.04, .8, '#ffffff', (0, 0, 4.4)); slab([(0, 0), (.8, .2), (0, .45)], .04, mat('#ff5f8f', .6), (0, 0, 4.4), (90, 0, 0), .01)
    [ball(.2, mat(['#ff8fb5', '#ffffff', '#ffc9dc'][k % 3], .6), (-2.3+k*.33, -1.75, 2.15), seg=12) for k in range(15)]; box(3, .9, .9, mat('#ffffff', .8), (0, -.6, .45), bevel=.05); box(3.05, .95, .1, mat('#ffb0c8', .6), (0, -.6, .92))
    [cyl(.42-.12*k, .28, mat('#fff4f8', .4, .4), (0, -.6, 1.12+.28*k)) for k in range(3)]; ball(.09, mat('#e0162d', .2, 1), (0, -.6, 1.88)); [lathe([(0, 0), (.3, 0), (.3, .1), (.22, .22), (0, .26)], mat('#d0d8e0', .15, metal=.9), (x, -.7, .98)) for x in (-1, 1)]; [table(x, -2.6, '#fff3f6') for x in (-1.9, 1.9)]
def b6():
    g = mat('#e0b04a', .25, metal=.7)
    for w, h, z in ((3.6, 2.2, 0), (2.8, 3.2, 2.2), (2.0, 2.2, 5.4)):
        box(w, w*.8, h, mat('#5a4fc0', .3, .6), (0, 0, z+h/2), bevel=.08); box(w+.2, w*.8+.2, .14, g, (0, 0, z+h), bevel=.04)
        n = int(w/.5)
        for a in range(n):
            for b in range(int(h/.6)): box(.3, .06, .36, mat('#ffe08a' if (a*3+b*5+int(z)) % 4 else '#a8e0ff', .3, emit=1.2), ((a-(n-1)/2)*.5, -w*.4-.01, z+.45+b*.6), bevel=.01); box(.06, .3, .36, mat('#ffe08a' if (a+b) % 3 else '#a8e0ff', .3, emit=1.0), (w/2+.01, (a-(n-1)/2)*.42, z+.45+b*.6), bevel=.01)
    lathe([(0, 1.5), (.05, 1), (.3, .7), (.75, .35), (.85, 0), (0, 0)], g, (0, 0, 7.6)); box(1.5, .8, .12, mat('#c8204a', .5), (0, -1.75, 1.2)); [cyl(.05, 1.2, g, (x, -2.1, .6)) for x in (-.7, .7)]; box(.8, .1, 1, mat('#fff0c0', .4, emit=1.5), (0, -1.46, .5)); box(.9, 1.4, .03, mat('#c8204a', .9), (0, -2.3, .02)); [ball(.28, mat('#3f9f46', .7), (x, -1.9, .3), wob=.2) for x in (-1.5, 1.5)]
MAPPOS = [(-15.5, -4.2), (-8.6, 2.6), (-1.6, -3.6), (4.6, 3.6), (9.4, -3.8), (15.8, 2.8)]
MAPPOS_P = [(-4.4, -18.3), (4.5, -12), (-4.4, -5.6), (4.5, .8), (-4.4, 7.2), (4.5, 13.2)]
def mapscene(tall=False):
    MAPPOS = MAPPOS_P if tall else globals()['MAPPOS']; RX, RY = (9.9, 25.5) if tall else (22.5, 11.8)
    random.seed(11); box(90, 70, .1, mat('#2fb7e0', .15, .8, color2='#49cdea', scale=.2, bump=.3, bscale=1), (0, 0, -1.0))
    out = []
    for i in range(80): a = 6.283*i/80; r = 1+.05*math.sin(5*a)+.04*math.sin(9*a+1); out.append((RX*r*math.cos(a), RY*r*math.sin(a)))
    slab([(x*1.05, y*1.08) for x, y in out], .5, mat('#ffe2a0', .9), (0, 0, -1.05), bevel=.2); slab(out, .75, mat('#86d65a', .9, color2='#74c94d', scale=.25), (0, 0, -.75), bevel=.25)
    pts = ([(0, -24.5, .02)] if tall else [(-20, -6.4, .02)])+[(x, y-2.6, .02) for x, y in MAPPOS]+([(0, 23, .02)] if tall else [(20.5, 1.5, .02)])
    for r, m, z in ((1.15, mat('#fff3d8', .9), 0), (.85, mat('#8b93a3', .9), .05)):
        o = tube(pts, r, m, res=16); o.scale = (1, 1, .06); o.location.z = z+.02
    c = S.objects[-1]
    def near(x, y, d): return any(math.hypot(x-a, y-b) < d for a, b in MAPPOS) or any(math.hypot(x-(p[0]+(q[0]-p[0])*t/10), y-(p[1]+(q[1]-p[1])*t/10)) < 1.7 for p, q in zip(pts, pts[1:]) for t in range(11))
    cs = [('#ff9f7a', '#c8452e'), ('#ffd97a', '#d98a1f'), ('#8fd8c8', '#2f8f80'), ('#ffb3c4', '#c84f78'), ('#a8c8ff', '#4a6fc0'), ('#ffe9c0', '#b8763a')]; used = []; k = 0
    for i in range(600):
        x, y = (u(-9, 9), u(-24, 24)) if tall else (u(-20, 20), u(-10, 10))
        if (x/(RX*.91))**2+(y/(RY*.9))**2 > .93 or (tall and (abs(x) < 3.9 or any(abs(x-a) < 4.2 and -3 < y-b < 5 for a, b in MAPPOS))) or near(x, y, 3.6) or any(math.hypot(x-a, y-b) < d for a, b, d in used): continue
        if k < 16: 
            c1, c2 = cs[k % 6]; h = u(1.2, 2); box(1.5, 1.3, h, mat(c1, .7), (x, y, h/2)); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=1.35, radius2=.0, depth=.9); add(bm, mat(c2, .6), (x, y, h+.44), (0, 0, 45), smooth=False); box(.35, .08, .6, '#8a5a34', (x-.3, y-.66, .3)); box(.36, .08, .36, mat('#ffe9a0', .3, emit=.5), (x+.3, y-.66, .75)); used.append((x, y, 2.1)); k += 1
        elif k < 85: tree(x, y, u(.75, 1.15), ['#4fb53f', '#3f9f46', '#6cc24a'][k % 3]); used.append((x, y, 1.15)); k += 1
    for x, y, z, s in ([(-7, 21, 4, .8), (7.5, -23, 4, .7)] if tall else [(-20, 9, 4, .9), (18, -10, 4, .8), (3, 11, 4.5, .8)]): cloud(x, y, z, s)
    for x, y in ([(8.4, 22.5), (-8.2, -24)] if tall else [(-23.5, 3), (24, -4)]): lathe([(0, 0), (.4, .05), (.9, .5), (.85, .5), (0, .2)], mat('#ffffff', .4), (x, y, -.95), scale=(1.5, .8, 1)); slab([(0, 0), (1.2, 0), (0, 2)], .05, mat('#ff5f6f', .6), (x, y, -.4), (90, 0, 0), .01)
def mapcam(): return cam(50, 41, (0, 0, .6))
if __name__ == '__main__':
    out = sys.argv[1]; q = float(os.environ.get('Q', '1')); names = sys.argv[2:] or ['bg%d' % i for i in range(1, 7)]+['counter%d' % i for i in range(1, 7)]+['b%d' % i for i in range(1, 7)]+['pcounter%d' % i for i in range(1, 7)]+['map', 'pmap', 'icon']
    for n in names:
        p = f'{out}/{n}.png'
        if len(sys.argv) == 2 and os.path.exists(p): continue
        if n.startswith('bg'):
            i = int(n[2:]); reset(int(W*q), int(H*q), 48, False, SKY[i], .75 if i in (1, 2, 5, 7, 9, 10) else .45); bgcam(); S.cycles.max_bounces = 4
            if i in (1, 2, 5, 7, 9, 10): sun((48, 12, -28), 3.0)
            else: sun((50, 5, -20), .5)
            globals()[n]()
        elif n.startswith('pcounter'):  # portrait worktop, same pixels-per-unit as landscape
            reset(int(900*q), int(1025*q), 48, True); sun((38, -14, 0), 2.1); area((-9, -6, 9), 700, 6, '#fff0d8'); cam(48, 820/65, (0, -2.85, 0)); counter(int(n[8]), 20)
        elif n == 'pmap':
            reset(int(900*q), int(1950*q), 48, False, '#cfeaff', .7); sun((42, 16, -35), 3.0); c = mapcam(); mapscene(True)
            from bpy_extras.object_utils import world_to_camera_view as wv
            bpy.context.view_layer.update(); json.dump([[round(v.x, 4), round(1-v.y, 4)] for v in [wv(bpy.context.scene, c, Vector((x, y, 0))) for x, y in MAPPOS_P]], open(f'{out}/pmap.json', 'w'))
        elif n.startswith('counter'):
            reset(int(W*q), int(510*q), 48, True); sun((38, -14, 0), 2.1); area((-9, -6, 9), 700, 6, '#fff0d8'); cam(48, 24, (0, 1.05, 0)); counter(int(n[7]))
        elif n[0] == 'b':
            i = int(n[1]); reset(560, 640 if i == 6 else 560, 48); sun((45, 14, -32), 2.8); area((8, -8, 6), 500, 5); cam(28, [4.6, 6.4, 6.8, 6.8, 6.6, 11.5][i-1], (0, -.4, [1.9, 1.7, 2.1, 2.2, 1.9, 4.1][i-1]), azim=24); globals()[n]()
        elif n == 'map':
            reset(int(W*q), int(H*q), 48, False, '#cfeaff', .7); sun((42, 16, -35), 3.0); c = mapcam(); mapscene()
            from bpy_extras.object_utils import world_to_camera_view as wv
            bpy.context.view_layer.update(); json.dump([[round(v.x, 4), round(1-v.y, 4)] for v in [wv(bpy.context.scene, c, Vector((x, y, 0))) for x, y in MAPPOS]], open(f'{out}/map.json', 'w'))
        elif n == 'icon':
            from food import bun_bottom, patty, lettuce, cheese, tomato, bun_top
            reset(1024, 1024, 64, False, '#ffb02e', 1.0); studio(); area((-3, -6, 3), 160, 3, '#fff1dc'); cam(16, 2.75, (0, 0, .78)); z = 0
            for fn, dz in ((bun_bottom, .25), (lettuce, .07), (patty, .23), (cheese, .1), (tomato, .13), (bun_top, 0)):
                a = set(S.objects); fn()
                for o in set(S.objects)-a: o.location.z += z
                z += dz
            w = mat('#ffffff', .6); lathe([(0, 0), (.42, 0), (.46, .32), (0, .32)], w, (.0, 0, z+.5)); [ball(.24, w, (.27*math.cos(R(a)), .27*math.sin(R(a)), z+.95)) for a in range(0, 360, 60)]; ball(.3, w, (0, 0, z+1.05))
            for s in (-1, 1): ball(.13, mat('#ffffff', .1, 1), (s*.27, -.74, z+.3), (1, .5, 1.25)); ball(.075, mat('#20120c', .1, 1), (s*.26, -.8, z+.29), (1, .4, 1.25)); ball(.028, mat('#ffffff', .1, emit=1), (s*.26-.03, -.83, z+.34)); pass
            tube([(-.15, -.885, z+.17), (-.06, -.915, z+.085), (.06, -.915, z+.085), (.15, -.885, z+.17)], .03, '#5a2412')
        render(p, (2.2, 1, .55) if n[0] == 'b' and n[1] != 'g' else (0, .8, .4) if n in ('map', 'pmap') else (0, 3, .8) if n == 'icon' else None)
