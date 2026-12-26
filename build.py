"""Gothic bar profile page. Edit the words below, then run: python build.py"""
import base64, datetime, json, math, random, re, urllib.request
from html import escape
from pathlib import Path
USER = 'inomuu'; EGGY = 'https://inomuu.github.io/eggy-chess/'
ABOUT = ("I study computer science and build **games**, **web apps** and **AI tools**. Pull up a chair: "
         "the menu below is everything I'm mixing right now, and one of them you can already try.")
CARDS = [('I', 'The Bear', 'A snow valley and its boss', 'Roblox, Luau'), ('II', 'The Scales', 'Balancing 24 heroes', 'TypeScript'), ('III', 'The House', 'A home for AI characters', 'Next.js, AI')]
POURS = [('Eggy Chess', 'Three in a row, where big eggs swallow small ones.', 'Next.js, TypeScript', EGGY),
         ('Etherblade', 'Anime fantasy roguelite. Every pair of heroes has a combo.', 'TypeScript', ''),
         ('Eternal Soul', 'Martial arts RPG with parties, clans and group dungeons.', 'Roblox, Luau', ''),
         ('Mellow AI', 'Create a character, then stay up talking to them.', 'Next.js, AI', '')]
STACK = [('figma', 'Figma'), ('chatgpt', 'ChatGPT'), ('blender', 'Blender'), ('claude', 'Claude'), ('robloxstudio', 'Roblox Studio'), ('unity', 'Unity')]
LAST = ['Thanks for stopping by.', 'One more round?']
HERE = Path(__file__).parent; ART, OUT = HERE/'art', HERE/'panels'; W = 846
INK, WALL, PLUM, ROSE, BLUSH, BONE, ASH = '#0e090d', '#170d15', '#321528', '#ff4f7e', '#f3a6bb', '#f2e8e6', '#a8949f'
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

def sign():
    b = '<defs><radialGradient id="d"><stop stop-color="#0e060c" stop-opacity=".95"/><stop offset=".55" stop-color="#0e060c" stop-opacity=".7"/><stop offset="1" stop-color="#0e060c" stop-opacity="0"/></radialGradient><clipPath id="in"><rect x="65" y="65" width="715" height="346"/></clipPath><radialGradient id="o"><stop stop-color="#ff4f7e" stop-opacity=".55"/><stop offset="1" stop-color="#ff4f7e" stop-opacity="0"/></radialGradient></defs>'
    b += img('pour', 0, 0, W, 476) + '<g clip-path="url(#in)"><ellipse cx="210" cy="385" rx="330" ry="150" fill="url(#d)"/></g><circle class="flick" cx="222" cy="172" r="150" fill="url(#o)" style="mix-blend-mode:screen"/>'
    b += '<g clip-path="url(#in)">' + bat(96, .8, 15, 4) + bat(140, .5, 11, 8) + '</g>' + sparks(26, 80, 740, 400, 2)
    b += T(92, 372, 'Inomuu', 104, BONE, 'black') + '<clipPath id="nm">' + T(92, 372, 'Inomuu', 104, BONE, 'black') + f'</clipPath><g clip-path="url(#nm)"><rect class="sweep" x="80" y="280" width="46" height="120" fill="{ROSE}"/></g>'
    b += '' + T(96, 398, 'Computer science, games, late hours', 20, BLUSH)
    save('sign', 476, b, 'Inomuu. Computer science, games, late hours. A horned bartender with pink hair holds out a glowing pink drink.')

