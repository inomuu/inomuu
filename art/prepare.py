"""Cuts the two ChatGPT pictures into small transparent sprites and makes the small font.
Only needed again if the pictures change. Needs Pillow, numpy, fonttools, brotli.
Run: python art/prepare.py [path to ark-pixel latin woff2]"""
import sys, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
A = Path(__file__).parent

# room: remove the flat dark colour around it
im = Image.open(A/'room-source.png').convert('RGB')
fill = im.copy()
for p in ((0, 0), (1253, 0), (0, 1253), (1253, 1253)):
    ImageDraw.floodfill(fill, p, (255, 0, 255), thresh=26)
gone = (np.asarray(fill) == (255, 0, 255)).all(2)
alpha = Image.fromarray(np.where(gone, 0, 255).astype('uint8')).filter(ImageFilter.MinFilter(13)).filter(ImageFilter.MaxFilter(9))   # drops loose dark specks
# the room is a hexagon: cut along the straight outline round everything that is left
ys, xs = np.nonzero(np.asarray(alpha))
pts = sorted({(int(xs[ys == y].min()), int(y)) for y in np.unique(ys)} | {(int(xs[ys == y].max()), int(y)) for y in np.unique(ys)})
def half(points):
    h = []
    for q in points:
        while len(h) > 1 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1]) <= (h[-1][1]-h[-2][1])*(q[0]-h[-2][0]): h.pop()
        h.append(q)
    return h[:-1]
alpha = Image.new('L', im.size); ImageDraw.Draw(alpha).polygon(half(pts) + half(pts[::-1]), fill=255)
im.putalpha(alpha)
im = im.crop(im.getbbox()); print('room', im.size)
im.thumbnail((800, 800), Image.LANCZOS); im.save(A/'room.webp', quality=88, method=6)

# sprites: magenta background
names = ['portrait', 'sleep', 'happy', 'walk1', 'walk2', 'peek', 'blacksleep', 'paw', 'fish']
sheet = np.asarray(Image.open(A/'sprites-source.png').convert('RGB')).astype(float)
for i, name in enumerate(names):
    r, c = divmod(i, 3)
    a = sheet[r*418:(r+1)*418, c*418:(c+1)*418]
    pink = np.clip((np.minimum(a[..., 0], a[..., 2]) - a[..., 1]) / 250, 0, 1)
    solid = Image.fromarray(((pink > .8)*255).astype('uint8'))
    near = np.asarray(solid.filter(ImageFilter.MaxFilter(7))) > 0      # only touch the edge
    al = np.where(near, np.clip(1 - pink*1.25, 0, 1), 1)
    al[pink > .8] = 0
    col = np.where((near & (al > 0))[..., None], (a - (1-al)[..., None]*np.array([252, 2, 252])) / np.maximum(al, .15)[..., None], a)
    # edge pixels that still look pink become outline colour
    p2 = np.minimum(col[..., 0], col[..., 2]) - col[..., 1]
    col[near & (p2 > 90)] = (40, 30, 62)
    out = Image.fromarray(np.dstack([np.clip(col, 0, 255), al*255]).astype('uint8'), 'RGBA')
    out = out.crop(out.getchannel('A').point(lambda v: 255 if v > 60 else 0).getbbox())
    if name in ('walk1', 'walk2'):                                     # same box for both steps
        box = Image.new('RGBA', (320, 236)); box.paste(out, ((320-out.width)//2, 236-out.height)); out = box
    out = out.resize((out.width*2//3, out.height*2//3), Image.LANCZOS)
    out.save(A/f'{name}.webp', quality=90, method=6); print(name, out.size)

if len(sys.argv) > 1:
    from fontTools import subset
    from fontTools.ttLib import TTFont
    o = subset.Options(); o.flavor = 'woff2'; o.layout_features = []
    f = subset.load_font(sys.argv[1], o)
    s = subset.Subsetter(o); s.populate(unicodes=range(32, 127)); s.subset(f)
    subset.save_font(f, str(A/'pixel.woff2'), o)
    cm, hm, em = f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
    json.dump({chr(k): hm[v][0]/em for k, v in cm.items()}, open(A/'pixel-widths.json', 'w'))
