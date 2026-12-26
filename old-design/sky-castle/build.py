"""Puts live numbers on art/source.png, cuts it into clickable slices and writes README.md.
Needs Pillow. Run: python build.py"""
import re, sys, datetime, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

USER = 'inomuu'
ME = f'https://github.com/{USER}'
# Leave a link empty to take its button off the picture.
LINKS = {'GitHub': ME, 'Portfolio': '', 'Discord': '', 'Email': ''}
SHOW_ALL = '--all-buttons' in sys.argv      # preview only

HERE = Path(__file__).parent
W, H = 1672, 941
INK, BOLD = (58, 48, 108), (45, 35, 95)
SS = 4                                       # draw big, then shrink, for smooth edges

def get(url):
    q = urllib.request.Request(url, headers={'User-Agent': 'profile-page', 'Accept': 'text/html,application/json'})
    return urllib.request.urlopen(q, timeout=30).read().decode()

def numbers():
    import json
    page = get(f'https://github.com/users/{USER}/contributions')
    days = {}
    for tag in re.findall(r'<td[^>]*data-date[^>]*>', page):
        days[re.search(r'data-date="([^"]+)"', tag)[1]] = int(re.search(r'data-level="(\d)"', tag)[1])
    total = int(re.search(r'([\d,]+)\s+contributions?\s+in the last year', page)[1].replace(',', ''))
    if len(days) < 350: raise SystemExit('Could not read the contribution calendar; pictures left as they were.')
    best = run = 0
    for d in sorted(days):
        run = run + 1 if days[d] else 0
        best = max(best, run)
    return dict(days=days, total=total, active=sum(v > 0 for v in days.values()), best=best,
                repos=json.loads(get(f'https://api.github.com/users/{USER}'))['public_repos'])

def erase(im, x0, y0, x1, y1, vertical=False, pad=5):
    """Fill a box by blending the plain background on either side of it."""
    px = im.load()
    def avg(pts):
        c = [px[p] for p in pts]
        return [sum(v[i] for v in c) / len(c) for i in range(3)]
    if vertical:
        ends = [(avg([(min(W-1, max(0, x+k)), y0-1-j) for k in range(-6, 7) for j in range(pad)]),
                 avg([(min(W-1, max(0, x+k)), y1+j) for k in range(-6, 7) for j in range(pad)])) for x in range(x0, x1)]
    else:
        ends = [(avg([(x0-1-j, y+k) for k in range(-4, 5) for j in range(pad)]),
                 avg([(x1+j, y+k) for k in range(-4, 5) for j in range(pad)])) for y in range(y0, y1)]
    for y in range(y0, y1):
        for x in range(x0, x1):
            a, b = ends[x-x0] if vertical else ends[y-y0]
            t = (y-y0)/(y1-y0) if vertical else (x-x0)/(x1-x0)
            px[x, y] = tuple(round(a[i]*(1-t)+b[i]*t) for i in range(3))

def text(im, x, base, s, size, weight=500, fill=INK, anchor='ls'):
    f = ImageFont.truetype(str(HERE/f'art/m-plus-rounded-1c-latin-{weight}-normal.woff'), size*SS)
    m = Image.new('L', (im.width*SS, 60*SS))
    ImageDraw.Draw(m).text((x*SS, 40*SS), s, font=f, fill=255, anchor=anchor)
    m = m.resize((im.width, 60), Image.LANCZOS)
    im.paste(Image.new('RGB', m.size, fill), (0, base-40), m)

