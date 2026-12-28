# The lettering of the logo, drawn again by hand as lines and curves, then moved onto the outline of the original file. Writes wm.svg and prints how far off it is
# a node: x, y, how the line runs through it (h flat, v upright, t as the straight line next to it, s free, k a corner), and what comes after it (L or C)
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from skimage import measure
a=np.asarray(Image.open('/mnt/user-data/uploads/1000331471.jpg').convert('L')).astype(float);X0,Y0=205,680;a=a[Y0:790,X0:875]
ink=nd.gaussian_filter(np.minimum(nd.minimum_filter(a,9),90),2.);cov=np.clip((255-a)/(255-ink),0,1);O=[c[:,::-1]-3+.5+[X0,Y0] for c in measure.find_contours(np.pad(cov,3),.5) if len(c)>30]
stem=lambda l,r,t,s,b:[(r,t,'k','L'),(r,b-9,'v','C'),((l+r)/2,b,'h','C'),(l,b-9,'v','L'),(l,s,'k','L')]
D={'M1':[(215,747,'v','C'),(224,738,'h','C'),(233,747,'v','L'),(233,769,'v','C'),(224,778,'h','C'),(215,769,'v','L')],
'M2':[(215,690.3,'k','L'),(266.8,745.6,'t','C'),(268.8,751.5,'v','C'),(260,760.5,'h','C'),(253.2,757,'t','L'),(215,714.5,'k','L')],
'M3':[(304.7,690.3,'k','L'),(304.7,769,'v','C'),(295.7,778,'h','C'),(286.7,769,'v','L'),(286.7,737.2,'k','L'),(261.5,737.2,'k','L')],
'A1':[(360.3,688.8,'k','L'),(369.5,706.5,'k','L'),(339.5,771,'t','C'),(330.5,778,'h','C'),(321.5,769,'v','C'),(322.8,764.5,'t','L')],
'A2':[(362.5,744.2,'k','C'),(399,769,'v','C'),(390.5,778,'h','C'),(383,773,'s','C'),(365,760,'h','L'),(355,760,'k','L')],
'G1':[(489,760.8,'k','C'),(453,778,'h','C'),(407.5,734,'v','C'),(453,690.5,'h','C'),(474,695.5,'s','C'),(479,702.3,'v','C'),(470.8,710.7,'h','C'),(465,709.5,'s','C'),(453,707.5,'h','C'),(426,734,'v','C'),(453,761,'h','C'),(471.3,754.5,'k','L'),(471.3,745,'k','L')],
'G2':[(449.5,727,'k','L'),(480.7,727,'h','C'),(489,735,'v','C'),(480.7,743,'h','L'),(466.3,743,'k','L')],
'i1':[(506.3,693.3,'k','L'),(524.8,693.3,'k','L'),(524.8,700.3,'v','C'),(515.5,709.3,'h','C'),(506.3,700.3,'v','L')],'i2':stem(506.3,524.8,711,728,778),
'S':[(588.8,694.3,'k','C'),(572,691,'h','C'),(542.2,714.5,'v','C'),(563,739.5,'s','C'),(584,753.3,'v','C'),(574.5,762.3,'s','C'),(569.3,769.5,'v','C'),(577.5,778,'h','C'),(583,777,'s','C'),(602.5,753.5,'v','C'),(583,729.5,'s','C'),(560.7,715,'v','C'),(572,709,'h','C'),(581.5,709.5,'k','L')],
'T1':[(614.5,693.2,'h','L'),(661.5,693.2,'h','C'),(670,701.6,'v','C'),(661.5,710,'h','L'),(614.5,710,'h','C'),(606,701.6,'v','C')],'T2':stem(629,647.8,711.8,728,778),
'C':[(794.5,769,'k','C'),(768,778,'h','C'),(722.8,734,'v','C'),(768,690.3,'h','C'),(786,694,'s','C'),(791,701.5,'v','C'),(782.5,709.6,'h','C'),(777,708.5,'s','C'),(768,707,'h','C'),(741.2,734,'v','C'),(768,761,'h','C'),(794.5,749.5,'k','L')]}
def build(nodes,x):
    n=len(nodes);i=0;P=[];H=[]
    for k,(X,Y,t,c) in enumerate(nodes):
        P.append(np.array([x[i],x[i+1]]));i+=2;pr=nodes[k-1][3];h={}
        if t=='s':h['a']=x[i];i+=1
        if t=='k' and pr=='C':h['ai']=x[i];i+=1
        if t=='k' and c=='C':h['ao']=x[i];i+=1
        if pr=='C':h['li']=x[i];i+=1
        if c=='C':h['lo']=x[i];i+=1
        H.append(h)
    U=lambda a:np.array([np.cos(a),np.sin(a)]);seg=[]
    for k in range(n):
        q=(k+1)%n
        if nodes[k][3]=='L':seg.append((P[k],P[q]));continue
        def dirn(m,out):
            t=nodes[m][2];g=P[q]-P[k]
            if t=='h':d=np.array([1.,0]);
            elif t=='v':d=np.array([0,1.])
            elif t=='s':return U(H[m]['a'])
            elif t=='k':return U(H[m]['ao' if out else 'ai'])
            else:
                d=P[m]-P[m-1] if nodes[m-1][3]=='L' else P[(m+1)%n]-P[m];return d/np.hypot(*d)
            z=nodes[m];w=nodes[(m+1)%n];p=nodes[m-1];v=np.array([w[0]-p[0],w[1]-p[1]]);return d*(1 if d@v>=0 else -1)
        seg.append((P[k],P[k]+dirn(k,1)*H[k]['lo'],P[q]-dirn(q,0)*H[q]['li'],P[q]))
    return seg
