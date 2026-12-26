"""The profile page. Edit the words below, then run: python build.py"""
import base64, datetime, json, math, random, re, urllib.request
from html import escape
from pathlib import Path
USER = 'inomuu'; EGGY = 'https://inomuu.github.io/eggy-chess/'
CARDS = [('I', 'The Bear', 'A snow valley and its boss', 'Roblox, Luau'), ('II', 'The Scales', 'Balancing 24 heroes', 'TypeScript'), ('III', 'The House', 'A home for AI characters', 'Next.js, AI')]
POURS = [('Eggy Chess', 'Three in a row, where big eggs swallow small ones.', 'Next.js, TypeScript', EGGY),
         ('Etherblade', 'Anime fantasy roguelite. Every pair of heroes has a combo.', 'TypeScript', '')]
STACK = [('figma', 'Figma'), ('chatgpt', 'ChatGPT'), ('blender', 'Blender'), ('claude', 'Claude'), ('robloxstudio', 'Roblox Studio'), ('unity', 'Unity')]
LAST = ['Leaving already, darling?', 'One more round?']
SAY = ["Welcome in. I'm Inomuu's bartender.", 'They study computer science and build', 'games, web apps and AI tools.']
CUTS = [('Eggy Chess', ['Three in a row, where big', 'eggs swallow small ones.'], 'cut1', 'g1'), ('Etherblade', ['Anime fantasy roguelite.', 'Every pair of heroes', 'has a combo.'], 'cut2', 'g2')]
HERE = Path(__file__).parent; ART, OUT = HERE/'art', HERE/'panels'; W = 846
INK, WALL, PLUM, ROSE, BLUSH, BONE, ASH = '#0e090d', '#170d15', '#321528', '#ff4f7e', '#f3a6bb', '#f2e8e6', '#a8949f'
WINE = '#6b2645'
b64 = lambda p: base64.b64encode((ART/p).read_bytes()).decode()
WID = json.loads((ART/'widths.json').read_text())
def width(s, size, f='text'): return sum(WID[f].get(c, .5) for c in s)*size
def T(x, y, s, size, fill=BONE, f='text', anchor='start', extra=''):
    return f'<text class="{f}" x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>'