def tab(total, active):
    lv = int(total**.5); nxt = (lv+1)**2; h = 392
    b = f'<defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="#5a1f3c"/><stop offset="1" stop-color="#1d0c17"/></linearGradient><clipPath id="a"><path d="M24 {h}V190C24 90 100 40 190 14 280 40 356 90 356 190V{h}Z"/></clipPath></defs>'
    b += f'<g clip-path="url(#a)"><rect width="380" height="{h}" fill="url(#g)"/>'
    for i in range(5): b += f'<g opacity=".2"><rect class="flick" style="animation-delay:-{i*.7}s" x="{36+i*66}" y="0" width="44" height="{h}" fill="{ROSE}"/></g>'
    for y in (96, 176, 256, 336): b += f'<rect x="0" y="{y}" width="380" height="7" fill="{WALL}" opacity=".75"/>'
    r = random.Random(8)
    for i in range(9): b += f'<g class="fall" style="animation-delay:-{i*1.1:.1f}s">{heart(r.randint(40, 340), 0, r.choice((.6, .8, 1.1)), r.choice((ROSE, BLUSH)))}</g>'
    b += '<g class="breathe">' + img('girl', -18, 52, 416, 384)
    # hypnotic eyes: rings that keep opening
    k = 416/585
    for ex, ey, c in ((323-90, 236-20, '#fff'), (424-90, 237-20, '#ffe1e1')):
        b += f'<circle class="eye" cx="{-18+ex*k:.1f}" cy="{52+ey*k:.1f}" r="13" fill="none" stroke="{c}" stroke-width="1.6"/>'
    b += '</g></g>'
    b += f'<path d="M24 {h}V190C24 90 100 40 190 14 280 40 356 90 356 190V{h}" fill="none" stroke="#4a3a46" stroke-width="9"/><path d="M24 {h}V190C24 90 100 40 190 14 280 40 356 90 356 190V{h}" fill="none" stroke="{ASH}" stroke-width="1.5"/>'
    b += T(404, 92, f'Level {lv}', 76, BONE, 'black') + stitch(406, 116, 236)
    b += T(404, 158, f'{total:,} contributions this year', 22) + T(404, 188, f'{active} nights with the lights on', 22) + T(404, 218, f'{nxt-total} more to reach level {lv+1}', 22, BLUSH)
    b += T(404, 290, 'Now mixing', 20, ASH) + T(404, 324, 'a Roblox action RPG', 32, BONE, 'black') + part('skull', 398, 334, .74) + cross(482, 364, 1.1) + cross(508, 364, 1.1) + cross(534, 364, 1.1)
    # the glass fills up towards the next level
    cx, t, bt = 742, 96, 296
    b += glow(cx, 326, 100, 26, .6, 'gl')
    b += f'<path d="M{cx-70} {t}H{cx+70}L{cx+52} 326H{cx-52}Z" fill="#fff" opacity=".07"/>' + liquid(cx, t+6, bt, 65, 50, total/nxt, ROSE, 'l1') + '<g class="up" fill="#fff">' + ''.join(f'<circle style="animation-delay:-{i*.47:.2f}s" cx="{cx-40+(i*37)%82}" cy="{bt-6}" r="{(2, 3.4, 2.6)[i%3]}"/>' for i in range(9)) + '</g>'
    b += f'<path d="M{cx-70} {t}L{cx-52} 326H{cx+52}L{cx+70} {t}" fill="none" stroke="{BONE}" stroke-width="4" stroke-linejoin="round"/><ellipse cx="{cx}" cy="{t}" rx="70" ry="9" fill="none" stroke="{BONE}" stroke-width="3.5"/><path d="M{cx-50} {bt+4}H{cx+50}" stroke="{BONE}" stroke-width="2.5" opacity=".6"/><path d="M{cx-52} 128l7 110" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".5"/>'
    b += T(cx, 362, f'{total} of {nxt}', 20, ASH, anchor='middle')
    save('tab', h, b, f'Level {lv}. {total} contributions this year, {active} active days, {nxt-total} more to level {lv+1}.', '@keyframes eye{0%{transform:scale(.2);opacity:0}40%{opacity:1}100%{transform:scale(1.15);opacity:0}}.eye{animation:eye 2.4s linear infinite;transform-box:fill-box;transform-origin:center}@keyframes breathe{50%{transform:translateY(-4px) rotate(.7deg)}}.breathe{animation:breathe 4.4s ease-in-out infinite;transform-origin:190px 440px}@keyframes fall{0%{transform:translate(0,-20px) rotate(0)}50%{transform:translate(16px,200px)}100%{transform:translate(-8px,420px)}}.fall{animation:fall 10s linear infinite}@keyframes up{0%{transform:translateY(0);opacity:0}15%{opacity:.7}85%{opacity:.6}100%{transform:translateY(-150px);opacity:0}}.up circle{opacity:0;animation:up 4.2s linear infinite}')

def head(name, text):
    w = width(text, 44, 'black')
    save('t-'+name, 74, T(24, 52, text, 44, BONE, 'black') + stitch(24+w+22, 40, W-24-w-22-52) + f'<circle class="run" cx="{24+w+22:.0f}" cy="40" r="3.2" fill="{ROSE}"/>' + f'<g class="swing">{cross(W-28, 38, 1)}</g>', text, f'@keyframes run{{0%{{transform:translateX(0);opacity:0}}8%,88%{{opacity:1}}100%{{transform:translateX({W-24-w-22-52:.0f}px);opacity:0}}}}.run{{animation:run 5s ease-in-out infinite}}@keyframes swing{{0%,100%{{transform:rotate(-14deg)}}50%{{transform:rotate(14deg)}}}}.swing{{animation:swing 2.8s ease-in-out infinite;transform-origin:{W-28}px 24px}}')

