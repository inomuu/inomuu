"""Draws every panel of the profile as an animated SVG (dark and light) and writes README.md.
Numbers come live from GitHub. Standard Python only. Run: python build.py
Edit the words in the block below."""
import base64, datetime, json, re, sys, urllib.request
from html import escape
from pathlib import Path

USER = 'inomuu'
ME = f'https://github.com/{USER}'
EGGY = 'https://inomuu.github.io/eggy-chess/'

ABOUT = ('I started with digital illustration and grew into **UI/UX**, **full-stack web** and **game development**. '
         'I like taking an idea the whole way myself: the drawing, the interface, the code and the game feel.')
ABOUT_TAGS = ['Illustration', 'UI / UX', 'Full-stack', 'Game design', 'Pixel art', 'Unity', 'Roblox']
QUESTS = [(['Raising a snow valley', 'and its bear boss'], 'Roblox + Luau'),
          (['Balancing a roguelite', 'with 24 heroes'], 'TypeScript'),
          (['Teaching characters', 'to chat in Thai'], 'Next.js + AI')]
# number, kind, name, two lines, tags, link ('' = private), colour
WORK = [('01', 'BOARD GAME', 'Eggy Chess', ['Three in a row with eggs in three sizes.', 'Big eggs cover small ones.'], ['Next.js', 'TypeScript', 'Solver'], EGGY, 'mint'),
        ('02', 'PIXEL ROGUELITE', 'Etherblade', ['Anime fantasy battles in the browser,', 'where every pair of heroes has a combo.'], ['TypeScript', 'Pixel art'], '', 'lilac'),
        ('03', 'ROBLOX RPG', 'Eternal Soul', ['Martial arts action with quests, parties,', 'clans and group dungeons.'], ['Luau', 'Roblox', 'Combat'], '', 'sky'),
        ('04', 'AI CHARACTERS', 'Mellow AI', ['Thai-first place to create characters', 'and chat with them.'], ['Next.js', 'AI', 'Thai'], '', 'pink')]
FEATS = [('Egg Master', 'Eggy Chess is live and playable', 'mint'), ('Full Party', '24 heroes drawn for Etherblade', 'gold')]
TALK = ['HEY, THANKS FOR STOPPING BY!', 'I MAKE GAMES, TOOLS AND PICTURES.', 'PICK A DOOR BELOW AND LOOK AROUND.']
BUTTONS = [('github', 'GITHUB', ME), ('repos', 'PROJECTS', ME + '?tab=repositories'), ('play', 'PLAY', EGGY)]
STACK = 'typescript react nextjs javascript nodejs tailwindcss python csharp unity threejs blender figma photoshop illustrator'.split()

