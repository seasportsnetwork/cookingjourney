"""Shared Blender helpers for Cooking Journey art. Run with a Python that has `bpy` installed."""
import bpy, bmesh, math, random, os, sys
from mathutils import Vector, noise
R = math.radians
S = None

def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple((x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4) for x in c) + (1,)

def reset(w=288, h=288, samples=40, transparent=True, world='#dfe8ff', strength=.55):
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'CYCLES'; S.cycles.samples = samples; S.cycles.use_denoising = True
    S.cycles.max_bounces = 6; S.cycles.use_adaptive_sampling = True; S.cycles.adaptive_threshold = .03
    S.cycles.sample_clamp_indirect = 4
    S.render.film_transparent = transparent
    S.render.resolution_x, S.render.resolution_y = w, h
    S.view_settings.view_transform = 'Standard'
    w_ = bpy.data.worlds.new('w'); S.world = w_; w_.use_nodes = True
    bg = w_.node_tree.nodes.get('Background')
    if bg is None:
        nt = w_.node_tree; bg = nt.nodes.new('ShaderNodeBackground'); o = nt.nodes.new('ShaderNodeOutputWorld')
        nt.links.new(bg.outputs[0], o.inputs[0])
    bg.inputs[0].default_value = srgb(world); bg.inputs[1].default_value = strength
    random.seed(7); _m.clear()

def cam(elev=48, scale=2.6, target=(0, 0, 0), dist=20, azim=0):
    e, a = R(elev), R(azim); t = Vector(target)
    d = Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))
    c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = scale; c.clip_end = 200
    o = bpy.data.objects.new('c', c); S.collection.objects.link(o)
    o.location = t + d*dist; o.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); S.camera = o
    return o

def pcam(loc, target, lens=40):
    c = bpy.data.cameras.new('c'); c.lens = lens; o = bpy.data.objects.new('c', c); S.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); S.camera = o

def area(loc, energy, size=3, color='#ffffff', target=(0, 0, 0)):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = energy; l.size = size; l.color = srgb(color)[:3]
    o = bpy.data.objects.new('l', l); S.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

def sun(rot, energy, color='#fff3df', angle=8):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = energy; l.angle = R(angle); l.color = srgb(color)[:3]
    o = bpy.data.objects.new('s', l); S.collection.objects.link(o); o.rotation_euler = tuple(R(x) for x in rot)

def studio():
    area((-4, -3, 6), 330, 3, '#fff1dc'); area((5, -4, 4), 100, 4, '#dbe8ff'); area((2.5, 7, 2.2), 230, 2.5, '#ffffff')

_m = {}
def mat(color, rough=.4, coat=0., metal=0., sss=0., trans=0., emit=0., alpha=1., color2=None, scale=6, bump=0., bscale=18, thr=(.4, .6)):
    key = (color, rough, coat, metal, sss, trans, emit, alpha, color2, scale, bump, bscale, thr)
    if key in _m: return _m[key]
    m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree
    p = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if p is None:
        p = nt.nodes.new('ShaderNodeBsdfPrincipled'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(p.outputs[0], o.inputs[0])
    i = p.inputs
    i['Base Color'].default_value = srgb(color); i['Roughness'].default_value = rough; i['Metallic'].default_value = metal
    i['Coat Weight'].default_value = coat; i['Coat Roughness'].default_value = .12
    i['Transmission Weight'].default_value = trans; i['Alpha'].default_value = alpha
    if sss: i['Subsurface Weight'].default_value = sss; i['Subsurface Radius'].default_value = (.12, .05, .03)
    if emit: i['Emission Color'].default_value = srgb(color); i['Emission Strength'].default_value = emit
    if color2 or bump:
        tc = nt.nodes.new('ShaderNodeTexCoord')
    if color2:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 4
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = thr[0]; r.color_ramp.elements[1].position = thr[1]
        r.color_ramp.elements[0].color = srgb(color); r.color_ramp.elements[1].color = srgb(color2)
        nt.links.new(tc.outputs['Object'], n.inputs['Vector']); nt.links.new(n.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], i['Base Color'])
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale
        b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .06
        nt.links.new(tc.outputs['Object'], n.inputs['Vector']); nt.links.new(n.outputs[0], b.inputs['Height']); nt.links.new(b.outputs[0], i['Normal'])
    if alpha < 1: m['see'] = 1
    _m[key] = m
    return m

