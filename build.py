"""The profile page. Edit the words below, then run: python build.py"""
import base64, datetime, json, math, random, re, urllib.request
from html import escape
from pathlib import Path
USER = 'inomuu'; EGGY = 'https://inomuu.github.io/eggy-chess/'
CARDS = [('I', 'The Bear', 'A snow valley and its boss', 'Roblox, Luau'), ('II', 'The Scales', 'Balancing 24 heroes', 'TypeScript'), ('III', 'The House', 'A home for AI characters', 'Next.js, AI')]
POURS = [('Eggy Chess', 'Three in a row, where big eggs swallow small ones.', 'Next.js, TypeScript', EGGY),
         ('Etherblade', 'Anime fantasy roguelite. Every pair of heroes has a combo.', 'TypeScript', '')]
STACK = [('figma', 'Figma'), ('chatgpt', 'ChatGPT'), ('claude', 'Claude'), ('robloxstudio', 'Roblox Studio')]
LAST = ['Leaving already, darling?', 'One more round?']
SAY = ["Welcome in. I'm Inomuu's bartender.", 'They study computer science and build', 'games, web apps and AI tools.']
CUTS = [('Eggy Chess', ['Three in a row, where big', 'eggs swallow small ones.'], 'cut1', 'g1'), ('Etherblade', ['Anime fantasy roguelite.', 'Every pair of heroes', 'has a combo.'], 'cut2', 'g2')]
ROUNDS = ['Round 1, 11 pm', 'Round 2, 1 am']
HERE = Path(__file__).parent; ART, OUT = HERE/'art', HERE/'panels'; W = 846
INK, WALL, PLUM, ROSE, BLUSH, BONE, ASH = '#0e090d', '#170d15', '#321528', '#ff4f7e', '#f3a6bb', '#f2e8e6', '#a8949f'
WINE = '#6b2645'
# One set of colours for each GitHub mode. PAGE is GitHub's own background, so the panels have no visible border.
MODES = {'': dict(PAGE='#0d1117', SHADE='#0d1117', TEXT=BONE, SOFT='#e6d5da', MUTE=ASH, DEEP=ROSE, LINE=BONE, CARD=BONE, WAX=(BONE, '#d9c0c6'), OFF='#4a3a46', MAT=('#150e1f', '#07040a', '#a99bb5', '#c4b6cd'), SQUARES=['#241520', '#6b2645', '#a8365f', '#ec4b7b', '#ffc0d1']),
         '-light': dict(PAGE='#ffffff', SHADE=INK, TEXT='#2a1420', SOFT='#54333f', MUTE='#7d5f6b', DEEP='#cf1f56', LINE='#2a1420', CARD='#fbe3ea', WAX=('#f6cdd8', '#e3a5b6'), OFF='#dcc7ce', MAT=('#fffafc', '#2a1420', '#d98aa8', '#cf6f93'), SQUARES=['#f3e7eb', '#f6b3c5', '#ff6d94', '#c42d62', '#5d1839'])}
MODE = ''
def use(mode): globals().update(MODES[mode], MODE=mode)
use('')
b64 = lambda p: base64.b64encode((ART/p).read_bytes()).decode()
WID = json.loads((ART/'widths.json').read_text())
def width(s, size, f='text'): return sum(WID[f].get(c, .5) for c in s)*size
def T(x, y, s, size, fill=None, f='text', anchor='start', extra=''):
    fill = fill or TEXT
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
    back = f'<rect width="{W}" height="{h}" fill="{PAGE}"/>' if bg else ''
    (OUT/f'{name}{MODE}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img"><title>{escape(title)}</title><style>{CSS}{css}</style>{back}{body}</svg>', encoding='utf8', newline='\n')
