# Builds PR-worksheet-verbes-de-noel.pdf from src/worksheet.html (fonts and sprites inlined)
import base64, random, subprocess, sys, os
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(here)
fonts=sys.argv[1] if len(sys.argv)>1 else '/tmp/node_modules/@fontsource'
s=open(os.path.join(here,'worksheet.html')).read()
b64=lambda p: base64.b64encode(open(p,'rb').read()).decode()
s=s.replace('{{PS}}',b64(f'{fonts}/press-start-2p/files/press-start-2p-latin-400-normal.woff2')).replace('{{VT}}',b64(f'{fonts}/vt323/files/vt323-latin-400-normal.woff2'))
PAL={'k':'#1b1b1b','w':'#f4f7fb','r':'#d12b2b','g':'#4caf3a','y':'#f5c518','b':'#8b5a2b','o':'#e8812a','l':'#2f6fd6','s':'#f2c29b','x':'#9e9e9e','X':'#4f4f4f'}
SP={'etoile':'...yy...|...yy...|yyyyyyyy|.yyyyyy.|..yyyy..|.yy..yy.|yy....yy|........','cadeaux':'..y..y..|...yy...|rrryyrrr|rrryyrrr|yyyyyyyy|rrryyrrr|rrryyrrr|rrryyrrr',
 'renne':'b.b..b.b|.bb..bb.|..bbbb..|..kbbk..|..bbbb..|..bkkb..|..bbbb..|..b..b..','traineau':'r.......|rr......|rrr..rrr|rrrrrrrr|rrrrrrr.|.y...y..|yyyyyyyy|........',
 'pere':'...rr...|..rrrr.w|.wwwwww.|.ssssss.|.skssks.|.wwwwww.|..wwww..|...ww...','boule':'...yy...|...xx...|..llll..|.lwllll.|.llllll.|.llllll.|..llll..|........',
 'lutins':'...gg...|..gggg..|.ggggggy|.ssssss.|.skssks.|.ssrrss.|..gggg..|..g..g..'}
def svg(k): return '<svg viewBox="0 0 8 8" shape-rendering="crispEdges" aria-hidden="true">'+''.join(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{PAL[c]}"/>' for y,row in enumerate(SP[k].split('|')) for x,c in enumerate(row) if c!='.')+'</svg>'
for k in SP: s=s.replace('{{SPR:'+k+'}}',svg(k))
V=[("téléphoner","to call (on the phone) / ring"),("manger","to eat"),("aimer","to love"),("travailler","to work"),("voyager","to travel"),("regarder","to watch"),("nager","to swim"),("parler","to speak"),("étudier","to study"),("écouter","to listen"),("chanter","to sing"),("danser","to dance"),("visiter","to visit"),("commencer","to begin / start"),("habiter","to live"),("penser","to think"),("détester","to hate"),("aider","to help"),("jouer","to play"),("chercher","to look for")]
random.seed(24); order=V[:]; random.shuffle(order); A,Bv=order[:10],order[10:]
s=s.replace('{{VTAB1}}',''.join(f'<tr><td class="w">{f}</td><td></td></tr>' for f,e in A)).replace('{{VTAB2}}',''.join(f'<tr><td class="w">{e}</td><td></td></tr>' for f,e in Bv))
s=s.replace('{{KEY1}}',''.join(f'<tr><td>{f}</td><td class="a">{e}</td></tr>' for f,e in A)).replace('{{KEY2}}',''.join(f'<tr><td>{e}</td><td class="a">{f}</td></tr>' for f,e in Bv))
random.seed(7)
while '{{FLAKES}}' in s: s=s.replace('{{FLAKES}}',''.join(f'<i class="flake" style="left:{random.random()*100:.1f}%;top:{random.random()*80:.1f}%"></i>' for _ in range(36)),1)
s=s.replace('{{WORDBANK}}',''.join(f'<div><span>{f}</span><span>{e}</span></div>' for f,e in sorted(V,key=lambda v:v[0].replace('é','e'))))
tmp='/tmp/worksheet_built.html'; open(tmp,'w').write(s)
subprocess.run(['google-chrome','--headless','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={root}/PR-worksheet-verbes-de-noel.pdf',f'file://{tmp}'],check=True,capture_output=True)
print('built')
