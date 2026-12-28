# reads the layers of a render, takes the grain out of each one
import numpy as np,OpenEXR,ctypes,os,sys
import oidn
lib=oidn.__dict__['_oidn__lib_oidn'] if '_oidn__lib_oidn' in oidn.__dict__ else [v for k,v in oidn.__dict__.items() if 'lib_oidn' in k and isinstance(v,ctypes.CDLL)][0]
dev=oidn.NewDevice();oidn.CommitDevice(dev)
lib.oidnSetFilter1b.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_bool]
def clean(a):
    a=np.ascontiguousarray(a[...,:3],np.float32);o=np.zeros_like(a);h,w=a.shape[:2];f=oidn.NewFilter(dev,'RT');oidn.SetSharedFilterImage(f,'color',a,oidn.FORMAT_FLOAT3,w,h);oidn.SetSharedFilterImage(f,'output',o,oidn.FORMAT_FLOAT3,w,h);lib.oidnSetFilter1b(f,b'hdr',True);oidn.CommitFilter(f);oidn.ExecuteFilter(f);oidn.ReleaseFilter(f);return np.maximum(o,0)
def read(p,den=True):
    r={}
    for q in OpenEXR.File(p).parts:
        n=q.name().split('.')[-1]
        for c in q.channels.values():
            a=np.asarray(c.pixels,np.float32)
            if n.startswith('Combined_'):r[n[9:]]=clean(a) if den else a[...,:3]
            elif n=='Depth':r['z']=a if a.ndim==2 else a[...,0]
    return r
def show(L,line=(1,.95,.9),k=1.,lamps=1.,sky=1.,key=1.,ex=1.15,bloom=.42):
    import cv2
    c=L['sky']*sky+L['key']*key+L['lamps']*lamps+sum(L['L%d'%i] for i in range(9))*np.array(line,np.float32)*k
    b=np.minimum(c,24);l=b.max(2,keepdims=True);b=b*np.clip((l-.55)/1.65,0,1);acc=0;h,w=c.shape[:2]
    for i,s in enumerate((3,7,16,36,80)):acc=acc+cv2.GaussianBlur(b.astype(np.float32),(0,0),s*w/1080)*(.55,.5,.4,.3,.22)[i]
    x=(c+acc*bloom)*ex;y=np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1);l=x.max(2,keepdims=True);t=np.clip((l-3)/11,0,1);y=y+(1-y)*t*t*(3-2*t)*.7
    return (np.where(y<.0031308,y*12.92,1.055*np.power(np.maximum(y,1e-6),1/2.4)-.055)*255).astype(np.uint8)
if __name__=='__main__':
    from PIL import Image
    L=read(sys.argv[1]);print({k:(v.shape,float(v.max())) for k,v in L.items()})
    A=[show(L),show(L,(3.7,.13,.17),.55),show(L,(1,.95,.9),.35),show(L,(1,.95,.9),0)];h,w=A[0].shape[:2];o=Image.new('RGB',(w*2+8,h*2+8),(90,90,90))
    for i,a in enumerate(A):o.paste(Image.fromarray(a),(i%2*(w+8),i//2*(h+8)))
    o.save(sys.argv[2])
