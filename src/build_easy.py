# Builds Easy-worksheet-joyeux-noel.pdf: a simple print-off sheet for younger learners
# (colour by numbers, an easy wordsearch, spot the difference, answers).
import base64, random, subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
fonts = sys.argv[1] if len(sys.argv) > 1 else '/tmp/node_modules/@fontsource'
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(root, 'Easy-worksheet-joyeux-noel.pdf')
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
PS = b64(f'{fonts}/press-start-2p/files/press-start-2p-latin-400-normal.woff2')
VT = b64(f'{fonts}/vt323/files/vt323-latin-400-normal.woff2')

PAL = {'k': '#1b1b1b', 'w': '#ffffff', 'r': '#d12b2b', 'g': '#3fa33a', 'y': '#f5c518', 'b': '#8b5a2b', 'o': '#e8812a',
       'l': '#2f6fd6', 's': '#cfe3ff', 'x': '#9e9e9e', 'p': '#f2c29b'}
SP = {'etoile': '...yy...|...yy...|yyyyyyyy|.yyyyyy.|..yyyy..|.yy..yy.|yy....yy|........',
      'sapin': '...yy...|...gg...|..gggg..|.ggrggg.|..gggg..|.ggggyg.|gggggggg|...bb...',
      'cadeaux': '..y..y..|...yy...|rrryyrrr|rrryyrrr|yyyyyyyy|rrryyrrr|rrryyrrr|rrryyrrr',
      'renne': 'b.b..b.b|.bb..bb.|..bbbb..|..kbbk..|..bbbb..|..bkkb..|..bbbb..|..b..b..',
      'traineau': 'r.......|rr......|rrr..rrr|rrrrrrrr|rrrrrrr.|.y...y..|yyyyyyyy|........',
      'pere': '...rr...|..rrrr.w|.wwwwww.|.pppppp.|.pkppkp.|.wwwwww.|..wwww..|...ww...',
      'boule': '...yy...|...xx...|..llll..|.lwllll.|.llllll.|.llllll.|..llll..|........',
      'lutins': '...gg...|..gggg..|.ggggggy|.pppppp.|.pkppkp.|.pprrpp.|..gggg..|..g..g..',
      'bonhomme': '..kkkk..|.kkkkkk.|..wwww..|..kwwk..|..wwow..|.rrrrrr.|.wwwwww.|..wwww..'}