def cards():
    cw, ch = 252, 400; b = ''
    r = random.Random(3)
    snow = ''.join(f'<circle class="fall" style="animation-delay:-{r.random()*7:.1f}s;animation-duration:{r.uniform(5, 9):.1f}s" cx="{r.randint(0, 212)}" cy="0" r="{r.choice((1.6, 2.2, 3))}" fill="{BONE}"/>' for _ in range(18))
    pic = {'I': part('bear') + snow, 'II': part('scales'), 'III': part('house') + '<g class="fly" style="animation-duration:9s">' + part('bat', 0, 52, .6) + '</g>'}
    for i, (n, name, line, tool) in enumerate(CARDS):
        x = 24+i*273; y = 30 if i != 1 else 10
        b += f'<g class="card" style="animation-delay:-{i*1.7}s"><g transform="translate({x} {y})"><rect width="{cw}" height="{ch}" rx="12" fill="{WALL}" stroke="{ASH}" stroke-width="2"/><rect x="9" y="9" width="{cw-18}" height="{ch-18}" rx="6" fill="none" stroke="{ASH}" opacity=".6"/>'
        b += f'<clipPath id="k{i}"><path d="M20 282V130C20 84 70 66 126 48 182 66 232 84 232 130V282Z"/></clipPath><g clip-path="url(#k{i})"><rect width="{cw}" height="290" fill="{PLUM}"/><circle cx="126" cy="150" r="92" fill="#8a2f57" opacity=".8"/>'
        for a in range(0, 360, 20): b += f'<path d="M126 150L{126+190*math.cos(math.radians(a)):.0f} {150+190*math.sin(math.radians(a)):.0f}" stroke="{BLUSH}" opacity=".22"/>'
        b += f'<g transform="translate(20 48)">{pic[n]}</g><rect class="sweep" style="animation-delay:-{i*2}s" x="0" y="40" width="38" height="250" fill="#fff" opacity=".16"/></g><path d="M20 282V130C20 84 70 66 126 48 182 66 232 84 232 130V282Z" fill="none" stroke="{BONE}" stroke-width="2.5"/>'
        b += T(126, 38, n, 24, BLUSH, 'black', 'middle') + cross(28, 34, .8) + cross(224, 34, .8)
        b += T(126, 322, name, 36, BONE, 'black', 'middle') + T(126, 349, line, 19, BLUSH, anchor='middle') + T(126, 374, tool, 17, ASH, anchor='middle') + '</g></g>'
    save('cards', 444, b, '; '.join(f'{c[1]}: {c[2]}' for c in CARDS), '@keyframes card{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}.card{animation:card 6s ease-in-out infinite}@keyframes tip{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}.p-beam{animation:tip 4s ease-in-out infinite;transform-origin:106px 82px}@keyframes nod{50%{transform:translateY(3px) rotate(-1.4deg)}}.p-head{animation:nod 3.6s ease-in-out infinite;transform-origin:106px 230px}@keyframes win{0%,60%,72%,100%{opacity:1}64%,68%{opacity:.25}}.p-win{animation:win 3.8s linear infinite}@keyframes smoke{0%{transform:translateY(6px);opacity:0}30%{opacity:1}100%{transform:translateY(-16px) skewX(-14deg);opacity:0}}.p-smoke{animation:smoke 3.4s linear infinite}@keyframes gem{50%{filter:brightness(1.35)}}.p-gem{animation:gem 1.8s ease-in-out infinite}@keyframes fall{0%{transform:translate(0,-10px)}50%{transform:translate(12px,115px)}100%{transform:translate(-6px,245px)}}.fall{animation:fall 7s linear infinite}')

