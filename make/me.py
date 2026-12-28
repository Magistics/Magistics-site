# The one who tells the story on the About page: a man in a light kurta, like in his photo. Same source as people.py (bodies CC0 MakeHuman, motion CC0 Quaternius)
import sys;sys.path.insert(0,'/home/claude/work/v2/src')
import pickle,json,os,numpy as np,human as h
from slim import lighter
from export_people import norms,ao,b64
R=pickle.load(open('/home/claude/work/v2/out/people.pkl','rb'))
def pack(q,v,clips):
    x0,w,i,part=q['x'],q['w'],q['i'],q['part'];rows=[];lay={};hand=[]
    for c,n in clips.items():
        lay[c]=[len(rows),n]
        for f in range(n):
            ps=h.clip(v,c,f/n);x=h.skin(x0,w,ps);off=np.percentile(x[:,1],.4);x[:,1]-=off;rows.append(x);hand.append((ps[1][h.BI['hand_r']]-np.array([0,off,0])).round(3).tolist())
    X=np.array(rows);a=ao(X[0],i,norms(X[0],i))
    return dict(n=len(part),rows=len(rows),clips=lay,hand=hand,pos=b64(np.clip(np.round(X*12000),-32767,32767).astype('<i2')),idx=b64(i.astype('<u2')),part=b64(part.astype(np.uint8)),ao=b64(np.round(a*255).astype(np.uint8)))
P=pack(lighter(R['m_kurta']['hi'],3000),R['m_kurta']['v'],{'standU':2,'walkU':14});f='/home/claude/work/home/site/data/me.json'
json.dump(P,open(f,'w'),separators=(',',':'));print(P['n'],P['rows'],P['hand'][0],os.path.getsize(f)//1024,'KB')
