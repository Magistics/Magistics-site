# by hand, after std.py and clean.py: leftovers of the background away, one hair line drawn by hand, coloured light made neutral. The faces themselves stay as they are
import cv2,numpy as np,os,sys
S=640
def poly(P,f=3.):
    m=np.zeros((S,S),np.uint8);cv2.fillPoly(m,[np.int32(np.array(P)*8)],255,cv2.LINE_AA,3);return cv2.GaussianBlur(m.astype(np.float32)/255.,(0,0),f)
rd=lambda f:np.power(cv2.imread(f).astype(np.float32)[...,::-1]/255.,2.2)
wr=lambda f,a:cv2.imwrite(f,(np.power(np.clip(a,0,1),1/2.2)*255).round().astype(np.uint8)[...,::-1])
lum=lambda a:(a@np.float32([.30,.59,.11]))[...,None]
yy,xx=np.mgrid[0:S,0:S].astype(np.float32)
for n in ['samyamay','atrika','rahul','hiya','saptorsi','sneha','sania','pritam','sohamjit','priyanshu','riya']:
    a=rd('out/%s.png'%n);N=cv2.imread('out/%s-n.png'%n)
    if n=='priyanshu':
        raw=rd('f_priyanshu.png');head=poly([(228,205),(219,170),(214,146),(213,118),(221,97),(236,74),(258,59),(292,52),(340,50),(384,55),(420,63),(446,75),(456,92),(456,140),(453,168),(447,200),(444,214),(404,206),(394,198),(384,160),(372,152),(300,156),(240,160),(234,200)],1.6)[...,None]
        keep=1-poly([(150,20),(540,20),(540,206),(446,214),(452,196),(400,206),(390,196),(378,146),(300,150),(240,154),(230,190),(150,190)],1.6)[...,None]  # what the machine left of the leaves around the hair goes
        L=lum(raw);t=np.clip((L-.015)/.06,0,1);t=t*t*(3-2*t);a=a*keep+(raw*1.72+(1-np.clip((L-.003)/.012,0,1))*np.minimum(np.maximum(L-.0002,0)*9,.020)*np.float32([1.05,1.0,.94]))*head*(1-keep)
        a*=1-.97*poly([(400,297),(434,303),(450,352),(430,348),(404,322)],2)[...,None]
        al=N[...,0].astype(np.float32)/255.;N[...,0]=(np.maximum(al*keep[...,0],head[...,0])*255).astype(np.uint8)
    if n=='sohamjit':
        a*=(1-poly([(446,110),(446,374),(400,364),(389,350),(389,330),(395,300),(405,270),(415,246),(419,222),(424,202),(418,190),(415,160),(413,132)],1.8))[...,None];a*=(1-poly([(218,272),(237,280),(244,300),(249,322),(243,338),(226,350),(206,342)],1.8))[...,None]
    if n=='hiya':
        # soft leftovers next to the hair
        al=cv2.imread('cut2/hiya.png',-1);g=a.max(2);out=1-np.clip((poly([(415,60),(520,60),(540,400),(430,392),(452,330),(440,300),(462,250),(440,200),(432,130)],5)),0,1)*.92;a*=out[...,None];a*=(1-.75*poly([(150,120),(206,150),(206,250),(232,300),(244,372),(170,390)],6))[...,None]
        # she stood between a pink and a green light. Every area gets the same white, skin keeps the colour of skin
        w=(lum(a)[...,0]>.01).astype(np.float32);bl=lambda q,s:cv2.GaussianBlur(q*w[...,None] if q.ndim==3 else q*w,(0,0),s);d=bl(w,26)+1e-4;lo=bl(a,26)/d[...,None];L=lum(lo);cast=lo/np.maximum(L,1e-4)
        skin=np.clip(cv2.GaussianBlur(np.maximum(cv2.ellipse(np.zeros((S,S),np.float32),(306,232),(104,138),-6,0,360,1,-1),poly([(238,330),(352,330),(320,420),(262,432)],1)),(0,0),7),0,1)[...,None];tint=np.float32([1.30,.945,.60])*skin+np.float32([1.06,1.0,.90])*(1-skin);b=a/np.maximum(cast,.25)*tint;b*=lum(a)/np.maximum(lum(b),1e-5);lips=poly([(246,283),(266,274),(284,278),(300,276),(318,287),(290,298),(264,294)],2.2)[...,None];one=lum(a)*(np.float32([1.74,.80,.47])*(1-lips)+np.float32([2.25,.60,.48])*lips);one/=np.maximum(lum(one),1e-5);one*=lum(a);b=b*(1-skin*.90)+one*skin*.90;sm=cv2.GaussianBlur(b,(0,0),1.1);b=lum(b)*np.where(lum(sm)>1e-5,sm/np.maximum(lum(sm),1e-5),1);b=b*skin+(1-skin)*(lum(b)*np.float32([1.05,.99,.90])+(b-lum(b))*.35);a=a*.04+b*.96
    if n=='sneha':
        # the strap of a card: its print goes, the strap stays
        p=np.power(a,1/2.2);strap=cv2.GaussianBlur(poly([(404,398),(430,396),(424,560),(414,640),(386,640),(398,540)],1),(0,0),1.2);med=cv2.medianBlur((np.clip(p,0,1)*255).astype(np.uint8),19).astype(np.float32)/255.;red=((p[...,0]-p[...,2])>.10)&(p[...,0]>.35);a=np.power(p*(1-strap[...,None])+med*strap[...,None],2.2)
        a*=(1-.85*poly([(70,340),(150,300),(168,330),(120,430),(70,430)],5))[...,None];a*=(1-.8*poly([(440,170),(560,300),(540,400),(505,360),(470,270)],7))[...,None]
    if n=='samyamay':
        L=lum(a);t=np.clip((L-.035)/.05,0,1);a*=1-.97*poly([(376,236),(410,262),(440,300),(470,340),(500,390),(480,410),(420,372),(376,356)],2.4)[...,None]*(1-t*t*(3-2*t))
    if n=='saptorsi':a=np.clip((a-.010)/(1-.010),0,1)*1.10;L=lum(a);w2=np.clip((a[...,2:3]-a[...,0:1]*1.15)/.02,0,1)*np.clip((.16-L)/.06,0,1);a=L+(a-L)*(1-.72*w2)  # haze, and the blue in the shade of the hat
    if n=='atrika':a*=(1-.9*poly([(566,390),(600,380),(604,470),(584,470),(576,430)],3))[...,None]
    if n=='saptorsi':
        # his hat is taller than the frame: a little smaller and lower, so that the hat fits, and its last edge fades
        M=np.float32([[.93,0,316-316*.93],[0,.93,226-208*.93]]);a=np.maximum(cv2.warpAffine(a,M,(S,S),flags=cv2.INTER_CUBIC),0);N=cv2.warpAffine(N,M,(S,S),borderValue=(0,128,128));t=np.clip((yy-30)/34,0,1);a*=(t*t*(3-2*t))[...,None]
    wr('fin/%s.png'%n,a);cv2.imwrite('fin/%s-n.png'%n,N)