def part(n, x=0, y=0, k=1): return f'<g transform="translate({x:g} {y:g}) scale({k:g})">{(ART/"parts"/(n+".svg")).read_text(encoding="utf8").strip()}</g>'      # drawn by ChatGPT, parts carry p-* classes
def bat(y, k, dur, delay): return f'<g class="fly" style="animation-duration:{dur}s;animation-delay:-{delay}s">{part("bat", 0, y, k)}</g>'
def heart(x, y, k, fill): return f'<path transform="translate({x} {y}) scale({k})" d="M0 9C-13 0-9-9-4-8-1-8 0-4 0-4S1-8 4-8C9-9 13 0 0 9Z" fill="{fill}"/>'
def sparks(n, x0, x1, y, seed):
    r = random.Random(seed)
    return ''.join(f'<circle class="rise" style="animation-delay:-{r.random()*6:.1f}s" cx="{r.uniform(x0,x1):.0f}" cy="{y-r.uniform(0,60):.0f}" r="{r.choice((1.2,1.8,2.4))}" fill="{r.choice((ROSE,BLUSH))}"/>' for _ in range(n))
def glow(x, y, rx, ry, strength, uid, delay=0):
    return (f'<radialGradient id="{uid}"><stop stop-color="{ROSE}" stop-opacity="{strength}"/><stop offset="1" stop-color="{ROSE}" stop-opacity="0"/></radialGradient>'
            f'<ellipse class="flick" style="animation-delay:-{delay}s" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{uid})"/>')
def cross(x, y, s):       # inverted cross with flared ends, from the character's sleeves
    return f'<path transform="translate({x} {y}) scale({s})" fill="{MUTE}" d="M-1.6-12h3.2l-.7 13h6.6l.1-1.2 2.4 2.6-2.4 2.6-.1-1.2H1l.6 5.4h-3.2L-1 3.8h-6.5l-.1 1.2L-10 2.4l2.4-2.6.1 1.2h6.6z"/>'
def stitch(x, y, w): return f'<path d="M{x} {y}h{w}" stroke="{MUTE}" stroke-width="1.4" opacity=".7"/>' + ''.join(f'<path d="M{x+i} {y-4}v8" stroke="{MUTE}" stroke-width="1.4" opacity=".7"/>' for i in range(8, int(w)-4, 14))

def liquid(cx, top, bottom, half_top, half_bottom, level, colour, uid, waves=True):
    """Liquid in a glass; level 0 to 1."""
    y = bottom-(bottom-top)*level
    d = ''.join(f'q10-5 20 0t20 0' for _ in range(10))
    return (f'<clipPath id="{uid}"><path d="M{cx-half_top} {top}H{cx+half_top}L{cx+half_bottom} {bottom}H{cx-half_bottom}Z"/></clipPath><g clip-path="url(#{uid})">'
            f'<path class="wave" d="M{cx-half_top-90} {y}{d}V{bottom+5}H{cx-half_top-90}Z" fill="{colour}"/><path class="wave" style="animation-duration:6s" d="M{cx-half_top-90} {y+7}{d}V{bottom+5}H{cx-half_top-90}Z" fill="#fff" opacity=".16"/></g>')


def wrap(b, h, name, title, css=''): save(name, h, b, title, css)

GLITCH = [(38, 26, 20, 0), (92, 44, -16, 1), (150, 14, 34, 0), (188, 52, 12, 2), (262, 18, -30, 1), (300, 40, 18, 2), (372, 24, -14, 0), (420, 34, 24, 1)]      # y, height, shift, rhythm
def glitch(back, front):
    """Two short bursts every six seconds: coloured edges split off the figure and strips of the picture slip sideways. Still in between."""
    tint = lambda i, c: f'<filter id="{i}" x="0" y="0" width="1" height="1"><feFlood flood-color="{c}"/><feComposite in2="SourceAlpha" operator="in"/></filter>'
    b = '<defs>' + tint('gp', '#ff1f6b') + tint('gc', '#27d9f5') + ''.join(f'<clipPath id="gs{i}"><rect y="{y}" width="{W}" height="{h}"/></clipPath>' for i, (y, h, _, _) in enumerate(GLITCH)) + '</defs>'
    b += f'<g id="pic">{back}<g class="gl g0" style="--d:-11px"><use href="#fig" filter="url(#gp)"/></g><g class="gl g0" style="--d:11px"><use href="#fig" filter="url(#gc)"/></g><g id="fig">{front}</g></g>'
    b += ''.join(f'<g clip-path="url(#gs{i})"><g class="gl g{k}" style="--d:{d}px"><use href="#pic"/></g></g>' for i, (_, _, d, k) in enumerate(GLITCH))
    for y, h, c, k in ((118, 4, '#27d9f5', 1), (246, 3, '#ff1f6b', 2), (344, 5, '#27d9f5', 0)): b += f'<rect class="gl g{k}" style="--d:0px" y="{y}" width="{W}" height="{h}" fill="{c}" fill-opacity=".7"/>'
    on = lambda m: f'opacity:1;transform:translateX(calc(var(--d)*{m}))'; off = 'opacity:0;transform:none'
    beat = lambda n, *f: f'@keyframes g{n}{{' + ''.join(f'{p}%{{{on(m) if m else off}}}' for p, m in f) + f'}}.g{n}{{animation:g{n} 6s step-end infinite}}'
    return b, '.gl{opacity:0}' + beat(0, (0, 0), (40, 1), (42, -.6), (44, 1.4), (46.5, 0), (90, .7), (92, 0), (100, 0)) + beat(1, (0, 0), (41, -1), (43.5, 1.2), (45.5, 0), (90.5, 1), (92.5, 0), (100, 0)) + beat(2, (0, 0), (40.5, 1.3), (42.5, 0), (43.5, -.8), (47, 0), (100, 0))

