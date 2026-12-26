"""Cuts the drawn pictures (art/*-source.png) into small transparent images for build.py.
Only needed again if the pictures change. Needs Pillow and numpy. Run: python art/prepare.py"""
from pathlib import Path
from PIL import Image, ImageFilter
import numpy as np
A = Path(__file__).parent

def cut(a, key, edge):
    """Remove a flat key colour ('pink' or 'blue') and clean the colour that bleeds into the outline."""
    a = a.astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    amount = lambda r, g, b: (np.minimum(r, b)-g if key == 'pink' else b-np.maximum(r, g))
    k = np.clip(amount(r, g, b)/245, 0, 1)
    solid = k > .7
    near = np.asarray(Image.fromarray((solid*255).astype('uint8')).filter(ImageFilter.MaxFilter(5))) > 0
    al = np.where(near, np.clip(1-k*1.3, 0, 1), 1); al[solid] = 0
    spill = near & (amount(r, g, b) > 25)
    a[spill] = edge
    if key == 'pink': a[(amount(r, g, b) > 45) & (g < 75) & ~solid] = edge      # dark leftovers in narrow gaps
    return Image.fromarray(np.dstack([a, al*255]).astype('uint8'), 'RGBA')

def trim(im):
    """Keep only the rows and columns that hold something bigger than a speck."""
    m = np.asarray(im)[..., 3] > 60
    y, x = np.nonzero(m.sum(1) > 3)[0], np.nonzero(m.sum(0) > 3)[0]
    return im.crop((int(x[0]), int(y[0]), int(x[-1])+1, int(y[-1])+1))

def save(im, name, size, q=88):
    im.thumbnail((size, size), Image.LANCZOS); im.save(A/f'{name}.webp', quality=q, method=6)
    print(name, im.size, (A/f'{name}.webp').stat().st_size//1024, 'KB')

load = lambda n: np.asarray(Image.open(A/f'{n}-source.png').convert('RGB'))
save(trim(cut(load('room'), 'pink', (62, 56, 50))), 'room', 830)
save(trim(Image.open(A/'portrait-source.png')), 'portrait', 440, 90)      # already transparent
sheet = load('calico'); ch, cw = sheet.shape[0]//3, sheet.shape[1]//2
for i, name in enumerate(['sleep', 'happy', 'walk1', 'walk2', 'paw', 'peek']):
    r, c = divmod(i, 2)
    im = trim(cut(sheet[r*ch:(r+1)*ch, c*cw:(c+1)*cw], 'pink', (62, 46, 40)))
    if name.startswith('walk'):                     # same box for both steps
        box = Image.new('RGBA', (370, 250)); box.paste(im, (370-10-im.width, 250-im.height)); im = box
    save(im, name, 240)
save(Image.open(A/'city-source.png').convert('RGB'), 'city', 1692, 86)      # sign and cat are part of the picture
