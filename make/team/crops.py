import glob,os,json,numpy as np
from PIL import Image,ImageOps
C={}
for f in sorted([q for q in glob.glob('src/*') if not os.path.exists('src2/'+os.path.splitext(os.path.basename(q))[0]+'.jpg')]+glob.glob('src2/*')):
    n=os.path.splitext(os.path.basename(f))[0];im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');a=np.asarray(Image.open((('cut2' if 'src2' in f else 'cut')+'/%s.png')%n))[...,3]>128;W,H=im.size;ys,xs=np.nonzero(a);y0=ys.min();h=ys.max()-y0;w=xs.max()-xs.min();L=[]
    top=a[y0:y0+max(12,int(h*.12))];cx=np.nonzero(top.any(0))[0].mean()
    for k in(.62,.45,.80,.33,1.05,.25):
        s=max(70,k*min(w*1.5,h));x=cx-s/2;y=y0-s*.16;b=(x,y,x+s,y+s);m='%s_%d.jpg'%(n,len(L));im.crop(tuple(int(round(v)) for v in b)).resize((512,512),Image.LANCZOS).save('/tmp/npmface/t/'+m,quality=95);L.append([m,[int(round(v)) for v in b]])
    C[n]={'size':[W,H],'c':L}
json.dump(C,open('/tmp/npmface/t/list.json','w'))