def pours():
    n = len(POURS); h = 112
    for i, (name, line, tool, link) in enumerate(POURS):
        top, bot = i == 0, i == n-1
        b = f'<path d="M25 {h+9}V{10 if top else -9}' + ('H821' if top else 'M821 -9') + f'V{h-10 if bot else h+9}' + (f'H25' if bot else '') + f'" fill="none" stroke="{ASH}" stroke-width="2"/>'
        b = f'<rect x="25" y="{10 if top else 0}" width="796" height="{h-(10 if top else 0)-(10 if bot else 0)}" fill="{WALL}"/>' + (f'<path d="M25 {h}V10H821V{h}" fill="none" stroke="{ASH}" stroke-width="2"/>' if top else f'<path d="M25 0V{h-10}H821V0" fill="none" stroke="{ASH}" stroke-width="2"/>' if bot else f'<path d="M25 0V{h}M821 0V{h}" stroke="{ASH}" stroke-width="2"/>')
        b += ('' if bot else f'<path d="M130 {h-.5}H790" stroke="{ASH}" opacity=".3"/>') + part(f'g{i+1}', 36, 8 if not top else 14, .98 if not (top or bot) else .92)
        state = 'Play' if link else 'Private'; sw = width(state, 30, 'black'); nw = width(name, 38, 'black')
        b += T(132, 54, name, 38, BONE, 'black') + T(132, 84, line, 20, '#d9c6cd') + T(790, 52, state, 30, ROSE if link else ASH, 'black', 'end') + T(790, 84, tool, 17, ASH, anchor='end')
        b += f'<path d="M{132+nw+16:.0f} 50H{790-sw-16:.0f}" stroke="{ASH}" stroke-width="2.4" stroke-dasharray="0 9" stroke-linecap="round" opacity=".7" class="dots"/>'
        if link: b += f'<path class="flick" d="M{790-sw:.0f} 59h{sw:.0f}" stroke="{ROSE}" stroke-width="2"/>'
        save(f'pour{i+1}', h, b, f'{name}. {line} {tool}. {state}.', '@keyframes dots{to{stroke-dashoffset:-18}}.dots{animation:dots 1.6s linear infinite}')

def shelf():
    h = 292; b = f'<defs><linearGradient id="w" x2="0" y2="1"><stop stop-color="{PLUM}"/><stop offset="1" stop-color="#b04a78"/></linearGradient></defs>'
    for i in range(3):      # arched windows behind the bottles
        x = 32+i*266; b += f'<path class="flick" style="animation-duration:{5+i}s" d="M{x} 226V90Q{x} 30 {x+125} 10Q{x+250} 30 {x+250} 90V226Z" fill="url(#w)" opacity=".8"/>'
        b += f'<path d="M{x+125} 10V226M{x+62} 26V226M{x+188} 26V226M{x} 120H{x+250}" stroke="{INK}" stroke-width="5"/>'
    b += bat(20, .7, 12, 3)
    for i, (k, name) in enumerate(STACK):
        cx = 88+i*134; icon = base64.b64encode((ART/f'icons/{k}.svg').read_bytes()).decode()
        b += f'<g transform="translate({cx-60*1.1:g} 17.5)"><g class="clink" style="animation-delay:{i*.9:.1f}s">{part(f"b{i+1}", 0, 0, 1.1)}<image x="48" y="136" width="36" height="36" href="data:image/svg+xml;base64,{icon}"/></g></g>'
        b += T(cx, 270, name, 20, BONE, anchor='middle')
    b += f'<rect x="16" y="226" width="814" height="12" fill="#3b2433"/><rect x="16" y="226" width="814" height="3" fill="{ASH}" opacity=".6"/>'
    save('shelf', h, b, 'Tools: ' + ', '.join(n for _, n in STACK), '@keyframes clink{0%,14%,100%{transform:rotate(0)}2%{transform:rotate(-4deg)}5%{transform:rotate(3.4deg)}8%{transform:rotate(-2deg)}11%{transform:rotate(1deg)}}.clink{animation:clink 5.4s ease-in-out infinite;transform-origin:66px 209px}@keyframes shine{50%{opacity:.35}}.p-shine{animation:shine 2.2s ease-in-out infinite}')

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
    for i, x in enumerate((78, 432, 768)):      # candles on the bar
        b += glow(x, round(y-62), 70, 50, .4, f'c{i}', i*.8) + part('candles', x-55, y-88, 1)
    b += part('skull', 664, y-50, .72) + bat(y-88, .55, 14, 6)
    b += T(268, y-18, f'{total:,} drinks poured', 24, BONE, 'black', 'middle') + T(572, y-18, 'and nobody is counting', 24, ASH, 'black', 'middle')
    b += f'<rect x="16" y="{y:.0f}" width="814" height="10" fill="#3b2433"/><rect x="16" y="{y:.0f}" width="814" height="2.5" fill="{ASH}" opacity=".6"/>'
    save('log', round(y+24), b, f'{total} contributions in the last year', '@keyframes glow{0%,12%,100%{filter:none}5%{filter:brightness(1.9)}}.glow{animation:glow 6s linear infinite}')

