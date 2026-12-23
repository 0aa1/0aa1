import math, html
FONT="'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"
MONO="'Cascadia Code',Consolas,'DejaVu Sans Mono',monospace"
def esc(s): return html.escape(s, quote=True)

def base(w,h,accent,inner,bg1="#060b14",bg2="#0c1a2c"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient>
<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{accent}" stroke-opacity=".06"/></pattern>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{accent}" stop-opacity="0"/><stop offset=".5" stop-color="{accent}" stop-opacity=".10"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></linearGradient>
</defs>
<style>
.f{{font-family:{FONT}}} .m{{font-family:{MONO}}}
.blink{{animation:b 1.1s steps(1) infinite}} @keyframes b{{50%{{opacity:0}}}}
.pulse{{animation:p 3s ease-in-out infinite}} @keyframes p{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
</style>
<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>
<rect width="{w}" height="{h}" rx="16" fill="url(#grid)"/>
<rect x="0" y="-80" width="{w}" height="80" fill="url(#scan)"><animate attributeName="y" values="-80;{h}" dur="6s" repeatCount="indefinite"/></rect>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="none" stroke="{accent}" stroke-opacity=".35"/>
<path d="M14 40 V14 H40" fill="none" stroke="{accent}" stroke-width="2"/><path d="M{w-40} {h-14} H{w-14} V{h-40}" fill="none" stroke="{accent}" stroke-width="2"/>
{inner}
</svg>'''

def pills(x,y,items,accent):
    out=[];cx=x
    for t in items:
        wd=12+len(t)*7.4
        out.append(f'<rect x="{cx}" y="{y}" width="{wd:.0f}" height="24" rx="12" fill="{accent}" fill-opacity=".08" stroke="{accent}" stroke-opacity=".45"/><text x="{cx+wd/2:.0f}" y="{y+16}" text-anchor="middle" class="m" font-size="12" fill="{accent}">{esc(t)}</text>')
        cx+=wd+8
    return "\n".join(out)


def mix(c,k,base_="#05070d"):
    a=[int(c[i:i+2],16) for i in (1,3,5)]; b=[int(base_[i:i+2],16) for i in (1,3,5)]
    return "#"+"".join(f"{round(b[j]+(a[j]-b[j])*k):02x}" for j in range(3))

def card(no, kind, title, sub, desc, motto, tech, accent, art, w=1200, h=300):
    inner=f'''
<text x="40" y="52" class="m" font-size="13" letter-spacing="2" fill="{accent}">{esc(no)} · {esc(kind)}</text>
<text x="40" y="104" class="f" font-size="46" font-weight="700" fill="#e8f4ff">{esc(title)}</text>
<line x1="40" y1="118" x2="40" y2="118" stroke="{accent}" stroke-width="2"><animate attributeName="x2" values="40;230;230" keyTimes="0;.4;1" dur="4s" repeatCount="indefinite"/></line>
<text x="40" y="148" class="f" font-size="18" fill="#cfe1f2">{esc(sub)}</text>
<text x="40" y="176" class="f" font-size="14.5" fill="#8fa8bf">{esc(desc[0])}</text>
<text x="40" y="196" class="f" font-size="14.5" fill="#8fa8bf">{esc(desc[1])}</text>
<text x="40" y="228" class="f" font-size="15" font-style="italic" fill="{accent}" fill-opacity=".9">“{esc(motto)}”</text>
{pills(40,248,tech,accent)}
<g transform="translate(760,30)">{art}</g>'''
    return base(w,h,accent,inner,bg1=mix(accent,.03),bg2=mix(accent,.13))

def panel(accent,label,right=""):
    return f'<rect width="400" height="240" rx="12" fill="{mix(accent,.07)}" stroke="{accent}" stroke-opacity=".4"/><text x="16" y="24" class="m" font-size="11" letter-spacing="1.5" fill="{accent}" fill-opacity=".8">{esc(label)}</text><text x="384" y="24" text-anchor="end" class="m" font-size="11" fill="#6f879e">{esc(right)}</text>'

def stamp(cx,cy,accent,l1,l2):
    return f'''<g transform="translate({cx},{cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite"/>
<circle r="38" fill="none" stroke="{accent}" stroke-dasharray="3 5" stroke-opacity=".8"/></g>
<circle r="31" fill="{accent}" fill-opacity=".12" stroke="{accent}"/>
<text y="-2" text-anchor="middle" class="m" font-size="10" font-weight="700" fill="{accent}">{esc(l1)}</text><text y="12" text-anchor="middle" class="m" font-size="9" fill="{accent}" fill-opacity=".8">{esc(l2)}</text></g>'''

# ---------- KORA art: orb + 3 language bubbles + offline lock
A="#40c4ff"
dots=[]
n=160; g=math.pi*(3-5**.5)
for i in range(n):
    y=1-2*i/(n-1); r=(1-y*y)**.5; t=g*i
    x=math.cos(t)*r; z=math.sin(t)*r
    if z<-.2: continue
    op=.3+.7*(z+1)/2
    dots.append(f'<circle cx="{110+x*62:.1f}" cy="{135+y*62:.1f}" r="{1+1.2*(z+1)/2:.2f}" fill="{A}" fill-opacity="{op:.2f}"/>')
kora_art=panel(A,"KORA · ORB","offline")+f'''
<g class="pulse">{''.join(dots)}</g>
<g><ellipse cx="110" cy="135" rx="92" ry="22" fill="none" stroke="{A}" stroke-opacity=".4"><animate attributeName="ry" values="22;12;22" dur="6s" repeatCount="indefinite"/></ellipse>
<circle r="4" fill="{A}"><animateMotion dur="7s" repeatCount="indefinite" path="M202 135 A92 22 0 1 1 18 135 A92 22 0 1 1 202 135"/></circle></g>
<g><ellipse cx="110" cy="135" rx="22" ry="88" fill="none" stroke="{A}" stroke-opacity=".4"><animate attributeName="rx" values="22;12;22" dur="6s" begin="-3s" repeatCount="indefinite"/></ellipse>
<circle r="4" fill="#bfe9ff"><animateMotion dur="9s" repeatCount="indefinite" path="M110 47 A22 88 0 1 0 110 223 A22 88 0 1 0 110 47"/></circle></g>
<g class="f" font-size="12">
<g opacity="0"><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.05;.3;.36;1" dur="9s" repeatCount="indefinite"/><rect x="200" y="60" width="180" height="30" rx="8" fill="#0e2033" stroke="{A}" stroke-opacity=".5"/><text x="212" y="80" fill="#d2e6f5">Merhaba, nasıl yardım edeyim?</text></g>
<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.33;.38;.63;.69;1" dur="9s" repeatCount="indefinite"/><rect x="200" y="60" width="180" height="30" rx="8" fill="#0e2033" stroke="{A}" stroke-opacity=".5"/><text x="370" y="80" text-anchor="end" fill="#d2e6f5" direction="rtl">مرحبا، كيف أساعدك؟</text></g>
<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.66;.71;.95;1" dur="9s" repeatCount="indefinite"/><rect x="200" y="60" width="180" height="30" rx="8" fill="#0e2033" stroke="{A}" stroke-opacity=".5"/><text x="212" y="80" fill="#d2e6f5">Hi! How can I help?</text></g>
</g>
<g class="m" font-size="11" fill="#8fa8bf"><text x="210" y="112">› llama.cpp  127.0.0.1</text><text x="210" y="130">› policy     fail-closed</text><text x="210" y="148">› live ctrl  pause on touch</text><text x="210" y="166">› network    <tspan fill="#50dc8c">blocked</tspan><tspan class="blink" fill="{A}">▌</tspan></text></g>
{stamp(352,206,A,"100%","LOCAL")}'''

# ---------- Rattle art: proof tree / verification bars
B="#ffbe46"
bars=[]
labels=[("BitVec n","ok"),("XOR stream","ok"),("Rotate-XOR","ok"),("Feistel net","ok"),("RingCursor","ok")]
for i,(l,_) in enumerate(labels):
    y=52+i*30
    bars.append(f'<text x="16" y="{y+12}" class="m" font-size="11" fill="#cfe1f2">{l}</text><rect x="110" y="{y+2}" width="200" height="12" rx="6" fill="{B}" fill-opacity=".1"/><rect x="110" y="{y+2}" width="0" height="12" rx="6" fill="{B}" fill-opacity=".75"><animate attributeName="width" values="0;200;200" keyTimes="0;{.25+i*.08:.2f};1" dur="6s" repeatCount="indefinite"/></rect><text x="322" y="{y+12}" class="m" font-size="11" fill="#50dc8c" opacity="0">✓ QED<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{.25+i*.08:.2f};{.27+i*.08:.2f};1" dur="6s" repeatCount="indefinite"/></text>')
rattle_art=panel(B,"ANTT · PROOF CHECK","2,249 statements")+"".join(bars)+f'<text x="16" y="222" class="m" font-size="11" fill="#8fa8bf">cold 1.76 s · warm 29 ms · ~60x</text>'+stamp(345,205,B,"0","AXIOMS")

# ---------- Customer prediction art: pipeline API -> DB -> ML -> probability
C="#aa78ff"
nodes=[("Express API",30,70),("PostgreSQL",160,70),("scikit-learn",290,70)]
cp=[]
for (l,x,y) in nodes:
    cp.append(f'<rect x="{x}" y="{y}" width="90" height="34" rx="8" fill="#120d22" stroke="{C}" stroke-opacity=".6"/><text x="{x+45}" y="{y+21}" text-anchor="middle" class="m" font-size="10.5" fill="#e0d4ff">{l}</text>')
for x in (120,250):
    cp.append(f'<line x1="{x}" y1="87" x2="{x+40}" y2="87" stroke="{C}" stroke-dasharray="4 4"><animate attributeName="stroke-dashoffset" values="16;0" dur="1s" repeatCount="indefinite"/></line>')
cp.append(f'<path d="M335 104 V140 H110 V170" fill="none" stroke="{C}" stroke-dasharray="4 4"><animate attributeName="stroke-dashoffset" values="16;0" dur="1s" repeatCount="indefinite"/></path>')
cp.append(f'<text x="30" y="196" class="m" font-size="11" fill="#8fa8bf">purchase_probability</text><rect x="30" y="204" width="200" height="12" rx="6" fill="{C}" fill-opacity=".12"/><rect x="30" y="204" width="0" height="12" rx="6" fill="{C}"><animate attributeName="width" values="0;184;184" keyTimes="0;.5;1" dur="4s" repeatCount="indefinite"/></rect><text x="240" y="215" class="m" font-size="12" fill="#e0d4ff">91.94%</text>')
cust_art=panel(C,"REST · ML PIPELINE","JWT · roles")+"".join(cp)+stamp(350,200,C,"500K","ROWS")

# ---------- NDM experience art: RTL UI mock
D="#50dc8c"
ndm_art=panel(D,"KHABIIR · UZMANAGEL","LTR ⇄ RTL")+f'''
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 0" dur="6s" repeatCount="indefinite"/>
<rect x="20" y="44" width="170" height="170" rx="10" fill="#0a1a14" stroke="{D}" stroke-opacity=".5"/>
<circle cx="44" cy="70" r="12" fill="{D}" fill-opacity=".3"/><rect x="62" y="62" width="100" height="8" rx="4" fill="{D}" fill-opacity=".5"/><rect x="62" y="76" width="70" height="6" rx="3" fill="{D}" fill-opacity=".25"/>
<rect x="32" y="100" width="146" height="10" rx="5" fill="#cfe1f2" fill-opacity=".15"/><rect x="32" y="118" width="120" height="10" rx="5" fill="#cfe1f2" fill-opacity=".15"/>
<rect x="32" y="146" width="110" height="24" rx="12" fill="#13261d" stroke="{D}" stroke-opacity=".5"/><rect x="70" y="178" width="108" height="24" rx="12" fill="{D}" fill-opacity=".25"/>
<text x="105" y="235" text-anchor="middle" class="m" font-size="10" fill="#8fa8bf">EN · TR</text></g>
<g transform="translate(210,0)">
<rect x="0" y="44" width="170" height="170" rx="10" fill="#0a1a14" stroke="{D}" stroke-opacity=".5"/>
<circle cx="146" cy="70" r="12" fill="{D}" fill-opacity=".3"/><rect x="28" y="62" width="100" height="8" rx="4" fill="{D}" fill-opacity=".5"/><rect x="58" y="76" width="70" height="6" rx="3" fill="{D}" fill-opacity=".25"/>
<rect x="12" y="100" width="146" height="10" rx="5" fill="#cfe1f2" fill-opacity=".15"/><rect x="38" y="118" width="120" height="10" rx="5" fill="#cfe1f2" fill-opacity=".15"/>
<rect x="48" y="146" width="110" height="24" rx="12" fill="#13261d" stroke="{D}" stroke-opacity=".5"/><rect x="12" y="178" width="108" height="24" rx="12" fill="{D}" fill-opacity=".25"/>
<text x="85" y="235" text-anchor="middle" class="m" font-size="10" fill="#8fa8bf">العربية · RTL</text></g>
<path d="M192 128 h16" stroke="{D}" stroke-width="2"><animate attributeName="stroke-opacity" values=".2;1;.2" dur="2s" repeatCount="indefinite"/></path>'''


# ---------- Kış Kalkanı art: road network, colors change with the hour, ambulance on route
E="#d2ecff"
nodesK={"H":(330,70),"B":(60,190),"T":(150,120),"G":(250,180),"K":(90,80),"Y":(230,60)}
edges=[("B","T","0;0;1;2;1;0"),("T","Y","0;1;2;2;1;0"),("Y","H","0;0;0;1;0;0"),("T","G","0;0;0;0;0;0"),("G","H","0;0;1;0;0;0"),("K","T","1;2;2;2;1;1"),("K","Y","2;2;2;1;1;0")]
cols=["#50dc8c","#ffbe46","#ff6e5a"]
ks=[]
for a,b,seq in edges:
    (x1,y1),(x2,y2)=nodesK[a],nodesK[b]
    vals=";".join(cols[int(v)] for v in seq.split(";"))
    ks.append(f'<line x1="{x1}" y1="{y1+20}" x2="{x2}" y2="{y2+20}" stroke="{cols[int(seq[0])]}" stroke-width="3" stroke-linecap="round"><animate attributeName="stroke" values="{vals}" dur="9s" repeatCount="indefinite"/></line>')
for k,(x,y) in nodesK.items():
    if k=="H":
        ks.append(f'<rect x="{x-11}" y="{y+9}" width="22" height="22" rx="4" fill="#0b1b2b" stroke="#ff6e5a"/><path d="M{x} {y+13} v14 M{x-7} {y+20} h14" stroke="#ff6e5a" stroke-width="3"/>')
    else:
        ks.append(f'<circle cx="{x}" cy="{y+20}" r="6" fill="#0b1b2b" stroke="{E}" stroke-width="2"/>')
ks.append(f'<circle r="5" fill="#fff"><animateMotion dur="4.5s" repeatCount="indefinite" path="M60 210 L150 140 L250 200 L330 90"/></circle>')
ks.append('<g class="m" font-size="11" fill="#8fa8bf"><text x="16" y="226">hour</text></g>')
ks.append(f'<text x="54" y="226" class="m" font-size="12" fill="{E}">05:00<animate attributeName="opacity" values="1;1" dur="1s"/></text>')
ks.append(f'<rect x="100" y="218" width="180" height="6" rx="3" fill="{E}" fill-opacity=".15"/><circle cx="100" cy="221" r="6" fill="{E}"><animate attributeName="cx" values="100;280" dur="9s" repeatCount="indefinite"/></circle>')
ks.append('<g class="m" font-size="10"><text x="300" y="214" fill="#50dc8c">● open</text><text x="300" y="228" fill="#ffbe46">● risky</text><text x="350" y="228" fill="#ff6e5a">● closed</text></g>')
kis_art=panel(E,"ANY REGION · WINTER ROADS","OSM · Dijkstra")+"".join(ks)

_rs=__import__("random").Random(7); _sn=[]
for _i in range(46):
    _x=_rs.uniform(-760,440); _d=_rs.uniform(6,14); _r=_rs.uniform(1,2.4); _b=_rs.uniform(0,_d)
    _sn.append(f'<circle cx="{_x:.0f}" cy="-40" r="{_r:.1f}" fill="#ffffff" fill-opacity="{_rs.uniform(.25,.7):.2f}"><animate attributeName="cy" values="-40;290" dur="{_d:.1f}s" begin="-{_b:.1f}s" repeatCount="indefinite"/><animate attributeName="cx" values="{_x:.0f};{_x+_rs.uniform(-30,30):.0f}" dur="{_d:.1f}s" begin="-{_b:.1f}s" repeatCount="indefinite"/></circle>')
kis_art="".join(_sn)+kis_art

cards={
 "c2-kora.svg":card("01","LOCAL AI ASSISTANT · RUST","KORA","A personal AI assistant that never needs the cloud.",("Runs Qwen3-4B locally, speaks Turkish, Arabic and English, and can take over","the mouse to finish a task. Every action passes a fail-closed Rust policy."),"Keep Offline, Reason Anywhere.",["Rust","egui","llama.cpp","Live Control","35 tests"],A,kora_art),
 "c2-kis.svg":card("03","HACKATHON · CODENIGHT v2.0 · TEAM PRIVATE UNION","Kış Kalkanı","Winter-road decision support for snowbound villages, any region.",("Builds any district from OpenStreetMap and Open-Meteo, scores roads hour by hour,","routes ambulances to the nearest hospital and answers questions through an AI agent."),"No village left without a road to a hospital.",["Python","FastAPI","SQLite","MapLibre","Docker"],E,kis_art),
 "c-rattle.svg":card("02","FORMAL VERIFICATION · OPEN SOURCE","Rattle / AnTT tools","Verified crypto modules and dev tools for Anthropic's Rattle.",("Dependent-typed BitVec, stream and Feistel ciphers, a contract-audit CLI (antt-kit)","and a VS Code extension with live LSP. 88 modules verify with zero errors."),"Proofs, not promises.",["Rattle","AnTT","CLI","VS Code","LSP"],B,rattle_art),
 "c-customer.svg":card("04","BACKEND · MACHINE LEARNING","Customer Prediction","Purchase-probability API with category recommendations.",("Node.js / Express REST API, PostgreSQL, JWT roles, CSV import of 500k rows,","and a scikit-learn pipeline that scores each customer per product category."),"Data in, decisions out.",["Node.js","Express","PostgreSQL","Python","scikit-learn"],C,cust_art)
}
for k,v in cards.items(): open("assets/"+k,"w").write(v)

# ---------- header (own identity: rose/gold monogram + skill constellation, distinct from KORA's cyan orb)
W,H=1200,360
R="#ff7eb6"; Gd="#ffd27e"
skills=[("Rust",-90),("Python",-30),("TS",30),("C#",90),("Unity",150),("AI",210)]
con=[]
import math as _m
for i,(lab,ang) in enumerate(skills):
    x=_m.cos(_m.radians(ang))*100; y=_m.sin(_m.radians(ang))*100
    d=f"{i*.35:.2f}s"
    con.append(f'<line x1="0" y1="0" x2="{x:.1f}" y2="{y:.1f}" stroke="{R}" stroke-opacity=".45" stroke-dasharray="100" stroke-dashoffset="100"><animate attributeName="stroke-dashoffset" values="100;0;0;100" keyTimes="0;.15;.85;1" dur="8s" begin="{d}" repeatCount="indefinite"/></line>')
    nx=_m.cos(_m.radians(ang+60))*100; ny=_m.sin(_m.radians(ang+60))*100
    con.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="{Gd}" stroke-opacity=".18"/>')
for i,(lab,ang) in enumerate(skills):
    x=_m.cos(_m.radians(ang))*100; y=_m.sin(_m.radians(ang))*100
    lx=_m.cos(_m.radians(ang))*122; ly=_m.sin(_m.radians(ang))*122+4
    anc="middle" if abs(lx)<20 else ("start" if lx>0 else "end")
    con.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#0d0a18" stroke="{R}" stroke-width="2"><animate attributeName="r" values="5;7;5" dur="3s" begin="{i*.5:.1f}s" repeatCount="indefinite"/></circle>')
    con.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anc}" class="m" font-size="12" fill="#e9d6ff">{lab}</text>')
hexp=" ".join(f"{_m.cos(_m.radians(60*k-90))*52:.1f},{_m.sin(_m.radians(60*k-90))*52:.1f}" for k in range(6))
code=["const abdulaziz = {","  role: \"Software Developer\",","  loves: [\"systems\", \"AI\", \"clean UX\"],","  speaks: [\"العربية\", \"Türkçe\", \"English\"],","  open_to: \"internships & projects\"","};"]
codelines="".join(f'<text x="20" y="{58+i*22}" class="m" font-size="13" fill="#f1e4ff" opacity="0">{esc(l)}<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{i*.09:.2f};{i*.09+.04:.2f};1" dur="8s" repeatCount="indefinite"/></text>' for i,l in enumerate(code))
header_inner=f"""
<defs><linearGradient id="nm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff3fa"/><stop offset=".55" stop-color="{R}"/><stop offset="1" stop-color="{Gd}"/>
<animate attributeName="x1" values="0;-.6;0" dur="6s" repeatCount="indefinite"/></linearGradient></defs>
<g transform="translate(165,180)">
<circle r="140" fill="{R}" fill-opacity=".04"/>
{''.join(con)}
<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite"/><circle r="72" fill="none" stroke="{Gd}" stroke-opacity=".5" stroke-dasharray="3 9"/></g>
<polygon points="{hexp}" fill="#120c22" stroke="{R}" stroke-width="2.5"/>
<text y="13" text-anchor="middle" class="f" font-size="38" font-weight="800" fill="url(#nm)">AA</text></g>
<text x="330" y="70" class="m" font-size="13" letter-spacing="2" fill="{Gd}">COMPUTER ENGINEERING · BITLIS EREN UNIVERSITY</text>
<text x="328" y="136" class="f" font-size="56" font-weight="700" fill="url(#nm)">Abdulaziz Akraa</text>
<text x="330" y="176" class="f" font-size="24" fill="{R}">Software developer<tspan fill="{Gd}" class="blink">_</tspan></text>
<text x="330" y="214" class="f" font-size="16" fill="#bfb0d4">I build local-first AI, systems software in Rust, and web backends.</text>
<text x="330" y="238" class="f" font-size="16" fill="#bfb0d4">Arabic (native) · Turkish (fluent) · English.</text>
<g class="m" font-size="12" fill="#8c7fa3"><text x="330" y="300">NOW BUILDING</text><text x="450" y="300" fill="#f1e4ff">KORA · Rattle/AnTT tools · Unity smart-home simulation</text></g>
<g transform="translate(830,60)"><rect width="340" height="200" rx="12" fill="#0f0a1c" stroke="{R}" stroke-opacity=".45"/>
<circle cx="18" cy="18" r="5" fill="#ff6e5a"/><circle cx="34" cy="18" r="5" fill="#ffbe46"/><circle cx="50" cy="18" r="5" fill="#50dc8c"/><text x="326" y="22" text-anchor="end" class="m" font-size="11" fill="#8c7fa3">about.ts</text>
{codelines}<rect x="20" y="186" width="8" height="2" fill="{R}" class="blink"/></g>"""
open("assets/hero.svg","w").write(base(W,H,R,header_inner,bg1="#0b0714",bg2="#1a0f26"))
