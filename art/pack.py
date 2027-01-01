"""Pack rendered PNGs into the game's WebP images + js/atlas.js (visible bounding boxes)."""
import sys, glob, os, json
from PIL import Image, ImageEnhance, ImageFilter
src, www = sys.argv[1], sys.argv[2]; box = {}
os.makedirs(f'{www}/img/i', exist_ok=True)
def go(f, size=None, q=88, punch=(1.12, 1.18), icon=False):
    n = os.path.basename(f)[:-4]; im = Image.open(f); a = im.getchannel('A') if im.mode == 'RGBA' else None
    rgb = im.convert('RGB')
    if punch: rgb = ImageEnhance.Brightness(rgb).enhance(punch[0]); rgb = ImageEnhance.Color(rgb).enhance(punch[1])
    if a: rgb.putalpha(a); im = rgb
    else: im = rgb
    if n[:2] == 'bg': im = im.filter(ImageFilter.GaussianBlur(im.width/900))  # soft depth of field
    if size: im.thumbnail((size, size), Image.LANCZOS)
    if a: b = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox() or (0, 0, *im.size); box[n] = [b[0], b[1], b[2]-b[0], b[3]-b[1]]
    im.save(f'{www}/img/{n}.webp', quality=q, method=5)
    if icon: c = im.crop(b); c.thumbnail((240, 240), Image.LANCZOS); c.save(f'{www}/img/i/{n}.webp', quality=q, method=5)  # trimmed copy for menus
for f in glob.glob(f'{src}/food2/*.png')+glob.glob(f'{src}/props/*.png')+glob.glob(f'{src}/items/*.png')+glob.glob(f'{src}/furn/*.png'): go(f, punch=None if os.path.basename(f)[:-4] in ('plate', 'plate_gold', 'bowl', 'basket', 'coffee') else (1.12, 1.18), icon=True)
for f in glob.glob(f'{src}/people/*.png')+glob.glob(f'{src}/bodies/*.png'): go(f, punch=(1.03, 1.1))
for f in glob.glob(f'{src}/final/*.png'):
    n = os.path.basename(f)
    if n == 'icon.png': continue
    go(f, q=86, punch=None if n[:2] in ('b5', 'ma') or n in ('counter5.png', 'pcounter5.png', 'pmap.png', 'bg5.png') else (1.05, 1.12))
m = json.load(open(f'{src}/final/map.json'))
open(f'{www}/js/atlas.js', 'w').write('const BOX='+json.dumps(box, separators=(',', ':'))+';\nconst MAPPOS='+json.dumps(m)+';\nconst MAPPOS_P='+json.dumps(json.load(open(f'{src}/final/pmap.json')))+';\n')
