# His photo for the reflection in the first stone: cut out, on black, and a map of which way each part of him faces, so that the lamp in the scene can light him.
# Needs make/face/src.jpg (his own photo, public on the site of HackInverse 1.0), make/face/lm.json (478 points of the face, from the free MediaPipe model), rembg with isnet-general-use.
# Another photo: replace src.jpg, make lm.json again, run this in the folder that holds make and site.
import json,sys,numpy as np,cv2
from scipy.interpolate import LinearNDInterpolator
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
D='make/face/';src=cv2.imread(D+'src.jpg')[...,::-1];H,W=src.shape[:2]
try:a=cv2.imread(D+'mask.png',0).astype(np.float32)/255.
except Exception:a=None
if a is None:
    from rembg import remove,new_session
    from PIL import Image
    cut=np.asarray(remove(Image.fromarray(src),session=new_session('isnet-general-use'),alpha_matting=True,alpha_matting_foreground_threshold=240,alpha_matting_background_threshold=12,alpha_matting_erode_size=8));cv2.imwrite(D+'mask.png',cut[...,3]);cv2.imwrite(D+'fore.png',cut[...,[2,1,0]]);a=cut[...,3].astype(np.float32)/255.
fore=cv2.imread(D+'fore.png')[...,::-1].astype(np.float32)/255.
P=np.array(json.load(open(D+'lm.json')))[:468];X=P[:,0]*W;Y=P[:,1]*H;Z=-P[:,2]*W # towards the camera is plus, in pixels
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# ---- the whole figure, blown up like a balloon: a smooth hill inside its outline
k=4;m=cv2.resize(a,(W//k,H//k),interpolation=cv2.INTER_AREA)>.5;h,w=m.shape;idx=-np.ones(m.shape,int);idx[m]=np.arange(m.sum());R,C,V=[],[],[];n=m.sum();b=np.ones(n)
for y,x in zip(*np.nonzero(m)):
    i=idx[y,x];d=0
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        q,r=y+dy,x+dx
        if q<0 or r<0 or q>=h or r>=w:continue # the edge of the photo is not an edge of him
        d+=1
        if m[q,r]:R.append(i);C.append(idx[q,r]);V.append(-1.)
    R.append(i);C.append(i);V.append(float(d))
s=spsolve(coo_matrix((V,(R,C)),(n,n)).tocsr(),b);hill=np.zeros(m.shape,np.float32);hill[m]=np.sqrt(np.maximum(s,0)*2)*k;hill=cv2.GaussianBlur(cv2.resize(hill,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),4)
# ---- the head: an egg around the face. ---- the face: the real points
cx,cy=(X.min()+X.max())/2,235.;rx,ry=(X.max()-X.min())*.60,(Y.max()-Y.min())*.80
e=1-((xx-cx)/rx)**2-((yy-cy+30)/ry)**2;egg=np.sqrt(np.maximum(e,0))*rx*.95
f=LinearNDInterpolator(np.c_[X,Y],Z)(np.c_[xx.ravel(),yy.ravel()]).reshape(H,W);inn=np.isfinite(f);f=np.where(inn,f,0).astype(np.float32);dist=cv2.distanceTransform(inn.astype(np.uint8),cv2.DIST_L2,5);wf=np.clip(dist/26,0,1);wf=wf*wf*(3-2*wf)
base=np.maximum(hill*.62,egg*.92);base=cv2.GaussianBlur(base,(0,0),7)
off=np.average((base-f)[inn],weights=wf[inn]);z=base*(1-wf)+(f+off)*wf;z=cv2.GaussianBlur(z.astype(np.float32),(0,0),2.2)
gx=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=5)/128;gy=cv2.Sobel(z,cv2.CV_32F,0,1,ksize=5)/128;N=np.dstack([-gx,gy,np.ones_like(z)]);N/=np.linalg.norm(N,axis=2,keepdims=True)
N=cv2.GaussianBlur(N,(0,0),1.6);N/=np.linalg.norm(N,axis=2,keepdims=True)
# ---- bright bits of sky that hang in the hair are not his: they get the colour of the hair next to them
lin=np.power(fore,2.2);L=lin.mean(2);hair=(yy<150)&(a>.02)&(np.abs(xx-cx)<130);dark=np.median(lin[(yy>70)&(yy<100)&(np.abs(xx-cx)<60)],axis=0);rim=cv2.distanceTransform((a>.6).astype(np.uint8),cv2.DIST_L2,5);t=np.clip((L-.055)/.09,0,1)*np.clip((34-rim)/14,0,1)*np.clip((112-yy)/24,0,1)*hair;lin=lin*(1-t[...,None])+dark*t[...,None];a2=a*(1-.75*np.clip((L-.16)/.2,0,1)*np.clip((7-rim)/7,0,1)*hair*(yy<100))
np.savez(D+'face.npz',lin=lin.astype(np.float32),a=a2.astype(np.float32),N=N.astype(np.float32),z=z.astype(np.float32))
print('face from',int(X.min()),int(Y.min()),'to',int(X.max()),int(Y.max()))
# ---- two small pictures for the site: him on black (light fades out towards the edges of the photo), and which way he faces (red and green) with his outline (blue)
from PIL import Image
S=640;g=np.clip(lin*a2[...,None],0,1)
Image.fromarray((np.power(g,1/2.2)*255).round().astype(np.uint8)).resize((S,S),Image.LANCZOS).save('site/img/abhirup.webp',quality=88,method=6)
n=np.dstack([N[...,0]*.5+.5,N[...,1]*.5+.5,a2]);Image.fromarray((np.clip(n,0,1)*255).round().astype(np.uint8)).resize((320,320),Image.LANCZOS).save('site/img/abhirup-n.webp',quality=93,method=6)
import os;print([(f,os.path.getsize('site/img/'+f)) for f in('abhirup.webp','abhirup-n.webp')])
