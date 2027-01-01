import base64,random,math
from data import coordinates, year_progress

def branch(colors):
    # Each line terminates at a merge node on main.
    lines=[
    ('M0 0H10C25 0 19-17 39-17H46C66-17 57 0 78 0',42,-17,78),
    ('M10 0H127',99,0,127),
    ('M69 0C91 0 76 17 97 17H116C135 17 126 0 149 0',107,17,149),
    ('M98 0C119 0 111-17 131-17H149C169-17 157 0 182 0',140,-17,182),
    ('M22 0C38 0 29 17 48 17H54C71 17 62 0 78 0',50,17,78)]
    a=['<g transform="translate(568 47)" fill="none" stroke-width="2.3" stroke-linecap="round"><path d="M0 0H207" stroke="var(--teal)" opacity=".67"/>']
    for i,(d,x,y,end) in enumerate(lines):
        ts=2.5+4*i
        a.append(f'''<g class="{colors[i]}" stroke="currentColor" style="--d:{ts}s">
        <path d="{d}" opacity=".36"/>
        <path class="lit" d="{d}" pathLength="100" stroke-dasharray="101 101" stroke-width="3.5"/>
        <circle class="transit" r="3.5" fill="var(--light)" stroke-width="1"><animateMotion path="{d}" calcMode="linear" keyPoints="0;1;1" keyTimes="0;0.053;1" begin="{ts}s" dur="22.5s" repeatCount="indefinite"/></circle>
        <circle cx="{x}" cy="{y}" r="4.1" stroke-width="1.4" fill="currentColor"/>
        <circle cx="{x}" cy="{y}" r="10" stroke="none" fill="currentColor" fill-opacity=".23" class="motion active"/>
        <g transform="translate({end} 0)"><circle class="ring" r="12" stroke-width="1.55"/></g></g>''')
    for x in (10,78,127,149,182,207):
        a.append(f'<circle cx="{x}" r="3.5" fill="var(--top)" stroke="var(--teal)"/>')
    return ''.join(a)+'</g>'

def icon(i):
    shapes=[
    '''<rect x="-12" y="-10" width="24" height="22" rx="3"/><path d="M-6-13v6M6-13v6M-11-4H11"/>
    <path d="M-4 3l3 3 5-6"/><g transform="translate(0 -4)"><path class="flip" fill="currentColor" d="M-11 0h22v11H-11Z" stroke="none" fill-opacity=".94"/><path class="flip" d="M-5 5h10" stroke="var(--top)"/></g>''',
    '''<rect x="-11" y="-12" width="25" height="24" rx="5" stroke-dasharray="2 4" opacity=".53"/><circle cx="-6" cy="6" r="2"/>
    <g class="expand"><rect x="-9" y="-8" width="18" height="16" rx="3" fill="var(--top)"/><path d="M-5-3H5M-5 2H0"/></g>''',
    '<path d="M-13 12H13"/><g transform="translate(0 8)" fill="currentColor" stroke="none">'+''.join(f'<rect x="{x}" y="-{h}" width="5.5" height="{h}" rx="1.2" class="bars" style="--lag:-{lag}s"/>' for x,h,lag in [(-11,13,.2),(-3,19,.93),(5,15,.58)])+'</g>',
    '''<g class="bounce"><path d="M0-5C-10-11-17 1-6 8Q1 13 7 7C17-1 9-11 0-5Z" fill="currentColor"/><path d="M-1-4Q4-1 0 7" stroke="#aa334f" stroke-width="1.6"/><path d="M0-6Q-1-14 10-12Q9-5 0-6Z" fill="#50c68f" stroke="none"/><path d="M-7-2l1-1" stroke="var(--light)"/></g>''',
    '''<path d="M-11 12H9" stroke-dasharray="1 4" opacity=".7"/><g class="pin"><path d="M0 3v10"/><path d="M-6-10H6L5-3L9 2H-9L-5-3Z" fill="currentColor"/><path d="M-7-10H7" stroke="var(--light)"/></g>''']
    particles=[]
    rng=random.Random(76+i)
    for j in range(16):
        x,y=rng.randint(-10,10),rng.randint(-8,8)
        particles.append(f'M{x} {y}h.2')
    path=''.join(particles)
    def circle(scale):
        return ''.join(f'M{round(scale*math.cos(math.tau*j/16))} {round(scale*math.sin(math.tau*j/16))}h.2' for j in range(16))
    paths=';'.join([path,circle(16),circle(9),circle(9),circle(16),path,path])
    return f'''<text x="35" y="-2" class="number">0{i+1}</text><g transform="translate(45 -9)" stroke="currentColor" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path class="morph" d="{path}" stroke-linecap="square"><animate attributeName="d" values="{paths}" keyTimes="0;.007;.016;.144;.153;.16;1" begin="{2.5+i*4}s" dur="22.5s" repeatCount="indefinite"/></path>
    <g class="icon">{shapes[i]}</g></g>'''

