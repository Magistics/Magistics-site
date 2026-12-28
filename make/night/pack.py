# pack.py render.exr name : the layers as small pictures for the site. name.webp: what is always there, in colour. name-1..4.webp: three grey layers under each other (every letter's light, the lamps, how far away, where the water is)
import sys,json,cv2,numpy as np
from layers import *
from PIL import Image
src,name=sys.argv[1:3];CL=float(sys.argv[3]) if len(sys.argv)>3 else .2;q=int(sys.argv[4]) if len(sys.argv)>4 else 93;O='/home/claude/work/home/site/img/night/';os.makedirs(O,exist_ok=True)
L=read(src);J=json.load(open(src[:-4]+'.json'));h,w=L['z'].shape;f=1/np.tan(J['fov']/2);hy=h/2+J['shift']*w # the line of the horizon, in rows
enc=lambda a,m:(np.clip(a/m,0,1)**(1/2.4)*255+.5).astype(np.uint8)
top=int(h*float(os.environ.get('TOP','.36')));lum=lambda a:a@np.array([.3,.55,.15],np.float32)
sk=L['sky'].copy();sk[...,0]=sk[...,0]/(1+.9*sk[...,0]);sk[...,1:]=np.minimum(sk[...,1:],sk[...,:1]*.13+.004) # the sun stays red, it never turns pink
B=sk*1.15+L['key']*1.5+L['cloth']*CL;M0=3.;Image.fromarray(enc(B,M0)).save(O+name+'.webp',quality=q+4,method=6)
z=L['z'].copy();yy,xx=np.mgrid[0:h,0:w].astype(np.float32);zw=J['pos'][1]*f*(w/2)/np.maximum(yy+.5-hy,1e-3) # how far the water would be at this place, straight ahead
r=np.sqrt(1+((xx+.5-w/2)/(f*w/2))**2+((yy+.5-hy)/(f*w/2))**2);wat=((np.abs(z-zw)<.02*zw+.05)|(np.abs(z-zw*r)<.02*zw+.05))&(yy>hy+1);print('depth is',('along the ray' if (np.abs(z-zw*r)<.02*zw)[-40:].mean()>(np.abs(z-zw)<.02*zw)[-40:].mean() else 'straight ahead'),'water',wat.mean())
sky=z>5000;zz=np.where(sky,1e9,z);near=float(z[z>0].min());dep=np.clip(4./zz,0,1);dep=cv2.GaussianBlur(cv2.dilate(dep.astype(np.float32),np.ones((5,5))),(0,0),1.6) # a little wider than the thing itself, so its edge moves with it. 1 is four metres away
G=[lum(L['L%d'%i]) for i in range(9)]+[lum(L['lamps'])];mx=[36.]*9+[60.];S=[enc(g,m) for g,m in zip(G,mx)]+[(dep**.5*255+.5).astype(np.uint8),(wat*255).astype(np.uint8)]
tot=0
for k in range(4):
    a=np.vstack([s[top:] for s in S[k*3:k*3+3]]);p=O+'%s-%d.webp'%(name,k+1);Image.fromarray(a).save(p,quality=q if k<3 else 92,method=6);tot+=os.path.getsize(p)
J.update(top=top/h,max=[M0,36.,60.],hy=hy/h);J.pop('hands');json.dump(J,open(O+name+'.json','w'),separators=(',',':'));print(name,w,h,'grey',tot//1024,'KB, colour',os.path.getsize(O+name+'.webp')//1024,'KB',[round(float(g.max()),1) for g in G])
