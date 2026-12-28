# Spotlight: the things a thousand lights draw in the air, as lines in space. Metres, middle at 0,0,0, y up, seen from +z. Whole centimetres in the file.
# One more thing = one more function here and one more line in THINGS (and one more line of words in index.html). Run it in the folder that holds make and site.
import json,math
src=open('make/names.py').read();exec(src[:src.index('out={}')]) # outlines of the typeface
pi=math.pi
def box(c,s,skip=()):
  x,y,z=c;a,b,d=[v/2 for v in s];q=lambda i,j,k:(x+i*a,y+j*b,z+k*d);L=[[q(-1,j,-1),q(1,j,-1),q(1,j,1),q(-1,j,1),q(-1,j,-1)] for j in(-1,1)];return L+[[q(i,-1,k),q(i,1,k)] for i in(-1,1) for k in(-1,1)]
def ring(c,r,ax='z',n=28,a0=0,a1=2*pi,ry=None,turn=0):
  ry=ry or r;P=[]
  for i in range(n+1):
    a=a0+(a1-a0)*i/n;u,v=r*math.cos(a),ry*math.sin(a);u,v=u*math.cos(turn)-v*math.sin(turn),u*math.sin(turn)+v*math.cos(turn);x,y,z=c;P.append((x+u,y+v,z) if ax=='z' else(x+u,y,z+v) if ax=='y' else(x,y+v,z+u))
  return P
def bar(a,b,w=.3):
  o=(w/2,0,w/2);return[[tuple(p[i]+s*o[i] for i in range(3)) for p in(a,b)] for s in(-1,1)]
def chair():
  L=[];w,d=2.1,2.0
  for sx in(-1,1):
    for sz in(-1,1):L+=bar((sx*w*.90,-.45,sz*d*.90),(sx*w*1.05,-4.3,sz*d*1.08))
    L+=bar((sx*w*.92,-.2,-d*.92),(sx*w*.98,4.3,-d*1.30))
  L+=box((0,-.25,0),(2*w,.42,2*d))
  for y in(1.0,2.05,3.1,4.15):
    z=-d*(.92+.38*(y+.2)/4.5);f=lambda yy:[(x*w*.94/6,yy,z-.42*(1-(x/6)**2)) for x in range(-6,7)];a,b=f(y-.32),f(y+.32);L.append(a+b[::-1]+[a[0]])
  return L
def song():
  L=[];t=.38
  for cx,cy in((-2.55,-3.35),(2.05,-2.55)):
    for z in(-.35,.35):L.append(ring((cx,cy,z),1.36,ry=.93,turn=t))
    for k in(.72,.42):L.append(ring((cx,cy,.35),1.36*k,ry=.93*k,turn=t))
  A=(-1.36,-3.0);B=(3.24,-2.2);h=6.2
  for x,y in(A,B):L+=bar((x,y,0),(x,y+h,0),.42)
  a=(A[0]-.15,A[1]+h);b=(B[0]+.15,B[1]+h)
  for k in(0,.95):
    q=[(a[0],a[1]-k,-.35),(b[0],b[1]-k,-.35),(b[0],b[1]-k,.35),(a[0],a[1]-k,.35)];L.append(q+[q[0]])
  for p in(a,b):
    for z in(-.35,.35):L.append([(p[0],p[1],z),(p[0],p[1]-.95,z)])
  k=1.75;L.append([(a[0],a[1]-k,.35),(b[0],b[1]-k,.35)]);return L
def robot():
  L=[];W=[]
  L+=box((0,2.55,0),(3.3,2.4,2.3))+box((0,-.75,0),(3.7,3.3,2.3))
  for s in(-1,1):
    L+=[ring((s*.78,2.75,1.15),.46),ring((s*.78,2.75,1.15),.20,n=12),ring((s*1.65,2.55,0),.40,'x',18)]
    L+=bar((s*.95,-2.4,0),(s*.95,-3.75,0),.5)
    for y in(-3.75,-4.25):q=[(s*.95-.6,y,-.7),(s*.95+.6,y,-.7),(s*.95+.6,y,1.1),(s*.95-.6,y,1.1)];L.append(q+[q[0]])
  L+=[[(-.7,1.85,1.15),(.7,1.85,1.15)],[(0,3.75,0),(0,4.55,0)],ring((0,4.8,0),.25,n=14),ring((0,-.35,1.15),.62),ring((0,-.35,1.15),.30,n=14)]
  L+=[[(-.4,1.35,0),(-.4,.9,0)],[(.4,1.35,0),(.4,.9,0)]]
  L+=bar((-1.85,.55,0),(-2.75,-.75,.2),.42)+bar((-2.75,-.75,.2),(-2.65,-2.05,.5),.42)+[ring((-2.63,-2.5,.55),.44)]
  W+=bar((1.85,.55,0),(3.1,1.25,.2),.42)+bar((3.1,1.25,.2),(3.35,2.75,.3),.42)+[ring((3.42,3.22,.3),.46)]
  return L,W,(1.85,.55,0)
