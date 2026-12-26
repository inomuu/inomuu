"""Draws every panel of the profile as an animated SVG (dark and light) and writes README.md.
Numbers come live from GitHub. Standard Python only. Run: python build.py
Edit the words in the block below."""
import base64, datetime, json, random, re, urllib.request
from html import escape
from pathlib import Path

USER = 'inomuu'
ME = f'https://github.com/{USER}'
EGGY = 'https://inomuu.github.io/eggy-chess/'

ABOUT = ('I study computer science and build **games**, **web apps** and **AI tools**. '
         'I like taking an idea the whole way myself, from the first rough version to something people can play.')
ABOUT_TAGS = ['Game development', 'Full-stack web', 'AI apps', 'Roblox', 'Unity']
QUESTS = [(['Raising a snow valley', 'and its bear boss'], 'Roblox + Luau'),
          (['Balancing a roguelite', 'with 24 heroes'], 'TypeScript'),
          (['Building a home', 'for AI characters'], 'Next.js + AI')]
# number, kind, name, two lines, tags, link ('' = private), colour
WORK = [('01', 'BOARD GAME', 'Eggy Chess', ['Three in a row with eggs in three sizes.', 'Big eggs cover small ones.'], ['Next.js', 'TypeScript', 'Solver'], EGGY, 'moss'),
        ('02', 'ROGUELITE', 'Etherblade', ['Anime fantasy battles in the browser,', 'where every pair of heroes has a combo.'], ['TypeScript', 'Browser game'], '', 'leaf'),
        ('03', 'ROBLOX RPG', 'Eternal Soul', ['Martial arts action with quests, parties,', 'clans and group dungeons.'], ['Luau', 'Roblox', 'Combat'], '', 'sky'),
        ('04', 'AI CHARACTERS', 'Mellow AI', ['A place to create characters', 'and chat with them.'], ['Next.js', 'AI'], '', 'rust')]
FEATS = [('Egg Master', 'Eggy Chess is live and playable', 'moss'), ('Full Party', '24 heroes playable in Etherblade', 'gold')]
TALK = ['HEY, THANKS FOR STOPPING BY!', 'I MAKE GAMES AND TOOLS.', 'MIND THE VINES ON YOUR WAY OUT.']
STACK = [('figma', 'FIGMA'), ('chatgpt', 'CHATGPT'), ('blender', 'BLENDER'), ('claude', 'CLAUDE'), ('robloxstudio', 'ROBLOX STUDIO'), ('unity', 'UNITY')]
HEADINGS = ['About', 'Right now', 'Selected work', 'Achievements', 'Activity', 'Before you go']

HERE = Path(__file__).parent
ART, OUT = HERE/'art', HERE/'panels'
W = 846
PIX = json.loads((ART/'pixel-widths.json').read_text())
THEMES = {
 'dark': dict(panel='#141d1b', panel2='#1c2925', line='#31443d', ink='#eef4ea', soft='#9db0a4', bar='#273630', leaf='#c3e052', moss='#74d391', sky='#6fc8f2', rust='#ee9a62', gold='#f2cf63', frame='#dfe8d8', paper='#ebe8d8', paperink='#2b3a32', cells=['#18231f', '#2f5238', '#4c8a45', '#86b83e', '#cfe765']),
 'light': dict(panel='#f7f9f1', panel2='#ebf0e1', line='#cdd8c3', ink='#22332c', soft='#586a5f', bar='#dde5d3', leaf='#567611', moss='#1c7742', sky='#17699a', rust='#a94d19', gold='#7d6008', frame='#3b5145', paper='#fbf8ea', paperink='#2b3a32', cells=['#e6ecdd', '#bcd6a0', '#8fbb66', '#5f963f', '#35692a'])}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
b64 = lambda f: base64.b64encode((ART/f).read_bytes()).decode()
FONT = b64('pixel.woff2')
C = {}                                             # colours of the theme being drawn

# ---------- live numbers
def numbers():
    q = urllib.request.Request(f'https://github.com/users/{USER}/contributions', headers={'User-Agent': 'profile-page'})
    page = urllib.request.urlopen(q, timeout=30).read().decode()
    days = {}
    for tag in re.findall(r'<td[^>]*data-date[^>]*>', page):
        days[re.search(r'data-date="([^"]+)"', tag)[1]] = int(re.search(r'data-level="(\d)"', tag)[1])
    if len(days) < 350: raise SystemExit('Could not read the contribution calendar; panels left as they were.')
    total = int(re.search(r'([\d,]+)\s+contributions?\s+in the last year', page)[1].replace(',', ''))
    return days, total

