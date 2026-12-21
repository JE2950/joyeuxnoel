# Builds Easy-worksheet-2-joyeux-noel.pdf: round two of the easy print-off sheet
# (join the dots 1-20, the advent calendar, counting to 20, il / elle / ils / elles, answers).
import base64, random, subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
fonts = sys.argv[1] if len(sys.argv) > 1 else '/tmp/node_modules/@fontsource'
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(root, 'Easy-worksheet-2-joyeux-noel.pdf')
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
      'chaussette': '..wwww..|..rrrr..|..rwrr..|..rrrr..|..rrwr..|rrrrrr..|rrrrrr..|.rrrr...'}
GIRL = {'g': '#d12b2b'}
def spr(k, rc=None, cls=''):
    rc = rc or {}
    cells = ''.join(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{rc.get(c, PAL[c])}"/>' for y, row in enumerate(SP[k].split('|')) for x, c in enumerate(row) if c != '.')
    return f'<svg class="sp {cls}" viewBox="0 0 8 8" shape-rendering="crispEdges" aria-hidden="true">{cells}</svg>'
NW = ['zéro', 'un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze', 'treize', 'quatorze', 'quinze', 'seize', 'dix-sept', 'dix-huit', 'dix-neuf', 'vingt']
strip = ''.join(f'<div><b>{i}</b><span>{NW[i]}</span></div>' for i in range(1, 21))

# ── 1 · join the dots: a stocking ──
PTS = [(30, 6), (50, 6), (70, 6), (70, 23), (70, 40), (70, 57), (80, 66), (92, 72), (98, 84), (96, 98), (86, 108), (72, 112), (56, 112), (42, 108), (32, 98), (28, 86), (29, 70), (30, 54), (30, 38), (30, 22)]
def dots(done=False):
    pts = ' '.join(f'{x},{y}' for x, y in PTS)
    body = (f'<polygon points="{pts}" fill="#d12b2b" stroke="#1b1b1b" stroke-width="1"/><polygon points="30,6 70,6 70,22 30,22" fill="#fff" stroke="#1b1b1b" stroke-width="1"/>' if done else '')
    labels = ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#1b1b1b"/><text x="{x + 4 if x > 60 else x - 4}" y="{y + 2}" text-anchor="{"start" if x > 60 else "end"}">{i + 1}</text>' for i, (x, y) in enumerate(PTS)) if not done else ''
    return f'<svg class="dots{" small" if done else ""}" viewBox="0 0 110 120">{body}{labels}</svg>'

# ── 2 · the advent calendar: number words on the doors ──
rnd = random.Random(20)
DOORS = rnd.sample(range(1, 21), 20)
cal = ''.join(f'<div class="door c{i % 3}"><span class="w">{NW[n]}</span><span class="box"></span></div>' for i, n in enumerate(DOORS))
cal_ans = ''.join(f'<div class="door c{i % 3}"><span class="w">{NW[n]}</span><span class="box a">{n}</span></div>' for i, n in enumerate(DOORS))

# ── 3 · count ──
COUNT = [('etoile', 12, 'étoiles', ['onze', 'douze', 'quinze']), ('boule', 15, 'boules', ['quinze', 'treize', 'seize']), ('cadeaux', 18, 'cadeaux', ['dix-sept', 'vingt', 'dix-huit'])]
cnt = ''.join(f'<div class="cnt"><div class="q">Combien de {fr} ?</div><div class="many">{spr(k) * n}</div><div class="choose">{"".join(f"<span>{w}</span>" for w in opts)}</div></div>' for k, n, fr, opts in COUNT)

# ── 4 · il, elle, ils, elles ──
CARDS = [(['renne'], None, 'le renne', 'il'), (['boule'], None, 'la boule', 'elle'), (['lutins', 'lutins'], None, 'les lutins', 'ils'), (['etoile', 'etoile'], None, 'les étoiles', 'elles'),
         (['chaussette'], None, 'la chaussette', 'elle'), (['cadeaux', 'cadeaux'], None, 'les cadeaux', 'ils'), (['lutins'], 0, 'Tom', 'il'), (['lutins', 'lutins'], 2, 'Léa et Zoé', 'elles')]
BUBBLES = [('« ___ suis Pip ! »', 'Pip talks about himself.', 'je', ['je', 'tu']), ('« ___ es mon ami ! »', 'Pip talks to his friend.', 'tu', ['je', 'tu'])]
def pics(ps, g):
    return ''.join(spr(k, GIRL if g == 2 else None) for k in ps)
def pron(show=False):
    h = ''
    for ps, g, t, a in CARDS:
        opts = ''.join(f'<span class="{"hit" if show and o == a else ""}">{o}</span>' for o in ['il', 'elle', 'ils', 'elles'])
        h += f'<div class="pc"><div class="pp">{pics(ps, g)}</div><b>{t}</b><div class="choose">{opts}</div></div>'
    for bub, t, a, os_ in BUBBLES:
        opts = ''.join(f'<span class="{"hit" if show and o == a else ""}">{o}</span>' for o in os_)
        h += f'<div class="pc"><div class="pp">{spr("lutins")}</div><div class="bub">{bub}</div><small>{t}</small><div class="choose">{opts}</div></div>'
    return h

random.seed(9)
flakes = lambda: ''.join(f'<i class="flake" style="left:{random.random() * 100:.1f}%;top:{random.random() * 80:.1f}%"></i>' for _ in range(30))
html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Fiche facile 2 · Joyeux Noël</title><style>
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
svg.dots{{display:block;width:135mm;margin:0 auto;background:#fff;border:2px solid #1b1b1b}}svg.dots.small{{width:52mm}}
svg.dots text{{font:4.4px "Press Start 2P";fill:#1b1b1b}}
.strip{{display:grid;grid-template-columns:repeat(5,1fr);gap:1.5mm;margin-top:3mm}}
.strip div{{background:#fff;border:2px solid #1b1b1b;padding:.6mm 2mm;display:flex;justify-content:space-between;font-size:20px}}.strip b{{font:10px "Press Start 2P";align-self:center}}
.cal{{display:grid;grid-template-columns:repeat(5,1fr);gap:2.5mm;background:#7d5228;border:3px solid #1b1b1b;padding:3mm}}
.door{{height:24mm;border:2px solid #1b1b1b;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:2mm 1mm;color:#fff}}
.door.c0{{background:#d12b2b}}.door.c1{{background:#3f8f2b}}.door.c2{{background:#2f6fd6}}
.door .w{{font-size:22px;text-shadow:1px 1px 0 #000}}.door .box{{width:13mm;height:10mm;background:#fff;border:2px solid #1b1b1b;padding:0;box-shadow:none;color:#1d6a1d;font:13px "Press Start 2P";display:grid;place-items:center}}
.cnts{{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}}
.cnt{{background:#fff;border:2px solid #1b1b1b;padding:2mm;display:flex;flex-direction:column;gap:2mm}}
.cnt .q{{font-size:20px;text-align:center}}.many{{display:flex;flex-wrap:wrap;gap:1.2mm;justify-content:center;min-height:38mm;align-content:center}}.many svg{{width:8.5mm;height:8.5mm}}
.choose{{display:flex;justify-content:center;gap:2mm;flex-wrap:wrap}}.choose span{{border:2px solid #1b1b1b;border-radius:999px;padding:.4mm 2.5mm;font-size:20px;background:#fff}}
.choose span.hit{{background:#ffe08a;box-shadow:0 0 0 2px #d12b2b}}
.pcs{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3mm}}
.pc{{background:#fff;border:2px solid #1b1b1b;padding:2mm 3mm;display:grid;grid-template-columns:27mm 1fr;grid-template-rows:auto auto;gap:1mm 3mm;align-items:center}}
.pp{{grid-row:span 1;display:flex;gap:1mm;justify-content:center}}.pp svg{{width:13mm;height:13mm}}
.pc b{{font:11px "Press Start 2P";line-height:1.4}}.pc small{{color:#555;font-size:18px}}
.pc .choose{{justify-content:center;grid-column:1/-1;flex-wrap:nowrap;gap:2mm;margin-top:1mm}}.pc .choose span{{padding:.3mm 3mm;font-size:21px}}
.bub{{background:#fffbe8;border:2px solid #1b1b1b;border-radius:8px;padding:.5mm 2mm;font-size:21px}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;font-size:17px;color:#555}}
.ans{{display:grid;grid-template-columns:auto 1fr;gap:4mm;align-items:start}}
.anst{{font-size:20px;line-height:1.35;margin:0}}
.cal.small .door{{height:15mm}}.cal.small .door .w{{font-size:18px}}.cal.small .door .box{{width:10mm;height:7mm;font-size:10px}}
</style></head><body>

<section class="page">
  <div class="top"><div class="tag">FICHE FACILE 2 · EASY · LES NOMBRES ET LES PRONOMS</div><h1>Joyeux Noël !</h1>
    <div class="spr">{spr("chaussette")}{spr("lutins")}{spr("etoile")}</div>
    <div class="who"><span>Nom :</span><span>Date :</span></div>{flakes()}<div class="ground"></div></div>
  <div class="box">
    <h2><span class="n">1</span> Relie les points {spr("chaussette")}</h2>
    <p class="inst">Join the dots from un (1) to vingt (20). Say each number in French. <small>Then colour your picture rouge.</small></p>
    {dots()}
    <div class="strip">{strip}</div>
  </div>
  <div class="foot"><span>L'Évasion de Noël · Fiche facile 2</span><span>1 / 3</span></div>
</section>

<section class="page">
  <div class="box">
    <h2><span class="n">2</span> Le calendrier de l'Avent {spr("cadeaux")}</h2>
    <p class="inst">Read the number on each door. Write it in the box in figures. <small>The help strip on page 1 shows every number.</small></p>
    <div class="cal">{cal}</div>
  </div>
  <div class="box">
    <h2><span class="n">3</span> Compte ! {spr("boule")}</h2>
    <p class="inst">Count the pictures. Circle the right number. <small>Tick each picture as you count it.</small></p>
    <div class="cnts">{cnt}</div>
  </div>
  <div class="foot"><span>L'Évasion de Noël · Fiche facile 2</span><span>2 / 3</span></div>
</section>

<section class="page">
  <div class="box">
    <h2><span class="n">4</span> Il, elle, ils ou elles ? {spr("traineau")}</h2>
    <p class="inst">Who is it? Circle the right word. <small>il = he · elle = she · ils = they (boys, or a mix) · elles = they (all girls) · je = I · tu = you</small></p>
    <div class="pcs">{pron()}</div>
  </div>
  <div class="foot"><span>L'Évasion de Noël · Fiche facile 2</span><span>3 / 3</span></div>
</section>

<section class="page">
  <div class="top" style="padding-bottom:4mm"><div class="tag">POUR LE PROFESSEUR · FOR THE TEACHER</div><h1 style="font-size:18px;margin:2mm 0 0">Les Réponses</h1></div>
  <div class="box"><h2><span class="n">1</span> Relie les points · <span style="font-family:VT323;font-size:22px">a red Christmas stocking</span></h2><div class="ans">{dots(True)}<p class="anst">The dots make a Christmas stocking (une chaussette).<br>Check the numbers aloud: un, deux, trois … dix-neuf, vingt.</p></div></div>
  <div class="box"><h2><span class="n">2</span> Le calendrier de l'Avent</h2><div class="cal small">{cal_ans}</div></div>
  <div class="box"><h2><span class="n">3</span> Compte !</h2><p class="anst">étoiles: douze (12) · boules: quinze (15) · cadeaux: dix-huit (18)</p></div>
  <div class="box"><h2><span class="n">4</span> Il, elle, ils ou elles ?</h2><p class="anst">le renne: il · la boule: elle · les lutins: ils · les étoiles: elles · la chaussette: elle · les cadeaux: ils · Tom: il · Léa et Zoé: elles · « Je suis Pip ! » · « Tu es mon ami ! »</p></div>
  <div class="foot"><span>L'Évasion de Noël · Fiche facile 2 · answers</span><span>Words: Linguascope Joyeux Noël</span></div>
</section>
</body></html>'''
tmp = '/tmp/easy2_built.html'; open(tmp, 'w').write(html)
subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={out}', f'file://{tmp}'], check=True, capture_output=True)
print('built', out)
