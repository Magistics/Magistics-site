# every portrait in the same frame as his: same height of the face, eyes on the same line, on black
import json,os,sys,numpy as np,cv2
from scipy.interpolate import LinearNDInterpolator
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
F=json.load(open('faces.json'));S=640;os.makedirs('out',exist_ok=True);rep=[]
def nrm(a,X,Y,Z):
    H=W=S;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);k=4;m=cv2.resize(a,(W//k,H//k),interpolation=cv2.INTER_AREA)>.5;h,w=m.shape;idx=-np.ones(m.shape,int);idx[m]=np.arange(m.sum());R,C,V=[],[],[];n=m.sum();b=np.ones(n)
    for y,x in zip(*np.nonzero(m)):
        i=idx[y,x];d=0
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
            q,r=y+dy,x+dx
            if q<0 or r<0 or q>=h or r>=w:continue
            d+=1
            if m[q,r]:R.append(i);C.append(idx[q,r]);V.append(-1.)
        R.append(i);C.append(i);V.append(float(d)+1e-3)
    s=spsolve(coo_matrix((V,(R,C)),(n,n)).tocsr(),b);hill=np.zeros(m.shape,np.float32);hill[m]=np.sqrt(np.maximum(s,0)*2)*k;hill=cv2.GaussianBlur(cv2.resize(hill,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),4)
    row=a[int(208-50):int(208+50)].mean(0)>.5;col=np.nonzero(row)[0];col=col[(col>316-190)&(col<316+190)];hw=(col.max()-col.min())/2 if len(col) else 100;cx=(col.min()+col.max())/2 if len(col) else 316.;cy=Y.min()+91.;rx=min(max((X.max()-X.min())*.60,hw*.95),130.);ry=(Y.max()-Y.min())*.80;e=1-((xx-cx)/rx)**2-((yy-cy+30)/ry)**2;egg=np.sqrt(np.maximum(e,0))*rx*.95
    # a turned face hides a part of itself: points that lie behind others don't count
    keep=np.ones(len(X),bool);D=np.hypot(X[:,None]-X[None],Y[:,None]-Y[None]);near=D<13;hid=(near&((Z[None]-Z[:,None])>9)).any(1);keep&=~hid
    f=LinearNDInterpolator(np.c_[X[keep],Y[keep]],Z[keep])(np.c_[xx.ravel(),yy.ravel()]).reshape(H,W);inn=np.isfinite(f)&(a>.4);f=np.where(np.isfinite(f),f,0).astype(np.float32);dist=cv2.distanceTransform(inn.astype(np.uint8),cv2.DIST_L2,5);wf=np.clip((dist-3)/34,0,1);wf=wf*wf*(3-2*wf);base=cv2.GaussianBlur(np.maximum(hill*.62,egg*.92*np.clip(cv2.GaussianBlur(a,(0,0),6)*1.6,0,1)).astype(np.float32),(0,0),7)
    f=np.where(inn,f,0);g0=cv2.GaussianBlur(inn.astype(np.float32),(0,0),3)+1e-4;f=np.where(inn,cv2.GaussianBlur(f,(0,0),3)/g0,0).astype(np.float32)
    off=np.average((base-f)[inn],weights=wf[inn]+1e-6);z=cv2.GaussianBlur((base*(1-wf)+(f+off)*wf).astype(np.float32),(0,0),2.4);gx=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=5)/128;gy=cv2.Sobel(z,cv2.CV_32F,0,1,ksize=5)/128;sl=np.hypot(gx,gy);lim=np.minimum(1,1.35/np.maximum(sl,1e-3));gx*=lim;gy*=lim;N=np.dstack([-gx,gy,np.ones_like(z)]);N/=np.linalg.norm(N,axis=2,keepdims=True);N=cv2.GaussianBlur(N,(0,0),6.5);return N/np.linalg.norm(N,axis=2,keepdims=True)
for n,o in F.items():
    big=os.path.exists('src2/%s.jpg'%n);c=cv2.imread(('cut2' if big else 'cut')+'/%s.png'%n,cv2.IMREAD_UNCHANGED);H0,W0=c.shape[:2];x0,y0,x1,y1=o['b'];P=np.array(o['p'][:468]);X=x0+P[:,0]*(x1-x0);Y=y0+P[:,1]*(y1-y0);Z=-P[:,2]*(x1-x0)
    fh=Y.max()-Y.min();k=205./fh;eye=np.mean([Y[33],Y[133],Y[362],Y[263]]);a=c[...,3].astype(np.float32)/255.
    # the middle of the head: between the face and the outline of the head at the height of the eyes
    r=a[int(max(0,eye-fh*.25)):int(eye+fh*.25)];col=np.nonzero(r.mean(0)>.5)[0];fx=(X.min()+X.max())/2;col=col[(col>fx-fh*1.1)&(col<fx+fh*1.1)];hx=(fx*.6+(col.min()+col.max())/2*.4) if len(col) else fx
    M=np.float32([[k,0,316-hx*k],[0,k,208-eye*k]]);img=cv2.warpAffine(c[...,:3],M,(S,S),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderValue=0);al=np.clip(cv2.warpAffine(a,M,(S,S),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderValue=0),0,1)
    # where the photo ends, the light ends
    inside=cv2.warpAffine(np.ones((H0,W0),np.float32),M,(S,S),borderValue=0);d=cv2.distanceTransform((inside>.5).astype(np.uint8),cv2.DIST_L2,5);edge=np.clip(d/46,0,1);edge=edge*edge*(3-2*edge)
    top=(H0*0-0);al2=al*edge
    Xn,Yn,Zn=X*k+M[0,2],Y*k+M[1,2],Z*k;N=nrm(al,Xn,Yn,Zn);lin=np.power(img[...,::-1].astype(np.float32)/255.,2.2)
    # same brightness for every face, within limits: photos were taken in sun, in rooms and at night
    hull=np.zeros((S,S),np.uint8);cv2.fillConvexPoly(hull,cv2.convexHull(np.int32(np.c_[Xn,Yn])),1);L=(lin@np.float32([.30,.59,.11]))[hull>0];med=np.median(L);g=float(np.clip(.17/max(med,.01),.62,1.9))
    rep.append((n,'orig' if big else 'site',round(fh),round(k,2),round(float(med),3),round(g,2)));lin=np.clip(lin*(1+(g-1)*.8),0,1)
    out=np.clip(np.power(np.clip(lin*al2[...,None],0,1),1/2.2)*255,0,255).round().astype(np.uint8);cv2.imwrite('out/%s.png'%n,out[...,::-1]);m=np.dstack([N[...,0]*.5+.5,N[...,1]*.5+.5,al2]);cv2.imwrite('out/%s-n.png'%n,(np.clip(m,0,1)*255).round().astype(np.uint8)[...,::-1])
for r in rep:print(r)