def resonance(i,width,longest):
    w=round(width*10)
    return f'''<defs><linearGradient id="fade{i}"><stop offset=".78" stop-color="white"/><stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient><mask id="band{i}" maskUnits="userSpaceOnUse" x="0" y="-310" width="{w}" height="620"><rect x="0" y="-310" width="{w}" height="620" stroke="none" fill="url(#fade{i})"/></mask></defs>
    <g mask="url(#band{i})"><g class="sync">
    <use xlink:href="#strand{longest}0" stroke-width="88" opacity=".18"/><use xlink:href="#strand{longest}1" stroke-width="72" opacity=".16"/>
    <use xlink:href="#strand{longest}0" stroke-width="18"/><use xlink:href="#strand{longest}1" stroke-width="15" opacity=".86"/>
    <use xlink:href="#strand{longest}0" stroke="var(--light)" stroke-dasharray="18 32" stroke-width="24"/></g></g>'''

def boot(colors,edges):
    a=['''<g class="splash">
    <path d="M36 89H884" stroke="var(--line)" stroke-width="1.5"/>
    <g transform="translate(225 289)">
    <text class="bootline command" style="font-size:32px;font-weight:610"><tspan fill="var(--teal)">❯ </tspan>git fetch --all<tspan class="blink" fill="var(--teal)">_</tspan></text>
    <text y="59" class="bootline soft" style="--wait:.27s">Resolving objects... <tspan fill="var(--teal)">100%</tspan></text>
    <text y="109" class="bootline soft" style="--wait:.67s">Loading 5 repositories...</text>
    <text y="167" class="bootline" style="--wait:1.06s;fill:var(--teal)">✓ Ready</text>
    </g>
    </g>''']
    rng=random.Random(212)
    for i in range(5):
        # Stars break away from the console, then settle on the five binary streams.
        a.append(f'<g class="{colors[i]}" fill="currentColor">')
        for j in range(39):
            k=rng.randrange(4)
            x=rng.randrange(230,[510,632,615,347][k])
            y=[278,338,389,447][k]+rng.randrange(-7,9)
            target=rng.randrange(96,96+edges[i])
            tx=target-x
            ty=161+i*91-y+rng.randrange(-9,10)
            r=rng.choice([2,3,3,4])
            a.append(f'<rect class="spark" x="{x}" y="{y}" width="{r}" height="{r}" style="--s:{rng.uniform(1.49,1.72):.2f}s;--mx:{tx//2+rng.randint(-100,100)}px;--my:{ty//2+rng.randint(-80,80)}px;--x:{tx}px;--y:{ty}px"/>')
        a.append('</g>')
    return ''.join(a)

