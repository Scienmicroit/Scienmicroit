"""Turn the username into an Invertocat outlined by its 96 bits once per minute."""
import random
import re
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).parent
NAME = "Scienmicroit"
SECONDS = 60
BITS = ''.join(f'{c:08b}' for c in NAME.encode("ascii"))
assert len(BITS) == 96 and int(BITS, 2).to_bytes(12, "big").decode() == NAME

# Only use the geometry of the supplied, single-path Invertocat SVG.
src = ET.parse(HERE/'Invertocat.svg').getroot()
assert src.get('viewBox') == '0 0 128 128' and len(src)==1
path = src.find('{http://www.w3.org/2000/svg}path').get('d')
assert re.fullmatch(r'M[CLZ0-9. ,]+Z',path)
SCALE = 3.84
TX, TY = 460-64.2*SCALE, 320-63.5*SCALE


def boundary():
    # Resample both the inner cutout and the circular exterior by arc length.
    points = []
    lengths = [0]
    for cmd,coords in re.findall(r'([MCL])([0-9. ,]+)',path):
        v = [float(n) for n in coords.replace(',',' ').split()]
        assert len(v) == (6 if cmd=='C' else 2)
        pos = [complex(x,y) for x,y in zip(v[::2],v[1::2])]
        if cmd=='M':
            points.append(pos[0])
            continue
        start = points[-1]
        for k in range(1,81):
            t = k / 80
            u = 1-t
            z = start*u+pos[0]*t if cmd=='L' else start*u**3+3*pos[0]*u*u*t+3*pos[1]*t*t*u+pos[2]*t**3
            lengths.append(lengths[-1]+abs(z-points[-1]))
            points.append(z)
    assert abs(points[-1]-points[0])<0.0001
    ix = 0
    for j in range(len(BITS)):
        target = lengths[-1]*(j+.18)/len(BITS)
        while lengths[ix] < target:
            ix+=1
        p=points[ix]
        yield round(TX+p.real*SCALE,1),round(TY+p.imag*SCALE,1)


def key(name, keys):
    return '@keyframes '+name+'{'+''.join(
        f'{100*s/SECONDS:.5f}%{{{value}}}' for s,value in keys) + '}'


def fade(name, *pairs):
    return key(name, [(s,f'opacity:{value}') for s,value in pairs])


def style():
    # Use a per-file seed when native CSS random() is unavailable.
    css = (HERE/'cameo.css').read_text().replace('[[SEED]]', f'{random.random()*6.283185:.8f}')
    css = css.replace('[[PERIOD]]', f'{SECONDS}s').replace('[[CLOCK]]', f'{65536*SECONDS}s')
    css += fade('openSky', (0,0),(1.83,0),(2.48,1),(5.89,1),(6.45,0),(SECONDS,0))
    css += fade('encodeName', (0,1),(.09,1),(.31,0),(2.39,0),(2.72,1),(SECONDS,1))
    css += fade('encodePrompt', (0,1),(.19,0),(2.39,0),(2.72,1),(SECONDS,1))
    css += fade('etch', (0,0),(2.99,0),(3.42,1),(5.39,1),(5.78,0),(SECONDS,0))
    css += fade('orbitLight', (0,0),(2.75,0),(3.1,1),(5.45,1),(5.9,0),(SECONDS,0))
    css += key('deliver', [
        (0,'opacity:0;transform:translate(var(--from)) scale(.2)'),
        (.12,'opacity:1'),
        (.58,'opacity:1;transform:translate(var(--grid)) scale(1)'),
        (1.88,'transform:translate(var(--grid)) scale(1)'),
        (2.07,'transform:translate(var(--grid)) scale(.67);animation-timing-function:cubic-bezier(.34,0,.63,.49)'),
        (2.49,'transform:translate(var(--arc)) scale(.54);animation-timing-function:cubic-bezier(.32,.54,.67,1)'),
        (2.99,'transform:translate(var(--cat)) scale(.92)'),
        (3.16,'transform:translate(var(--cat)) scale(.83)'),
        (5.49,'opacity:1;transform:translate(var(--cat)) scale(.83);animation-timing-function:cubic-bezier(.37,0,.66,.45)'),
        (5.87,'opacity:.88;transform:translate(var(--out)) scale(.56);animation-timing-function:cubic-bezier(.28,.52,.71,1)'),
        (6.32,'opacity:0;transform:translate(var(--to)) scale(.15)'),
        (SECONDS,'opacity:0;transform:translate(var(--to)) scale(.15)')])
    css += key('orbit', [(t,f'transform:rotate({angle}deg)') for t,angle in
        ((0,120),(2.65,120),(5.97,434),(SECONDS,434))])
    css += key('sweep', [(t,f'transform:translateX({dx}px)') for t,dx in
        ((0,-335),(3.16,-335),(5.56,335),(SECONDS,335))])
    assert '[[' not in css
    return css


