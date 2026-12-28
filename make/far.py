# The same people as in people.json, but with few triangles, for a crowd that is far away. Only the four kinds that hold a lamp up. pip install fast-simplification numpy
import json,base64,numpy as np,fast_simplification as fs
J=json.load(open('site/data/people.json'));out={}
b=lambda a:base64.b64encode(a.tobytes()).decode()
for k in('m_shirt','f_long','f_bun','m_kurta'):
  p=J[k];n=p['n'];P=np.frombuffer(base64.b64decode(p['pos']),np.int16).reshape(p['rows'],n,3)[0].astype(np.float32)/12000;I=np.frombuffer(base64.b64decode(p['idx']),np.uint16).reshape(-1,3).astype(np.int32)
  v,f=fs.simplify(P,I,target_count=150,agg=5)
  N=np.zeros_like(v);t=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
  for c in range(3):np.add.at(N,f[:,c],t)
  N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
  out[k]={'n':len(v),'pos':b(np.round(v*12000).astype(np.int16)),'nor':b(np.round(N*127).astype(np.int8)),'idx':b(f.astype(np.uint16)),'hand':p['hand'][0]};print(k,len(v),len(f),'height %.2f'%v[:,1].max(),'hand',p['hand'][0])
json.dump(out,open('site/data/far.json','w'),separators=(',',':'));import os;print(os.path.getsize('site/data/far.json'),'bytes')
