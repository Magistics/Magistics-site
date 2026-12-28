# The words in steel: outlines of Anek Latin, flattened, as whole numbers (1000 = height of a capital)
import json,math,sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.recordingPen import DecomposingRecordingPen
f=TTFont('site/fonts/anek.woff2');print({a.axisTag:(a.minValue,a.defaultValue,a.maxValue) for a in f['fvar'].axes})
f=instancer.instantiateVariableFont(f,{'wght':400,'wdth':125});gs=f.getGlyphSet();cm=f.getBestCmap();cap=f['OS/2'].sCapHeight;print('cap',cap)
def quad(a,b,c,n):return[((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in[(i+1)/n for i in range(n)]]
def cubic(a,b,c,d,n):return[((1-t)**3*a[0]+3*t*(1-t)**2*b[0]+3*t*t*(1-t)*c[0]+t**3*d[0],(1-t)**3*a[1]+3*t*(1-t)**2*b[1]+3*t*t*(1-t)*c[1]+t**3*d[1]) for t in[(i+1)/n for i in range(n)]]
def glyph(ch):
  p=DecomposingRecordingPen(gs);gs[cm[ord(ch)]].draw(p);C=[];cur=None
  for op,a in p.value:
    if op=='moveTo':cur=[a[0]]
    elif op=='lineTo':cur.append(a[0])
    elif op=='qCurveTo':
      pts=list(a);on=pts.pop();s=cur[-1]
      for i,q in enumerate(pts):
        e=on if i==len(pts)-1 else((q[0]+pts[i+1][0])/2,(q[1]+pts[i+1][1])/2);cur+=quad(s,q,e,5);s=e
    elif op=='curveTo':cur+=cubic(cur[-1],*a,9)
    elif op in('closePath','endPath'):C.append(cur)
  return C,gs[cm[ord(ch)]].width
def area(c):return sum(c[i][0]*c[(i+1)%len(c)][1]-c[(i+1)%len(c)][0]*c[i][1] for i in range(len(c)))/2
out={}
for w,track in(('EVENTS',.02),('COMMUNITY',.05),('PARTNERS',.05),('ABOUT',.04)):
  x=0;L=[]
  for ch in w:
    C,adv=glyph(ch);G=[]
    for c in C:
      k=1000/cap;q=[(round((px+x)*k),round(py*k)) for px,py in c];r=[q[0]]
      for p in q[1:]:
        if p!=r[-1]:r.append(p)
      if r[0]==r[-1]:r.pop()
      # drop points that lie on a straight line
      s=[p for i,p in enumerate(r) if abs((p[0]-r[i-1][0])*(r[(i+1)%len(r)][1]-p[1])-(p[1]-r[i-1][1])*(r[(i+1)%len(r)][0]-p[0]))>2];G.append(s)
    big=max(range(len(G)),key=lambda i:abs(area(G[i])));sg=1 if area(G[big])>0 else -1
    outer=[c if area(c)>0 else c[::-1] for c in G if area(c)*sg>0];holes=[c if area(c)<0 else c[::-1] for c in G if area(c)*sg<0]
    L.append([outer,holes]);x+=adv+track*cap
  xs=[p[0] for o,h in L for c in o for p in c];x0,x1=min(xs),max(xs)
  L=[[[[v for p in c for v in(p[0]-x0,p[1])] for c in part] for part in g] for g in L];out[w.lower()]={'w':x1-x0,'g':L};print(w,x1-x0,sum(len(c)//2 for g in L for part in g for c in part))
json.dump(out,open('site/data/letters.json','w'),separators=(',',':'))
