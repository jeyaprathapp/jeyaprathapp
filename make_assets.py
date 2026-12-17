import os,random
from xml.sax.saxutils import escape as E
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','')
BG,PN,CY,BL,PU,MG,TX,DIM,GR='#070b17','#0d1326','#22e4ff','#3b82f6','#a855f7','#ff3ea5','#e6f1ff','#7f8db0','#3dffa2'
F="font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
def svg(name,w,h,body,css='',label=''):
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{E(label)}">
<style>text{{{F};white-space:pre}}{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.cover,.fx{{display:none}}}}</style>
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CY}"/><stop offset=".5" stop-color="{PU}"/><stop offset="1" stop-color="{MG}"/></linearGradient>
<pattern id="p" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="{BL}" stroke-opacity=".13"/></pattern></defs>
<rect width="{w}" height="{h}" rx="14" fill="{BG}"/><rect width="{w}" height="{h}" rx="14" fill="url(#p)"/>
{body}
<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="12" fill="none" stroke="url(#g)" stroke-width="2.5"/></svg>'''
    open(R+name,'w').write(s)
def T(x,y,t,s=18,c=TX,extra=''):
    return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" {extra}>{E(t)}</text>'

# banner
b=''.join(f'<rect class="fx pt" x="{random.Random(i).randint(20,680)}" y="{random.Random(i+99).randint(20,300)}" width="4" height="4" fill="{[CY,PU,MG][i%3]}" style="animation-delay:-{i*.37:.2f}s"/>' for i in range(26))
b+=T(36,52,'// DEV_COMMAND_CENTER',18,CY)+f'<circle class="blink" cx="546" cy="46" r="6" fill="{GR}"/>'+T(560,52,'ONLINE',18,GR)
b+=T(38,148,'JEYA PRATHAP P',58,MG,'font-weight="bold" opacity=".55" class="gl"')+T(36,146,'JEYA PRATHAP P',58,TX,'font-weight="bold"')
b+=f'<rect x="36" y="166" width="460" height="4" fill="url(#g)"/>'
b+=T(36,208,'PYTHON FULL STACK DEVELOPER',27,CY,'font-weight="bold"')
b+=T(36,246,'Chennai, India  |  Backend · Frontend · AI',19,DIM)
for i,(t,c) in enumerate([('FastAPI',CY),('Django',GR),('React.js',BL),('RAG',MG)]):
    x=36+i*132
    b+=f'<rect x="{x}" y="270" width="118" height="34" rx="6" fill="{PN}" stroke="{c}"/>'+T(x+59,293,t,17,c,'text-anchor="middle"')
b+=f'<rect class="fx scan" x="0" y="0" width="700" height="2" fill="{CY}" opacity=".25"/>'
css='.pt{animation:f 6s ease-in-out infinite}@keyframes f{50%{opacity:.1;transform:translateY(-12px)}}.scan{animation:s 7s linear infinite}@keyframes s{to{transform:translateY(330px)}}.blink{animation:b 2s infinite}@keyframes b{50%{opacity:.3}}.gl{animation:g 5s steps(1) infinite}@keyframes g{90%{transform:translate(5px,0)}94%{transform:translate(-4px,0)}}'
svg('banner.svg',700,330,b,css,'Jeya Prathap P, Python Full Stack Developer, Chennai, India')

# typing terminals
def term(name,w,title,lines,label,size=17,cycle=18):
    lh=26;h=66+lh*len(lines)+14
    b=f'<rect x="2" y="2" width="{w-4}" height="40" rx="12" fill="{PN}"/>'
    for i,c in enumerate([MG,'#ffd166',GR]): b+=f'<circle cx="{24+i*20}" cy="22" r="6" fill="{c}"/>'
    b+=T(94,28,title,16,DIM);css=''
    step=70/len(lines)
    for i,(t,c) in enumerate(lines):
        y=72+i*lh
        b+=T(22,y,t,size,c)
        if t:
            a=2+i*step;z=a+step
            b+=f'<rect class="cover c{i}" x="20" y="{y-19}" width="{w-26}" height="25" fill="{BG}"/>'
            css+=f'.c{i}{{animation:k{i} {cycle}s linear infinite}}@keyframes k{i}{{0%,{a:.1f}%{{transform:translateX(0);animation-timing-function:steps({max(len(t),1)})}}{z:.1f}%{{transform:translateX({len(t)*size*.61:.0f}px)}}{z+.1:.1f}%,96%{{transform:translateX({w}px)}}100%{{transform:translateX(0)}}}}'
    svg(name,w,h,b,css,label)
K,S,N,C=PU,GR,TX,DIM
term('cyberpunk-intro.svg',700,'boot.sh',[
('$ ./init_developer --profile jeyaprathapp',CY),('[ OK ] python_core ........ loaded',GR),('[ OK ] backend_services ... loaded',GR),('[ OK ] frontend_ui ........ loaded',GR),('[ OK ] genai_modules ...... loaded',GR),('> access granted. welcome, visitor_',MG)],'Boot sequence: Python, backend, frontend and GenAI modules loaded')
term('terminal.svg',700,'workspace : api.py · App.jsx · rag.py',[
('# FastAPI + Pydantic',C),('class Skill(BaseModel):',K),('    name: str',N),('@app.post("/skills", status_code=201)',CY),('def add_skill(skill: Skill) -> Skill:',K),('    return skill',N),('',N),
('// React',C),('function Status() {',K),('  const [on, setOn] = useState(true);',N),('  return <button onClick={() => setOn(!on)}>',CY),('    {on ? "Online" : "Away"}</button>;',S),('}',K),('',N),
('# RAG retrieval with ChromaDB',C),('docs = store.similarity_search(q, k=4)',N),('context = "\\n".join(d.page_content',N),('                    for d in docs)',N),('answer = llm.invoke(prompt(context, q))',CY)],'Code samples: FastAPI endpoint, React component and RAG retrieval',17,22)

# skill matrix
groups=[('LANGUAGES',CY,'Python, JavaScript, Java, SQL'),('FRONTEND',BL,'HTML5, CSS3, React.js, Bootstrap, jQuery'),('BACKEND',GR,'Django, FastAPI, Flask, Pydantic, REST APIs, Authentication'),('DATABASES','#ffd166','PostgreSQL, MySQL, SQLAlchemy'),('AI / GENAI',MG,'RAG, LangChain, ChromaDB, Vector Search, Prompt Engineering, Gemini AI, Scikit-Learn, Pandas, NumPy'),('CLOUD / TOOLS',PU,'AWS EC2, AWS S3, Git, GitHub'),('ENGINEERING',CY,'OOP, Data Structures and Algorithms, Exception Handling, Unit Testing, Debugging, Agile Development')]
b=T(24,42,'> SKILL_MATRIX',24,CY,'font-weight="bold"');y=64
for gi,(n,c,items) in enumerate(groups):
    b+=f'<circle class="led" cx="30" cy="{y+12}" r="5" fill="{c}" style="animation-delay:{gi*.4}s"/>'+T(44,y+18,n,18,c,'font-weight="bold"')
    y+=30;x=24
    for t in items.split(', '):
        wd=int(len(t)*10.4)+24
        if x+wd>676: x=24;y+=40
        b+=f'<rect x="{x}" y="{y}" width="{wd}" height="32" rx="6" fill="{PN}" stroke="{c}" stroke-opacity=".75"/>'+T(x+wd/2,y+22,t,17,TX,'text-anchor="middle"')
        x+=wd+10
    y+=54
svg('skill-matrix.svg',700,y,b,'.led{animation:l 3s ease-in-out infinite}@keyframes l{50%{opacity:.25}}','Skills: '+'; '.join(f'{g[0]}: {g[2]}' for g in groups))

# game of life: pulsars (p3) + pentadecathlon (p15), loops every 15 generations
W,H=58,19
live=set()
for ox in (2,43):
    for a in (0,5,7,12):
        for c in (2,3,4,8,9,10): live|={(ox+c,3+a),(ox+a,3+c)}
for i in range(10):
    x=29
    if i in (2,7): live|={(x-1,5+i),(x+1,5+i)}
    else: live.add((x,5+i))
def nxt(s):
    n={}
    for x,y in s:
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                if dx or dy:
                    k=((x+dx)%W,(y+dy)%H);n[k]=n.get(k,0)+1
    return {k for k,v in n.items() if v==3 or(v==2 and k in s)}
fr=[live]
for i in range(14): fr.append(nxt(fr[-1]))
assert nxt(fr[-1])==live
b=T(24,34,'CELLULAR_AUTOMATON :: B3/S23',18,CY)
for i,s in enumerate(fr):
    b+=f'<g class="fr{" fx" if i else ""}" style="animation-delay:{i*.4-6:.1f}s;opacity:{0 if i else 1}">'+''.join(f'<rect x="{3+x*12}" y="{48+y*12}" width="10" height="10" rx="2" fill="url(#g)" />' if False else f'<rect x="{3+x*12}" y="{48+y*12}" width="10" height="10" rx="2" fill="{[CY,PU,MG][0 if x<20 else 1 if x<40 else 2]}"/>' for x,y in sorted(s))+'</g>'
svg('game-of-life.svg',700,290,b,f'.fr{{animation:v 6s steps(1) infinite}}@keyframes v{{0%{{opacity:1}}{100/15:.3f}%,100%{{opacity:0}}}}',"Conway's Game of Life oscillators")

# HUD
b=T(24,40,'SYSTEM_HUD',22,CY,'font-weight="bold"')
for i,(n,c) in enumerate([('BACKEND',GR),('FRONTEND',BL),('DATA',PU),('GEN_AI',MG)]):
    cx=90+i*173
    b+=f'<circle cx="{cx}" cy="112" r="46" fill="none" stroke="{PN}" stroke-width="8"/><circle class="spin" cx="{cx}" cy="112" r="46" fill="none" stroke="{c}" stroke-width="8" stroke-dasharray="72 217" style="transform-origin:{cx}px 112px;animation-duration:{5+i}s"/>'+T(cx,119,'ON',20,TX,'text-anchor="middle"')+T(cx,190,n,18,c,'text-anchor="middle"')
svg('hud.svg',700,212,b,'.spin{animation:r linear infinite}@keyframes r{to{transform:rotate(360deg)}}','Developer HUD: backend, frontend, data and GenAI online')

# project banners
for fn,n,sub,a,c in [('chromafuse','ChromaFuse','Interactive Color Mixing Lab',CY,MG),('civicaccess','CivicAccess','Citizen-services frontend demo',GR,BL),('orbit','ORBIT','Dark-space application concept',PU,CY)]:
    b=''
    if fn=='chromafuse': b=''.join(f'<circle cx="{x}" cy="{y}" r="44" fill="{k}" opacity=".5"/>' for x,y,k in [(565,75,CY),(615,75,MG),(590,115,'#ffd166')])
    elif fn=='civicaccess': b=''.join(f'<rect x="{540+i*44}" y="{70}" width="24" height="80" fill="{PN}" stroke="{a}" stroke-width="2"/>' for i in range(3))+f'<path d="M525 68L594 30L664 68Z" fill="{PN}" stroke="{c}" stroke-width="2"/>'
    else: b=f'<circle cx="590" cy="90" r="24" fill="{a}"/><ellipse cx="590" cy="90" rx="78" ry="28" fill="none" stroke="{c}" stroke-width="2" transform="rotate(-18 590 90)"/>'
    b+=T(32,84,n,44,TX,'font-weight="bold"')+T(32,124,sub,20,a)+f'<rect x="32" y="138" width="180" height="4" fill="url(#g)"/>'
    svg(f'project-banners/{fn}.svg',700,180,b,'',f'{n}: {sub}')

# snake placeholders
for n in ('snake.svg','snake-dark.svg'):
    svg('snake/'+n,700,110,T(350,62,'SNAKE OFFLINE: run the "Snake" workflow',22,CY,'text-anchor="middle"'),'','Snake animation not generated yet')

# original pixel arcade GIF
from PIL import Image,ImageDraw,ImageFont
spr=['..#...#..','...###...','.##.#.##.','#########','#.#####.#','..#...#..']
ship=['....#....','...###...','.#######.','#########','##.....##']
def px(d,s,x,y,c,k=4):
    for r,row in enumerate(s):
        for q,ch in enumerate(row):
            if ch=='#': d.rectangle([x+q*k,y+r*k,x+q*k+k-1,y+r*k+k-1],fill=c)
rnd=random.Random(3);stars=[(rnd.randrange(480),rnd.randrange(220)) for _ in range(50)]
frames=[];N=48;xs=[60,160,260,360]
f=ImageFont.load_default(size=16)
for t in range(N):
    im=Image.new('RGB',(480,220),BG);d=ImageDraw.Draw(im)
    for i,(x,y) in enumerate(stars): d.point((x,(y+t*(220//N+0))%220),fill=DIM)
    d.text((14,8),'BUG BLASTER',font=f,fill=CY);d.text((370,8),'DEBUG ON',font=f,fill=MG)
    seg=t//12;local=t%12
    for i,x in enumerate(xs):
        if i<seg or (i==seg and local>8): continue
        px(d,spr,x,48+(4 if (t//6)%2 else 0),[GR,PU,MG,CY][i])
    sx=xs[seg] if local>2 else int((xs[seg-1])+(xs[seg]-xs[seg-1])*(local+1)/4)
    px(d,ship,sx,180,CY)
    if 3<=local<=8:
        by=170-(local-3)*22;d.rectangle([sx+16,by,sx+19,by+10],fill='#ffd166')
    if local in(9,10):
        r=12 if local==9 else 22
        for dx,dy in[(-1,-1),(1,-1),(-1,1),(1,1),(0,-1),(1,0),(0,1),(-1,0)]:
            d.rectangle([sx+18+dx*r,60+dy*r,sx+22+dx*r,64+dy*r],fill='#ffd166')
    d.rectangle([1,1,478,218],outline=PU,width=2)
    frames.append(im)
frames[0].save(R+'arcade.png',optimize=True)
q=[x.quantize(colors=16,dither=Image.Dither.NONE) for x in frames]
q[0].save(R+'arcade.gif',save_all=True,append_images=q[1:],duration=110,loop=0,optimize=True)