def binary(edges):
    rng = random.Random(521)
    outline = list(boundary())
    result=[]
    for j,(x,y) in enumerate(outline):
        byte,bit = divmod(j,8)
        # Each letter expands to one eight-bit word, in reading order.
        gx = 100+111*(byte%4)+11.6*bit
        gy = 26+22*(byte//4)
        phase = .017*byte + .007*bit
        ax = round((x+gx)*.50+rng.uniform(-172,172))
        ay = max(103,round((y+gy)*.54+rng.uniform(-62,83)))
        ox=x+rng.uniform(-115,115)
        oy=min(537,max(107,y+rng.uniform(-87,87)))
        tx=rng.randint(101, 96 + edges[j % len(edges)])
        ty=161+91*(j%5)+rng.randint(-8,8)
        col = 'mint' if x<394 else 'blue' if x<528 else 'violet'
        result.append(f'<text class="digit {col}" style="--from:{104+19.5*byte:g}px,47px;--grid:{gx:g}px,{gy}px;--arc:{ax}px,{ay}px;--cat:{x:g}px,{y:g}px;--out:{ox:.0f}px,{oy:.0f}px;--to:{tx}px,{ty}px;--late:{phase:.3f}s" y="6.6">{BITS[j]}</text>')
    return ''.join(result)


def scene(rows, edges):
    rng=random.Random(2027)
    backdrop = []
    for j in range(60):
        x,y=rng.randrange(65,855),rng.randrange(113,527)
        if 225 < x < 666: continue
        r=rng.choice([1.3,1.7,2.1,2.3])
        backdrop.append(f'<rect x="{x}" y="{y}" width="{r}" height="{r}" fill="var(--teal)" opacity=".5"/>')
    for i,(x,y,sc) in enumerate([(192,182,.55),(731,245,.8),(658,153,.56),(253,458,.65),(147,416,.42),(711,445,.52),(295,152,.41),(218,264,.57)]):
        backdrop.append(f'<g transform="translate({x} {y}) scale({sc})"><use xlink:href="#glint" class="sparkle {["mint","violet","orange"][i%3]}" style="animation-delay:-{i*.38:.2f}s"/></g>')
    # The smaller bits in the body encode the five short commit IDs.
    hashes = [sha for _, _, sha, _ in rows]
    assert len(hashes) == len(edges) == 5
    lines=[]
    for line in range(30):
        sha=hashes[line%5]
        word=f'{int(sha,16):032b}'
        lines.append(f'<text x="{245-6*((line*7)%32)}" y="{153+12*line}">{word*5}</text>')
    art=(HERE/'stage.svgpart').read_text().replace('[[SKY]]',''.join(backdrop))
    art=art.replace('[[PATH]]',path).replace('[[FIT]]',f'translate({TX:g} {TY:g}) scale({SCALE})').replace('[[CODE]]',''.join(lines))
    assert '[[' not in art
    return '<g id="cameo" aria-hidden="true">'+art+binary(edges)+'</g>'