def title():
    h = 476; pic, gcss = glitch(img('fall'+MODE, 0, 0, W, 476), img('title', 0, 0, W, 476))
    b = f'<defs><linearGradient id="a"><stop stop-color="{PAGE}"/><stop offset=".05" stop-color="{PAGE}" stop-opacity="0"/></linearGradient><clipPath id="f"><path d="M0 0H846V476H0Z"/></clipPath></defs>'
    b += f'<g clip-path="url(#f)">{pic}<rect width="{W}" height="{h}" fill="url(#a)"/>'
    r = random.Random(4)
    for i in range(14): b += f'<circle class="drop" style="animation-delay:-{r.random()*7:.1f}s;animation-duration:{r.uniform(5, 9):.1f}s" cx="{r.randint(20, 830)}" cy="490" r="{r.choice((2, 3.4, 5))}" fill="{r.choice((ROSE, "#c23bd6", BLUSH))}"/>'
    b += '</g>' + bat(60, .8, 15, 5)
    box, css = say(); b += f'<g transform="translate(8 286) scale(.66)">{box}</g>'
    save('title', h, b, 'Inomuu. Computer science, games, late hours. ' + ' '.join(SAY), gcss + css + '@keyframes drop{0%{transform:translateY(0);opacity:0}15%{opacity:.9}100%{transform:translate(18px,-500px);opacity:0}}.drop{animation:drop 7s linear infinite}')

def say():
    """The bartender's speech box, drawn 846 wide; title() shrinks it onto the picture."""
    b = f'<defs><linearGradient id="p" x2="0" y2="1"><stop stop-color="#7d2348"/><stop offset="1" stop-color="{PLUM}"/></linearGradient><clipPath id="q"><path d="M20 26H262L236 262H20Z"/></clipPath></defs>'
    b += f'<path d="M20 26H262L236 262H20Z" fill="url(#p)"/><g clip-path="url(#q)">'
    for i in range(12): b += f'<path class="flick" style="animation-delay:-{i*.3:.1f}s" d="M{20+i*24} 20l-60 260" stroke="{ROSE}" stroke-width="5" opacity=".25"/>'
    b += f'{img("smile", 8, 22, 256, 256)}</g><path d="M20 26H262L236 262H20Z" fill="none" stroke="{BONE}" stroke-width="4" stroke-linejoin="round"/>'
    b += f'<path d="M272 74H824V262H251Z" fill="{WALL}" stroke="{BONE}" stroke-width="4" stroke-linejoin="round"/><path d="M296 44H480L474 88H291Z" fill="{ROSE}" stroke="{INK}" stroke-width="4"/>' + T(384, 76, 'Bartender', 32, INK, 'black', 'middle')
    for i, s in enumerate(SAY):
        w = width(s, 31)+8
        b += f'<clipPath id="l{i}"><rect class="type t{i}" x="296" y="{98+i*48}" width="{w:.0f}" height="46"/></clipPath><g clip-path="url(#l{i})">{T(298, 132+i*48, s, 31, BONE)}</g>'
    b += f'<path class="nudge" d="M788 236h18l-9 12z" fill="{ROSE}"/>'
    ty = ''.join(f'@keyframes t{i}{{0%,{4+i*13}%{{transform:scaleX(0)}}{15+i*13}%,96%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}.t{i}{{animation:t{i} 14s linear -7s infinite}}' for i in range(3))
    return b, (ty + '.type{transform-box:fill-box;transform-origin:0 50%}@keyframes nudge{50%{transform:translateY(5px)}}.nudge{animation:nudge .9s ease-in-out infinite}')