# ---------- drawing helpers
def width(s, size): return sum(PIX.get(c, .5) for c in s)*size
def px(x, y, s, size=12, fill='ink', anchor='start', extra=''):
    return f'<text class="p" x="{x:g}" y="{y:g}" font-size="{size}" fill="{C.get(fill, fill)}" text-anchor="{anchor}"{extra}>{escape(s)}</text>'
def tx(x, y, s, size=14, fill='soft', weight=400):
    return f'<text class="s" x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" fill="{C.get(fill, fill)}">{escape(s)}</text>'
def box(x, y, w, h, fill='panel', stroke='line', r=6, sw=1, extra=''):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{C.get(fill, fill)}" stroke="{C.get(stroke, stroke)}" stroke-width="{sw}"{extra}/>'
def bar(x, y, w, h, fill, extra=''):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{C.get(fill, fill)}"{extra}/>'
def art(name, x, y, w, h, extra=''):
    return f'<image x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" href="data:image/webp;base64,{b64(name + ".webp")}"{extra}/>'
def tags(x, y, names, fill='soft'):
    out = ''
    for n in names:
        w = width(n, 12) + 16
        out += box(x, y, w, 22, 'panel2', r=4) + px(x+8, y+15.5, n, 12, fill)
        x += w + 7
    return out
def paper(x, y, lines, size=12):
    w = max(width(s, size) for s in lines) + 24
    out = bar(x, y, w, len(lines)*19+14, 'paper', f' stroke="{C["paperink"]}" stroke-width="2"')
    return out + ''.join(px(x+12, y+21+i*19, s, size, 'paperink') for i, s in enumerate(lines)), w
def segments(x, y, w, colour, n=24):
    """A row of small blocks with a light running along it."""
    s = w/n
    return ''.join(bar(x+i*s, y, s-2, 4, colour, f' class="run" style="animation-delay:{i*.09:.2f}s"') for i in range(n))
