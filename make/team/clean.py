import cv2,numpy as np,os
D='/tmp/ft/team/out/';im=cv2.imread(D+'priyanshu.png').astype(np.float32);yy=np.mgrid[0:640,0:640][0].astype(np.float32);t=np.clip((150-yy)/26,0,1);im*=(1-t*.80)[...,None];cv2.imwrite(D+'priyanshu.png',np.clip(im,0,255).round().astype(np.uint8))
for f in sorted(os.listdir(D)):
    if f.endswith('-n.png'):
        m=cv2.imread(D+f);a=m[...,0].astype(np.float32)/255.;e=cv2.GaussianBlur(cv2.erode(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))),(0,0),1.6);c=cv2.imread(D+f.replace('-n',''));r=np.clip((e+.02)/(a+.02),0,1);cv2.imwrite(D+f.replace('-n',''),(c.astype(np.float32)*np.power(r,.6)[...,None]).round().astype(np.uint8));m[...,0]=(e*255).astype(np.uint8);cv2.imwrite(D+f,m)
