import sys, glob,os,time,numpy as np
from PIL import Image,ImageOps
from rembg import remove,new_session
S=new_session('isnet-general-use');t=time.time()
for f in sorted(glob.glob(sys.argv[1]+'/*')):
    n=os.path.splitext(os.path.basename(f))[0]
    if os.path.exists(sys.argv[2]+'/%s.png'%n):continue
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');c=remove(im,session=S,alpha_matting=True,alpha_matting_foreground_threshold=240,alpha_matting_background_threshold=12,alpha_matting_erode_size=6);c.save(sys.argv[2]+'/%s.png'%n);a=np.asarray(c)[...,3]>128;ys,xs=np.nonzero(a);print(n,im.size,'mask',xs.min(),ys.min(),xs.max(),ys.max(),'%.1fs'%(time.time()-t),flush=True)