def glasses(i, x, y):
    """Four shots; the one for this round drains."""
    b = ''
    for k in range(4):
        gx = x+k*46; b += f'<path d="M{gx} {y}h34l-5 44h-24z" fill="{INK}" fill-opacity=".72" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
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
        b = f'<clipPath id="s"><path d="{shape}"/></clipPath><rect width="{W}" height="{p}" fill="{PAGE}"/>'
        r = random.Random(i)      # speed lines behind the words
        for k in range(9): b += f'<rect class="dash" style="animation-delay:-{r.random()*2:.2f}s;animation-duration:{r.uniform(1.2, 2.6):.1f}s" x="{-200 if left else W}" y="{r.choice((7, 12, 17, p-18, p-13, p-8))}" width="{r.randint(60, 200)}" height="{r.choice((1.5, 2.5))}" fill="{ROSE}" opacity=".3"/>'
        b += f'<g clip-path="url(#s)">{img(pic, x0, 0, 532, p+8)}</g>'
        b += f'<path d="{edge}" stroke="{LINE}" stroke-width="7"/><path class="flick" d="{edge}" transform="translate({10 if left else -10} 0)" stroke="{ROSE}" stroke-width="3"/><path d="M0 {p}H{W}" stroke="{LINE}" stroke-width="4"/>' + (f'<path d="M0 2H{W}" stroke="{LINE}" stroke-width="4"/>' if i == 0 else '')
        off = 0 if left else 0
        b += T(tx, 62, name, 50, TEXT, 'black')
        for k, s in enumerate(lines): b += T(tx+2, 98+k*27, s, 21, SOFT)
        ty = 204
        if link:
            b += f'<g class="pulse"><path d="M24 172H138L128 212H24Z" fill="{ROSE}"/>' + T(78, 202, 'Play', 32, INK, 'black', 'middle') + '</g>' + T(150, 200, tool, 18, MUTE)
        else:
            b += T(tx+2, ty, 'Private', 28, DEEP, 'black') + T(tx+2+width('Private', 28, 'black')+14, ty-1, tool, 18, MUTE)
        if i < 2:      # a round of shots, tucked into the outer corner of each picture
            b += T(20 if left else 826, 146, ROUNDS[i], 32, '#fff', 'black', 'start' if left else 'end', extra=' stroke="#0e090d" stroke-width="8" stroke-linejoin="round" paint-order="stroke"') + '<g transform="translate(' + ('24' if left else '642') + ' 158) scale(1.06)">' + glasses(i, 0, 0) + '</g>'
        save(f'cut{i+1}', h, b, f'{name}. {" ".join(lines)} {tool}. {"Play" if link else "Private"}.', '@keyframes drain{0%,20%{transform:none}45%,92%{transform:scaleY(0)}100%{transform:none}}.drain{animation:drain 6.857s ease-in infinite;transform-box:fill-box;transform-origin:50% 100%}' + f'@keyframes dash{{to{{transform:translateX({1300 if left else -1300}px)}}}}.dash{{animation:dash 2s linear infinite}}@keyframes pulse{{50%{{transform:scale(1.06)}}}}.pulse{{animation:pulse 1.3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}')