def start(nodes):
    x=[];n=len(nodes)
    for k,(X,Y,t,c) in enumerate(nodes):
        p=nodes[k-1];w=nodes[(k+1)%n];x+=[X,Y];A=lambda u,v:np.arctan2(v[1]-u[1],v[0]-u[0]);L=lambda u,v:np.hypot(v[0]-u[0],v[1]-u[1])*.39
        if t=='s':x+=[A(p,w)]
        if t=='k' and p[3]=='C':x+=[A(p,nodes[k])]
        if t=='k' and c=='C':x+=[A(nodes[k],w)]
        if p[3]=='C':x+=[L(p,nodes[k])]
        if c=='C':x+=[L(nodes[k],w)]
    return np.array(x)
def smooth(seg): # no curve may leave its ends too short or too long: that is what makes a bump
    r=[]
    for g in seg:
        if len(g)==4:
            L=np.hypot(*(g[3]-g[0]));d0=g[1]-g[0];d1=g[2]-g[3];A=np.arccos(np.clip(-(d0@d1)/max(np.hypot(*d0)*np.hypot(*d1),1e-9),-1,1));k=(4/3*np.tan(max(A,.02)/4))/(2*np.sin(max(A,.02)/2))*L;r+=[(np.hypot(*d0)-k)/L,(np.hypot(*d1)-k)/L]
    return np.array(r)
def pts(seg,n=60):
    t=np.linspace(0,1,n,endpoint=False)[:,None];r=[]
    for s in seg:r.append(s[0]*(1-t)+s[1]*t if len(s)==2 else(1-t)**3*s[0]+3*t*(1-t)**2*s[1]+3*t*t*(1-t)*s[2]+t**3*s[3])
    return np.vstack(r)
def dist(Q,seg):
    p=pts(seg);T=cKDTree(p);_,i=T.query(Q);n=len(p);b=1e9
    for u,v in((i-1,i),(i,(i+1)%n)):
        A=p[u];B=p[v];d=B-A;t=np.clip(((Q-A)*d).sum(1)/np.maximum((d*d).sum(1),1e-12),0,1)[:,None];e=np.hypot(*(Q-A-d*t).T);b=np.minimum(b,e)
    return b
F={}
for name,N in D.items():
    c0=pts(build(N,start(N)));m=c0.mean(0);Q=min(O,key=lambda c:np.abs(c.min(0)-c0.min(0)).sum()+np.abs(c.max(0)-c0.max(0)).sum())
    K=[np.array(z[:2]) for z in N if z[2]=='k'];far=np.ones(len(Q),bool) # corners are blunt in a picture made of pixels: leave them out
    for k in K:far&=np.hypot(*(Q-k).T)>2.2
    x=start(N);x0=x.copy();f=lambda x:(lambda g:np.r_[dist(Q[far],g),smooth(g)*1.1,(x-x0)*.02])(build(N,x))
    r=least_squares(f,x,method='trf',loss='soft_l1',f_scale=.3,max_nfev=120);e=dist(Q[far],build(N,r.x));print(name,'mean %.3f max %.3f'%(e.mean(),e.max()));F[name]=build(N,r.x)
def svg(seg,dx=0,dy=0):
    o=np.array([dx,dy]);s='M%.2f %.2f'%tuple(seg[0][0]+o)
    for g in seg:s+=('L%.2f %.2f'%tuple(g[1]+o)) if len(g)==2 else 'C'+' '.join('%.2f %.2f'%tuple(p+o) for p in g[1:])
    return s+'Z'
# the second i is the first one again, the last S too (in the file its right side is cut off)
L=[svg(F[k]) for k in('M1','M2','M3','A1','A2','G1','G2','i1','i2','S','T1','T2')]+[svg(F['i1'],181),svg(F['i2'],181),svg(F['C']),svg(F['S'],263.2)]
open('wm.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" class="wm" viewBox="212 684 658 98" role="img" aria-label="Magistics"><path d="'+' '.join(L)+'"/></svg>')