def img(n, x, y, w, h, extra=''): return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" href="data:image/webp;base64,{b64(n+".webp")}"{extra}/>'
CSS = f'''@font-face{{font-family:bl;src:url(data:font/woff2;base64,{b64('black.woff2')})}}@font-face{{font-family:tx;src:url(data:font/woff2;base64,{b64('text.woff2')})}}
.black{{font-family:bl,serif}}.text{{font-family:tx,Georgia,serif}}
@keyframes flick{{0%,100%{{opacity:.9}}45%{{opacity:.55}}55%{{opacity:1}}70%{{opacity:.7}}}}.flick{{animation:flick 2.7s ease-in-out infinite}}
@keyframes rise{{0%{{transform:translateY(0);opacity:0}}15%{{opacity:.9}}100%{{transform:translateY(-120px);opacity:0}}}}.rise{{animation:rise 6s linear infinite}}
@keyframes wave{{to{{transform:translateX(-80px)}}}}.wave{{animation:wave 4s linear infinite}}
@keyframes liq{{50%{{transform:scaleY(.955) skewX(1.6deg)}}}}.p-liq{{animation:liq 3.4s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}}
@keyframes bub{{0%{{transform:translateY(5px);opacity:0}}25%{{opacity:.95}}100%{{transform:translateY(-17px);opacity:0}}}}.p-bub circle{{animation:bub 2.6s linear infinite}}.p-bub circle:nth-child(2n){{animation-duration:3.5s;animation-delay:-1.3s}}.p-bub circle:nth-child(3n){{animation-delay:-2.1s}}
@keyframes fire{{0%,100%{{transform:scale(1)}}25%{{transform:scale(.9,1.12) skewX(4deg)}}50%{{transform:scale(1.06,.92)}}75%{{transform:scale(.95,1.08) skewX(-5deg)}}}}.p-flame{{animation:fire .9s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}}
@keyframes bob{{50%{{transform:translateY(-2.5px) rotate(4deg)}}}}.p-gar{{animation:bob 3s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 60%}}
@keyframes eyes{{0%,42%,50%,100%{{transform:scaleY(1)}}46%{{transform:scaleY(.08)}}}}.p-eyes{{animation:eyes 4.6s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes wl{{50%{{transform:scaleX(.45) skewY(18deg)}}}}@keyframes wr{{50%{{transform:scaleX(.45) skewY(-18deg)}}}}.p-wl{{animation:wl .38s ease-in-out infinite;transform-origin:30px 17px}}.p-wr{{animation:wr .38s ease-in-out infinite;transform-origin:30px 17px}}
@keyframes fly{{0%{{transform:translate(-90px,0)}}20%{{transform:translate(110px,-26px)}}45%{{transform:translate(370px,16px)}}70%{{transform:translate(620px,-20px)}}100%{{transform:translate(940px,6px)}}}}.fly{{animation:fly 13s linear infinite}}
@keyframes sweep{{0%,55%{{transform:translateX(-160px) skewX(-18deg)}}100%{{transform:translateX(420px) skewX(-18deg)}}}}.sweep{{animation:sweep 6s ease-in-out infinite}}
@media (prefers-reduced-motion:reduce){{.fly,.sweep,.p-bub,.fall{{display:none}}*{{animation:none!important}}}}'''
def save(name, h, body, title, css='', bg=True):
    back = f'<rect width="{W}" height="{h}" fill="{INK}"/>' if bg else ''
    (OUT/f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img"><title>{escape(title)}</title><style>{CSS}{css}</style>{back}{body}</svg>', encoding='utf8', newline='\n')
def part(n, x=0, y=0, k=1): return f'<g transform="translate({x:g} {y:g}) scale({k:g})">{(ART/"parts"/(n+".svg")).read_text(encoding="utf8").strip()}</g>'      # drawn by ChatGPT, parts carry p-* classes
def bat(y, k, dur, delay): return f'<g class="fly" style="animation-duration:{dur}s;animation-delay:-{delay}s">{part("bat", 0, y, k)}</g>'
def heart(x, y, k, fill): return f'<path transform="translate({x} {y}) scale({k})" d="M0 9C-13 0-9-9-4-8-1-8 0-4 0-4S1-8 4-8C9-9 13 0 0 9Z" fill="{fill}"/>'
def sparks(n, x0, x1, y, seed):
    r = random.Random(seed)
    return ''.join(f'<circle class="rise" style="animation-delay:-{r.random()*6:.1f}s" cx="{r.uniform(x0,x1):.0f}" cy="{y-r.uniform(0,60):.0f}" r="{r.choice((1.2,1.8,2.4))}" fill="{r.choice((ROSE,BLUSH))}"/>' for _ in range(n))
def glow(x, y, rx, ry, strength, uid, delay=0):
    return (f'<radialGradient id="{uid}"><stop stop-color="{ROSE}" stop-opacity="{strength}"/><stop offset="1" stop-color="{ROSE}" stop-opacity="0"/></radialGradient>'
            f'<ellipse class="flick" style="animation-delay:-{delay}s" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{uid})"/>')
def cross(x, y, s, fill=ASH):       # inverted cross with flared ends, from the character's sleeves
    return f'<path transform="translate({x} {y}) scale({s})" fill="{fill}" d="M-1.6-12h3.2l-.7 13h6.6l.1-1.2 2.4 2.6-2.4 2.6-.1-1.2H1l.6 5.4h-3.2L-1 3.8h-6.5l-.1 1.2L-10 2.4l2.4-2.6.1 1.2h6.6z"/>'
def stitch(x, y, w): return f'<path d="M{x} {y}h{w}" stroke="{ASH}" stroke-width="1.4" opacity=".7"/>' + ''.join(f'<path d="M{x+i} {y-4}v8" stroke="{ASH}" stroke-width="1.4" opacity=".7"/>' for i in range(8, int(w)-4, 14))

def liquid(cx, top, bottom, half_top, half_bottom, level, colour, uid, waves=True):
    """Liquid in a glass; level 0 to 1."""
    y = bottom-(bottom-top)*level
    d = ''.join(f'q10-5 20 0t20 0' for _ in range(10))
    return (f'<clipPath id="{uid}"><path d="M{cx-half_top} {top}H{cx+half_top}L{cx+half_bottom} {bottom}H{cx-half_bottom}Z"/></clipPath><g clip-path="url(#{uid})">'
            f'<path class="wave" d="M{cx-half_top-90} {y}{d}V{bottom+5}H{cx-half_top-90}Z" fill="{colour}"/><path class="wave" style="animation-duration:6s" d="M{cx-half_top-90} {y+7}{d}V{bottom+5}H{cx-half_top-90}Z" fill="#fff" opacity=".16"/></g>')


def wrap(b, h, name, title, css=''): save(name, h, b, title, css)
KEN = '@keyframes ken{50%{transform:scale(1.06) translate(-8px,4px)}}.ken{animation:ken 12s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 40%}'

def title():
    h = 476
    b = f'<defs><linearGradient id="a"><stop stop-color="{INK}" stop-opacity=".96"/><stop offset=".34" stop-color="{INK}" stop-opacity=".72"/><stop offset=".62" stop-color="{INK}" stop-opacity="0"/></linearGradient><linearGradient id="c" x2="0" y2="1"><stop offset=".72" stop-color="{INK}" stop-opacity="0"/><stop offset="1" stop-color="{INK}"/></linearGradient><clipPath id="f"><path d="M0 0H846V436L0 476Z"/></clipPath></defs>'
    b += f'<g clip-path="url(#f)"><g class="ken">{img("title", 0, 0, W, 476)}</g><rect width="{W}" height="{h}" fill="url(#a)"/><rect width="{W}" height="{h}" fill="url(#c)"/>'
    r = random.Random(4)
    for i in range(14): b += f'<circle class="drop" style="animation-delay:-{r.random()*7:.1f}s;animation-duration:{r.uniform(5, 9):.1f}s" cx="{r.randint(20, 830)}" cy="490" r="{r.choice((2, 3.4, 5))}" fill="{r.choice((ROSE, "#c23bd6", BLUSH))}"/>'
    b += '</g>' + bat(60, .8, 15, 5) + f'<path class="edge" d="M0 474L846 434" stroke="{ROSE}" stroke-width="5"/>'
    x = 40
    for i, c in enumerate('Inomuu'):
        b += f'<g class="hop" style="animation-delay:{i*.13:.2f}s">{T(x, 330, c, 168, BONE, "black", extra=" stroke=\"#0e090d\" stroke-width=\"10\" paint-order=\"stroke\"")}</g>'; x += width(c, 168, 'black')
    b += T(46, 376, 'Computer science, games, late hours', 24, BLUSH)
    save('title', h, b, 'Inomuu. Computer science, games, late hours.', KEN + '@keyframes drop{0%{transform:translateY(0);opacity:0}15%{opacity:.9}100%{transform:translate(18px,-500px);opacity:0}}.drop{animation:drop 7s linear infinite}@keyframes hop{0%,16%,100%{transform:translateY(0)}8%{transform:translateY(-14px)}}.hop{animation:hop 5s ease-in-out infinite}')

def say():
    h = 286
    b = f'<defs><linearGradient id="p" x2="0" y2="1"><stop stop-color="#7d2348"/><stop offset="1" stop-color="{PLUM}"/></linearGradient><clipPath id="q"><path d="M20 26H262L236 262H20Z"/></clipPath></defs>'
    b += f'<path d="M20 26H262L236 262H20Z" fill="url(#p)"/><g clip-path="url(#q)">'
    for i in range(12): b += f'<path class="flick" style="animation-delay:-{i*.3:.1f}s" d="M{20+i*24} 20l-60 260" stroke="{ROSE}" stroke-width="5" opacity=".25"/>'
    b += f'<g class="breathe">{img("smile", 8, 22, 256, 256)}</g></g><path d="M20 26H262L236 262H20Z" fill="none" stroke="{BONE}" stroke-width="4" stroke-linejoin="round"/>'
    b += f'<path d="M272 74H824V262H251Z" fill="{WALL}" stroke="{BONE}" stroke-width="4" stroke-linejoin="round"/><path d="M296 44H480L474 88H291Z" fill="{ROSE}" stroke="{INK}" stroke-width="4"/>' + T(384, 76, 'Bartender', 32, INK, 'black', 'middle')
    for i, s in enumerate(SAY):
        w = width(s, 25)+8
        b += f'<clipPath id="l{i}"><rect class="type t{i}" x="296" y="{100+i*42}" width="{w:.0f}" height="40"/></clipPath><g clip-path="url(#l{i})">{T(298, 130+i*42, s, 25)}</g>'
    b += f'<path class="nudge" d="M788 236h18l-9 12z" fill="{ROSE}"/>'
    ty = ''.join(f'@keyframes t{i}{{0%,{4+i*13}%{{transform:scaleX(0)}}{15+i*13}%,96%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}.t{i}{{animation:t{i} 14s linear -7s infinite}}' for i in range(3))
    save('say', h, b, ' '.join(SAY), ty + '.type{transform-box:fill-box;transform-origin:0 50%}@keyframes nudge{50%{transform:translateY(5px)}}.nudge{animation:nudge .9s ease-in-out infinite}@keyframes breathe{50%{transform:translateY(-4px)}}.breathe{animation:breathe 4s ease-in-out infinite}')

def glasses(i, x, y):
    """Four shots; the one for this round drains."""
    b = ''
    for k in range(4):
        gx = x+k*46; b += f'<path d="M{gx} {y}h34l-5 44h-24z" fill="#fff" opacity=".1"/>'
        if k > i: b += f'<path d="M{gx+2} {y+12}h30l-4 30h-22z" fill="{ROSE}"/><path d="M{gx+2} {y+12}h30l-.6 5h-28.8z" fill="{BLUSH}"/>'
        if k == i: b += f'<g class="drain"><path d="M{gx+2} {y+12}h30l-4 30h-22z" fill="{ROSE}"/></g>'
        b += f'<path d="M{gx} {y}h34l-5 44h-24z" fill="none" stroke="{BONE}" stroke-width="3" stroke-linejoin="round"/>'
    return b

def cuts():
    h = 244; p = 232
    for i, ((name, lines, pic, g), (_, _, tool, link)) in enumerate(zip(CUTS, POURS)):
        left = i % 2 == 1
        shape = f'M0 0H532L438 {p}H0Z' if left else f'M408 0H846V{p}H314Z'; edge = f'M532 0L438 {p}' if left else f'M408 0L314 {p}'
        x0 = 0 if left else 314; tx = 556 if left else 24
        b = f'<clipPath id="s"><path d="{shape}"/></clipPath><rect width="{W}" height="{p}" fill="{WALL}"/>'
        r = random.Random(i)      # speed lines behind the words
        for k in range(9): b += f'<rect class="dash" style="animation-delay:-{r.random()*2:.2f}s;animation-duration:{r.uniform(1.2, 2.6):.1f}s" x="{-200 if left else W}" y="{r.choice((7, 12, 17, p-18, p-13, p-8))}" width="{r.randint(60, 200)}" height="{r.choice((1.5, 2.5))}" fill="{ROSE}" opacity=".3"/>'
        b += f'<g clip-path="url(#s)"><g class="ken">{img(pic, x0, 0, 532, p+8)}</g><rect class="sweep" style="animation-delay:-{i*1.4}s" x="{x0+60}" y="0" width="50" height="{p}" fill="#fff" opacity=".14"/></g>'
        b += f'<path d="{edge}" stroke="{BONE}" stroke-width="7"/><path class="flick" d="{edge}" transform="translate({10 if left else -10} 0)" stroke="{ROSE}" stroke-width="3"/><path d="M0 {p}H{W}" stroke="{BONE}" stroke-width="4"/>' + (f'<path d="M0 2H{W}" stroke="{BONE}" stroke-width="4"/>' if i == 0 else '')
        off = 0 if left else 0
        b += T(tx, 62, name, 50, BONE, 'black')
        for k, s in enumerate(lines): b += T(tx+2, 98+k*27, s, 21, '#e6d5da')
        ty = 204
        if link:
            b += f'<g class="pulse"><path d="M24 172H138L128 212H24Z" fill="{ROSE}"/>' + T(78, 202, 'Play', 32, INK, 'black', 'middle') + '</g>' + T(150, 200, tool, 18, ASH)
        else:
            b += T(tx+2, ty, 'Private', 28, ROSE, 'black') + T(tx+2+width('Private', 28, 'black')+14, ty-1, tool, 18, ASH)
        if i == 0:      # the first round, tucked into the corner of the picture
            b += f'<defs><linearGradient id="rd" x2="0" y2="1"><stop stop-color="{INK}" stop-opacity=".55"/><stop offset=".45" stop-color="{INK}" stop-opacity=".94"/></linearGradient></defs><rect x="634" y="100" width="212" height="{p-102}" fill="url(#rd)"/>' + T(826, 146, 'Round 1, 11 pm', 32, BLUSH, 'black', 'end') + '<g transform="translate(642 158) scale(1.06)">' + glasses(0, 0, 0) + '</g>'
        save(f'cut{i+1}', h, b, f'{name}. {" ".join(lines)} {tool}. {"Play" if link else "Private"}.', '@keyframes drain{0%,20%{transform:none}45%,92%{transform:scaleY(0)}100%{transform:none}}.drain{animation:drain 6.857s ease-in infinite;transform-box:fill-box;transform-origin:50% 100%}' + KEN + f'@keyframes dash{{to{{transform:translateX({1300 if left else -1300}px)}}}}.dash{{animation:dash 2s linear infinite}}@keyframes pulse{{50%{{transform:scale(1.06)}}}}.pulse{{animation:pulse 1.3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}')

def orders():
    h = 396; b = f'<ellipse cx="176" cy="318" rx="110" ry="14" fill="{ROSE}" opacity=".25" class="shadow"/>'
    b += '<path id="rg" d="M176 62A134 134 0 1 1 175.9 62" fill="none"/><g class="spin"><text class="black" font-size="50" fill="#fff" textLength="815" lengthAdjust="spacing"><textPath href="#rg">Orders up! One more round!</textPath></text></g>'
    b += f'<g class="dance">{img("chibi", 48, 72, 256, 245)}</g>'
    for i in range(6): b += f'<g class="float" style="animation-delay:-{i*.8:.1f}s">{heart(50+i*52, 120, (.8, 1.2, 1)[i%3], (ROSE, BLUSH)[i%2])}</g>'
    b += T(366, 56, 'Orders tonight', 50, BONE, 'black')
    for i, (n, name, line, tool) in enumerate(CARDS):
        y = 82+i*102; k = ('bear', 'scales', 'house')[i]
        zig = ''.join(f'l-5 {90/12:.2f}l5 {90/12:.2f}' for _ in range(6))
        b += f'<g class="slip" style="animation-delay:-{i*.9}s;transform-origin:590px {y}px"><path d="M366 {y}H820{zig}H366Z" fill="{BONE}"/><path d="M462 {y+10}v70" stroke="{WINE}" stroke-width="2" stroke-dasharray="5 5"/><circle cx="590" cy="{y+2}" r="6" fill="{ROSE}" stroke="{INK}" stroke-width="2"/>'
        b += f'<clipPath id="o{i}"><rect x="374" y="{y+8}" width="78" height="74" rx="4"/></clipPath><g clip-path="url(#o{i})"><rect x="374" y="{y+8}" width="78" height="74" fill="{PLUM}"/>{part(k, 374, y+4, .368)}</g>'
        b += T(478, y+40, name, 36, INK, 'black') + T(478, y+70, line, 21, WINE) + T(804, y+38, tool, 17, WINE, anchor='end') + '</g>'
    save('orders', h, b, 'In progress: ' + '; '.join(f'{c[1]}: {c[2]}' for c in CARDS), '@keyframes spin{to{transform:rotate(360deg)}}.spin{animation:spin 24s linear infinite;transform-origin:176px 196px}@keyframes dance{0%,100%{transform:translateY(0) rotate(-3deg) scale(1.02,.97)}25%{transform:translateY(-16px) rotate(0) scale(.98,1.03)}50%{transform:translateY(0) rotate(3deg) scale(1.02,.97)}75%{transform:translateY(-16px) rotate(0) scale(.98,1.03)}}.dance{animation:dance 1.3s ease-in-out infinite;transform-origin:176px 316px}@keyframes shadow{0%,50%,100%{transform:scaleX(1)}25%,75%{transform:scaleX(.8)}}.shadow{animation:shadow 1.3s ease-in-out infinite;transform-origin:176px 318px}@keyframes slip{0%,100%{transform:rotate(-.9deg)}50%{transform:rotate(.9deg)}}.slip{animation:slip 3.6s ease-in-out infinite}@keyframes float{0%{transform:translateY(20px);opacity:0}25%{opacity:1}100%{transform:translateY(-100px);opacity:0}}.float{animation:float 4.8s linear infinite}.p-beam{animation:none}')

def level(total, active):
    lv = int(total**.5); nxt = (lv+1)**2; h = 486
    b = f'<defs><linearGradient id="a"><stop offset=".22" stop-color="{INK}"/><stop offset=".48" stop-color="{INK}" stop-opacity="0"/></linearGradient><linearGradient id="c" x2="0" y2="1"><stop offset=".7" stop-color="{INK}" stop-opacity="0"/><stop offset="1" stop-color="{INK}"/></linearGradient></defs>'
    b += img('chain', 176, 0, 670, 422) + f'<rect width="{W}" height="424" fill="url(#a)"/><rect width="{W}" height="424" fill="url(#c)"/>' + sparks(30, 180, 830, 420, 9) + sparks(20, 180, 830, 260, 12)
    b += T(24, 92, f'Level {lv}', 82, BONE, 'black')
    for i, s in enumerate((f'{total:,} contributions', 'in the last year', f'{active} nights with', 'the lights on')): b += T(26, 140+i*28+(12 if i > 1 else 0), s, 23, BONE if i % 2 == 0 else '#d9c6cd')
    n = 20; lit = int(n*total/nxt); step = (W-60)/n
    for i in range(n):      # the experience bar is a chain
        x = 30+i*step; on = i < lit; c = ROSE if on else '#4a3a46'
        s = f'<rect x="{x:.1f}" y="{420 if i%2==0 else 427}" width="{step+9:.1f}" height="{28 if i%2==0 else 14}" rx="{12 if i%2==0 else 7}" fill="none" stroke="{INK}" stroke-width="13"/><rect x="{x:.1f}" y="{420 if i%2==0 else 427}" width="{step+9:.1f}" height="{28 if i%2==0 else 14}" rx="{12 if i%2==0 else 7}" fill="none" stroke="{c}" stroke-width="7"/>'
        b += f'<g class="{"link" if on else ""}" style="animation-delay:{i*.11:.2f}s">{s}</g>'
    b += T(26, 402, f'{nxt-total} more to break into level {lv+1}', 23, BLUSH) + T(822, 476, f'{total} of {nxt}', 19, ASH, anchor='end')
    save('level', h, b, f'Level {lv}. {total} contributions in the last year, {active} active days, {nxt-total} more to level {lv+1}.', '@keyframes link{0%,18%,100%{filter:none;transform:none}8%{filter:brightness(1.5);transform:translateY(-4px)}}.link{animation:link 3.6s ease-in-out infinite}')

def log(days, total):
    first = datetime.date.fromisoformat(min(days)); first -= datetime.timedelta((first.weekday()+1) % 7)
    cols = 1+(datetime.date.fromisoformat(max(days))-first).days//7; p = 798/cols; q = p-3
    shade = ['#241520', '#6b2645', '#a8365f', '#ec4b7b', '#ffc0d1']; b = ''; months = {}
    for d, v in days.items():
        D = datetime.date.fromisoformat(d); k = (D-first).days; c, r = k//7, k % 7
        if D.day <= 7 and r == 0: months[c] = D.strftime('%b')
        b += f'<rect x="{24+c*p:.1f}" y="{30+r*p:.1f}" width="{q:.1f}" height="{q:.1f}" rx="2" fill="{shade[v]}"' + (f' class="glow" style="animation-delay:{c*.05:.2f}s"/>' if v else '/>')
    for c, m in months.items(): b += T(24+c*p, 18, m, 16, ASH)
    y = 30+7*p+84
    r = random.Random(5)
    for i, x in enumerate((60, 92, 118, 420, 446, 742, 774, 800)):   # candles on the bar
        t = r.choice((22, 34, 46)); b += f'<rect x="{x-8}" y="{y-t:.0f}" width="16" height="{t}" fill="#d9c0c6"/><path d="M{x-8} {y-t:.0f}h16v9q-3 6-5 0-2 10-5 2-3 5-6-2z" fill="{BONE}"/>' + glow(x, round(y-t-14), 30, 30, .45, f'c{i}', i*.37) + f'<path class="flick" style="animation-delay:-{i*.37}s" d="M{x} {y-t-26:.0f}q9 13 0 24-9-11 0-24z" fill="{ROSE}"/><path d="M{x} {y-t-14:.0f}q4 6 0 11-4-5 0-11z" fill="#ffe3ea"/>'
    b += T(268, y-18, f'{total:,} drinks poured', 24, BONE, 'black', 'middle') + T(594, y-18, 'and nobody is counting', 24, ASH, 'black', 'middle')
    b += f'<rect x="16" y="{y:.0f}" width="814" height="10" fill="#3b2433"/><rect x="16" y="{y:.0f}" width="814" height="2.5" fill="{ASH}" opacity=".6"/>'
    b = T(24, 50, 'Night log', 46, BONE, 'black') + stitch(180, 40, 600) + cross(820, 40, 1.1) + f'<g transform="translate(0 72)">{b}</g>'
    save('log', round(y+96), b, f'{total} contributions in the last year', '@keyframes glow{0%,12%,100%{filter:none}5%{filter:brightness(1.9)}}.glow{animation:glow 6s linear infinite}')

FADES = f'<linearGradient id="ft" x2="0" y2="1"><stop stop-color="{INK}"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></linearGradient><linearGradient id="fb" x2="0" y2="1"><stop stop-color="{INK}" stop-opacity="0"/><stop offset="1" stop-color="{INK}"/></linearGradient>'

def ending():
    h = 800; k = .8; ox = -181     # the bar picture, close enough that she leans over the counter
    b = FADES + f'<g class="lean">{img("bar", ox, 0, 1178, 589)}</g>' + f'<rect width="{W}" height="90" fill="url(#ft)"/><rect y="440" width="{W}" height="150" fill="url(#fb)"/><rect y="589" width="{W}" height="211" fill="{INK}"/>'
    b += ''.join(f'<g class="drift" style="animation-delay:-{i*.9:.1f}s">{heart(676+(i*29)%90, 130, (.9, 1.3, 1)[i%3], (ROSE, BLUSH)[i%2])}</g>' for i in range(7))
    b += f'<linearGradient id="ct" x2="0" y2="1"><stop stop-color="#5a2440"/><stop offset="1" stop-color="{WALL}"/></linearGradient><rect y="640" width="{W}" height="76" fill="url(#ct)"/><rect y="640" width="{W}" height="3" fill="{BLUSH}" opacity=".7"/>'
    b += bat(420, .6, 13, 5)
    for i, (n, name) in enumerate(STACK):
        cx = 88+i*134; icon = base64.b64encode((ART/f'icons/{n}.svg').read_bytes()).decode()
        b += f'<ellipse cx="{cx}" cy="664" rx="54" ry="9" fill="#000" opacity=".4"/><g transform="translate({cx-60} 474)"><g class="clink" style="animation-delay:{i*.857:.2f}s"><g class="halo">{part(f"b{i+1}")}</g><image x="43" y="123" width="34" height="34" href="data:image/svg+xml;base64,{icon}"/></g></g>' + T(cx, 698, name, 21, BONE, anchor='middle')
    for i, s in enumerate(LAST): b += T(W/2, 768, s, 46, '#fff', 'black', 'middle').replace('class="black"', f'class="black say s{i}" style="animation-delay:-{i*4}s"')
    save('ending', h, b, ' '.join(LAST) + ' Tools: ' + ', '.join(n for _, n in STACK), '.halo{filter:drop-shadow(0 0 2px #f3a6bb)}@keyframes say{0%{opacity:0}4%,46%{opacity:1}50%,100%{opacity:0}}.say{animation:say 8s linear infinite both}@keyframes lean{50%{transform:scale(1.035) translateY(5px)}}.lean{animation:lean 6.857s ease-in-out infinite;transform-origin:423px 240px}@keyframes drift{0%{transform:translate(0,10px);opacity:0}15%{opacity:1}100%{transform:translate(-6px,-115px);opacity:0}}.drift{opacity:0;animation:drift 6.3s linear infinite}@keyframes clink{0%,14%,100%{transform:rotate(0)}2%{transform:rotate(-4deg)}5%{transform:rotate(3.4deg)}8%{transform:rotate(-2deg)}11%{transform:rotate(1deg)}}.clink{animation:clink 5.143s ease-in-out infinite;transform-origin:60px 190px}@media (prefers-reduced-motion:reduce){.s1{display:none}}')

def main():
    q = urllib.request.Request(f'https://github.com/users/{USER}/contributions', headers={'User-Agent': 'profile-page'}); page = urllib.request.urlopen(q, timeout=30).read().decode()
    days = {re.search(r'data-date="([^"]+)"', t)[1]: int(re.search(r'data-level="(\d)"', t)[1]) for t in re.findall(r'<td[^>]*data-date[^>]*>', page)}
    total = int(re.search(r'([\d,]+)\s+contributions?\s+in the last year', page)[1].replace(',', '')); active = sum(v > 0 for v in days.values())
    OUT.mkdir(exist_ok=True); [f.unlink() for f in OUT.glob('*.svg')]
    title(); say(); cuts(); orders(); level(total, active); log(days, total); ending()
    P = lambda n, alt: f'<img src="panels/{n}.svg" width="100%" align="top" alt="{escape(alt)}">'
    rows = [(f'<a href="{x[3]}">' + P(f'cut{i}', f'{x[0]}: {x[1]}') + '</a>') if x[3] else P(f'cut{i}', f'{x[0]}: {x[1]} Private.') for i, x in enumerate(POURS, 1)]
    rest = [P('orders', 'In progress: ' + '; '.join(f'{c[1]}: {c[2]}' for c in CARDS)), P('level', f'{total} contributions in the last year'), P('log', f'{active} active days'), P('ending', 'Tools: ' + ', '.join(n for _, n in STACK))]
    credit = '\n<sub>Femme Soule is from <a href="https://store.steampowered.com/app/4150720/">Drunken Goddess Reflux</a>, © Alliance Arts Inc. Chibi by @Fgd_428.</sub>\n'
    (HERE/'README.md').write_text('<p>' + ''.join([P('title', 'Inomuu. Computer science, games, late hours.'), P('say', ' '.join(SAY)), *rows, *rest]) + '</p>\n' + credit, encoding='utf8', newline='\n')
    print(total, active, sum(f.stat().st_size for f in OUT.iterdir())//1024, 'KB')
main()
