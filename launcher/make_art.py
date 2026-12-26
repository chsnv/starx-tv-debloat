#!/usr/bin/env python3
"""Ana səhifə üçün plitələr və fon şəkli. Lazımdır: rsvg-convert, ImageMagick, Roboto.
Nəticə: art/ qovluğu. Plitələri dəyişmək üçün tile(...) sətirlərinə bax."""
import math,os,random,subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('art',exist_ok=True)
W,H=640,360
F="Roboto"
def tile(name,label,c1,c2,glyph,fg="#fff"):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<radialGradient id="h" cx=".85" cy="0" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="url(#g)"/><rect width="{W}" height="{H}" fill="url(#h)"/>
<g transform="translate(320 145)" fill="none" stroke="{fg}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round">{glyph}</g>
<text x="320" y="305" text-anchor="middle" font-family="{F}" font-weight="500" font-size="46" fill="{fg}">{label}</text></svg>'''
    open(f'art/{name}.svg','w').write(svg); subprocess.run(['rsvg-convert','-o',f'art/{name}.png',f'art/{name}.svg'],check=True)
tile('iptv','IPTV Pro','#7b2ff7','#2b1fb3','<rect x="-88" y="-48" width="176" height="116" rx="18"/><path d="M-42 -92 L0 -50 L42 -92"/><path d="M-20 -18 L28 10 L-20 38 Z" fill="#fff"/>')
tile('internet','İnternet','#12a5ff','#0b4fc4','<circle r="80"/><ellipse rx="34" ry="80"/><path d="M-76 -26 H76 M-76 26 H76"/>')
tile('media','Media','#ff8a1f','#d6306b','<path d="M-92 -52 h62 l20 22 h102 v104 h-184 z"/><path d="M-16 0 L28 24 L-16 48 Z" fill="#fff"/>')
pts=[]
for i in range(32):
    a=math.pi*2*(i+(.35 if i%4==0 else -.35 if i%4==1 else 0))/32; r=84 if i%4<2 else 62
    pts.append(f"{r*math.cos(a):.1f},{r*math.sin(a):.1f}")
tile('settings','Ayarlar','#5b6b80','#27303d',f'<polygon points="{" ".join(pts)}"/><circle r="26"/>')
tile('airplay','AirPlay','#14c7a8','#0a6f8f','<path d="M-46 44 H-84 V-66 H84 V44 H46"/><path d="M0 14 L48 74 H-48 Z" fill="#fff"/>')
tile('eshare','Telefondan ekrana','#ff4d6d','#a3155e','<rect x="-96" y="-62" width="140" height="96" rx="14"/><path d="M-52 68 H0"/><rect x="26" y="-22" width="66" height="104" rx="14" fill="#c92a62"/><path d="M52 58 h14"/>')
tile('files','Fayllar','#3ccf6e','#0f7a55','<path d="M-60 -82 h76 l46 46 v118 h-122 z"/><path d="M14 -82 v48 h48"/><path d="M-26 8 h54 M-26 42 h54"/>')
tile('youtube','YouTube','#fafafa','#e2e2e2','<path d="M-52 -78 L88 0 L-52 78 Z" fill="#212121"/>',fg='#212121')
# wallpaper: night sky, aurora, mountain silhouettes
random.seed(7)
def ridge(base,amp,step,seed):
    r=random.Random(seed); x=0; p=[f"M0 1080 L0 {base}"]
    while x<1920:
        x+=r.randint(step//2,step); p.append(f"L{x} {base-r.randint(0,amp)}"); x+=r.randint(step//2,step); p.append(f"L{x} {base+r.randint(0,amp//3)}")
    return ' '.join(p)+' L2100 1080 Z'
stars=''.join(f'<circle cx="{random.randint(0,1920)}" cy="{random.randint(0,520)}" r="{random.choice([.8,1,1.3,2])}" fill="#fff" opacity="{random.uniform(.25,.95):.2f}"/>' for _ in range(230))
open('art/wall.svg','w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080"><defs>
<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1238"/><stop offset=".45" stop-color="#23317a"/><stop offset=".72" stop-color="#7a4b9c"/><stop offset="1" stop-color="#d9708a"/></linearGradient>
<filter id="b" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="46"/></filter></defs>
<rect width="1920" height="1080" fill="url(#s)"/>{stars}
<g filter="url(#b)" fill="none" stroke-linecap="round"><path d="M-600 420 C300 40 760 480 1200 220 S2000 60 2600 300" stroke="#2df5c0" stroke-width="80" opacity=".5"/><path d="M-600 520 C300 180 820 540 1260 320 S2000 170 2600 400" stroke="#37b6ff" stroke-width="70" opacity=".42"/></g>
<path d="{ridge(620,150,170,3)}" fill="#3b3b7c"/><path d="{ridge(760,140,150,11)}" fill="#232757"/><path d="{ridge(920,100,130,5)}" fill="#0f1330"/></svg>''')
subprocess.run(['rsvg-convert','-o','art/wall.png','art/wall.svg'],check=True)
subprocess.run('magick art/wall.png -attenuate 0.03 +noise Gaussian -quality 90 art/wall.jpg',shell=True,check=True)
for f in os.listdir('art'):   # launcher üçün sadə 24-bit PNG
    if f.endswith('.png') and f!='wall.png': subprocess.run(['magick','art/'+f,'-strip','PNG24:art/'+f],check=True)
os.remove('art/wall.png'); [os.remove('art/'+f) for f in os.listdir('art') if f.endswith('.svg')]
