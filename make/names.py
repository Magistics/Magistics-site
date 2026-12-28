# The partner names in steel, and the open place: outlines of Anek Latin, flattened, whole numbers (1000 = height of a capital).
# Every name is set at the same height. A long one uses a narrower width of the same typeface, so it still fits the stone. A new partner = one line in NAMES.
import json,sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.recordingPen import DecomposingRecordingPen
FULL=7060 # the widest a name may be: 9.46 metres at 1.34 metres high
NAMES=[('devfolio','DEVFOLIO'),('codecrafters','CODECRAFTERS'),('mercy','MERCY FOR'),('animals','ANIMALS'),('osen','OSEN'),('hacknest','HACKNEST'),('unstop','UNSTOP'),('yours','YOUR NAME')]
def quad(a,b,c,n):return[((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in[(i+1)/n for i in range(n)]]
def cubic(a,b,c,d,n):return[((1-t)**3*a[0]+3*t*(1-t)**2*b[0]+3*t*t*(1-t)*c[0]+t**3*d[0],(1-t)**3*a[1]+3*t*(1-t)**2*b[1]+3*t*t*(1-t)*c[1]+t**3*d[1]) for t in[(i+1)/n for i in range(n)]]
def area(c):return sum(c[i][0]*c[(i+1)%len(c)][1]-c[(i+1)%len(c)][0]*c[i][1] for i in range(len(c)))/2
def word(w,wdth,track=.045,wght=400):
  f=instancer.instantiateVariableFont(TTFont('site/fonts/anek.woff2'),{'wght':wght,'wdth':wdth});gs=f.getGlyphSet();cm=f.getBestCmap();cap=f['OS/2'].sCapHeight;k=1000/cap;x=0;L=[]
  for ch in w:
    p=DecomposingRecordingPen(gs);g=gs[cm[ord(ch)]];g.draw(p);C=[];cur=None
    for op,a in p.value:
      if op=='moveTo':cur=[a[0]]
      elif op=='lineTo':cur.append(a[0])
      elif op=='qCurveTo':
        pts=list(a);on=pts.pop();s=cur[-1]
        for i,q in enumerate(pts):e=on if i==len(pts)-1 else((q[0]+pts[i+1][0])/2,(q[1]+pts[i+1][1])/2);cur+=quad(s,q,e,6);s=e
      elif op=='curveTo':cur+=cubic(cur[-1],*a,10)
      elif op in('closePath','endPath'):C.append(cur)
    G=[]
    for c in C:
      q=[(round((px+x)*k),round(py*k)) for px,py in c];r=[q[0]]
      for p1 in q[1:]:
        if p1!=r[-1]:r.append(p1)
      if r[0]==r[-1]:r.pop()
      G.append([p1 for i,p1 in enumerate(r) if abs((p1[0]-r[i-1][0])*(r[(i+1)%len(r)][1]-p1[1])-(p1[1]-r[i-1][1])*(r[(i+1)%len(r)][0]-p1[0]))>2])
    if G:
      big=max(range(len(G)),key=lambda i:abs(area(G[i])));sg=1 if area(G[big])>0 else -1
      L.append([[c if area(c)>0 else c[::-1] for c in G if area(c)*sg>0],[c if area(c)<0 else c[::-1] for c in G if area(c)*sg<0]])
    x+=g.width+track*cap
  xs=[p1[0] for o,h in L for c in o for p1 in c];x0,x1=min(xs),max(xs);return{'w':x1-x0,'g':[[[[v for p1 in c for v in(p1[0]-x0,p1[1])] for c in part] for part in g1] for g1 in L]}
out={}
for id,w in NAMES:
  wd=118;d=word(w,wd)
  while d['w']>FULL and wd>78:wd-=2;d=word(w,wd)
  out[id]=d;print('%-13s width %d, %5d wide = %.2f m, %d points'%(w,wd,d['w'],d['w']*.00134,sum(len(c)//2 for g in d['g'] for part in g for c in part)))
json.dump(out,open('site/data/names.json','w'),separators=(',',':'))