def orders():
    h = 396; b = f'<ellipse cx="176" cy="318" rx="110" ry="14" fill="{ROSE}" opacity=".25" class="shadow"/>'
    b += f'<path id="rg" d="M176 62A134 134 0 1 1 175.9 62" fill="none"/><g class="spin"><text class="black" font-size="50" fill="{TEXT}" textLength="815" lengthAdjust="spacing"><textPath href="#rg">Orders up! One more round!</textPath></text></g>'
    b += f'<g class="dance">{img("chibi", 48, 72, 256, 245)}</g>'
    for i in range(6): b += f'<g class="float" style="animation-delay:-{i*.8:.1f}s">{heart(50+i*52, 120, (.8, 1.2, 1)[i%3], (ROSE, BLUSH)[i%2])}</g>'
    b += T(366, 56, 'Orders tonight', 50, TEXT, 'black')
    for i, (n, name, line, tool) in enumerate(CARDS):
        y = 82+i*102; k = ('bear', 'scales', 'house')[i]
        zig = ''.join(f'l-5 {90/12:.2f}l5 {90/12:.2f}' for _ in range(6))
        b += f'<g class="slip" style="animation-delay:-{i*.9}s;transform-origin:590px {y}px"><path d="M366 {y}H820{zig}H366Z" fill="{CARD}"/><path d="M462 {y+10}v70" stroke="{WINE}" stroke-width="2" stroke-dasharray="5 5"/><circle cx="590" cy="{y+2}" r="6" fill="{ROSE}" stroke="{INK}" stroke-width="2"/>'
        b += f'<clipPath id="o{i}"><rect x="374" y="{y+8}" width="78" height="74" rx="4"/></clipPath><g clip-path="url(#o{i})"><rect x="374" y="{y+8}" width="78" height="74" fill="{PLUM}"/>{part(k, 374, y+4, .368)}</g>'
        b += T(478, y+40, name, 36, INK, 'black') + T(478, y+70, line, 21, WINE) + T(804, y+38, tool, 17, WINE, anchor='end') + '</g>'
    save('orders', h, b, 'In progress: ' + '; '.join(f'{c[1]}: {c[2]}' for c in CARDS), '@keyframes spin{to{transform:rotate(360deg)}}.spin{animation:spin 24s linear infinite;transform-origin:176px 196px}@keyframes dance{0%,100%{transform:translateY(0) rotate(-3deg) scale(1.02,.97)}25%{transform:translateY(-16px) rotate(0) scale(.98,1.03)}50%{transform:translateY(0) rotate(3deg) scale(1.02,.97)}75%{transform:translateY(-16px) rotate(0) scale(.98,1.03)}}.dance{animation:dance 1.3s ease-in-out infinite;transform-origin:176px 316px}@keyframes shadow{0%,50%,100%{transform:scaleX(1)}25%,75%{transform:scaleX(.8)}}.shadow{animation:shadow 1.3s ease-in-out infinite;transform-origin:176px 318px}@keyframes slip{0%,100%{transform:rotate(-.9deg)}50%{transform:rotate(.9deg)}}.slip{animation:slip 3.6s ease-in-out infinite}@keyframes float{0%{transform:translateY(20px);opacity:0}25%{opacity:1}100%{transform:translateY(-100px);opacity:0}}.float{animation:float 4.8s linear infinite}.p-beam{animation:none}')

def level(total, active):
    lv = int(total**.5); nxt = (lv+1)**2; h = 486
    b = f'<defs><linearGradient id="a"><stop stop-color="{PAGE}"/><stop offset=".07" stop-color="{PAGE}" stop-opacity=".45"/><stop offset=".22" stop-color="{PAGE}" stop-opacity="0"/></linearGradient><linearGradient id="c" x2="0" y2="1"><stop offset=".86" stop-color="{PAGE}" stop-opacity="0"/><stop offset="1" stop-color="{PAGE}"/></linearGradient></defs>'
    b += img('sky'+MODE, 0, 0, W, 424) + f'<rect width="{W}" height="424" fill="url(#a)"/>' + img('chain', 150, 0, 636, 423) + f'<rect width="{W}" height="424" fill="url(#c)"/>' + sparks(30, 180, 830, 420, 9) + sparks(20, 180, 830, 260, 12)
    b += T(24, 66, 'GitHub', 64, TEXT, 'black') + T(24, 124, 'activity', 64, TEXT, 'black')
    for i, s in enumerate((f'{total:,} contributions', 'in the last year', f'{active} nights with', 'the lights on')): b += T(26, 166+i*28+(12 if i > 1 else 0), s, 23, TEXT if i % 2 == 0 else SOFT)
    n = 20; lit = int(n*total/nxt); step = (W-60)/n
    for i in range(n):      # the experience bar is a chain
        x = 30+i*step; on = i < lit; c = ROSE if on else OFF
        s = f'<rect x="{x:.1f}" y="{420 if i%2==0 else 427}" width="{step+9:.1f}" height="{28 if i%2==0 else 14}" rx="{12 if i%2==0 else 7}" fill="none" stroke="{PAGE}" stroke-width="13"/><rect x="{x:.1f}" y="{420 if i%2==0 else 427}" width="{step+9:.1f}" height="{28 if i%2==0 else 14}" rx="{12 if i%2==0 else 7}" fill="none" stroke="{c}" stroke-width="7"/>'
        b += f'<g class="{"link" if on else ""}" style="animation-delay:{i*.11:.2f}s">{s}</g>'
    b += T(26, 402, f'{nxt-total} more to break into level {lv+1}', 23, '#fff' if not MODE else TEXT, extra=f' stroke="{PAGE}" stroke-width="6" stroke-linejoin="round" paint-order="stroke"') + T(822, 476, f'{total} of {nxt}', 19, MUTE, anchor='end')
    save('level', h, b, f'GitHub activity. {total} contributions in the last year, {active} active days, {nxt-total} more to level {lv+1}.', '@keyframes link{0%,18%,100%{filter:none;transform:none}8%{filter:brightness(1.5);transform:translateY(-4px)}}.link{animation:link 3.6s ease-in-out infinite}')

