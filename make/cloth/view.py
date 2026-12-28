# quick look: front and back of the shirt as shaded points and triangles
import sys,numpy as np,cv2
f=open(sys.argv[1]).read().split('\n');n,t=map(int,f[0].split());A=np.array([l.split() for l in f[1:n+1]],float);T=np.array([l.split() for l in f[n+1:n+1+t]],int);P=A[:,6:9] if len(sys.argv)>3 else A[:,:3]
W=620;ims=[]
for sg in(1,-1):
  im=np.zeros((W,W,3),np.uint8);im[:]=(24,22,22);q=np.stack([W/2+sg*P[:,0]*W/1.15,40-P[:,1]*W/1.0],1);z=P[:,2]*sg
  a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]];N=np.cross(b-a,c-a);N/=np.linalg.norm(N,axis=1)[:,None]+1e-12;l=np.array([-.55*sg,.35,.75*sg]);s=np.clip(np.abs(N@l),0,1)
  for i in np.argsort(z[T].mean(1)):cv2.fillConvexPoly(im,np.int32(q[T[i]]*16),(int(40+205*s[i]),)*3,cv2.LINE_AA,4)
  ims.append(im)
cv2.imwrite(sys.argv[2],np.hstack(ims))