GREENS = ('#3f6f35', '#5f9a3c', '#8fc145', '#c6dd5a')
def moss(x, y, w, seed, h=1, vines=True):
    """Bumpy pixel moss along the top edge of a panel, in a few patches, with vines hanging from it."""
    r = random.Random(seed); out = ''; i = 0
    while i < w-12:
        run = r.randrange(3, 9)*4
        if r.random() < .85*h:
            for k in range(0, run, 4):
                if i+k > w-6: break
                t = r.choice((4, 4, 8)); out += bar(x+i+k, y-t+3, 4, t+r.choice((0, 2, 4)), r.choice(GREENS))
            if r.random() < .3*h and vines: out += vine(x+min(i+run//2, w-10), y+4, r.randrange(3, 7), r.random())
        i += run+r.randrange(4, 12)*4
    return out
def grass(x, y, w, seed, h=.6):
    """Tufts of grass and a few flowers standing on the line y."""
    r = random.Random(seed); out = ''; i = 0
    while i < w-16:
        if r.random() < h:
            for k in range(r.randrange(3, 7)):
                t = r.choice((4, 8, 8, 12)); out += bar(x+i+k*4, y-t, 3, t, r.choice(GREENS))
            if r.random() < .3: out += bar(x+i+6, y-17, 5, 5, r.choice(('#f2cf63', '#f5f3e6', '#ee9a62')))
        i += r.randrange(6, 14)*4
    return out
def tree(x, y, size, seed):
    """A small pixel tree with its foot at x, y."""
    r = random.Random(seed); u = 5; out = bar(x-u, y-size*.5, u*2, size*.5, '#7a5a3c') + bar(x-u, y-size*.5, u, size*.5, '#5f452e')
    top = y-size; rows = int(size*.68/u)
    for j in range(rows):
        half = round((1-abs(j/rows-.55)*1.5)*size*.42/u) + r.randrange(0, 2)
        for i in range(-half, half+1):
            shade = 3-min(3, int(j/rows*2.4+(i > 0)*.9+r.random()*.9))
            out += bar(x+i*u-u/2, top+j*u, u+.3, u+.3, GREENS[shade])
    return f'<g class="sway2" style="animation-delay:-{r.random()*4:.1f}s">{out}</g>'
def vine(x, y, n, seed):
    r = random.Random(seed); out = bar(x, y, 2, n*6, GREENS[0])
    for k in range(n):
        side = -4 if k % 2 else 2
        out += bar(x+side, y+k*6+2, 4, 4, r.choice(GREENS[1:]))
    return f'<g class="sway" style="animation-delay:-{r.random()*4:.1f}s">{out}</g>'
CSS = '''.p{font-family:px,monospace}.s{font-family:%s}
@keyframes run{0%%,30%%,100%%{opacity:.28}8%%{opacity:1}}.run{animation:run 3s linear infinite}
@keyframes blink{0%%,100%%{opacity:1}50%%{opacity:.25}}.blink{animation:blink 2.4s ease-in-out infinite}
@keyframes breathe{0%%,100%%{transform:scaleY(1)}50%%{transform:scaleY(1.035)}}.breathe{animation:breathe 3.6s ease-in-out infinite;transform-box:fill-box;transform-origin:50%% 100%%}
@keyframes zzz{0%%{opacity:0;transform:translate(0,8px)}35%%{opacity:1}100%%{opacity:0;transform:translate(12px,-22px)}}.zzz{animation:zzz 3.6s ease-out infinite}
@keyframes float{0%%,100%%{transform:translateY(0)}50%%{transform:translateY(-6px)}}.float{animation:float 3s ease-in-out infinite}
@keyframes sway{0%%,100%%{transform:rotate(-2.5deg)}50%%{transform:rotate(2.5deg)}}.sway2{animation:sway2 6s ease-in-out infinite;transform-box:fill-box;transform-origin:50%% 100%%}@keyframes sway2{0%%,100%%{transform:skewX(-.8deg)}50%%{transform:skewX(.8deg)}}.sway{animation:sway 5s ease-in-out infinite;transform-box:fill-box;transform-origin:50%% 0}
@keyframes grow{from{transform:scaleX(0)}}.grow{animation:grow 1.6s cubic-bezier(.2,.8,.2,1) both;transform-box:fill-box;transform-origin:0 50%%}
''' % SANS
def save(name, theme, w, h, body, title, css='', pixel=True):
    font = f"@font-face{{font-family:px;src:url(data:font/woff2;base64,{FONT}) format('woff2')}}" if pixel else ''
    still = '@media (prefers-reduced-motion:reduce){*{animation:none!important}.moves{display:none}}'
    (OUT/f'{name}-{theme}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{escape(title)}</title>'
        f'<style>{font}{CSS}{css}{still}</style>{body}</svg>', encoding='utf8', newline='\n')

# ---------- panels
def intro(t):
    note, w = paper(110, 14, ['WELCOME! MY HUMAN BUILDS GAMES,', 'I SUPERVISE.'])
    save('intro', t, W, 92, art('paw', 14, 2, 78, 84, ' class="breathe"') + note +
         f'<path d="M110 30l-12 6 12 6z" fill="{C["paper"]}"/><path d="M0 85H{W}" stroke="{C["line"]}" stroke-width="2" stroke-dasharray="7 6"/>' + tree(790, 85, 74, 5) + tree(738, 85, 50, 6) + tree(690, 85, 34, 9) + grass(400, 85, 440, 7), 'The calico cat says hello')

def hero(t, total):
    level = int(total**.5); lo, hi = level**2, (level+1)**2
    x, w = 424, 420
    b = art('room', 0, 8, 414, 414)
    b += '<g class="float">' + box(8, 18, 92, 38, '#0d1117', '#4fe0a8', r=2, sw=2) + px(54, 34, '+10 XP', 12, '#4fe0a8', 'middle') + px(54, 49, 'GAME DEV', 12, '#ffd166', 'middle') + '</g>'
    b += box(x, 14, w-2, 402, r=10) + moss(x+215, 14, w-230, 3)
    b += px(x+24, 46, 'COMPUTER SCIENCE / GAMES', 12, 'soft') + px(x+24, 92, 'INOMUU', 48, 'ink')
    b += tx(x+24, 122, 'I turn ideas into games and tools', 15, 'ink') + tx(x+24, 143, 'through code and curiosity.', 15, 'ink')
    s = 'Now making: a Roblox action RPG'
    b += box(x+24, 160, width(s, 12)+42, 26, 'panel2', 'moss', r=13) + f'<circle class="blink" cx="{x+40}" cy="173" r="4" fill="{C["moss"]}"/>' + px(x+52, 177.5, s, 12, 'moss')
    b += tags(x+24, 198, ['Games', 'Web', 'AI', 'Roblox', 'Unity'])
    b += box(x+24, 236, w-50, 78, 'panel2', 'frame', r=6, sw=2)
    b += px(x+40, 258, f'LV {level}', 12, 'ink') + px(x+w-42, 258, f'EXP {total:,}', 12, 'ink', 'end')
    full = w-82
    b += bar(x+40, 267, full, 10, 'bar') + bar(x+40, 267, max(4, full*(total-lo)/(hi-lo)), 10, 'moss', ' class="grow"')
    b += px(x+40, 300, 'NEXT LV UP', 12, 'soft') + px(x+w-42, 300, f'{hi-total}', 12, 'gold', 'end')
    b += box(x+24, 328, 72, 72, 'paper', 'line', r=4) + art('happy', x+28, 331, 64, 66)
    b += px(x+110, 345, 'CALICO CAT  LV 99', 12, 'ink')
    for i, (n, part, col, word) in enumerate((('HUNGER', 1, 'rust', 'ALWAYS'), ('SLEEP', .82, 'moss', 'OK'))):
        y = 368 + i*22
        b += px(x+110, y, n, 12, 'soft') + bar(x+166, y-9, 156, 9, 'bar') + bar(x+166, y-9, 156*part, 9, col, ' class="grow"') + px(x+w-26, y, word, 12, col, 'end')
    b += grass(x+110, 415, w-130, 44, .7)
    save('hero', t, W, 424, b, f'inomuu, computer science and games. Level {level} with {total} contributions in the last year.')

def stack(t):
    n = len(STACK); names = [width(x, 12) for _, x in STACK]; pad = (W-10*(n-1)-sum(names)-42*n)/n; b = ''; x = 0
    for i, (k, name) in enumerate(STACK):
        size = 12; w = names[i]+42+pad
        icon = base64.b64encode((ART/f'icons/{k}.svg').read_bytes()).decode()
        whole = 34+8+width(name, size); left = x+(w-whole)/2
        b += box(x+1, 9, w-2, 54, r=8) + moss(x+8, 9, w-16, i+20, .8, False)
        b += f'<rect x="{left:.1f}" y="19" width="34" height="34" rx="7" fill="#f4f5ec"/><image x="{left+5:.1f}" y="24" width="24" height="24" href="data:image/svg+xml;base64,{icon}"/>'
        b += px(left+42, 40.5, name, size, 'ink'); x += w+10
    save('stack', t, W, 72, b, 'Tools: ' + ', '.join(n for _, n in STACK))

def heading(t, i, name):
    x = 40 + len(name)*13.5 + 26
    b = px(0, 28, f'{i:02d} /', 12, 'moss') + f'<text class="s" x="40" y="30" font-size="23" font-weight="700" fill="{C["ink"]}">{escape(name)}</text>'
    b += bar(x, 22, W-x, 1, 'line') + moss(x+30, 23, W-x-40, i+40, .45) + f'<g class="slide">{bar(x, 21, 60, 3, "leaf")}</g>'
    save(f'h{i}', t, W, 44, b, name, f'@keyframes slide{{0%{{transform:none}}50%{{transform:translateX({W-x-60:.0f}px)}}100%{{transform:none}}}}.slide{{animation:slide 9s ease-in-out infinite}}')

def about_tags(t):
    save('about', t, W, 30, tags(0, 3, ABOUT_TAGS), ', '.join(ABOUT_TAGS))

def quests(t):
    cw = 270; b = ''
    note, w = paper(0, 0, ['OCCUPIED.'])
    b += art('peek', 712, 4, 92, 64) + f'<g transform="translate({690-w:.0f} 16)">{note}</g>'
    for i, (title, tool) in enumerate(QUESTS):
        x = 1 + i*(cw+17)
        b += box(x, 65, cw, 136, r=4) + moss(x+80, 65, cw-90 if i < 2 else 20, i+60) + bar(x+16, 58, width('QUEST', 12)+16, 15, 'gold') + px(x+24, 70, 'QUEST', 12, '#20152f' if t == 'dark' else '#fff')
        b += tx(x+18, 102, title[0], 17, 'ink', 600) + tx(x+18, 124, title[1], 17, 'ink', 600) + px(x+18, 153, tool, 12, 'soft')
        b += segments(x+18, 176, cw-36, 'gold', 18)
    save('quests', t, W, 204, b, 'Right now: ' + '; '.join(' '.join(q[0]) for q in QUESTS))

def work(t, i, item):
    num, kind, name, lines, tg, link, col = item
    w = 416; state = 'PLAY >' if link else 'PRIVATE'
    sw = width(state, 12) + 18
    b = '<g transform="translate(0 8)">' + box(1, 1, w-2, 176, r=8) + moss(190, 1, w-205, i+70, .8, False) + px(20, 32, f'{num} / {kind}', 12, col)
    b += box(w-20-sw, 16, sw, 24, 'panel2', col if link else 'line', r=4) + px(w-11-sw, 32.5, state, 12, col if link else 'soft')
    b += tx(20, 66, name, 21, 'ink', 700) + tx(20, 91, lines[0], 14.5) + tx(20, 111, lines[1], 14.5) + tags(20, 124, tg) + segments(20, 161, w-40, col) + '</g>'
    save(f'work{i}', t, w, 186, b, f'{name}: {" ".join(lines)} {"Playable" if link else "Private project"}.')

def feats(t):
    b = ''
    for i, (name, line, col) in enumerate(FEATS):
        x = 1 + i*430
        b += box(x, 7, 414, 78, r=8) + moss(x+230, 7, 170, i+81)
        # medal: pixel shield with a star
        b += f'<g transform="translate({x+20} 22)"><path d="M0 0H44V28H38V36H30V44H14V36H6V28H0Z" fill="{C[col]}"/><path d="M5 5H39V25H33V32H27V39H17V32H11V25H5Z" fill="{C["panel2"]}"/><path class="blink" d="M20 9h4v7h8v4h-4v4h2v6h-4v-3h-8v3h-4v-6h2v-4h-4v-4h8z" fill="{C[col]}"/></g>'
        b += px(x+82, 32, 'ACHIEVEMENT UNLOCKED', 12, col) + tx(x+82, 53, name, 17, 'ink', 700) + tx(x+82, 72, line, 13.5)
    b += box(216, 98, 414, 78, 'panel2', 'rust', r=8, sw=2, extra=' stroke-dasharray="6 5"') + art('sleep', 230, 109, 78, 48, ' class="breathe"')
    b += px(322, 123, 'SECRET ACHIEVEMENT', 12, 'rust') + tx(322, 144, 'Nap Master', 17, 'ink', 700) + tx(322, 163, 'Calico cat, undefeated since forever', 13.5)
    save('feats', t, W, 180, b, 'Achievements: ' + '; '.join(f'{a}, {c}' for a, c, _ in FEATS) + '; Nap Master, the calico cat')

def activity(t, days, total):
    first = datetime.date.fromisoformat(min(days)); first -= datetime.timedelta((first.weekday()+1) % 7)
    level = {}
    for d, v in days.items():
        k = (datetime.date.fromisoformat(d)-first).days; level[k//7, k % 7] = v
    cols = max(c for c, _ in level)+1
    p = (W-4)/cols; s = p-3; top = 34
    # the snake walks from food to nearest food, one square at a time
    todo = {k for k, v in level.items() if v}; pos = (-1, 3); path = [pos]; eaten = {}
    while todo:
        goal = min(todo, key=lambda k: (abs(k[0]-pos[0])+abs(k[1]-pos[1]), k))
        while pos != goal:
            dx, dy = goal[0]-pos[0], goal[1]-pos[1]
            pos = (pos[0]+(dx > 0)-(dx < 0), pos[1]) if dx else (pos[0], pos[1]+(dy > 0)-(dy < 0))
            path.append(pos)
            if pos in todo: todo.discard(pos); eaten[pos] = len(path)-1
    path += [(pos[0]+i, pos[1]) for i in range(1, cols-pos[0]+6)]
    n = len(path)-1; hold = 14; dur = (n+hold)*.13
    at = lambda i: i/(n+hold)
    xy = lambda c: (2+c[0]*p, top+c[1]*p)
    b = px(0, 16, f'{total:,} CONTRIBUTIONS IN THE LAST YEAR', 12, 'soft')
    b += px(W, 16, f'{sum(v > 0 for v in days.values())} ACTIVE DAYS', 12, 'leaf', 'end')
    for c, v in sorted(level.items()):
        x, y = xy(c)
        eat = (f'<animate attributeName="fill" calcMode="discrete" dur="{dur:.2f}s" repeatCount="indefinite" keyTimes="0;{at(eaten[c]):.4f}" values="{C["cells"][v]};{C["cells"][0]}"/>' if c in eaten else '')
        b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{s:.1f}" rx="2" fill="{C["cells"][v]}"' + (f'>{eat}</rect>' if eat else '/>')
    body = ''
    for k in range(5, -1, -1):                      # tail first, head on top
        spots = [path[max(0, i-k)] for i in range(n+1)]
        # keep only corners so the file stays small
        keep = [i for i in range(n+1) if i in (0, n) or not (spots[i][0]-spots[i-1][0] == spots[i+1][0]-spots[i][0] and spots[i][1]-spots[i-1][1] == spots[i+1][1]-spots[i][1])]
        vals = ';'.join('%.1f %.1f' % xy(spots[i]) for i in keep) + ';%.1f %.1f' % xy(spots[n])
        times = ';'.join(f'{at(i):.5f}' for i in keep) + ';1'
        q = s - k*.9; o = (s-q)/2
        eye = f'<rect x="{s*.6:.1f}" y="{s*.25:.1f}" width="2.6" height="2.6" fill="#10201c"/>' if k == 0 else ''
        body += f'<g><rect x="{o:.1f}" y="{o:.1f}" width="{q:.1f}" height="{q:.1f}" rx="2.5" fill="{C["sky"]}" opacity="{1-k*.09:.2f}"/>{eye}<animateTransform attributeName="transform" type="translate" dur="{dur:.2f}s" repeatCount="indefinite" values="{vals}" keyTimes="{times}"/></g>'
    b += f'<g class="moves">{body}</g>'
    y = top+7*p+14
    b += bar(2, y, W-4, 7, 'bar') + f'<rect class="moves" x="2" y="{y:.1f}" width="0" height="7" fill="{C["sky"]}"><animate attributeName="width" dur="{dur:.2f}s" repeatCount="indefinite" values="0;{W-4};{W-4}" keyTimes="0;{at(max(eaten.values(), default=1)):.4f};1"/></rect>'
    # the cat walks past underneath
    gy = y+90
    b += f'<path d="M0 {gy:.0f}H{W}" stroke="{C["line"]}" stroke-width="2" stroke-dasharray="7 6"/>' + ''.join(tree(a, gy, h, a) for a, h in ((40, 72), (92, 46), (250, 58), (430, 76), (486, 44), (640, 54), (770, 78), (818, 50))) + grass(0, gy, W, 12, .8) + f'<g class="walk"><g class="s1">{art("walk1", 0, gy-68, 96, 71)}</g><g class="s2">{art("walk2", 0, gy-68, 96, 71)}</g></g>'
    css = f'@keyframes walk{{from{{transform:translateX(-110px)}}to{{transform:translateX({W+10}px)}}}}.walk{{animation:walk 16s linear infinite}}@keyframes s1{{0%,49.9%{{opacity:1}}50%,100%{{opacity:0}}}}.s1{{animation:s1 .5s infinite}}.s2{{opacity:0;animation:s1 .5s -.25s infinite}}'
    save('activity', t, W, round(gy+4), b, f'{total} contributions in the last year, being eaten by a snake', css)

def talk(t):
    b = box(2, 22, W-4, 168, 'panel', 'frame', r=8, sw=3) + moss(330, 22, W-350, 91, 1.1) + box(22, 44, 160, 143, 'panel2', 'gold', r=4, sw=2)
    b += art('portrait', 12, 10, 180, 178)
    b += px(212, 66, 'INOMUU', 24, 'gold')
    css = ''; T = 13
    clock = .5
    for i, s in enumerate(TALK):
        y = 98 + i*30; w = width(s, 24); size = 24
        if w > W-244: size = 12*(W-244)/w*2; w = W-244
        d = len(s)*.055
        b += px(212, y, s, f'{size:g}', 'ink') + f'<rect class="c{i}" x="211" y="{y-22}" width="{w+8:.0f}" height="29" fill="{C["panel"]}" opacity="0"/>'
        # a cover the colour of the box slides off letter by letter
        css += f'@keyframes c{i}{{0%{{opacity:1;transform:none;animation-timing-function:step-end}}{clock/T*100:.2f}%{{opacity:1;transform:none;animation-timing-function:steps({len(s)})}}{(clock+d)/T*100:.2f}%{{opacity:1;transform:scaleX(0)}}100%{{opacity:1;transform:scaleX(0)}}}}.c{i}{{transform-box:fill-box;transform-origin:100% 0;animation:c{i} {T}s infinite}}'
        clock += d+.35
    b += f'<path class="blink" d="M{W-36} 168h14l-7 9z" fill="{C["gold"]}"/>'
    b += grass(214, 188, W-294, 33, .55)
    save('talk', t, W, 194, b, ' '.join(TALK), css)

def city(t):
    h = 330
    b = f'<defs><clipPath id="r"><rect width="{W}" height="{h}" rx="10"/></clipPath></defs><g clip-path="url(#r)">{art("city", 0, h-363, W, 363)}'
    for i in range(16):                             # leaves drifting past
        r = random.Random(i)
        b += f'<rect class="leaf" style="animation-delay:-{r.random()*14:.1f}s;animation-duration:{11+r.random()*7:.1f}s" x="{r.randrange(-60, W-60)}" y="{r.randrange(-60, 120)}" width="5" height="5" fill="{r.choice(GREENS[1:])}"/>'
    b += '</g>' + art('sleep', 470, h-92, 116, 72, ' class="breathe"')
    for i, (x, z) in enumerate(((560, 12), (572, 24))):
        b += f'<g class="zzz" style="animation-delay:{i*1.4:.1f}s">' + px(x, h-98, 'Z', z, '#22332c') + '</g>'
    b += paper(20, 20, ['END OF THE TOUR.', 'THE CAT WENT TO SLEEP.', '(IT WAS ALREADY ASLEEP.)'])[0]
    save('city', t, W, h, b, 'A flooded, overgrown city. End of the tour. The cat went to sleep.',
         '@keyframes leaf{from{transform:translate(0,0)}to{transform:translate(190px,330px)}}.leaf{animation:leaf 14s linear infinite}')

# ---------- page
def pic(name, alt, w='100%', link=''):
    s = (f'<picture><source media="(prefers-color-scheme: light)" srcset="panels/{name}-light.svg">'
         f'<img src="panels/{name}-dark.svg" width="{w}" alt="{escape(alt)}"></picture>')
    return f'<a href="{link}">{s}</a>' if link else s

def page(total):
    P = lambda s: f'<p align="center">{s}</p>\n'
    H = lambda i, n: f'<p>{pic(f"h{i}", n)}</p>\n'
    out = [P(pic('intro', 'The calico cat says: Welcome! My human builds games, I supervise.')),
           P(pic('hero', 'inomuu. Computer science and games. I turn ideas into games and tools through code and curiosity.')),
           P(pic('stack', 'Tools: ' + ', '.join(n for _, n in STACK))),
           H(1, HEADINGS[0]), ABOUT + '\n', f'<p>{pic("about", ", ".join(ABOUT_TAGS))}</p>\n',
           H(2, HEADINGS[1]), P(pic('quests', '; '.join(' '.join(q[0]) for q in QUESTS))),
           H(3, HEADINGS[2])]
    cards = [pic(f'work{i}', f'{w[2]}: {" ".join(w[3])} {"Play it" if w[5] else "Private project"}', '49%', w[5]) for i, w in enumerate(WORK, 1)]
    out += [P(' '.join(cards[i:i+2])) for i in range(0, len(cards), 2)]
    out += [H(4, HEADINGS[3]), P(pic('feats', '; '.join(f'{a}: {c}' for a, c, _ in FEATS) + '; Nap Master: the calico cat')),
            H(5, HEADINGS[4]), P(pic('activity', f'{total:,} contributions in the last year')),
            H(6, HEADINGS[5]), P(pic('talk', ' '.join(TALK))),
            P(pic('city', 'A flooded, overgrown city. End of the tour. The cat went to sleep.'))]
    (HERE/'README.md').write_text('\n'.join(out), encoding='utf8', newline='\n')

def main():
    days, total = numbers()
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob('*.svg'): f.unlink()
    for t, colours in THEMES.items():
        C.clear(); C.update(colours)
        intro(t); hero(t, total); stack(t); about_tags(t); quests(t); feats(t); activity(t, days, total); talk(t); city(t)
        for i, n in enumerate(HEADINGS, 1): heading(t, i, n)
        for i, w in enumerate(WORK, 1): work(t, i, w)
    page(total)
    print(f'{total} contributions, {sum(f.stat().st_size for f in OUT.iterdir())//1024} KB of panels')

main()
