# last step: the pictures the site uses. key.webp 640 the portrait on black, key-n.webp 320 which way each part of it faces, key-s.webp the face alone for the wall, already in the light of the lamp
import cv2,numpy as np,os
from PIL import Image
O='/home/claude/work/home/site/img/team/';F='/tmp/ft/team/fin/';S=640
rd=lambda f:np.power(cv2.imread(f).astype(np.float32)[...,::-1]/255.,2.2)
def save(a,f,q):Image.fromarray(a).save(f,'WEBP',quality=q,method=6)
def small(a,n,f):
    f0=a;L=(f0@np.float32([.30,.59,.11]))[...,None];c=L+(f0-L)*.62;c=c/(1+2.2*np.maximum(c.max(2,keepdims=True)-.30,0));b=n[...,:2]*2-1;z=np.sqrt(np.maximum(1-(b**2).sum(2),.05));N=np.dstack([b,z]);N/=np.linalg.norm(N,axis=2,keepdims=True)
    yy,xx=np.mgrid[0:S,0:S].astype(np.float32);X=(xx/S-.5)*.51;Y=(.5-yy/S)*.51;P=np.dstack([-.30-X,.12-Y,np.full_like(X,.32)]);r2=(P**2).sum(2);li=np.maximum((N*P).sum(2)/np.sqrt(r2)*.80+.20,0)/(r2+.05)
    g=c*(.34+.250*li[...,None]*np.float32([1.,.955,.91]));g=g*(2.51*g+.03)/(g*(2.43*g+.59)+.14);g=np.power(np.clip(g,0,1),1/2.2);g=g[8:352,122:510];cv=cv2.resize(g,(384,340),interpolation=cv2.INTER_AREA);h,w=cv.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);e=np.clip((h-yy)/(h*.34),0,1);e=e*e*(3-2*e);bg=np.float32([10,10,12])/255.;cv=cv*(.25+.75*e[...,None]);cv=np.maximum(cv,bg*np.ones_like(cv));save((cv*255).round().astype(np.uint8),f,82)
K=['samyamay','atrika','rahul','hiya','saptorsi','sneha','sania','pritam','sohamjit','priyanshu','riya']
for k in K:
    p=cv2.imread(F+k+'.png')[...,::-1];n=cv2.imread(F+k+'-n.png')[...,::-1];save(np.ascontiguousarray(p),O+k+'.webp',82);save(cv2.resize(n,(320,320),interpolation=cv2.INTER_AREA),O+k+'-n.webp',88);small(rd(F+k+'.png'),n.astype(np.float32)/255.,O+k+'-s.webp')
W='/home/claude/work/home/site/img/';p=np.asarray(Image.open(W+'abhirup.webp').convert('RGB').resize((S,S)));n=np.asarray(Image.open(W+'abhirup-n.webp').convert('RGB').resize((S,S),Image.BICUBIC));small(np.power(p.astype(np.float32)/255.,2.2),n.astype(np.float32)/255.,O+'abhirup-s.webp')
print(sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'KB in',len(os.listdir(O)),'files')