def log(days, total):
    first = datetime.date.fromisoformat(min(days)); first -= datetime.timedelta((first.weekday()+1) % 7)
    cols = 1+(datetime.date.fromisoformat(max(days))-first).days//7; p = 798/cols; q = p-3
    shade = SQUARES; b = ''; months = {}
    for d, v in days.items():
        D = datetime.date.fromisoformat(d); k = (D-first).days; c, r = k//7, k % 7
        if D.day <= 7 and r == 0: months[c] = D.strftime('%b')
        b += f'<rect x="{24+c*p:.1f}" y="{30+r*p:.1f}" width="{q:.1f}" height="{q:.1f}" rx="2" fill="{shade[v]}"' + (f' class="glow" style="animation-delay:{c*.05:.2f}s"/>' if v else '/>')
    for c, m in months.items(): b += T(24+c*p, 18, m, 16, MUTE)
    y = 30+7*p+84
    r = random.Random(5)
    for i, x in enumerate((60, 92, 118, 420, 446, 742, 774, 800)):   # candles on the bar
        t = r.choice((22, 34, 46)); b += f'<rect x="{x-8}" y="{y-t:.0f}" width="16" height="{t}" fill="{WAX[1]}"/><path d="M{x-8} {y-t:.0f}h16v9q-3 6-5 0-2 10-5 2-3 5-6-2z" fill="{WAX[0]}"/>' + glow(x, round(y-t-14), 30, 30, .45, f'c{i}', i*.37) + f'<path class="flick" style="animation-delay:-{i*.37}s" d="M{x} {y-t-26:.0f}q9 13 0 24-9-11 0-24z" fill="{ROSE}"/><path d="M{x} {y-t-14:.0f}q4 6 0 11-4-5 0-11z" fill="#ffe3ea"/>'
    b += T(268, y-18, f'{total:,} drinks poured', 24, TEXT, 'black', 'middle') + T(594, y-18, 'and nobody is counting', 24, MUTE, 'black', 'middle')
    b += f'<rect x="16" y="{y:.0f}" width="814" height="10" fill="#3b2433"/><rect x="16" y="{y:.0f}" width="814" height="2.5" fill="{ASH}" opacity=".6"/>'
    b = T(24, 50, 'Night log', 46, TEXT, 'black') + stitch(180, 40, 600) + cross(820, 40, 1.1) + f'<g transform="translate(0 72)">{b}</g>'
    save('log', round(y+96), b, f'{total} contributions in the last year', '@keyframes glow{0%,12%,100%{filter:none}5%{filter:brightness(1.9)}}.glow{animation:glow 6s linear infinite}')