def footer(here,now,levels,total):
    today = now.date()
    frac = year_progress(now)
    star = base64.b64encode((here/'star.png').read_bytes()).decode()
    a=['<g id="activity">']
    first = min(levels)
    for day in sorted(levels):
        x,y=coordinates(day,today)
        # Skip a truncated label at the right edge of the rolling calendar.
        if (day.day == 1 or (day == first and day.day <= 10)) and x <= 850:
            a.append(f'<text class="cap" x="{x-5}" y="581">{day:%b}</text>')
        a.append(f'<rect x="{x-5.75}" y="{y-5.75}" width="11.5" height="11.5" rx="2.3" fill="var(--l{levels[day]})"/>')
    w=round(434*frac,2)
    a.append(f'''</g>
    <text x="36" y="726" class="stat">{total:,} contributions</text>
    <text x="333" text-anchor="end" y="727" class="value"><tspan fill="var(--teal)">// </tspan>{now.year}</text>
    <g transform="translate(350 719)" style="--span:{w}px">
    <defs>
      <linearGradient id="annual"><stop stop-color="var(--teal)"/><stop offset=".55" stop-color="var(--l3)"/><stop offset="1" stop-color="var(--gold)"/></linearGradient>
      <linearGradient id="tail"><stop stop-color="var(--gold)" stop-opacity="0"/><stop offset="1" stop-color="var(--gold)"/></linearGradient>
      <radialGradient id="sun"><stop stop-color="var(--gold)" stop-opacity=".56"/><stop offset="1" stop-color="var(--gold)" stop-opacity="0"/></radialGradient>
    </defs>
    <path d="M0 0H434" stroke="var(--line)" stroke-width="5" stroke-linecap="round"/>
    <rect class="track" y="-2.5" width="{w}" height="5" rx="2.5" fill="url(#annual)"/>
    <g class="beam"><rect x="-21" y="-2.5" rx="2.5" width="22" height="5" fill="url(#tail)"/></g>
    <g class="comet" transform="translate({w} 0)">
      <ellipse rx="25" ry="22" fill="url(#sun)"/>
      <g class="star"><image id="meter-star" x="-12" y="-12" width="24" height="24" style="image-rendering:pixelated" xlink:href="data:image/png;base64,{star}"/></g>
    </g></g>
    <text class="value percent" text-anchor="end" x="884" y="727" style="font-size:20px">{frac:.2%}</text>''')
    return "".join(a)

def dust(rows,colors,today,levels):
    rng=random.Random(800)
    a=[]
    for i,(_,_,_,stamp) in enumerate(rows):
        if not levels.get(stamp.date()):
            continue
        x,y=coordinates(stamp.date(),today)
        start=161+i*91
        d=2.5+i*4
        a.append(f'<g class="{colors[i]}" fill="currentColor" style="--d:{d}s">')
        # Stay inside the gutter and skirt the labels on the way to a dated cell.
        for j in range(10):
            t=d+1.21+j*.043
            cx=rng.randint(13,24)
            cy=rng.randint(546,554)
            rad=(4.7-j*.29)
            path=f'M96 {start}C57 {start} {cx} {start-12} {cx} {min(start+18,cy-16)}V{cy-16}Q{cx} {cy} {cx+38} {cy}H{max(62,x-56)}Q{x} {cy} {x} {cy+44}V{y}'
            a.append(f'''<g class="transit falling" style="--d:{t:.3f}s">
            <animateMotion path="{path}" keyPoints="0;1;1" keyTimes="0;.081;1" calcMode="linear" begin="{t:.3f}s" dur="22.5s" repeatCount="indefinite"/>
            <rect width="{rad:.1f}" height="{rad:.1f}" x="{-rad/2:.1f}" y="{-rad/2:.1f}" rx=".7" opacity="{1-.061*j:.2f}"/>
            {f'<circle r="12" fill="url(#shine{i})" opacity=".8"/>' if j<2 else ''}</g>''')
        a.append(f'''<g transform="translate({x} {y})">
            <g class="ripple"><circle r="24" fill="none" stroke="currentColor" stroke-width="2.3"/><circle r="31" fill="url(#shine{i})"/></g>
            <rect class="hit" opacity="0" x="-6.5" y="-6.5" width="13" height="13" rx="2.5" fill="var(--light)"/>
            </g></g>''')
    return ''.join(a)
