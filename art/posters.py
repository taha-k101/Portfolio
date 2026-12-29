"""Run from the project root with Pillow to draw the cinema artwork."""
from PIL import Image, ImageDraw
from random import Random
from math import sin, cos, pi
from pathlib import Path

out = Path('public/posters')
out.mkdir(exist_ok=True)
ink = '#151328'
light = '#fff2bd'
def paint(name, top, bottom, accent):
    rng = Random(name)
    img = Image.new('RGB',(96,72))
    d = ImageDraw.Draw(img)
    def disk(x,y,r,c): d.ellipse((x-r,y-r,x+r,y+r),c)
    def rect(x,y,w,h,c): d.rectangle((x,y,x+w-1,y+h-1),c)
    for y in range(72):
        color=tuple(int(a+(b-a)*y/72) for a,b in zip(bytes.fromhex(top),bytes.fromhex(bottom)))
        rect(0,y,96,1,color)
    for _ in range(52):
        x,y=rng.randrange(96),rng.randrange(48)
        d.point((x,y),light)
    for x,y in [(12,18),(78,10),(84,32)]:
        rect(x,y-2,1,5,light)
        rect(x-1,y,3,1,light)
    disk(48,34,25,accent)
    for x in range(0,96,4):
        y=rng.randrange(44,62)
        rect(x,y,4,72-y,ink)
        for j in range(y+3,70,4):
            if rng.randrange(3)==0: rect(x+1,j,1,2,accent)
    if name=='apipatch':
        # A patch between code brackets
        for sign in (-1,1):
            points=[(48+sign*x,y) for x,y in [(25,24),(35,34),(25,44)]]
            d.line(points,ink,9)
            d.line(points,light,4)
        for y in range(9,60):
            for x in range(23,74):
                u,v=x-y-14,x+y-82
                r=max(abs(u)-18,0)**2+v*v
                if r>225: continue
                c=ink if r>144 else '#dc543e' if v>8 else '#ff9251'
                if r<144 and v<-8: c=light
                if abs(u)<=10 and abs(v)<=10: c=ink
                if abs(u)<=8 and abs(v)<=8: c='#fff3cf'
                if abs(u)<=6 and abs(v)<=6 and min(abs(u),abs(v))<=2: c='#ef4846'
                if abs(u) in (16,17,22,23) and abs(v) in (3,4): c='#913747'
                d.point((x,y),c)
    elif name=='thermal':
        for i in range(11):
            d.line([(x,round(52+i*2-30*sin(x/14+i*.1)**4*(.65+.35*cos(x/8)))) for x in range(96)],ink,4)
            d.line([(x,round(52+i*2-30*sin(x/14+i*.1)**4*(.65+.35*cos(x/8)))) for x in range(96)],light if i<3 else accent)
    elif name=='shield':
        d.polygon([(48,11),(67,19),(64,41),(58,49),(48,57),(38,49),(32,41),(29,19)],ink,light)
        disk(48,30,6,accent);rect(45,32,7,10,accent)
    elif name=='code':
        rect(22,16,52,36,ink);rect(25,19,46,3,light)
        for i in range(6):rect(27+i*4,19,2,3,ink)
        d.line([(31,29),(38,35),(31,41)],accent,3);rect(42,40,14,3,light)
    elif name=='compass':
        disk(48,34,22,ink);disk(48,34,19,light);disk(48,34,17,ink)
        for i in range(12):
            a=i*pi/6;disk(round(48+14*cos(a)),round(34+14*sin(a)),1,accent)
        d.polygon([(59,17),(53,38),(37,51),(43,30)],light)
        d.polygon([(59,17),(53,38),(43,30)],'#ff5452');disk(48,34,2,ink)
    elif name=='resume':
        for x,y in [(39,14),(35,18),(31,22)]:
            rect(x,y,28,36,ink);rect(x+2,y+2,24,32,light)
        disk(45,32,5,ink);rect(38,37,15,4,ink)
        for i in range(3):rect(36,44+i*4,18-i*3,2,ink)
    elif name=='scan':
        d.polygon([(24,26),(62,12),(71,49),(34,56)],ink)
        for i in range(5):d.line([(33+i*2,29+i*5),(56+i*2,21+i*5)],light,2)
        for x,y in [(24,26),(62,12),(71,49),(34,56)]:rect(x-2,y-2,5,5,light)
        rect(16,35,64,2,'#ff544b')
    elif name=='dungeon':
        for x in [15,62]:
            rect(x,19,19,48,ink)
            for i in range(3):rect(x+7*i,14,5,7,ink)
            rect(x+8,27,3,9,accent)
        rect(30,31,36,41,ink);disk(48,46,8,accent);rect(40,46,17,16,accent)
        d.polygon([(40,62),(56,62),(70,72),(26,72)],accent)
    elif name=='eye':
        d.polygon([(14,34),(32,21),(48,19),(64,21),(82,34),(64,47),(48,49),(32,47)],ink)
        disk(48,34,12,light);disk(48,34,9,ink);disk(53,30,3,accent)
    elif name=='sign':
        for x,y in [(33,25),(41,14),(49,10),(57,17)]:
            rect(x,y,7,28,ink);disk(x+3,y,3,ink)
        rect(33,34,31,18,ink);rect(38,51,22,21,ink)
        d.line([(33,48),(23,34)],ink,8)
        for x,y in [(23,34),(36,25),(44,14),(52,10),(60,17)]:
            d.line([(48,46),(x,y)],accent);disk(x,y,2,light)
    elif name=='car':
        d.polygon([(14,40),(26,36),(36,24),(60,24),(70,36),(82,40),(82,52),(14,52)],ink)
        d.polygon([(32,35),(38,27),(58,27),(64,35)],light)
        for x in [28,68]:
            disk(x,52,8,ink);disk(x,52,4,accent);rect(x-8,42,14,3,light)
    else:
        avatar=Image.open('public/taha0.png').resize((42,64),Image.Resampling.NEAREST)
        img.paste(avatar,(27,10),avatar)
    img.save(out/(name+'.png'))

for spec in [
    ('apipatch','16234b','138c98','#52efce'),
    ('thermal','491e49','ff5738','#ffbe47'),('shield','152b48','0ecab2','#57ffdd'),
    ('code','321752','e06ccb','#ff94ee'),('compass','99393e','ffb55a','#ffdd78'),
    ('resume','131953','5277da','#96e4ff'),('scan','173e55','32bc9e','#abff8b'),
    ('dungeon','321a4f','f44c65','#ff664f'),('eye','1a1649','8754d4','#b79aff'),
    ('sign','984379','fa8366','#ffdd6a'),('car','124377','24c3f3','#ffe182'),
    ('world','342352','ff9753','#ffd55b')]:
    paint(*spec)