def paint(n):
    im = Image.open(HERE/'art/source.png').convert('RGB')
    # stats
    erase(im, 128, 745, 350, 860)
    for y, label, value in ((766, 'Best streak', f"{n['best']} days"), (795, 'Contributions', f"{n['total']:,}"),
                            (824, 'Public repos', str(n['repos'])), (853, 'Active days', str(n['active']))):
        text(im, 133, y, label, 19); text(im, 342, y, value, 19, anchor='rs')
    # contribution calendar: one column a week, Sunday at the top
    erase(im, 544, 771, 1535, 860, vertical=True, pad=2)
    first = datetime.date.fromisoformat(min(n['days']))
    first -= datetime.timedelta((first.weekday()+1) % 7)
    big = Image.new('RGBA', (1000*SS, 92*SS)); d = ImageDraw.Draw(big)
    shade = [(233, 222, 238), (203, 192, 236), (165, 150, 222), (124, 106, 196), (88, 70, 160)]
    cols = 1 + (datetime.date.fromisoformat(max(n['days'])) - first).days // 7
    px, py = 982/cols, 12.4
    for day, level in n['days'].items():
        k = (datetime.date.fromisoformat(day) - first).days
        x, y = (k//7)*px, (k % 7)*py
        d.rounded_rectangle([x*SS, y*SS, (x+px-3.2)*SS, (y+py-2.8)*SS], 2.6*SS, fill=shade[level])
    big = big.resize((1000, 92), Image.LANCZOS)
    im.paste(big, (550, 773), big)
    text(im, 1490, 760, f"{n['total']:,} in the last year", 17, fill=(118, 105, 160), anchor='rs')
    # card text
    erase(im, 794, 603, 1000, 652); text(im, 798, 622, 'Three in a row, where', 17); text(im, 798, 644, 'big eggs cover small ones.', 17)
    erase(im, 1329, 603, 1540, 652); text(im, 1333, 622, 'Hides data inside photos.', 17); text(im, 1333, 644, 'Forked from VocanicZ.', 17)
    return im

BUTTONS = {'GitHub': (318, 442), 'Portfolio': (442, 582), 'Discord': (582, 722), 'Email': (722, 848)}

def main():
    im = paint(numbers())
    for name, (a, b) in BUTTONS.items():
        if not LINKS[name] and not SHOW_ALL: erase(im, a+1, 424, b-1, 476, vertical=True, pad=3)
    eggy, imprint = 'https://inomuu.github.io/eggy-chess/', f'{ME}/ImPrint'
    row2 = [(0, 318, '', ME)] + [(a, b, k if LINKS[k] or SHOW_ALL else '', LINKS[k] or ME) for k, (a, b) in BUTTONS.items()] + [(848, W, '', ME)]
    bands = [(0, 350, [(0, W, "inomuu. Art and code: artist, computer science. A purple-haired girl and a white cat look at a castle in the sky.", ME)]),
             (350, 476, row2),
             (476, 716, [(0, 540, 'Tech stack: React, Next.js, TypeScript, Python, Figma, C#, Unity, Blender, Photoshop, Illustrator', ME),
                         (540, 1069, 'Play Eggy Chess', eggy), (1069, 1600, 'ImPrint on GitHub', imprint), (1600, W, '', ME)]),
             (716, H, [(0, W, 'GitHub stats and contribution activity', ME)])]
    out = HERE/'slices'
    html = []
    for r, (y0, y1, cells) in enumerate(bands, 1):
        line = ''
        for c, (a, b, alt, url) in enumerate(cells, 1):
            name = f'{r}-{c}.webp'
            im.crop((a, y0, b, y1)).save(out/name, quality=92, method=6)
            pc = int((b-a)/W*10000)/100
            line += f'<a href="{url}"><img src="slices/{name}" width="{pc:g}%" align="top" alt="{alt}"></a>'
        html.append(line)
    links = ' · '.join(f'[{k}]({v})' for k, v in LINKS.items() if v and k != 'GitHub')
    body = '<p>' + ''.join(html) + '</p>\n\n**[Play Eggy Chess](' + eggy + ')** · [Eggy Chess code](' + ME + '/eggy-chess) · [ImPrint](' + imprint + ')' + (' · ' + links if links else '') + '\n'
    (HERE/'README.md').write_text(body, encoding='utf8', newline='\n')
    im.save(HERE/'full.png') if '--full' in sys.argv else None

main()