HERE = Path(__file__).parent
ART, OUT = HERE/'art', HERE/'panels'
W = 846
PIX = json.loads((ART/'pixel-widths.json').read_text())
THEMES = {
 'dark': dict(panel='#161b22', panel2='#1c2130', line='#30363d', ink='#f0f3f8', soft='#9aa4b2', bar='#2b3140', lilac='#b79cf7', mint='#4fe0a8', sky='#58c4f5', pink='#ff9cc2', gold='#ffd166', frame='#f0f3f8', paper='#f6ead4', paperink='#3a2b55', cells=['#1b2130', '#3f3566', '#6650a8', '#8f73dd', '#c4aaff']),
 'light': dict(panel='#fbf9ff', panel2='#f3eefc', line='#d8cfec', ink='#2d235f', soft='#665d86', bar='#e4dcf3', lilac='#7a55d6', mint='#0f8a5f', sky='#1476ab', pink='#c23f78', gold='#94650a', frame='#2d235f', paper='#fff3dc', paperink='#3a2b55', cells=['#ebe5f5', '#cbbcf0', '#a48be3', '#7a5bcf', '#50349c'])}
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
CSS = '''.p{font-family:px,monospace}.s{font-family:%s}
@keyframes run{0%%,30%%,100%%{opacity:.28}8%%{opacity:1}}.run{animation:run 3s linear infinite}
@keyframes blink{0%%,100%%{opacity:1}50%%{opacity:.25}}.blink{animation:blink 2.4s ease-in-out infinite}
@keyframes breathe{0%%,100%%{transform:scaleY(1)}50%%{transform:scaleY(1.035)}}.breathe{animation:breathe 3.6s ease-in-out infinite;transform-box:fill-box;transform-origin:50%% 100%%}
@keyframes zzz{0%%{opacity:0;transform:translate(0,8px)}35%%{opacity:1}100%%{opacity:0;transform:translate(12px,-22px)}}.zzz{animation:zzz 3.6s ease-out infinite}
@keyframes float{0%%,100%%{transform:translateY(0)}50%%{transform:translateY(-6px)}}.float{animation:float 3s ease-in-out infinite}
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
    note, w = paper(110, 14, ['WELCOME! MY HUMAN DRAWS AND CODES,', 'I SUPERVISE.'])
    save('intro', t, W, 92, art('paw', 14, 4, 74, 80, ' class="breathe"') + note +
         f'<path d="M110 30l-12 6 12 6z" fill="{C["paper"]}"/><path d="M0 85H{W}" stroke="{C["line"]}" stroke-width="2" stroke-dasharray="7 6"/>', 'The white cat says hello')

def hero(t, total):
    level = int(total**.5); lo, hi = level**2, (level+1)**2
    x, w = 424, 420
    b = art('room', 2, 12, 402, 408)
    b += '<g class="float">' + box(300, 12, 92, 38, '#0d1117', '#4fe0a8', r=2, sw=2) + px(346, 28, '+10 XP', 12, '#4fe0a8', 'middle') + px(346, 43, 'PIXEL ART', 12, '#ffd166', 'middle') + '</g>'
    b += box(x, 14, w-2, 402, r=10)
    b += px(x+24, 46, 'ARTIST / COMPUTER SCIENCE', 12, 'soft') + px(x+24, 92, 'INOMUU', 48, 'ink')
    b += tx(x+24, 122, 'I turn ideas into games, tools and pictures', 15, 'ink') + tx(x+24, 143, 'through code, design and curiosity.', 15, 'ink')
    s = 'Now making: a Roblox action RPG'
    b += box(x+24, 160, width(s, 12)+42, 26, 'panel2', 'mint', r=13) + f'<circle class="blink" cx="{x+40}" cy="173" r="4" fill="{C["mint"]}"/>' + px(x+52, 177.5, s, 12, 'mint')
    b += tags(x+24, 198, ['Art', 'Games', 'Web', 'UI / UX', 'Thai + English'])
    b += box(x+24, 236, w-50, 78, 'panel2', 'frame', r=6, sw=2)
    b += px(x+40, 258, f'LV {level}', 12, 'ink') + px(x+w-42, 258, f'EXP {total:,}', 12, 'ink', 'end')
    full = w-82
    b += bar(x+40, 267, full, 10, 'bar') + bar(x+40, 267, max(4, full*(total-lo)/(hi-lo)), 10, 'mint', ' class="grow"')
    b += px(x+40, 300, 'NEXT LV UP', 12, 'soft') + px(x+w-42, 300, f'{hi-total}', 12, 'gold', 'end')
    b += box(x+24, 328, 72, 72, 'paper', 'line', r=4) + art('happy', x+30, 332, 60, 65)
    b += px(x+110, 345, 'WHITE CAT  LV 99', 12, 'ink')
    for i, (n, part, col, word) in enumerate((('HUNGER', 1, 'pink', 'ALWAYS'), ('SLEEP', .82, 'mint', 'OK'))):
        y = 368 + i*22
        b += px(x+110, y, n, 12, 'soft') + bar(x+166, y-9, 156, 9, 'bar') + bar(x+166, y-9, 156*part, 9, col, ' class="grow"') + px(x+w-26, y, word, 12, col, 'end')
    save('hero', t, W, 424, b, f'inomuu, artist and computer scientist. Level {level} with {total} contributions in the last year.')

def stack(t):
    n = len(STACK); step = W/n; s = 50; b = ''
    for i, k in enumerate(STACK):
        x = i*step + (step-s)/2
        icon = base64.b64encode((ART/f'icons/{k}.svg').read_bytes()).decode()
        tile = '#ffffff' if k in ('nextjs', 'threejs', 'unity') else '#242938'
        b += f'<rect x="{x:.1f}" y="5" width="{s}" height="{s}" rx="11" fill="{tile}" stroke="{C["line"]}"/><image x="{x+10:.1f}" y="15" width="30" height="30" href="data:image/svg+xml;base64,{icon}"/>'
    save('stack', t, W, 60, b, 'Tools: ' + ', '.join(STACK), pixel=False)

def heading(t, i, name):
    x = 40 + len(name)*13.5 + 26
    b = px(0, 28, f'{i:02d} /', 12, 'mint') + f'<text class="s" x="40" y="30" font-size="23" font-weight="700" fill="{C["ink"]}">{escape(name)}</text>'
    b += bar(x, 22, W-x, 1, 'line') + f'<g class="slide">{bar(x, 21, 60, 3, "lilac")}</g>'
    save(f'h{i}', t, W, 44, b, name, f'@keyframes slide{{0%{{transform:none}}50%{{transform:translateX({W-x-60:.0f}px)}}100%{{transform:none}}}}.slide{{animation:slide 9s ease-in-out infinite}}')

def about_tags(t):
    save('about', t, W, 30, tags(0, 3, ABOUT_TAGS), ', '.join(ABOUT_TAGS))

def quests(t):
    cw = 270; b = ''
    note, w = paper(0, 0, ['OCCUPIED.'])
    b += art('peek', 706, 8, 88, 58) + f'<g transform="translate({690-w:.0f} 16)">{note}</g>'
    for i, (title, tool) in enumerate(QUESTS):
        x = 1 + i*(cw+17)
        b += box(x, 65, cw, 136, r=4) + bar(x+16, 58, width('QUEST', 12)+16, 15, 'gold') + px(x+24, 70, 'QUEST', 12, '#20152f' if t == 'dark' else '#fff')
        b += tx(x+18, 102, title[0], 17, 'ink', 600) + tx(x+18, 124, title[1], 17, 'ink', 600) + px(x+18, 153, tool, 12, 'soft')
        b += segments(x+18, 176, cw-36, 'gold', 18)
    save('quests', t, W, 204, b, 'Right now: ' + '; '.join(' '.join(q[0]) for q in QUESTS))

def work(t, i, item):
    num, kind, name, lines, tg, link, col = item
    w = 416; state = 'PLAY >' if link else 'PRIVATE'
    sw = width(state, 12) + 18
    b = box(1, 1, w-2, 176, r=8) + px(20, 32, f'{num} / {kind}', 12, col)
    b += box(w-20-sw, 16, sw, 24, 'panel2', col if link else 'line', r=4) + px(w-11-sw, 32.5, state, 12, col if link else 'soft')
    b += tx(20, 66, name, 21, 'ink', 700) + tx(20, 91, lines[0], 14.5) + tx(20, 111, lines[1], 14.5) + tags(20, 124, tg) + segments(20, 161, w-40, col)
    save(f'work{i}', t, w, 178, b, f'{name}: {" ".join(lines)} {"Playable" if link else "Private project"}.')

def feats(t):
    b = ''
    for i, (name, line, col) in enumerate(FEATS):
        x = 1 + i*430
        b += box(x, 1, 414, 78, r=8)
        # medal: pixel shield with a star
        b += f'<g transform="translate({x+20} 16)"><path d="M0 0H44V28H38V36H30V44H14V36H6V28H0Z" fill="{C[col]}"/><path d="M5 5H39V25H33V32H27V39H17V32H11V25H5Z" fill="{C["panel2"]}"/><path class="blink" d="M20 9h4v7h8v4h-4v4h2v6h-4v-3h-8v3h-4v-6h2v-4h-4v-4h8z" fill="{C[col]}"/></g>'
        b += px(x+82, 26, 'ACHIEVEMENT UNLOCKED', 12, col) + tx(x+82, 47, name, 17, 'ink', 700) + tx(x+82, 66, line, 13.5)
    b += box(216, 92, 414, 78, 'panel2', 'pink', r=8, sw=2, extra=' stroke-dasharray="6 5"') + art('sleep', 232, 106, 72, 47, ' class="breathe"')
    b += px(322, 117, 'SECRET ACHIEVEMENT', 12, 'pink') + tx(322, 138, 'Nap Master', 17, 'ink', 700) + tx(322, 157, 'White cat, undefeated since forever', 13.5)
    save('feats', t, W, 174, b, 'Achievements: ' + '; '.join(f'{a}, {c}' for a, c, _ in FEATS) + '; Nap Master, the white cat')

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
    b += px(W, 16, f'{sum(v > 0 for v in days.values())} ACTIVE DAYS', 12, 'lilac', 'end')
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
        body += f'<g><rect x="{o:.1f}" y="{o:.1f}" width="{q:.1f}" height="{q:.1f}" rx="2.5" fill="{C["mint"]}" opacity="{1-k*.09:.2f}"/>{eye}<animateTransform attributeName="transform" type="translate" dur="{dur:.2f}s" repeatCount="indefinite" values="{vals}" keyTimes="{times}"/></g>'
    b += f'<g class="moves">{body}</g>'
    y = top+7*p+14
    b += bar(2, y, W-4, 7, 'bar') + f'<rect class="moves" x="2" y="{y:.1f}" width="0" height="7" fill="{C["mint"]}"><animate attributeName="width" dur="{dur:.2f}s" repeatCount="indefinite" values="0;{W-4};{W-4}" keyTimes="0;{at(max(eaten.values(), default=1)):.4f};1"/></rect>'
    # the white cat walks past underneath
    gy = y+90
    b += f'<path d="M0 {gy:.0f}H{W}" stroke="{C["line"]}" stroke-width="2" stroke-dasharray="7 6"/><g class="walk"><g class="s1">{art("walk1", 0, gy-68, 96, 71)}</g><g class="s2">{art("walk2", 0, gy-68, 96, 71)}</g></g>'
    css = f'@keyframes walk{{from{{transform:translateX(-110px)}}to{{transform:translateX({W+10}px)}}}}.walk{{animation:walk 16s linear infinite}}@keyframes s1{{0%,49.9%{{opacity:1}}50%,100%{{opacity:0}}}}.s1{{animation:s1 .5s infinite}}.s2{{opacity:0;animation:s1 .5s -.25s infinite}}'
    save('activity', t, W, round(gy+4), b, f'{total} contributions in the last year, being eaten by a snake', css)

def talk(t):
    b = box(2, 22, W-4, 168, 'panel', 'frame', r=8, sw=3) + box(22, 42, 128, 128, 'panel2', 'gold', r=4, sw=2)
    b += art('portrait', 14, 24, 144, 145)
    b += px(178, 66, 'INOMUU', 24, 'gold')
    css = ''; T = 13
    clock = .5
    for i, s in enumerate(TALK):
        y = 98 + i*30; w = width(s, 24); size = 24
        if w > W-210: size = 12*(W-210)/w*2; w = W-210
        d = len(s)*.055
        b += px(178, y, s, f'{size:g}', 'ink') + f'<rect class="c{i}" x="177" y="{y-22}" width="{w+8:.0f}" height="29" fill="{C["panel"]}" opacity="0"/>'
        # a cover the colour of the box slides off letter by letter
        css += f'@keyframes c{i}{{0%{{opacity:1;transform:none;animation-timing-function:step-end}}{clock/T*100:.2f}%{{opacity:1;transform:none;animation-timing-function:steps({len(s)})}}{(clock+d)/T*100:.2f}%{{opacity:1;transform:scaleX(0)}}100%{{opacity:1;transform:scaleX(0)}}}}.c{i}{{transform-box:fill-box;transform-origin:100% 0;animation:c{i} {T}s infinite}}'
        clock += d+.35
    b += f'<path class="blink" d="M{W-36} 168h14l-7 9z" fill="{C["gold"]}"/>'
    save('talk', t, W, 194, b, ' '.join(TALK), css)

def button(t, name, label, main):
    w = 180
    b = box(2, 2, w-4, 44, 'panel', 'mint' if main else 'line', r=6, sw=2) + px(w/2, 32, label, 24, 'mint' if main else 'ink', 'middle')
    save(f'b-{name}', t, w, 48, b, label)

def night(t):
    import random; r = random.Random(4)
    b = f'<defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="#0b1030"/><stop offset="1" stop-color="#2b2360"/></linearGradient></defs><rect width="{W}" height="190" rx="8" fill="url(#g)"/>'
    for i in range(46):
        k = r.choice((2, 2, 3))
        b += f'<rect class="blink" style="animation-delay:-{r.random()*4:.1f}s" x="{r.randrange(8, W-8)}" y="{r.randrange(6, 118)}" width="{k}" height="{k}" fill="{r.choice(("#fff", "#cbbcff", "#ffe6a3"))}"/>'
    b += '<path d="M752 22h24v6h8v8h-14v6h-6v20h6v8h14v8h-8v6h-24v-6h-8v-8h-6v-34h6v-8h8z" fill="#ffe6a3"/>'
    b += f'<path d="M0 154H{W}V182a8 8 0 0 1-8 8H8a8 8 0 0 1-8-8Z" fill="#171236"/><path d="M0 154H{W}" stroke="#5a4a9c" stroke-width="2"/>'
    b += art('sleep', 372, 92, 100, 65, ' class="breathe"') + art('blacksleep', 520, 108, 104, 49, ' class="breathe" style="animation-delay:-1.5s"')
    for i, (x, z) in enumerate(((452, 12), (462, 24), (604, 12), (612, 24))):
        b += f'<g class="zzz" style="animation-delay:{i*.9:.1f}s">' + px(x, 88 if x < 500 else 104, 'Z', z, '#cbbcff') + '</g>'
    note, _ = paper(20, 20, ['END OF THE TOUR.', 'THE CATS WENT TO SLEEP.', '(THEY WERE ALREADY ASLEEP.)'])
    b += note + px(20, 177, 'made with tea, pixel art and two cats on the keyboard', 12, '#a99be0')
    save('night', t, W, 190, b, 'Night sky. End of the tour. The cats went to sleep.')

def cat_button(t, name, label, sprite, n):
    count = f'{n:,}'; w = 190
    b = f'<rect x="2" y="2" width="{w-4}" height="56" fill="{C["paper"]}" stroke="{C["paperink"]}" stroke-width="2"/>' + art(sprite, 14, 8, 42, 45)
    b += px(68, 38, label, 24, 'paperink') + px(w-14, 36, count, 12, '#8a5a2b', 'end')
    save(f'b-{name}', t, w, 60, b, f'{label} the cat, {count} so far')

# ---------- page
def pic(name, alt, w='100%', link=''):
    s = (f'<picture><source media="(prefers-color-scheme: light)" srcset="panels/{name}-light.svg">'
         f'<img src="panels/{name}-dark.svg" width="{w}" alt="{escape(alt)}"></picture>')
    return f'<a href="{link}">{s}</a>' if link else s

def page(total, cats):
    P = lambda s: f'<p align="center">{s}</p>\n'
    H = lambda i, n: f'<p>{pic(f"h{i}", n)}</p>\n'
    out = [P(pic('intro', 'The white cat says: Welcome! My human draws and codes, I supervise.')),
           P(pic('hero', 'inomuu. Artist and computer scientist. I turn ideas into games, tools and pictures through code, design and curiosity.')),
           P(pic('stack', 'Tools: ' + ', '.join(STACK))),
           H(1, 'About'), ABOUT + '\n', f'<p>{pic("about", ", ".join(ABOUT_TAGS))}</p>\n',
           H(2, 'Right now'), P(pic('quests', '; '.join(' '.join(q[0]) for q in QUESTS))),
           H(3, 'Selected work')]
    cards = [pic(f'work{i}', f'{w[2]}: {" ".join(w[3])} {"Play it" if w[5] else "Private project"}', '49%', w[5]) for i, w in enumerate(WORK, 1)]
    out += [P(' '.join(cards[i:i+2])) for i in range(0, len(cards), 2)]
    out += [H(4, 'Achievements'), P(pic('feats', '; '.join(f'{a}: {c}' for a, c, _ in FEATS) + '; Nap Master: the white cat')),
            H(5, 'Activity'), P(pic('activity', f'{total:,} contributions in the last year')),
            H(6, "Let's talk"), P(pic('talk', ' '.join(TALK))),
            P(' '.join(pic(f'b-{n}', label, '180', link) for n, label, link in BUTTONS)),
            P(' '.join(pic(f'b-{k}', f'{k} the white cat ({cats[k]} so far)', '190', f'{ME}/{USER}/issues/new?title={k}&body=Just+press+the+green+button.') for k in ('pet', 'treat'))),
            P(pic('night', 'End of the tour. The cats went to sleep.'))]
    (HERE/'README.md').write_text('\n'.join(out), encoding='utf8', newline='\n')

def main():
    days, total = numbers()
    store = ART/'cats.json'
    cats = json.loads(store.read_text())
    if len(sys.argv) == 3 and sys.argv[1] == '--count' and sys.argv[2] in cats:      # used by .github/workflows/cat.yml
        cats[sys.argv[2]] += 1; store.write_text(json.dumps(cats))
    OUT.mkdir(exist_ok=True)
    for t, colours in THEMES.items():
        C.clear(); C.update(colours)
        intro(t); hero(t, total); stack(t); about_tags(t); quests(t); feats(t); activity(t, days, total); talk(t); night(t)
        for i, n in enumerate(('About', 'Right now', 'Selected work', 'Achievements', 'Activity', "Let's talk"), 1): heading(t, i, n)
        for i, w in enumerate(WORK, 1): work(t, i, w)
        for i, (n, label, _) in enumerate(BUTTONS): button(t, n, label, i == 0)
        cat_button(t, 'pet', 'PET', 'happy', cats['pet']); cat_button(t, 'treat', 'TREAT', 'fish', cats['treat'])
    page(total, cats)
    print(f'{total} contributions, {sum(f.stat().st_size for f in OUT.iterdir())//1024} KB of panels')

main()