def add(bm, m, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), smooth=True, bevel=0., sub=0, seg=3):
    me = bpy.data.meshes.new('x'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('x', me); S.collection.objects.link(o)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if isinstance(scale, (int, float)): scale = (scale,)*3
    o.location = loc; o.rotation_euler = tuple(R(a) for a in rot); o.scale = scale
    me.materials.append(m if not isinstance(m, str) else mat(m))
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = seg; b.limit_method = 'ANGLE'
    if sub:
        s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = sub
    return o

def ball(r, m, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), wob=0., wf=1.6, seed=0, seg=32):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=r)
    if wob:
        for v in bm.verts:
            n = noise.noise(v.co/r*wf + Vector((seed*3.1, seed*1.7, 0))); v.co *= 1+n*wob
    return add(bm, m, loc, rot, scale)

def box(sx, sy, sz, m, loc=(0, 0, 0), rot=(0, 0, 0), bevel=.04, seg=3):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x*sx, v.co.y*sy, v.co.z*sz))
    return add(bm, m, loc, rot, bevel=min(bevel, min(sx, sy, sz)*.49), seg=seg)

def cyl(r, h, m, loc=(0, 0, 0), rot=(0, 0, 0), r2=None, bevel=.03, seg=40):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    return add(bm, m, loc, rot, bevel=min(bevel, h*.45))

def torus(r, t, m, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), arc=360, seg=40, tseg=12):
    bm = bmesh.new(); rings = []; full = arc == 360; n = seg if full else seg+1
    for i in range(n):
        a = R(arc)*i/seg; c = Vector((math.cos(a), math.sin(a), 0)); ring = []
        for j in range(tseg):
            b = 2*math.pi*j/tseg; ring.append(bm.verts.new(c*(r+t*math.cos(b)) + Vector((0, 0, t*math.sin(b)))))
        rings.append(ring)
    for i in range(seg):
        A, B = rings[i], rings[(i+1) % n]
        for j in range(tseg): bm.faces.new((A[j], B[j], B[(j+1) % tseg], A[(j+1) % tseg]))
    if not full: bm.faces.new(rings[0]); bm.faces.new(list(reversed(rings[-1])))
    return add(bm, m, loc, rot, scale)

