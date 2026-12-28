# The shirt from make/cloth/shirt.c, packed: two moments of the cloth as whole numbers, and where every column of the pattern begins and ends. The page rebuilds threads and triangles from that.
#   cd make/cloth && gcc -O3 -march=native shirt.c -o shirt -lm && ./shirt 3 shirt.txt .0150 2900 170 && cd ../.. && python3 make/shirt.py
import numpy as np,json,base64
H=.0150;f=open('make/cloth/shirt.txt').read().split('\n');n,t=map(int,f[0].split());A=np.array([l.split() for l in f[1:n+1]],float);K=40000
col=[];k=0
while k<n:
  s=int(A[k,5]);u=A[k,3];e=k
  while e<n and int(A[e,5])==s and abs(A[e,3]-u)<1e-4:e+=1
  col.append([s,round(u/H),round(A[k+1,4]/H)-1,e-k,round(A[k,4]*1e4),round(A[e-1,4]*1e4)]);k=e
b=lambda a:base64.b64encode(np.round(a*K).astype('<i2').tobytes()).decode()
json.dump({'n':n,'k':K,'h':H,'col':col,'a':b(A[:,:3]),'b':b(A[:,6:9])},open('site/data/shirt.json','w'),separators=(',',':'));print(n,'points,',len(col),'columns')