def dress():
  L=[];R=[(3.0,1.16,0),(1.0,.80,0),(-.1,1.36,.02),(-1.6,2.12,.07),(-3.05,2.85,.15),(-4.35,3.45,.26)]
  f=lambda i,a:(lambda y,r,w:((r+w*math.sin(9*a))*math.cos(a),y+(-.28*math.cos(a)**2+.10 if i==0 else w*.5*math.sin(9*a+1)),.80*(r+w*math.sin(9*a))*math.sin(a)))(*R[i])
  for i in range(len(R)):L.append([f(i,2*pi*k/72) for k in range(73)])
  for k in range(9):
    a=2*pi*(k+.25)/9;q=f(0,a);m=f(1,a);bust=(q[0]*.99,2.15,q[2]*.99);L.append([q,bust,m]+[f(i,a) for i in range(2,len(R))])
  for s in(-1,1):L.append([(s*(.66+.05*math.sin(pi*t/8)),2.98+1.05*math.sin(pi*t/8)**.7,.70*math.cos(pi*t/8)) for t in range(9)])
  return L
def book():
  L=[];w,h=3.7,5.3;T=math.radians(52);c,s=math.cos(T),math.sin(T);P=lambda x,y,z:(x,y*s+z*c-.2,-y*c+z*s);cu=lambda x,k:(.95-.16*k)*math.sin(pi*min(1,abs(x)/w*.86+.06))**.8-.13*k
  L.append([P(*p) for p in((-w-.25,-h/2-.2,-.75),(w+.25,-h/2-.2,-.75),(w+.25,h/2+.2,-.75),(-w-.25,h/2+.2,-.75),(-w-.25,-h/2-.2,-.75))])
  L.append([P(0,-h/2,cu(0,0)-.1),P(0,h/2,cu(0,0)-.1)])
  for sx in(-1,1):
    for k in range(3):
      e=w-.05*k;row=lambda y:[P(sx*e*i/12,y,cu(e*i/12,k)) for i in range(13)];lo,hi=row(-h/2),row(h/2);L.append(lo);L.append([lo[-1],hi[-1]])
      if k==0:L.append(hi)
    for j,l in enumerate((.9,.66,.82,.50,0,.88,.72,.60)):
      if l:y=h/2-.75-j*.52;L.append([P(sx*(.55 if sx>0 else w-.5)+(sx if sx>0 else 1)*(w-1.05)*l*i/8,y,cu(abs(sx*(.55 if sx>0 else w-.5)+(sx if sx>0 else 1)*(w-1.05)*l*i/8),0)+.02) for i in range(9)])
  return L
def plane():
  N=(0,.1,4.0);K=(0,-1.35,-2.9);L=[]
  for s in(-1,1):
    t,f=(s*3.0,.85,-3.1),(s*.30,.40,-3.1);L+=[[N,t,f,N],[f,K]]
    for k in range(1,4):q=k/4;L.append([N,tuple(f[i]+(t[i]-f[i])*q for i in range(3))])
  L.append([N,K]);return L
def cm(L):return[[round(v*100) for p in l for v in p] for l in L]
THINGS=[('chair',chair),('song',song),('robot',robot),('dress',dress),('book',book),('plane',plane)]
out={}
for n,f in THINGS:
  r=f();L,W,c=r if isinstance(r,tuple) else(r,[],None);ln=sum(math.dist(l[i],l[i+1]) for l in L+W for i in range(len(l)-1));out[n]={'l':cm(L),**({'w':cm(W),'c':[round(v*100) for v in c]} if W else {})};ys=[p[1] for l in L+W for p in l];print('%-6s %6.1f m of line, from %.1f to %.1f'%(n,ln,min(ys),max(ys)))
d=word('SPOTLIGHT',112,.10,100);H=2.75;k=H/1000;w=d['w'];L=[]
for o,h in d['g']:
  for c in o+h:q=[((c[i]-w/2)*k,(c[i+1]-500)*k,0) for i in range(0,len(c),2)];L.append(q+[q[0]])
print('word   %6.1f m of line, %.1f wide'%(sum(math.dist(l[i],l[i+1]) for l in L for i in range(len(l)-1)),w*k));out['word']={'l':cm(L)}
json.dump(out,open('site/data/spot.json','w'),separators=(',',':'));import os;print(os.path.getsize('site/data/spot.json'),'bytes')
