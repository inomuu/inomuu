"""Draws art/cute.webp, the calico's portrait: the sleeping cat of room.webp, redrawn pixel by pixel. Run: python art/cute_cat.py"""
from pathlib import Path
from PIL import Image, ImageDraw
CAT = """
..........###
.........#OOo#
.###.....#OPo#
#GGG##.##OOPP#.#######
#PGGGG#WOOOPP##OOOGGGG##
#PPGGGWOOOOOOO#OOOGGGGGG#
#PGGGGWOOOOOOOoOOWWGGGGOO#
.#GGGWWWOOOOOObWWWWWGGGOOo#
.#GGGWWWWOOOOObWWWWWWWOOOo#
.#GGWWWWWWOOOObWwWWWWWWOOoo#
.#OWWWWWW###WWbWwWWWWWWWOoo#
.#O###WWWWWWWWbWwWWWWWWWOoo#
.#OWWWWPWWWPPWbWwWWWWWWWboo#
.#WPPWWWWWWWWbWWwWWWWWwbboo#
..#WWWWWWbbbbWWWw#wwww#OOoo#
...#####wwWWWW########OOoo#
.......#WWWWW#GGGGGOOOOo##
........#####.#GGGGOOO###
...............#######
""".strip('\n').split('\n')
COLOUR = {'#': '#3a283a', 'W': '#fffaf0', 'w': '#e8d8d6', 'O': '#f5ae58', 'o': '#de8a55', 'G': '#6c5c62', 'P': '#f3aba8', 'b': '#a8706a'}
N = 36
im = Image.new('RGB', (N, N), '#eadfe6'); d = ImageDraw.Draw(im)
# the pale stone behind and under it
d.line([(9, 0), (9, 14)], '#cdbdd8')
d.polygon([(0, 24), (18, 17), (35, 24), (35, 27), (18, 34), (0, 27)], '#fbf4ef'); d.polygon([(0, 28), (18, 35), (0, 35)], '#e9dcd8'); d.polygon([(35, 28), (18, 35), (35, 35)], '#c3b2d2')
for x, y, s in ((22, 7, 5), (29, 1, 5)):            # z z
    d.line([(x, y), (x+s-1, y)], '#9a86b4'); d.line([(x+s-1, y), (x, y+s-1)], '#9a86b4'); d.line([(x, y+s-1), (x+s-1, y+s-1)], '#9a86b4')
for y, row in enumerate(CAT):
    for x, c in enumerate(row):
        if c != '.': im.putpixel((x+4, y+11), tuple(int(COLOUR[c][i:i+2], 16) for i in (1, 3, 5)))
im.resize((N*8, N*8), Image.NEAREST).save(Path(__file__).parent/'cute.webp', lossless=True, method=6)
