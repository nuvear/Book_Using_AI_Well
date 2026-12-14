import math as m,random
from PIL import Image,ImageDraw,ImageFilter,ImageChops
random.seed(8)
S=4; im=Image.new('RGB',(760*S,590*S));d=ImageDraw.Draw(im)
def line(ps,c,w=.6):
 d.line([(int(x*S),int(y*S)) for x,y in ps],c,round(w*S),joint='curve')
def dot(x,y,r,c):d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),c)
def point(t,u):
 r=187+42*m.sin(3*t+.9)+67*m.cos(u+2*t)+13*m.sin(4*t+u)
 x=r*m.cos(t);y=r*m.sin(t)
 z=95*m.sin(2*t-.8)+75*m.sin(u+2*t)
 return 393+.99*x+.12*y,296+.69*y-.34*x+.69*z
for x in range(14,760,22):
 for y in range(8,590,22):dot(x,y,.75,(18,38,62))
stars=[(random.uniform(45,730),random.uniform(25,565)) for i in range(118)]
for x,y in stars:
 for a,b in stars:
  if 0<a-x and (a-x)**2+(b-y)**2<10000:line([(x,y),(a,b)],(13,34,57),.3)
 dot(x,y,random.uniform(.5,1.9),(35,70,105))
for i in range(140):
 u=i*m.tau/140
 for j in range(120):
  t=j*m.tau/120;v=(.53+.47*m.sin(2*t+u+.5))**2
  c=tuple(int(a+(b-a)*v) for a,b in zip((8,38,95),(100,202,247)))
  if i in [2,3,4,5,6,7]:c=(225,137,53)
  line([point(t+q*m.tau/720,u) for q in range(7)],c,.55)
for i in range(62):
 t=random.random()*m.tau;u=random.random()*m.tau;x,y=point(t,u)
 dot(x,y,random.choice([1,1.5,2,3]),random.choice([(195,235,255),(239,159,70),(73,177,251)]))
im=ImageChops.add(im,im.filter(ImageFilter.GaussianBlur(5*S)),1.14)
im.resize((1520,1180),Image.Resampling.LANCZOS).save('cover.webp',quality=94)
im.thumbnail((520,410));im.save('/tmp/k.png')