# a shot glass drawn after the game's, 68 wide and 99 tall, standing on 0,0
SHOT = f'''<g transform="scale(.25) translate(-209 -958)"><path d="M72 590Q74 563 209 563T346 590L304 928Q296 960 209 960T114 928Z" fill="#fff1f7" stroke="{INK}" stroke-width="13" paint-order="stroke"/>
<ellipse cx="209" cy="589" rx="126" ry="17" fill="#f1cfe3" stroke="#ee8fb0" stroke-width="4"/><path d="M150 578q40-9 90-5l-14 26q-50 2-82-6z" fill="#fff" opacity=".75"/>
<g class="p-liq"><path d="M97 662Q210 648 325 656L291 838Q282 872 213 876T139 846Z" fill="#fff6fb"/><path d="M97 662Q210 648 325 656L302 778q-14 14-26 4t-26 4-26-2-24 10-30 0-26 2-22-8z" fill="#efb4de"/><path d="M97 662Q210 648 325 656L313 718q-40 14-84 4t-66 2-54 0z" fill="#f2609d"/><path d="M118 672q30 4 62 18M278 706q14 2 22-10" stroke="#ffd3e4" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M97 662L139 846Q146 874 213 876T291 838L325 656" fill="none" stroke="#de5580" stroke-width="7"/></g>
<path d="M126 878Q209 906 292 878L290 922Q209 946 134 920Z" fill="#f8cfe2"/><path d="M146 900q20 26 44 10t40 4 44-14" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M90 612L126 900" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>'''

def mat(x0, x1, y0, X0, X1, y1):
    """The embroidered cloth, seen from the front: narrow at the back, wide at the front."""
    def at(u, v): f = v; return x0+(X0-x0)*f+u*((x1-x0)+((X1-X0)-(x1-x0))*f), y0+(y1-y0)*v
    P = lambda pts: 'M'+'L'.join('%.1f %.1f' % at(*p) for p in pts)
    b = f'<path d="{P([(0,0),(1,0),(1,1),(0,1)])}Z" fill="{MAT[0]}" stroke="{MAT[1]}" stroke-width="5" stroke-linejoin="round"/>'
    b += f'<path d="{P([(.03,.08),(.97,.08),(.97,.93),(.03,.93)])}Z" fill="none" stroke="{MAT[2]}" stroke-width="2.2" stroke-dasharray="74 7 16 7 40 9" opacity=".7"/><path d="{P([(.045,.14),(.955,.14),(.957,.88),(.043,.88)])}Z" fill="none" stroke="{MAT[2]}" stroke-width="1" stroke-dasharray="30 22" opacity=".5"/>'
    for sx, sy in ((0, 0), (1, 0)):      # curls in the back corners; the names stand at the front
        c = [[(.035,.34),(.075,.30),(.085,.12),(.055,.14),(.04,.2),(.062,.24)], [(.09,.1),(.12,.24),(.15,.2),(.17,.1)], [(.035,.4),(.06,.46),(.055,.56),(.034,.6)]]
        for q in c:
            q = [at(1-u if sx else u, 1-v if sy else v) for u, v in q]; d = 'M%.1f %.1f' % q[0]
            for k in range(1, len(q)-1): d += 'Q%.1f %.1f %.1f %.1f' % (*q[k], *(q[k+1] if k == len(q)-2 else ((q[k][0]+q[k+1][0])/2, (q[k][1]+q[k+1][1])/2)))
            b += f'<path d="{d}" fill="none" stroke="{MAT[3]}" stroke-width="2.6" stroke-linecap="round" opacity=".75"/>'
    return b

