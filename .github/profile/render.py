from pathlib import Path
from html import escape
import base64,datetime,math,random,sys
from xml.etree import ElementTree as ET
from data import PROJECTS, ZONE, get_profile, project_row, read_calendar
import cameo
from scenes import branch, boot, icon, footer, dust, resonance
from math import sin,cos,tau
here=Path(__file__).parent
destination=Path(sys.argv[1])
font=base64.b64encode((here/'JetBrainsMono.woff2').read_bytes()).decode()
license=escape((here/'OFL.txt').read_text())
now=datetime.datetime.now(ZONE).replace(second=0,microsecond=0)
profile=get_profile(now.date())
rows=[project_row(profile[f'r{i}'],name) for i,name in enumerate(PROJECTS)]
levels,total=read_calendar(profile,now.date())
colors=['orange','mint','violet','peach','blue']
svg=[]
emit=svg.append
def pc(s):
    return f'{s/22.5*100:.5f}%'

def gate(name,start,end):
    emit(f'@keyframes {name}{{0%,100%{{opacity:0}} {pc(start)}{{opacity:1}} {pc(end)}{{opacity:0}}}}')

emit(f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="920" height="750" viewBox="0 0 920 750" role="img" aria-labelledby="title desc" xml:lang="en">
<title id="title">Scienmicroit // git log</title>
<desc id="desc">Five projects. {total} contributions in the 365 days through {now.date()}. Year progress as of {now:%Y-%m-%d %H:%M} UTC+8. The cursor marks the local commit time (UTC+8). Binary digits encode the commit ID. {' '.join(f'{name} {v}, {sha} on {stamp:%Y-%m-%d}.' for name,v,sha,stamp in rows)}</desc>
<metadata>{license}</metadata>
<style>
@font-face{{font-family:JB;font-style:normal;font-weight:100 900;src:url("data:font/woff2;base64,{font}") format("woff2")}}
''')
emit('''
svg {--top:#fbfdff;--bottom:#f1f5fa;--line:#d4dee8;--faint:#8c9aac;--rail:#889ab1;--text:#202835;--sub:#57677b;--shade:#d6fffa;--shine:#fff;--twiddle:#4e67c9;--teal:#008579}
.orange {--ink:#b3490c;color:#e66b19;--light:#ff9d29}
.mint {--ink:#00776f;color:#00998d;--light:#04c6b7}
.violet {--ink:#6941bb;color:#8653e9;--light:#b382ff}
.peach {--ink:#c34361;color:#ef617a;--light:#ff93a3}
.blue {--ink:#215daa;color:#3682dc;--light:#59b0fa}
svg {--l0:#e1e8ee;--l1:#9addaf;--l2:#57c67a;--l3:#259e5a;--l4:#146e40;--gold:#ce8114}
@media (prefers-color-scheme:dark) {
svg {--top:#181f2a;--bottom:#10151f;--line:#333f51;--faint:#8595aa;--rail:#596d87;--text:#eff4fc;--sub:#acbbcf;--shade:#193f41;--shine:#243d48;--twiddle:#96aaff;--teal:#57e5cd}
.orange {--ink:#ffb575;color:#ff9843;--light:#ffdf9e}
.mint {--ink:#57e5cd;color:#2fe3c4;--light:#a2fff1}
.violet {--ink:#c2a2ff;color:#b48bff;--light:#e9cdff}
}
@media (prefers-color-scheme:dark) {
.peach {--ink:#ff9aad;color:#ff829d;--light:#ffc9e1}
.blue {--ink:#8abfff;color:#66afff;--light:#c9ebff}
svg {--l0:#222e3c;--l1:#1c6a42;--l2:#2c9a50;--l3:#40c769;--l4:#7bf692;--gold:#ffd677}
}
text {font:500 20px JB,"SFMono-Regular",Consolas,monospace;fill:var(--text);font-variant-ligatures:none}
.name {font-size:35px;font-weight:700;letter-spacing:-1.5px}
.prompt {font-size:23px;fill:var(--sub)}
.repo {font-size:26px;letter-spacing:-.8px;font-weight:630}
.tag {fill:var(--ink);font-size:20px;font-weight:550}
.time {font-size:32px;font-weight:560}
.date {font-size:19px;fill:var(--sub)}
.colon {fill:var(--faint)}
.hash {fill:var(--ink)}
.roll {fill:var(--twiddle)}
.number {font-size:17px;fill:var(--ink);font-weight:620}
.soft {fill:var(--sub)}
.motion {animation-duration:22.5s;animation-delay:var(--d,0s);animation-iteration-count:infinite;animation-timing-function:linear}
.still {display:none}
.secret,.noise,.active,.trace {opacity:0}
@media(prefers-reduced-motion:no-preference) {
 .normal {animation-name:normal;animation-timing-function:step-end}
 .secret {animation-name:secret;animation-timing-function:step-end}
 .noise {animation-name:noise;animation-timing-function:step-end;animation-delay:calc(var(--d) + var(--frame))}
 .active {animation-name:active}
 .trace {animation-name:trace}
 .beat,.breath {animation-delay:var(--phase)}
 .breath {animation-name:breath;animation-duration:1.5s}
 .blink {animation:blink 1.5s ease-in-out infinite}
 .beat {animation-name:beat;animation-duration:2.5s}
}
@media(prefers-reduced-motion:reduce) {
 .flow,.trace {display:none}
 .still {display:inline}
}
@keyframes blink {0%,100%{opacity:1}50%{opacity:.2}}
@keyframes breath {0%,100%{opacity:1}50%{opacity:.55}}
@keyframes beat {0%,100%{opacity:.8}50%{opacity:.4}}
@keyframes active {0%,16.5%,100%{opacity:0}1.6%,14%{opacity:1}}
@keyframes trace {0%,7%,100%{opacity:0;transform:translateX(0px)} .8%{opacity:1} 5.6%{opacity:.81} 6.999%{opacity:0;transform:translateX(var(--travel))}}
''')
emit(f'@keyframes normal{{0%,100%{{opacity:1}} {pc(.55)}{{opacity:0}} {pc(2.57+18*.041)}{{opacity:1}}}}')
gate('secret',.55+18*.041,2.57)
emit(f'@keyframes noise{{0%{{opacity:1}} {pc(.041)},100%{{opacity:0}}}}')
emit((here/'style.css').read_text())
emit(cameo.style())
emit('''</style>
<defs>
  <linearGradient id="base" x2=".18" y2="1"><stop stop-color="var(--top)"/><stop offset="1" stop-color="var(--bottom)"/></linearGradient>
  <radialGradient id="wash" cx=".83" cy="0" r=".68"><stop stop-color="var(--shade)" stop-opacity=".48"/><stop offset="1" stop-color="var(--shade)" stop-opacity="0"/></radialGradient>
  <linearGradient id="edge" x2=".22" y2="1"><stop stop-color="var(--faint)" stop-opacity=".56"/><stop offset=".55" stop-color="var(--line)"/></linearGradient>
  <g id="label" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linejoin="round">
    <path d="M-8-7.6h7.7l8.4 8.4q1 1.1 0 2.1L3 8q-1 1-2.1 0L-7.8-.4Z"/><circle cx="-3.25" cy="-3.2" r="1.45" fill="currentColor" stroke="none"/>
  </g>
  <g id="commit" fill="none" stroke="currentColor" stroke-linecap="round" stroke-width="2.4">
    <circle r="6.2"/><path d="M-13 0h6m14 0h6"/>
  </g>
  <g id="fork" stroke-width="2.2" stroke="var(--sub)" fill="none">
    <path d="M0-6v13m0-2c0-7 12-2 12-10"/><circle cx="12" cy="-8" r="3"/><circle cy="-9" r="3"/><circle cy="10" r="3"/>
  </g>''')
for i,name in enumerate(colors):
    emit(f'''<radialGradient id="shine{i}" class="{name}"><stop stop-color="currentColor"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></radialGradient>''')
emit('''</defs>
<rect x="1" y="1" width="918" height="748" rx="30" fill="url(#base)"/>
<rect x="1" y="1" width="918" height="748" rx="30" fill="url(#wash)" stroke="url(#edge)" stroke-width="1.5"/>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke="var(--teal)" stroke-width="5.2">
  <path d="M39 36l12 12-12 12"/><path class="blink" d="M57 62h17"/>
</g>
<text x="94" y="60" class="name">Scienmicroit</text>
<text x="353" y="58" class="prompt"><tspan fill="var(--faint)">//</tspan> git log</text>
''')
emit(branch(colors))
emit('''<use xlink:href="#fork" x="808" y="48"/>
<text class="soft" x="836" y="56">main</text>
<g class="content"><path d="M36 89H884M73 106V514M36 550H884" stroke="var(--line)" stroke-width="1.5"/>
''')
def time_text(data,style):
    if ':' in data: data=data.replace(':','<tspan class="colon">:</tspan>')
    return f'<text class="time {style}" x="730" y="0">{data}</text>'

def readout(i,date,clock,sha):
    emit(f'<g class="normal motion"><text class="date" text-anchor="end" x="710">{date}</text>{time_text(clock,"")}</g>')
    emit(f'<g class="secret motion"><use xlink:href="#commit" x="696" y="-11"/>{time_text(sha,"hash")}</g>')
    chars="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#*%!?{}[]/@"
    for off,val,style in [(.55,sha,"hash"),(2.57,clock,"")]:
        for k in range(18):
            fixed=max(0,(k-2)//2)
            noise=''.join(chars[(i*5+j*17+(k+1)*(11+j*2)+int(off*13))%len(chars)] for j in range(fixed,8))
            content=val[:fixed]+'<tspan class="roll">'+noise+'</tspan>'
            emit(f'<g class="noise motion" style="--frame:{(off+.041*k):.3f}s">{time_text(content,style)}</g>')

def smooth(a,b,x):
    v=max(0,min(1,(x-a)/(b-a)))
    return v*v*(3-2*v)

# The two pixel masks and lane assignment follow YuShi's CursorScene.
def glyph(b):
    lanes=[[],[]]
    for x,m in enumerate(([62,65,73,65,62],[66,65,127,64,64])[int(b)]):
        for y in range(-3,4):
            if m & (1<<(y+3)): lanes[int(y>0 or (y==0 and x!=2))].append((x-2,y))
    return [(x,y,lane,(k+.5)*7/len(pts)-3.5) for lane,pts in enumerate(lanes) for k,(x,y) in enumerate(pts)]

pitch=3.36
length=786
period=7.5
step=period/32
speed=7*pitch/step
def stream(i,edge,sha):
    # Fit the waves within short intervals after midnight without moving the actual caret.
    width=max(edge,300)
    scale=edge/width
    split=width*.53+21
    merge=split-122
    bits=f'{int(sha,16):032b}'
    assert len(bits)==32 and hex(int(bits,2))[2:].zfill(8)==sha
    emit(f'''<defs><clipPath id="span{i}"><rect x="0" y="-30" width="{max(0,edge-4)}" height="60"/></clipPath></defs>
    <path d="M{min(length,edge+13)} 0H{length}" stroke="var(--rail)" stroke-width="2.4" stroke-dasharray="4.2 6.6" opacity=".67"/>
    <ellipse fill="url(#shine{i})" cx="{edge/2}" rx="{edge*.61:.1f}" ry="26" opacity=".095"/>
    <g clip-path="url(#span{i})">
      <ellipse fill="url(#shine{i})" class="trace motion" style="--travel:-{edge}px" cx="{edge}" rx="69" ry="25" fill-opacity=".37"/>
    ''')
    def wave(x,t,lane):
        a=tau*(x/176+t/2.5)+i*2.43
        amp=(.14+.86*smooth(0,42,x))*(.81+.19*cos(x*.021+tau*t/2.5+i))
        if lane==1: return -10.5*sin(a+.86+.24*sin(tau*t/2.5))*amp
        return (11.9*sin(a)+2.4*sin(2*a+.5))*amp
    def curve(t,lane):
        pts=[]
        for k in range(count+1):
            x=dx*k
            y=wave(x,t,lane)
            m=(wave(x+.1,t,lane)-wave(x-.1,t,lane))*5*dx/3
            if k==0: pts.append(f'M0 {round(y*10)}')
            else: pts.append(f'C{round((x-dx*2/3)*10)} {prev} {round((x-dx/3)*10)} {round((y-m)*10)} {round(x*10)} {round(y*10)}')
            prev=round((y+m)*10)
        return ''.join(pts)
    count=math.ceil((merge+12)/17)
    dx=(merge+12)/count
    emit(f'<g transform="scale({scale*.1:.6f} .1)" fill="none" stroke="currentColor"><g class="strands">')
    still=[]
    for lane in range(2):
        path=curve(0,lane)
        seq=';'.join(curve((f%24)*2.5/24,lane) for f in range(25))
        emit(f'<defs><path id="strand{i}{lane}" d="{path}" class="flow"><animate attributeName="d" values="{seq}" dur="2.5s" repeatCount="indefinite"/></path>')
        emit(f'<path id="quiet{i}{lane}" d="{path}" class="still"/></defs>')
        # Two passes give a hairline under the moving dots.
        for cls,id_ in [('flow','strand'),('still','quiet')]:
            ref=f'#{id_}{i}{lane}'
            emit(f'<use class="{cls}" xlink:href="{ref}" opacity=".14" stroke-width="53"/><use class="{cls}" xlink:href="{ref}" stroke-width="9" opacity=".55"/><use class="{cls}" xlink:href="{ref}" stroke-dasharray="17 10" stroke-width="{20-lane*2}" opacity="{1-lane*.24}"/>')
    emit('</g>')
    emit(resonance(i,merge+12,longest))
    # Each bit runs from the caret to the wave. Use extra keyframes only during disintegration.
    emit('<g class="flow" stroke-linecap="square">')
    x0=width+12
    stop=(x0-merge+12)/speed
    start=(x0-split-9)/speed
    frames=[0]+[start+(stop-start)*j/16 for j in range(17)]+[period]
    assert 0<start<stop<period
    times=';'.join(f'{v/period:.6f}' for v in frames)
    for j,b in enumerate(bits):
        seed=random.Random(441*i+37*j)
        dots=[(*dot,seed.random(),seed.random()) for dot in glyph(b)]
        age=((31-j+i*7+.3)*step)%period
        def position(elapsed):
            x=x0-speed*min(stop,elapsed)
            t=elapsed-age
            parts=[]
            for u,v,lane,slot,r,s in dots:
                p=(split-x-pitch*u)/(split-merge)
                drop=(p-.15*r)/.85
                loose=smooth(0,.35,drop)*(1-smooth(.35,.89,drop))
                lock=smooth(.13,.96,drop)
                px=x+pitch*(u+(slot-u)*lock+loose*3.8*(r-.41))
                y=pitch*v
                py=y+(wave(px,t,lane)-y)*lock+loose*(.63*y+(s-.5)*9+3*(lane-.5))
                parts.append(f'M{round(px*10)} {round(py*10)}h1')
            return ''.join(parts)
        paths=';'.join(position(t) for t in frames)
        stamp=f'begin="-{age:.7f}s" dur="{period}s" repeatCount="indefinite"'
        sz=';'.join(str(round(27-12*smooth(.04,.94,(t-start)/(stop-start)))) for t in frames)
        emit(f'<path stroke-width="27"><animate attributeName="d" values="{paths}" keyTimes="{times}" {stamp}/><animate attributeName="stroke-width" values="{sz}" keyTimes="{times}" {stamp}/><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{(stop-.22)/period:.6f};{stop/period:.6f};1" {stamp}/></path>')
        if age<stop: still.append(f'<path d="{position(age)}" stroke-width="{round(27-12*smooth(.04,.94,(age-start)/(stop-start)))}"/>')
    emit('</g><g class="still" stroke-linecap="square">'+''.join(still)+'</g></g></g>')
    emit(f'''<g transform="translate({edge-2} 0)">
      <g class="motion beat" fill="url(#shine{i})"><ellipse rx="20" ry="33" opacity=".53"/><ellipse rx="8" ry="24" opacity=".86"/></g>
      <rect x="-2.45" y="-16" width="4.9" height="32" rx=".7" fill="currentColor"/>
      <rect class="motion breath" x="-1.35" y="-15" width="2.7" height="30" fill="var(--light)"/>
    </g>''')

edges=[max(5, round(length*(t.hour*3600+t.minute*60+t.second)/86400)) for _,_,_,t in rows]
longest=edges.index(max(edges))
for i,(repo,tag,sha,dt) in enumerate(rows):
    edge=edges[i]
    print(repo,tag,sha[:8],dt,edge)
    emit(f'''<g class="{colors[i]}" transform="translate(0 {126+91*i})" style="--d:{2.5+i*4}s;--phase:{-.5*i}s">
    {icon(i)}
    <path d="M73-21V1" stroke="currentColor" stroke-width="4" stroke-linecap="round" opacity=".45"/>
    <path class="motion active" d="M73-24V4" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    <text x="96" class="repo">{repo}</text>
    <g transform="translate({round(96+14.8*len(repo)+31)} 0)">
      <use xlink:href="#{'commit' if tag in ('init','main') else 'label'}" y="-8"/><text class="tag" x="17" y="-1">{tag}</text>
    </g>''')
    readout(i,dt.strftime('%m/%d'),dt.strftime('%H:%M:%S'),sha[:8])
    emit('<g transform="translate(96 35)">')
    stream(i,edge,sha[:8])
    emit('</g></g>')
emit(footer(here,now,levels,total))
emit(dust(rows,colors,now.date(),levels))
emit('</g>')
emit(boot(colors,edges))
emit(cameo.scene(rows, edges))
emit('</svg>')
source='\n'.join(svg).encode()
ET.register_namespace('','http://www.w3.org/2000/svg')
ET.register_namespace('xlink','http://www.w3.org/1999/xlink')
svg=ET.fromstring(source)
svg.remove(svg.find('./*[@id="cameo"]'))
for node in list(svg.iter()):
    for child in list(node):
        if {'flow','noise','secret','active','trace','splash','spark','sync','ring','hit','ripple','lit','beam','transit','morph','icon'}.intersection(child.get('class','').split()) or 'animate' in child.tag:
            node.remove(child)
    if node.tag.endswith('style'):
        node.text=node.text.split('.motion {')[0]+node.text[node.text.index('.cap {'):node.text.index('.bootline {')]
    if not node.tag.endswith('text'):
        node.attrib.pop('style',None)
    if node.get('class'):
        node.set('class',' '.join(k for k in node.get('class').split() if k not in ['motion','still','beat','breath','blink','normal']))
        if not node.get('class'): del node.attrib['class']

static=ET.tostring(svg,encoding='utf-8')
assert len([v for v in svg.iter() if v.get('id')=='activity'][0].findall('{http://www.w3.org/2000/svg}rect'))==365
assert b'@keyframes' not in static and b'<animate' not in static and b'id="cameo"' not in static
for file in (static,source):
    doc=ET.fromstring(file)
    # XML parsing alone does not validate SVG transform expressions.
    for node in doc.iter():
        transform=node.get("transform", "")
        if "{" in transform or "}" in transform:
            raise ValueError(f"Unresolved SVG transform: {transform}")
    ids=[n.get('id') for n in doc.iter() if n.get('id')]
    assert len(ids)==len(set(ids)) and all((href.startswith('#') and href[1:] in ids) or href.startswith('data:image/png;base64,') for n in doc.iter() if (href:=n.get('{http://www.w3.org/1999/xlink}href')))
    assert not any(e.tag.endswith(('script','foreignObject')) for e in doc.iter())
destination.mkdir(exist_ok=True)
(destination/'Scienmicroit.svg').write_bytes(source)
(destination/'Scienmicroit-still.svg').write_bytes(static)