def spr(k, cls=''):
    cells = ''.join(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{PAL[c]}"/>' for y, row in enumerate(SP[k].split('|')) for x, c in enumerate(row) if c != '.')
    return f'<svg class="sp {cls}" viewBox="0 0 8 8" shape-rendering="crispEdges" aria-hidden="true">{cells}</svg>'

# ── 1 · colour by numbers: a Christmas tree with presents ──
TREE = ['.......YY.......', '......YYYY......', '.......YY.......', '.......GG.......', '......GGGG......', '.....GGRGGG.....',
        '....GGGGGGGG....', '.....GGGGBG.....', '....GGGGGGGG....', '...GGYGGGGGGG...', '..GGGGGGGRGGGG..', '.GGGBGGGGGGGGYG.',
        'GGGGGGGGGGGGGGGG', '.......NN.......', '.RRYRR.NN.BBYBB.', '.RRYRR....BBYBB.', '.YYYYY....YYYYY.', '.RRYRR....BBYBB.']
assert all(len(r) == 16 for r in TREE)
KEY = [('G', 1, 'vert', 'un', '#3fa33a'), ('Y', 2, 'jaune', 'deux', '#f5c518'), ('R', 3, 'rouge', 'trois', '#d12b2b'),
       ('B', 4, 'bleu', 'quatre', '#2f6fd6'), ('N', 5, 'marron', 'cinq', '#8b5a2b')]
NUM = {k: n for k, n, *_ in KEY}; COL = {k: c for k, n, f, e, c in KEY}
def cbn(filled=False):
    h = ''
    for row in TREE:
        h += '<tr>' + ''.join(f'<td style="background:{COL[c]}"></td>' if filled and c != '.' else f'<td>{NUM[c] if c != "." else ""}</td>' for c in row) + '</tr>'
    return f'<table class="cbn{" filled" if filled else ""}">{h}</table>'
key_html = ''.join(f'<div class="k"><b>{w}</b><span class="sw" style="background:{c}"></span><span>{f}</span></div>' for k, n, f, w, c in KEY)

# ── 2 · an easy wordsearch: across and down only ──
WORDS = [('NOEL', 'Noël', 'Christmas', 'etoile'), ('SAPIN', 'le sapin', 'the Christmas tree', 'sapin'), ('ETOILE', 'l\'étoile', 'the star', 'etoile'),
         ('RENNE', 'le renne', 'the reindeer', 'renne'), ('BOULE', 'la boule', 'the bauble', 'boule'), ('LUTIN', 'le lutin', 'the elf', 'lutins'),
         ('CADEAU', 'le cadeau', 'the present', 'cadeaux'), ('TRAINEAU', 'le traîneau', 'the sleigh', 'traineau')]
N = 10
def place(seed):
    rnd = random.Random(seed); g = [[''] * N for _ in range(N)]; where = {}
    for w, *_ in sorted(WORDS, key=lambda t: -len(t[0])):
        for _ in range(500):
            d = rnd.choice(['a', 'a', 'd']); r = rnd.randrange(N if d == 'a' else N - len(w) + 1); c = rnd.randrange(N - len(w) + 1 if d == 'a' else N)
            cells = [(r, c + i) if d == 'a' else (r + i, c) for i in range(len(w))]
            if all(g[y][x] == '' for y, x in cells):
                for i, (y, x) in enumerate(cells): g[y][x] = w[i]
                where[w] = cells; break
        else: return None
    filler = 'ABCDEFGHIJLMNOPRSTUV'
    for y in range(N):
        for x in range(N):
            if not g[y][x]: g[y][x] = rnd.choice(filler)
    return g, where
seed = 3
while not place(seed): seed += 1
GRID, WHERE = place(seed)
def ws(show=False, small=False):
    hit = {cell for cells in WHERE.values() for cell in cells} if show else set()
    return f'<table class="ws{" small" if small else ""}">' + ''.join('<tr>' + ''.join(f'<td class="{"hit" if (y, x) in hit else ""}">{GRID[y][x]}</td>' for x in range(N)) + '</tr>' for y in range(N)) + '</table>'
wordlist = ''.join(f'<div class="wl"><span class="tick"></span>{spr(s)}<b>{w}</b><small>{fr} · {en}</small></div>' for w, fr, en, s in WORDS)

# ── 3 · spot the difference: a snowman and a tree in the snow ──
W2, H2 = 20, 14
def scene(b=False):
    g = [['s'] * W2 for _ in range(H2)]
    for y in range(11, H2):
        for x in range(W2): g[y][x] = 'w'
    for (x, y) in [(6, 0), (11, 3), (18, 12 - 12), (9, 6), (1, 7)]: g[y][x] = 'w'
    g[1][1] = 'y'                                   # a star in the sky
    if not b: g[2][9] = 'y'                         # difference 1: a second star (only in picture A)
    for x in range(4, 7): g[1][x] = 'k'             # the snowman's hat
    for x in range(3, 8): g[2][x] = 'k'
    for y in range(3, 6):
        for x in range(4, 7): g[y][x] = 'w'
    g[3][4] = g[3][6] = 'k'; g[4][5] = 'o'
    for x in range(4, 7): g[6][x] = 'g' if b else 'r'   # difference 2: the scarf colour
    for y in range(7, 10):
        for x in range(3, 8): g[y][x] = 'w'
    for x in range(4, 7): g[10][x] = 'w'
    g[7][5] = 'k'
    if not b: g[9][5] = 'k'                        # difference 3: a missing button
    for y in range(2, 10):                         # the tree
        hw = [0, 1, 1, 2, 2, 3, 3, 3][y - 2]
        for x in range(15 - hw, 16 + hw): g[y][x] = 'g'
    g[1][15] = 'y'; g[10][15] = 'b'
    g[5][14] = 'r'; g[7][16] = 'l' if b else 'r'; g[9][13] = 'r'   # difference 4: a blue bauble
    c = 'l' if b else 'r'                           # difference 5: the present colour
    for y in (9, 10):
        g[y][8] = c; g[y][9] = 'y'; g[y][10] = c
    return g
DIFFS = [(9, 2), (5, 6), (5, 9), (16, 7), (9, 9.5)]
def scene_svg(g, circles=False):
    cells = ''.join(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{PAL[c]}"/>' for y, row in enumerate(g) for x, c in enumerate(row))
    ring = ''.join(f'<circle cx="{x + .5}" cy="{y + .5}" r="1.6" fill="none" stroke="#d12b2b" stroke-width=".28"/>' for x, y in DIFFS) if circles else ''
    return f'<svg class="scene" viewBox="0 0 {W2} {H2}" shape-rendering="crispEdges">{cells}{ring}</svg>'
A, Bs = scene(False), scene(True)
assert sum(a != b for ra, rb in zip(A, Bs) for a, b in zip(ra, rb)) == 1 + 3 + 1 + 1 + 4

random.seed(7)
flakes = lambda: ''.join(f'<i class="flake" style="left:{random.random() * 100:.1f}%;top:{random.random() * 80:.1f}%"></i>' for _ in range(30))

html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Fiche facile · Joyeux Noël</title><style>
@font-face{{font-family:"Press Start 2P";src:url(data:font/woff2;base64,{PS}) format("woff2")}}
@font-face{{font-family:VT323;src:url(data:font/woff2;base64,{VT}) format("woff2")}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{font:22px/1.2 VT323,monospace;color:#1b1b1b}}
.page{{width:210mm;height:297mm;padding:10mm 12mm 7mm;overflow:hidden;page-break-after:always;display:flex;flex-direction:column;gap:4mm}}
.page:last-child{{page-break-after:auto}}.page>*{{flex-shrink:0}}
h1,h2{{font-family:"Press Start 2P",monospace;font-weight:400}}
.top{{background:linear-gradient(#0d1530,#24386e);color:#fff;padding:5mm 6mm 0;margin:-10mm -12mm 0;position:relative;overflow:hidden}}
.top .tag{{font:9px "Press Start 2P";color:#ffe08a}}.top h1{{font-size:24px;margin:2.5mm 0 3mm;text-shadow:3px 3px 0 #000}}
.top .who{{display:flex;gap:6mm;margin:0 0 3mm;font-size:22px}}.top .who span{{flex:1;border-bottom:2px dashed #b9c8f0;padding-bottom:1mm}}
.top .spr{{position:absolute;right:8mm;top:5mm;display:flex;gap:3mm}}.top .spr svg{{width:15mm;height:15mm}}
.flake{{position:absolute;width:5px;height:5px;background:#fff}}
.ground{{height:6mm;margin:0 -6mm;background:linear-gradient(#fff 0 2.6mm,#dfe9f5 2.6mm 3.6mm,transparent 3.6mm),repeating-linear-gradient(90deg,#0000 0 9mm,#0003 9mm 9.5mm),linear-gradient(#7a5232,#5e3d22)}}
.box{{border:3px solid #1b1b1b;box-shadow:inset 3px 3px 0 #fff,inset -3px -3px 0 #8b8b8b;background:#ececec;padding:3mm 4mm}}
h2{{font-size:13px;margin:0 0 2.5mm;display:flex;align-items:center;gap:3mm}}
h2 .n{{background:#3f8f2b;color:#fff;padding:3px 7px 4px;border:2px solid #000}}h2 svg{{width:8mm;height:8mm}}
.inst{{margin:0 0 2.5mm;font-size:22px}}.inst small{{color:#555;font-size:19px}}
svg.sp{{shape-rendering:crispEdges}}
.cbnwrap{{display:flex;justify-content:center;margin-top:3mm}}
table{{border-collapse:collapse}}
.cbn td{{width:9.6mm;height:9.6mm;border:1px solid #9a9a9a;background:#fff;text-align:center;vertical-align:middle;font:11px "Press Start 2P";padding:0}}
.cbn.filled td{{width:3.6mm;height:3.6mm;border-color:#ccc}}
.keys{{display:grid;grid-template-columns:repeat(5,1fr);gap:2.5mm}}
.k{{display:grid;grid-template-columns:7mm 1fr;align-items:center;gap:1mm 2mm;background:#fff;border:2px solid #1b1b1b;padding:1.5mm 2mm;font-size:24px}}
.k b{{font:11px "Press Start 2P";grid-column:1/3;text-align:center;padding:1mm 0}}.k .sw{{grid-column:1/3;height:7mm;border:2px solid #1b1b1b}}.k span:not(.sw){{grid-column:1/3;text-align:center}}.k small{{grid-column:1/3;text-align:center;color:#555;font-size:17px;margin-top:-1.5mm}}
.wsw{{display:grid;grid-template-columns:auto 1fr;gap:5mm;align-items:start}}
.ws td{{width:8.4mm;height:8.4mm;border:1px solid #9a9a9a;background:#fff;text-align:center;vertical-align:middle;font:14px "Press Start 2P";padding:0}}
.ws td.hit{{background:#ffe08a}}.ws.small td{{width:5.6mm;height:5.6mm;font-size:9px}}
.ansrow{{display:grid;grid-template-columns:auto 1fr;gap:4mm}}.ansrow .ansgrid{{grid-template-columns:1fr}}
.wls{{display:flex;flex-direction:column;gap:2.2mm}}
.wl{{display:grid;grid-template-columns:6mm 8mm 1fr;align-items:center;gap:2mm;font-size:20px;line-height:1}}
.wl b{{font:10px "Press Start 2P";grid-column:3;margin-bottom:.8mm}}.wl small{{grid-column:3;color:#555;font-size:17px}}.wl svg{{width:8mm;height:8mm;grid-row:span 2}}
.tick{{width:5mm;height:5mm;border:2px solid #1b1b1b;background:#fff;grid-row:span 2}}
.spot{{display:grid;grid-template-columns:1fr 1fr;gap:5mm}}
.spot figure{{margin:0;text-align:center}}.spot figcaption{{font:10px "Press Start 2P";margin-bottom:1.5mm}}
svg.scene{{width:100%;border:3px solid #1b1b1b;display:block}}
.count{{display:flex;align-items:center;gap:3mm;margin-top:3mm;font-size:22px}}.count span{{width:8mm;height:8mm;border:3px solid #1b1b1b;background:#fff}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;font-size:17px;color:#555}}
.ansgrid{{display:grid;grid-template-columns:auto 1fr;gap:6mm;align-items:start}}
.anslist{{font-size:21px;line-height:1.35;margin:0;padding-left:6mm}}
</style></head><body>

<section class="page">
  <div class="top"><div class="tag">FICHE FACILE · EASY · JOYEUX NOËL</div><h1>Joyeux Noël !</h1>
    <div class="spr">{spr("pere")}{spr("sapin")}{spr("cadeaux")}</div>
    <div class="who"><span>Nom :</span><span>Date :</span></div>{flakes()}<div class="ground"></div></div>
  <div class="box">
    <h2><span class="n">1</span> Colorie ! {spr("sapin")}</h2>
    <p class="inst">Read the number in French. Colour each square with the colour for its number. <small>Leave the empty squares white.</small></p>
    <div class="keys">{key_html}</div><div class="cbnwrap">{cbn()}</div>
  </div>
  <div class="foot"><span>L'Évasion de Noël · Fiche facile</span><span>1 / 2</span></div>
</section>

<section class="page">
  <div class="box">
    <h2><span class="n">2</span> Cherche les mots {spr("etoile")}</h2>
    <p class="inst">Find the 8 Christmas words. They go across → or down ↓. <small>Tick each word when you find it.</small></p>
    <div class="wsw">{ws()}<div class="wls">{wordlist}</div></div>
  </div>
  <div class="box">
    <h2><span class="n">3</span> Trouve les 5 différences {spr("bonhomme")}</h2>
    <p class="inst">Look at the two pictures. Circle 5 things that are different in picture B.</p>
    <div class="spot"><figure><figcaption>A</figcaption>{scene_svg(A)}</figure><figure><figcaption>B</figcaption>{scene_svg(Bs)}</figure></div>
    <div class="count">Colour a box for each difference you find:<span></span><span></span><span></span><span></span><span></span></div>
  </div>
  <div class="foot"><span>L'Évasion de Noël · Fiche facile</span><span>2 / 2</span></div>
</section>

<section class="page">
  <div class="top" style="padding-bottom:4mm"><div class="tag">POUR LE PROFESSEUR · FOR THE TEACHER</div><h1 style="font-size:18px;margin:2mm 0 0">Les Réponses</h1></div>
  <div class="ansrow"><div class="box"><h2><span class="n">1</span> Colorie !</h2>{cbn(True)}</div>
  <div class="box"><h2><span class="n">2</span> Cherche les mots</h2><div class="ansgrid">{ws(True, True)}<p class="anslist">{"<br>".join(f"{w} = {fr}" for w, fr, en, s in WORDS)}</p></div></div></div>
  <div class="box"><h2><span class="n">3</span> Les 5 différences</h2><div class="ansgrid"><div style="width:80mm">{scene_svg(Bs, True)}</div>
    <ol class="anslist"><li>The second star in the sky has gone.</li><li>The scarf is green, not red.</li><li>The snowman has one button, not two.</li><li>One bauble on the tree is blue.</li><li>The present is blue, not red.</li></ol></div></div>
  <div class="foot"><span>L'Évasion de Noël · Fiche facile · answers</span><span>Words: Linguascope Joyeux Noël</span></div>
</section>
</body></html>'''
tmp = '/tmp/easy_built.html'; open(tmp, 'w').write(html)
subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={out}', f'file://{tmp}'], check=True, capture_output=True)
print('built', out)