def ending():
    h = 802      # the room, then her behind the table, then the table top over her waist
    b = f'<defs><clipPath id="up"><path d="M0 0H{W}V464H0Z"/></clipPath><linearGradient id="tb" x2="0" y2="1"><stop stop-color="{PAGE}" stop-opacity="0"/><stop offset="1" stop-color="{PAGE}"/></linearGradient></defs>'
    b += img('room'+MODE, 0, 0, W, 589) + f'<rect y="588" width="{W}" height="136" fill="{PAGE}"/><g clip-path="url(#up)">{img("femme", -47, 24, 786, 442.4)}</g><rect y="480" width="{W}" height="109" fill="url(#tb)"/>'
    b += ''.join(f'<g class="drift" style="animation-delay:-{i*.9:.1f}s">{heart(676+(i*29)%90, 130, (.9, 1.3, 1)[i%3], (ROSE, BLUSH)[i%2])}</g>' for i in range(7))
    b += mat(130, 700, 472, 6, 840, 690) + img('hand', 580, 48, 334, 452.8) + bat(400, .6, 13, 5)
    for i, (n, name) in enumerate(STACK):
        cx = 423+(i-(len(STACK)-1)/2)*168; icon = base64.b64encode((ART/f'icons/{n}.svg').read_bytes()).decode()
        b += f'<ellipse cx="{cx:.1f}" cy="606" rx="42" ry="8" fill="#ff7fb0" opacity=".22"/><g transform="translate({cx:.1f} 608)"><g class="clink" style="animation-delay:{i*.857:.2f}s">{SHOT}</g></g>'
        b += f'<g class="hover" style="animation-delay:-{i*.5:.1f}s"><rect x="{cx-23:.1f}" y="448" width="46" height="46" rx="9" fill="#fffbe9" stroke="{INK}" stroke-width="4"/><image x="{cx-16:.1f}" y="455" width="32" height="32" href="data:image/svg+xml;base64,{icon}"/></g>' + T(round(cx, 1), 637, name, 20, TEXT, anchor='middle')
    for i, s in enumerate(LAST): b += T(W/2, 772, s, 46, TEXT, 'black', 'middle').replace('class="black"', f'class="black say s{i}" style="animation-delay:-{i*4}s"')
    save('ending', h, b, ' '.join(LAST) + ' Tools: ' + ', '.join(n for _, n in STACK), '@keyframes hover{50%{transform:translateY(-5px)}}.hover{animation:hover 3s ease-in-out infinite}@keyframes say{0%{opacity:0}4%,46%{opacity:1}50%,100%{opacity:0}}.say{animation:say 8s linear infinite both}@keyframes drift{0%{transform:translate(0,10px);opacity:0}15%{opacity:1}100%{transform:translate(-6px,-115px);opacity:0}}.drift{opacity:0;animation:drift 6.3s linear infinite}@keyframes clink{0%,14%,100%{transform:rotate(0)}2%{transform:rotate(-4deg)}5%{transform:rotate(3.4deg)}8%{transform:rotate(-2deg)}11%{transform:rotate(1deg)}}.clink{animation:clink 5.143s ease-in-out infinite}@media (prefers-reduced-motion:reduce){.s1{display:none}}')

def main():
    q = urllib.request.Request(f'https://github.com/users/{USER}/contributions', headers={'User-Agent': 'profile-page'}); page = urllib.request.urlopen(q, timeout=30).read().decode()
    days = {re.search(r'data-date="([^"]+)"', t)[1]: int(re.search(r'data-level="(\d)"', t)[1]) for t in re.findall(r'<td[^>]*data-date[^>]*>', page)}
    total = int(re.search(r'([\d,]+)\s+contributions?\s+in the last year', page)[1].replace(',', '')); active = sum(v > 0 for v in days.values())
    OUT.mkdir(exist_ok=True); [f.unlink() for f in OUT.glob('*.svg')]
    for mode in MODES: use(mode); title(); cuts(); orders(); level(total, active); log(days, total); ending()
    use('')
    P = lambda n, alt: f'<picture><source media="(prefers-color-scheme: light)" srcset="panels/{n}-light.svg"><img src="panels/{n}.svg" width="100%" align="top" alt="{escape(alt)}"></picture>'
    rows = [(f'<a href="{x[3]}">' + P(f'cut{i}', f'{x[0]}: {x[1]}') + '</a>') if x[3] else P(f'cut{i}', f'{x[0]}: {x[1]} Private.') for i, x in enumerate(POURS, 1)]
    rest = [P('orders', 'In progress: ' + '; '.join(f'{c[1]}: {c[2]}' for c in CARDS)), P('level', f'GitHub activity: {total} contributions in the last year'), P('log', f'{active} active days'), P('ending', 'Tools: ' + ', '.join(n for _, n in STACK))]
    credit = '\n<sub>Femme Soule is from <a href="https://store.steampowered.com/app/4150720/">Drunken Goddess Reflux</a>, © Alliance Arts Inc. Chibi by @Fgd_428.</sub>\n'
    (HERE/'README.md').write_text('<p>' + ''.join([P('title', 'Inomuu. Computer science, games, late hours. ' + ' '.join(SAY)), *rows, *rest]) + '</p>\n' + credit, encoding='utf8', newline='\n')
    print(total, active, sum(f.stat().st_size for f in OUT.iterdir())//1024, 'KB')
main()