def last():
    h = 423; b = img('bar', 0, 0, W, h) + f'<defs><linearGradient id="v" x2="0" y2="1"><stop offset=".6" stop-color="{INK}" stop-opacity="0"/><stop offset="1" stop-color="{INK}" stop-opacity=".85"/></linearGradient></defs><rect width="{W}" height="{h}" fill="url(#v)"/>' + sparks(12, 60, 780, 400, 7)
    b += glow(641, 140, 120, 120, .3, 'gw') + ''.join(f'<g class="drift" style="animation-delay:-{i*.9:.1f}s">{heart(604+(i*29)%76, 100, (.7, 1, .8)[i%3], (ROSE, BLUSH)[i%2])}</g>' for i in range(7)) + ''.join(f'<g class="drift" style="animation-delay:-{i*1.6:.1f}s">{heart(330+i*9, 130, .6, ROSE)}</g>' for i in range(3))
    for i, s in enumerate(LAST): b += T(W/2, 398, s, 32, BONE, 'text', 'middle', f' class2="" style="animation-delay:{i*4}s;paint-order:stroke;stroke:#0e090d;stroke-width:6px"').replace('class="text"', f'class="text say s{i}"')
    b = b.replace(' class2=""', '') + f'<rect x="1.5" y="1.5" width="{W-3}" height="{h-3}" fill="none" stroke="#3b2f38" stroke-width="3"/>'
    save('last', h, b, ' '.join(LAST), '@keyframes drift{0%{transform:translate(0,10px);opacity:0}15%{opacity:1}60%{transform:translate(10px,-55px)}100%{transform:translate(-6px,-105px);opacity:0}}.drift{opacity:0;animation:drift 6.3s linear infinite}@keyframes say{0%{opacity:0}5%,45%{opacity:1}50%,100%{opacity:0}}.say{animation:say 8s linear infinite both}@media (prefers-reduced-motion:reduce){.s1{display:none}}')

def main():
    q = urllib.request.Request(f'https://github.com/users/{USER}/contributions', headers={'User-Agent': 'profile-page'}); page = urllib.request.urlopen(q, timeout=30).read().decode()
    days = {re.search(r'data-date="([^"]+)"', t)[1]: int(re.search(r'data-level="(\d)"', t)[1]) for t in re.findall(r'<td[^>]*data-date[^>]*>', page)}
    total = int(re.search(r'([\d,]+)\s+contributions?\s+in the last year', page)[1].replace(',', '')); active = sum(v > 0 for v in days.values())
    OUT.mkdir(exist_ok=True)
    sign(); tab(total, active); cards(); pours(); shelf(); log(days, total); last()
    heads = [('cards', 'On the cards'), ('menu', 'House pours'), ('shelf', 'Behind the bar'), ('log', 'Night log')]
    for k, v in heads: head(k, v)
    P = lambda n, alt: f'<img src="panels/{n}.svg" width="100%" align="top" alt="{escape(alt)}">'
    H = dict(heads); blk = lambda *a: '<p>' + ''.join(a) + '</p>\n'
    rows = [(f'<a href="{x[3]}">' + P(f'pour{i}', f'{x[0]}: {x[1]}') + '</a>') if x[3] else P(f'pour{i}', f'{x[0]}: {x[1]} Private.') for i, x in enumerate(POURS, 1)]
    (HERE/'README.md').write_text('\n'.join([blk(P('sign', 'Inomuu. Computer science, games, late hours.')), ABOUT + '\n', blk(P('tab', f'{total} contributions this year')),
        blk(P('t-cards', H['cards']), P('cards', '; '.join(f'{c[1]}: {c[2]}' for c in CARDS))), blk(P('t-menu', H['menu']), *rows),
        blk(P('t-shelf', H['shelf']), P('shelf', ', '.join(n for _, n in STACK))), blk(P('t-log', H['log']), P('log', f'{total} contributions in the last year')), blk(P('last', ' '.join(LAST)))]), encoding='utf8', newline='\n')
    print(total, active, sum(f.stat().st_size for f in OUT.iterdir())//1024, 'KB')
main()
