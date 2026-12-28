# wm.svg (the lettering of the logo, see wmfit.py) as outlines for the letters at the end of every page: [which letter, [x, y, which way the edge faces in degrees, ...]]. 1000 = height of a letter, 0 = the water. At a corner the same point stands twice, once for each side of it
import re,json,math
s=open('/home/claude/work/home/make/wm.svg').read();d=re.search(r' d="([^"]+)"',s).group(1)
BASE,K=777.9,1000/87.6;LET=[0,0,0,1,1,2,2,3,3,4,5,5,6,6,7,8];out=[]
for li,p in zip(LET,['M'+x for x in d.split('M')[1:]]):
    n=[float(v) for v in re.findall(r'-?[\d.]+',p)];T=re.findall(r'([MLCZ])([^MLCZ]*)',p);cur=None;S=[]
    for op,a in T:
        v=[float(x) for x in re.findall(r'-?[\d.]+',a)];q=[((v[i]-215)*K,(BASE-v[i+1])*K) for i in range(0,len(v),2)]
        if op=='M':cur=q[0]
        elif op=='L':
            if math.dist(cur,q[0])>1:S.append([(cur,q[0]),1])
            cur=q[0]
        elif op=='C':
            L=math.dist(cur,q[2]);S.append([(cur,*q),max(5,round(L/22))]);cur=q[2]
    if math.dist(cur,S[0][0][0])>1:S.append([(cur,S[0][0][0]),1])
    A=sum(a[0][0]*a[-1][1]-a[-1][0]*a[0][1] for a,_ in S)
    def at(c,t):
        if len(c)==2:x=[c[0][i]+(c[1][i]-c[0][i])*t for i in(0,1)];u=[c[1][i]-c[0][i] for i in(0,1)]
        else:
            w=((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3);x=[sum(w[k]*c[k][i] for k in range(4)) for i in(0,1)];e=min(max(t,.001),.999);y=(3*(1-e)**2,6*e*(1-e),3*e*e);u=[sum(y[k]*(c[k+1][i]-c[k][i]) for k in range(3)) for i in(0,1)]
        s=1 if A>0 else -1;return x,math.degrees(math.atan2(-u[0]*s,u[1]*s))
    R=[]
    for c,m in S:R.append([at(c,i/m) for i in range(m+1)])
    P=[]
    for i,r in enumerate(R):
        a=R[i-1][-1][1];b=r[0][1];df=(b-a+180)%360-180;keep=abs(df)>9 # a real corner, not two curves that run into each other
        if not keep:P.append((r[0][0],a+df/2))
        else:P+= [(r[0][0],a),(r[0][0],b)]
        P+=r[1:-1]
    if A<0:P=P[::-1]
    out.append([li,[round(v,1) for x,a in P for v in(x[0],x[1],((a+180)%360)-180)]]);print(li,len(P),'corners',sum(1 for i in range(len(P)) if P[i][0]==P[i-1][0]))
w=max(v for _,p in out for v in p[::3]);json.dump({'w':round(w,1),'p':out},open('/home/claude/work/home/site/data/wm.json','w'),separators=(',',':'));print('w',w)
