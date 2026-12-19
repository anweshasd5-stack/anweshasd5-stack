"""Generates assets/canvas.svg: an animated 'agent trace' hero (pure SVG/SMIL, no JS)."""
import random, os
random.seed(21)
A="assets"; os.makedirs(A,exist_ok=True)
F="'JetBrains Mono','Fira Code','SFMono-Regular',Consolas,'Liberation Mono',monospace"
esc=lambda s:s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
W,H=1000,520
CYC=16.0; SLOT=4.0

def anim(attr, base, pts, s):
    """Animate `attr` from `base`; inside the slot starting at s seconds follow pts [(t_in_slot, value)]."""
    ts=[0,s]+[s+t for t,_ in pts]+[s+SLOT,CYC]
    vs=[base,base]+[v for _,v in pts]+[base,base]
    assert all(b>=a for a,b in zip(ts,ts[1:])), (attr,ts)
    kt=";".join(f"{t/CYC:.4f}" for t in ts)
    return f'<animate attributeName="{attr}" values="{";".join(str(v) for v in vs)}" keyTimes="{kt}" dur="{CYC}s" repeatCount="indefinite"/>'

def T(x,y,txt,size=12,fill="#94A3B8",extra="",anims=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{esc(txt)}{anims}</text>'

# ---- neon rain (background) ----
CH="01{}<>/=;$#%&*+-0123456789ABCDEF"
rain=[]
for i in range(40):
    x=10+i*25; n=12; ts=[]
    for k in range(n):
        op=round(0.04+0.5*k/(n-1),2); col="#7DD3FC" if k==n-1 else "#1E90FF"
        ts.append(f'<tspan x="{x}" dy="18" fill="{col}" fill-opacity="{op}">{esc(random.choice(CH))}</tspan>')
    d=round(random.uniform(8,16),1); dl=-round(random.uniform(0,d),1)
    rain.append(f'<text class="r" style="animation-duration:{d}s;animation-delay:{dl}s" font-size="15">{"".join(ts)}</text>')

# ---- four stage panels ----
PY,PW,PH=196,215,230
panels=[]
def panel(i,name,sub,metric,body):
    px=40+i*235; s=i*SLOT
    return f'''<g transform="translate({px},{PY})">
<rect width="{PW}" height="{PH}" rx="12" fill="#0B132B" fill-opacity="0.93"/>
<rect x="0.5" y="0.5" width="{PW-1}" height="{PH-1}" rx="11.5" fill="none" stroke="#1E90FF" stroke-opacity="0.35" stroke-width="1.5">
{anim("stroke-opacity",0.35,[(0.01,1),(SLOT-0.01,1)],s)}{anim("stroke","#1E90FF",[(0.01,"#22D3EE"),(SLOT-0.01,"#22D3EE")],s)}</rect>
<g opacity="0.6">{anim("opacity",0.6,[(0.01,1),(SLOT-0.01,1)],s)}
{T(16,34,name,20,"#FFFFFF",'font-weight="bold"')}
{T(16,54,sub,12,"#93C5FD")}
{body}
{T(16,PH-16,metric,13,"#22D3EE",'font-weight="bold"')}
</g></g>'''

# 1: bolASHAA, voice waveform + language cycle
cy=124; bars=[]
for j in range(11):
    d=round(random.uniform(0.7,1.5),2); hs=[random.choice([10,18,28,38,46,22]) for _ in range(4)]; hs.append(hs[0])
    bars.append(f'<rect x="{16+j*16}" y="{cy-7}" width="7" height="14" rx="3.5" fill="#22D3EE" fill-opacity="0.85">'
      f'<animate attributeName="height" values="{";".join(map(str,hs))}" dur="{d}s" repeatCount="indefinite"/>'
      f'<animate attributeName="y" values="{";".join(str(cy-h/2) for h in hs)}" dur="{d}s" repeatCount="indefinite"/></rect>')
langs="".join(T(16,86,l,16,"#E2E8F0",'font-weight="bold" opacity="0"',anim("opacity",0,[(k,0),(k+0.08,1),(k+0.92,1),(k+1,0)],0)) for k,l in enumerate(["Marathi","Hindi","Odia","English"]))
panels.append(panel(0,"bolASHAA","voice-first · offline-first","4 languages",langs+"".join(bars)+T(16,184,"patient memory · supervisor alerts",10.5,"#64748B")))

# 2: TokenSlim-X, only the relevant files light up, token bar shrinks
files=[("agent/core.py",1.0),("agent/io.py",None),("tests/test_calc.py",1.7),("docs/guide.md",None),("calc/ops.py",2.4),("assets/logo.png",None)]
rows=[]
for r,(nm,t) in enumerate(files):
    y=84+r*19
    a=anim("fill","#475569",[(t,"#475569"),(t+0.2,"#34D399"),(SLOT-0.01,"#34D399")],SLOT) if t else ""
    rows.append(f'<rect x="16" y="{y-8}" width="7" height="7" rx="1.5" fill="#475569">{a}</rect>'+T(31,y,nm,12,"#475569","",a))
bar=(f'<rect x="16" y="188" width="183" height="6" rx="3" fill="#1E293B"/>'
     f'<rect x="16" y="188" width="183" height="6" rx="3" fill="#22D3EE">{anim("width",183,[(1.0,183),(3.0,85),(SLOT-0.01,85)],SLOT)}</rect>')
panels.append(panel(1,"TokenSlim-X","reads only what matters","53.6% fewer tokens","".join(rows)+bar))

# 3: PatchPilot AI, flag -> patch -> verified
s3=2*SLOT
body3=(
 f'<rect x="8" y="98" width="199" height="26" rx="5" fill="#F87171" fill-opacity="0.12"/>'
 +T(16,115,"- run(q + user_id)",12,"#F87171","",anim("opacity",0.5,[(0.1,0.5),(0.4,1),(1.6,1),(1.9,0.3)],s3))
 +f'<rect x="8" y="130" width="199" height="26" rx="5" fill="#34D399" fill-opacity="0.12"/>'
 +T(16,147,"+ run(q, (user_id,))",12,"#34D399","",anim("opacity",0.3,[(1.5,0.3),(1.9,1),(SLOT-0.01,1)],s3))
 +T(16,84,"! SQL injection flagged",12,"#F87171",'opacity="0"',anim("opacity",0,[(0.1,0),(0.4,1),(1.6,1),(1.9,0)],s3))
 +f'<g opacity="0">{anim("opacity",0,[(2.8,0),(3.1,1),(SLOT-0.01,1)],s3)}<path d="M16 178l6 6 12-13" stroke="#34D399" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
 +T(44,183,"patch verified",12,"#34D399")+'</g>')
panels.append(panel(2,"PatchPilot AI","local-first AppSec","scan · patch · verify",body3))

# 4: Label-Lenss, phone with scanning line
body4=(
 '<rect x="16" y="78" width="66" height="104" rx="10" fill="#070D1C" stroke="#60A5FA" stroke-opacity="0.8" stroke-width="1.5"/>'
 '<rect x="28" y="96" width="42" height="7" rx="3" fill="#1E3A8A"/><rect x="28" y="110" width="34" height="7" rx="3" fill="#1E3A8A"/><rect x="28" y="124" width="42" height="7" rx="3" fill="#1E3A8A"/><rect x="28" y="138" width="26" height="7" rx="3" fill="#1E3A8A"/>'
 '<rect x="20" y="84" width="58" height="2.5" rx="1" fill="#22D3EE"><animate attributeName="y" values="84;172;84" dur="2.4s" repeatCount="indefinite"/></rect>'
 +T(98,104,"Kotlin",17,"#E2E8F0",'font-weight="bold"')+T(98,126,"Android",12,"#93C5FD")+T(98,146,"mobile-first",12,"#64748B"))
panels.append(panel(3,"Label-Lenss","built for real-world use","Kotlin · Android",body4))

prog=(f'<rect x="40" y="448" width="920" height="4" rx="2" fill="#1E293B"/>'
      f'<rect x="40" y="448" width="0" height="4" rx="2" fill="#22D3EE"><animate attributeName="width" values="0;920" keyTimes="0;1" dur="{CYC}s" repeatCount="indefinite"/></rect>'
      +"".join(f'<rect x="{40+920*q/4}" y="444" width="2" height="12" fill="#1E90FF" fill-opacity="0.6"/>' for q in (1,2,3)))
done=(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.9375;0.95;1" dur="{CYC}s" repeatCount="indefinite"/>'
      '<circle cx="840" cy="487" r="4" fill="#34D399"/>'+T(954,491,"all checks passed",12,"#34D399",'text-anchor="end"')+'</g>')

svg=f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Anweshaa Debta. AI Agents, Systems, Open Source. upGrad School of Technology, Pune. Animated trace of four builds: bolASHAA, TokenSlim-X, PatchPilot AI and Label-Lenss.">
<title>Anweshaa Debta: AI Agents · Systems · Open Source</title>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#03060F"/><stop offset="1" stop-color="#0A1428"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#050811" stop-opacity="0.9"/><stop offset="0.45" stop-color="#050811" stop-opacity="0.65"/><stop offset="1" stop-color="#050811" stop-opacity="0"/></linearGradient>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22D3EE" stop-opacity="0"/><stop offset="0.5" stop-color="#22D3EE" stop-opacity="0.15"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" stroke="#1E90FF" stroke-opacity="0.07"/></pattern>
<filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="card"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>
<style>
text{{font-family:{F}}}
.r{{animation-name:fall;animation-timing-function:linear;animation-iteration-count:infinite}}
@keyframes fall{{from{{transform:translateY(-230px)}}to{{transform:translateY({H+20}px)}}}}
.scan{{animation:sweep 7s linear infinite}}
@keyframes sweep{{from{{transform:translateY(-80px)}}to{{transform:translateY({H+20}px)}}}}
@media (prefers-reduced-motion:reduce){{.r,.scan{{animation:none}}}}
</style>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>
{chr(10).join(rain)}
<rect width="{W}" height="190" fill="url(#fade)"/>
<rect class="scan" width="{W}" height="80" fill="url(#scan)"/>
</g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="15" stroke="#1E90FF" stroke-opacity="0.5" stroke-width="2"/>
<circle cx="34" cy="34" r="5" fill="#F87171" fill-opacity="0.85"/><circle cx="54" cy="34" r="5" fill="#FBBF24" fill-opacity="0.85"/><circle cx="74" cy="34" r="5" fill="#34D399" fill-opacity="0.85"/>
{T(100,39,"anweshasd5-stack@github:~$ agent --trace",14,"#60A5FA")}
<circle cx="878" cy="34" r="4" fill="#34D399"><animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/></circle>
{T(892,39,"SYS ONLINE",12,"#60A5FA")}
<line x1="24" y1="58" x2="{W-24}" y2="58" stroke="#1E90FF" stroke-opacity="0.22"/>
{T(40,116,"ANWESHAA DEBTA",46,"#FFFFFF",'font-weight="bold" letter-spacing="2" filter="url(#glow)"')}
{T(40,150,"AI Agents · Systems · Open Source",22,"#93C5FD")}
{T(40,176,"upGrad School of Technology, Pune",14,"#64748B")}
{chr(10).join(panels)}
{prog}
{T(40,491,"// illustrative trace of what each build does",12,"#475569")}
{done}
</svg>'''
open(A+"/canvas.svg","w").write(svg)
print("ok",len(svg)//1024,"KB")