def lathe(prof, m, loc=(0, 0, 0), seg=48, rot=(0, 0, 0), scale=(1, 1, 1), sub=1, wob=None):
    """prof = [(radius, z)...]; wob(angle, r, z) -> (dr, dz)"""
    bm = bmesh.new(); rows = []
    for r, z in prof:
        if r < 1e-4: rows.append([bm.verts.new((0, 0, z))]); continue
        row = []
        for i in range(seg):
            a = 2*math.pi*i/seg; dr, dz = wob(a, r, z) if wob else (0, 0)
            row.append(bm.verts.new(((r+dr)*math.cos(a), (r+dr)*math.sin(a), z+dz)))
        rows.append(row)
    for A, B in zip(rows, rows[1:]):
        for i in range(seg):
            j = (i+1) % seg
            if len(A) == 1 and len(B) == 1: continue
            if len(A) == 1: bm.faces.new((A[0], B[i], B[j]))
            elif len(B) == 1: bm.faces.new((A[i], A[j], B[0]))
            else: bm.faces.new((A[i], A[j], B[j], B[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return add(bm, m, loc, rot, scale, sub=sub)

def tube(pts, r, m, taper=False, res=8, loc=(0, 0, 0)):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; c.use_fill_caps = True; c.resolution_u = res
    s = c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u = True; s.order_u = min(4, len(pts))
    for i, p in enumerate(pts):
        s.points[i].co = (*p, 1); s.points[i].radius = (1-.75*abs(2*i/(len(pts)-1)-1)**2) if taper else 1
    o = bpy.data.objects.new('t', c); S.collection.objects.link(o); c.materials.append(m if not isinstance(m, str) else mat(m)); o.location = loc
    return o

def slab(outline, h, m, loc=(0, 0, 0), rot=(0, 0, 0), bevel=.03, sub=0):
    bm = bmesh.new(); vs = [bm.verts.new((x, y, 0)) for x, y in outline]; f = bm.faces.new(vs)
    e = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in e['geom']:
        if isinstance(v, bmesh.types.BMVert): v.co.z += h
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return add(bm, m, loc, rot, bevel=bevel, sub=sub)

def text(t, size, m, loc, rot=(90, 0, 0), ext=.03, font=None):
    c = bpy.data.curves.new('tx', 'FONT'); c.body = t; c.size = size; c.extrude = ext; c.bevel_depth = ext*.3; c.align_x = 'CENTER'; c.align_y = 'CENTER'
    if font: c.font = bpy.data.fonts.load(font)
    c.materials.append(m if not isinstance(m, str) else mat(m))
    o = bpy.data.objects.new('tx', c); S.collection.objects.link(o); o.location = loc; o.rotation_euler = tuple(R(a) for a in rot); return o

LINE = (62, 28, 26)
def _ids():
    """Repaint every material a flat unique colour, so colour borders become ink lines."""
    seen = {}
    for o in list(bpy.context.scene.objects):
        d = getattr(o, 'data', None)
        if not hasattr(d, 'materials') or not len(d.materials): continue
        m = d.materials[0]
        if o.get('noline') or 'see' in m: o.hide_render = True; continue
        k = m.name + str(o.get('lid', ''))
        if k not in seen:
            n = len(seen)+1; c = ((n*97 % 251)/255, (n*57 % 241)/255, (n*151 % 239)/255, 1)
            e = bpy.data.materials.new('id'); e.use_nodes = True; nt = e.node_tree; nt.nodes.clear()
            em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = c; out = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0], out.inputs[0]); seen[k] = e
        d.materials[0] = seen[k]

def render(path, line=None):
    """line = (outer px, inner px, inner strength) adds illustrated ink outlines."""
    s = bpy.context.scene; os.makedirs(os.path.dirname(path), exist_ok=True)
    s.render.filepath = path; s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGBA' if s.render.film_transparent else 'RGB'
    bpy.ops.render.render(write_still=True)
    if not line: return
    import numpy as np
    from PIL import Image, ImageFilter
    idp = path[:-4]+'_id.png'; tr = s.render.film_transparent; w, h = s.render.resolution_x, s.render.resolution_y
    _ids(); s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'; s.render.resolution_x, s.render.resolution_y = w*2, h*2
    s.cycles.samples = 1; s.cycles.use_denoising = False; s.cycles.use_adaptive_sampling = False; s.cycles.filter_width = .01; s.render.filepath = idp; bpy.ops.render.render(write_still=True)
    a = np.asarray(Image.open(idp).convert('RGBA')).astype(int); os.remove(idp); a = a*(a[..., 3:] > 127)
    dx = np.zeros(a.shape[:2], bool); dx[:, 1:] |= np.abs(a[:, 1:]-a[:, :-1]).sum(-1) > 30; dx[1:] |= np.abs(a[1:]-a[:-1]).sum(-1) > 30
    def grow(m, px): 
        i = Image.fromarray((m*255).astype('uint8')); r = max(1, int(round(px*2)))
        for _ in range(r//2): i = i.filter(ImageFilter.MaxFilter(3))
        return np.asarray(i.resize((w, h), Image.LANCZOS)).astype(float)/255
    im = np.asarray(Image.open(path).convert('RGBA')).astype(float); ink = np.array(LINE, float)
    e = (grow(dx, line[1])*line[2])[..., None]; im[..., :3] = im[..., :3]*(1-e)+ink*e
    if tr and line[0]:
        big = np.asarray(Image.open(path).convert('RGBA').getchannel('A').resize((w*2, h*2), Image.LANCZOS)) > 36
        o = grow(big, line[0]); A = im[..., 3]/255; core = np.asarray(Image.fromarray((big*255).astype('uint8')).filter(ImageFilter.MinFilter(5)).resize((w, h), Image.LANCZOS)) > 250; o = np.where(core, 0, o)  # leave clear glass clear
        T = np.maximum(o, A); rgb = (im[..., :3]*A[..., None]+ink*(T-A)[..., None])/np.maximum(T, 1e-4)[..., None]; im[..., :3] = rgb; im[..., 3] = T*255
    Image.fromarray(im.clip(0, 255).astype('uint8')).convert('RGBA' if tr else 'RGB').save(path)
