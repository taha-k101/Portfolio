"""Rebuild original pixel scenery from repository root with Pillow."""
from PIL import Image,ImageDraw
from random import seed,randint as R,choice as C
from math import sin
seed(17)
im=Image.new('RGB',(480,280))
d=ImageDraw.Draw(im)
def box(x,y,w,h,c,b=None):d.rectangle((x,y,x+w-1,y+h-1),c,b)
def oval(x,y,w,h,c):d.ellipse((x-w,y-h,x+w,y+h),c)
def line(a,b,c,w=1):d.line([a,b],c,w)
ink='#382d46';cream='#fff3ca'
for y in range(120):box(0,y,480,1,(105+y,193+y//2,249-y//6))
for x,y in [(12,32),(88,60),(390,49),(466,20),(186,75),(328,70)]:
 for t,c in [(4,'#b6e2f5'),(0,'#fff9e5')]:
  for j in range(-30,31,6):oval(x+j,y+t,12,int(4+12*(1-abs(j)/30)**2),c)
 box(x-45,y+5,91,2,'#fffaec')
for x,y in [(91,22),(100,19),(106,26),(366,32),(373,29)]:
 d.line([(x-3,y),(x-1,y+1),(x,y+2),(x+2,y),(x+4,y-1)],'#426187')
for x,y in [(0,44),(47,57),(138,70),(218,85),(320,68),(432,46),(478,63)]:
 for j in range(72):
  w=int(j*1.1+R(0,2))
  box(x-w,y+j,w*2+1,1,'#87acc9')
  box(x-w,y+j,w+int(sin(j/5)*j*.3)+1,1,'#a0c5db')
  if j<13:box(x-w,y+j,w*2+1,1,'#eef6ec')
  elif j<22:box(x-w,y+j,R(1,7),1,'#eef6ec')
for n,c in enumerate(['#649fab','#488984','#36746b']):
 for x in range(480):
  y=int(95+9*n+sin(x*.04+n*3)*7+sin(x*.077)*4)
  box(x,y-R(1,6),1,63,c)
box(0,126,480,154,'#9bca60')
for _ in range(2400):
 x,y=R(0,480),R(128,280)
 box(x,y,R(1,6),1,C(['#bcda66','#88bc57','#aeda5b']))
 if R(1,5)==2:
  box(x,y,1,2,'#579849');box(x,y-1,2,1,C(['white','#ffe569','#ff9170','#80b653']))
def tree(x,y,s):
 oval(x+2,y,s,4,'#649448')
 box(x-3,y-18,6,19,ink);box(x-2,y-17,3,16,'#926044')
 for j in range(3):
  w=s-3*j;v=y-9-j*int(s*.62)
  for i,c in enumerate(['#204d50','#246955','#469854','#81bc50','#b6db60']):
   for u in range(-w+i,w-i+1):
    h=int((w-abs(u))*1.45)+R(1,3)
    if h>i*2:box(x+u,v-h,1,h-i*2,c)
for y in (128,140,151):
 for x in range(-5,510,17):tree(x,y+R(-4,4),R(9,17))
for x in (23,101,187,288,380,462):tree(x,177,16)
for x in (0,478,14,465):tree(x,206,22)
def road(points):
 for w,c in [(15,'#be9c56'),(13,'#ffe19b'),(10,'#f4c67e')]:
  d.line(points,c,w,joint='curve')
road([(0,211),(112,211),(155,203),(325,203),(370,211),(480,211)])
stops=[(57,190),(141,169),(240,180),(339,169),(423,190)]
for x,y in stops:
 road([(x,y),(x,191),(x+(-10 if x<240 else 10 if x>240 else 0),211)])
road([(240,201),(240,280)])
for _ in range(480):
 x,y=R(0,479),R(190,240)
 if im.getpixel((x,y))==(244,198,126):box(x,y,R(1,3),1,'#dfb474')
def window(x,y):
 box(x-6,y-7,13,15,ink);box(x-5,y-6,11,12,'#8d5551')
 box(x-4,y-5,9,10,'#ffcb66');box(x-4,y-5,9,4,'#fff5a8')
 box(x,y-5,1,11,ink);box(x-5,y,11,1,ink);box(x-7,y+7,15,2,'#853d39')
def home(x,y,palette):
 a,b,c=palette
 oval(x,y,36,5,'#628848')
 box(x-27,y-31,55,33,'#d69261',ink)
 box(x-25,y-28,50,25,cream)
 for j in range(5):box(x-25,y-25+j*5,50,1,'#efc692')
 for i in [-25,-10,9,24]:box(x+i,y-27,2,27,'#855045')
 box(x+14,y-54,8,19,'#ad5a49',ink);box(x+12,y-55,12,4,'#c97b56',ink)
 for i in range(26):
  w=17+int(i*.65)
  box(x-w,y-51+i,w*2+1,1,ink)
  if 0<i<24:
   box(x-w+2,y-51+i,w*2-3,1,[a,b,b,b,c,c][i%6])
   for k in range(-w+3,w-2):
    if (k+3*(i//6))%7==0:box(x+k,y-51+i,1,1,c)
 for i in [-17,17]:window(x+i,y-14)
 box(x-7,y-19,15,20,'#784552',ink);box(x-5,y-17,11,16,'#ad6445')
 box(x-4,y-16,9,6,'#ffcf6d',ink);box(x+3,y-7,2,2,cream)
 box(x-10,y,21,3,'#d59767',ink)
 oval(x,y-35,10,10,ink);oval(x,y-35,8,8,cream)
 d.polygon([(x-6,y-39),(x+6,y-39),(x+5,y-33),(x,y-28),(x-5,y-33)],b,ink)
 for i in [-27,27]:
  oval(x+i,y-3,8,5,'#35704a');oval(x+i,y-6,7,4,'#6ba73c')
  for j in range(7):box(x+i+R(-5,5),y-R(2,8),2,2,C([cream,'#ff9561']))
home(141,169,('#76ddd0','#248e93','#314a75'))
# Thermal laboratory
oval(57,190,35,5,'#628848')
for x in (33,73):
 box(x,134,9,17,'#bcc9db',ink)
 for y in (136,141):box(x+1,y,7,2,'#eb5442')
box(26,146,63,45,'#bfcbe1',ink)
box(23,143,69,6,'#f16345',ink)
box(28,150,59,20,'#edf4fa',ink)
for x in (39,75):
 oval(x,160,9,9,ink);oval(x,160,8,8,'#427594')
for y in range(153,168,4):box(51,y,13,2,ink);box(52,y,3,1,'#7effdd')
box(49,172,17,19,ink)
for x in (51,58):box(x,174,6,15,'#397294');box(x,174,6,4,'#7de3e8')
for x in (31,70):
 box(x,173,14,11,'#20577a',ink)
 for j in range(3):box(x+2+j*4,175,2,7,'#6ddfe1')
box(47,190,21,3,cream,ink)
# Museum portico
gold='#e5993f'
oval(339,169,36,5,'#618348')
box(311,136,57,32,'#814456',ink)
box(330,145,19,22,gold,ink)
box(333,147,13,19,ink)
for x in (312,323,349,360):
 box(x,138,7,28,cream,ink);box(x+4,139,2,26,'#ddab70')
 for y in (138,162):box(x-1,y,9,4,gold,ink)
for j in range(3):box(310-j*2,165+2*j,59+j*4,3,cream,ink)
d.polygon([(303,138),(339,112),(375,138)],cream,ink)
d.polygon([(311,136),(339,116),(367,136)],'#a3424f')
for x in (332,346):oval(x,126,3,3,cream);oval(x,126,2,2,'#a3424f')
box(334,122,11,7,'#ffce56');oval(339,128,4,3,'#ffce56')
box(338,129,3,5,gold);box(334,134,11,2,cream)
# Aquatics centre: a raised oval basin with diagonal lane ropes.
oval(424,188,38,6,'#598744')
for x in (395,449):
 box(x,136,2,28,ink)
 d.polygon([(x+1,135),(x+11,138),(x+1,142)],'#fa6254',ink)
for y,c in [(172,ink),(171,'#996352'),(168,'#da9160'),(166,ink)]:
 oval(423,y,38,19,c)
oval(423,166,37,18,cream)
oval(423,166,34,16,ink)
oval(423,166,33,15,'#2278af')
oval(423,168,32,13,'#30b3da')
oval(423,170,30,11,'#50dce0')
for x,y in [(395,166),(402,171),(412,160),(428,177),(443,165),(434,159),(409,175),(446,170)]:
 box(x,y,5,1,'#baffff')
 box(x+4,y-2,3,1,cream)
for x,y in [(392,164),(398,174),(416,180)]:
 for i in range(57):
  u,v=x+i,y-i//3
  if ((u-423)/33)**2+((v-166)/15)**2 < 1:
   box(u,v,1,2,'#22649e')
   box(u,v,1,1,cream if i%8<4 else '#fa5345')
# Wave emblem and steel ladder
box(408,132,31,19,'#d36346',ink)
box(411,135,25,13,'#30578a',ink)
for x in range(413,434,7):d.line([(x,142),(x+3,139),(x+6,142),(x+7,142)],cream,2)
for x in (418,426):
 box(x,180,3,11,ink)
 box(x+1,181,1,9,cream)
for y in (183,187):box(421,y,5,1,cream)
# Art deco movie house
oval(240,180,43,6,'#63944a')
for w,h in [(38,44),(31,51),(21,56)]:
 box(240-w,181-h,w*2+1,h,'#b53949',ink)
 for i in [1,-1]:box(239+i*(w-3),184-h,2,h-5,'#ffb755')
box(218,154,45,27,ink)
for x in range(221,260,10):
 box(x,156,9,24,'#ce6748');box(x+1,157,7,15,'#5c435a');box(x+2,157,3,14,'#9c6872');box(x+6,171,1,4,cream)
box(197,132,87,23,'#f66841',ink);box(201,136,79,15,cream,ink)
for x in range(200,283,4):
 for y in [134,152]:box(x,y,2,2,'#fff5a2')
from PIL import ImageFont
d.text((240,143),'CINEMA',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',14),fill=ink,anchor='mm')
for x in [209,270]:box(x-5,158,11,15,'#ffbe64',ink);box(x-3,160,7,9,'#417497')
for x in [92,176,304,387]:
 box(x,169,2,27,ink);box(x-3,167,8,10,'#ffe27b',ink);box(x-4,166,10,2,ink);box(x-2,164,6,2,ink)
for x in range(480):
 y=int(238+sin(x*.043)*5)
 for offset,c in [(0,'#52773f'),(2,'#af784b'),(6,'#9ef0de'),(8,'#42bbd4'),(16,'#309ac4')]:box(x,y+offset,1,60,c)
for _ in range(300):box(R(0,480),R(252,280),R(2,8),1,C(['#55cddd','#97e3ea','#2789bc']))
for y in range(230,285,5):box(220,y,41,6,C(['#be7953','#e89963']),ink);box(221,y+1,39,1,'#ffd594')
for x in (220,257):
 box(x,225,4,55,'#915135',ink)
 for y in range(225,281,16):box(x-1,y,6,8,'#ad6945',ink);box(x,y+1,4,2,cream)
for x in [0,22,57,102,142,178,307,346,394,429,464,480]:tree(x,R(240,259),R(13,21))
im.save('public/world.png')
palette=dict(k='#211d32',h='#382736',l='#634147',s='#e89b62',f='#ffc082',a='#ac5b43',b='#2e4074',n='#1c274b',w='#fff5dd',p='#434159')
head=[
'......kkkkk.kkk......',
'....kkhlllhkhllkk....',
'...khhlhhhhhkhhhhkk..',
'..khllhhhhhkhkhhlhhk.',
'.khhhhhhkhkshkkhhhkk.',
'.khhhkkhhkffshhkhhhk.',
'khhhkhhksffffshhkhhhk',
'kkhkkksffffffffskkhhk',
'.khkkkkkkfffkkkkkkhk.',
'.kkkwffsfkkkfwsffkkk.',
'.kskffkkfkfkffkkfkak.',
'.kskffkkfkfkffkkfksk.',
'..kakfffkfffkfffkak..',
'...kskkkfffsfkkksk...',
'....ksffkfffkffsk....',
'.....kasfkkkfsak.....',
'......kkkasskkk......',
'.....kkwwkkwwknk.....',
'....kbbkwbbwkbbnk....',
'....kbbbkbbkbbbnk....',
'....kbnnbbbbbbnbk....',
'....kbnnbbbbbbnbk....',
'....kwwnbbbbbnwwk....',
'....kfsnnnnnnnsfk....',
'....kakkwwwwwkkak....',
'.....kkpppkpppkk.....']
for frame in range(3):
 sprite=Image.new('RGBA',(21,32))
 for y,row in enumerate(head+['......kpppkpppk......']*3+['.....kwwwkkwwwk......','.....kkkkkkkkkk......']):
  for x,v in enumerate(row):
   if v!='.':
    step=(frame==1 and x<10 or frame==2 and x>=10) and y>=28
    sprite.putpixel((x,y-int(step)),tuple(bytes.fromhex(palette[v][1:])))
 sprite.save(f'public/taha{frame}.png')

# Night palette for the same world coordinates, keeping the lit windows.
from random import Random
stars=Random(42)
for y in range(280):
 for x in range(480):
  r,g,b=im.getpixel((x,y))
  if y<110 and (r,g,b)==(105+y,193+y//2,249-y//6):
   color=(27+y,25+y//2,77+y)
  elif y<100 and r>235 and g>230:
   color=(98,88,158)
  elif 201<=x<=279 and 136<=y<=150:
   color=(255,229,157) if r>200 else (45,28,51)
  elif 130<y<190 and r>245 and g>180 and b<175 and (r,g,b)!=(255,225,155):
   color=(255,204,116)
  else:
   color=(int(r*.44+20),int(g*.41+9),int(b*.55+49))
  im.putpixel((x,y),color)
for _ in range(125):
 x,y=stars.randrange(480),stars.randrange(1,62)
 box(x,y,1,1,cream)
 if stars.random()<.1:
  box(x-1,y,3,1,cream);box(x,y-2,1,5,cream)
oval(395,22,11,11,cream)
for y in range(9,30):
 for x in range(390,412):
  if (x-400)**2+(y-18)**2<107:
   im.putpixel((x,y),(27+y,25+y//2,77+y))
for x in [92,176,304,387]:
 for dy in range(-15,16):
  for dx in range(-15,16):
   a=max(0,1-(dx*dx+dy*dy)**.5/16)**2*.9
   pt=(x+dx,172+dy)
   im.putpixel(pt,tuple(int(u*(1-a)+v*a) for u,v in zip(im.getpixel(pt),(255,185,75))))
im.save('public/night.png')
