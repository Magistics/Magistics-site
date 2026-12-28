# The name at night: nine letters as giant stones with a line of light in each, people with lamps at their feet. python3 scene.py out W H spp [-exr] ; settings come from the environment
import bpy,sys,math,os,re,json,base64
import numpy as np
from mathutils import Vector,noise
from svgpathtools import parse_path
from shapely.geometry import Polygon
E=lambda k,d:type(d)(os.environ.get(k,d));out=sys.argv[1];W,H,spp=map(int,sys.argv[2:5])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=spp;C.use_adaptive_sampling=True;C.adaptive_threshold=E('AT',.02);C.use_denoising=True;C.max_bounces=6;C.glossy_bounces=4;C.diffuse_bounces=2;C.sample_clamp_indirect=10;C.use_light_tree=True;C.caustics_reflective=False
S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=E('EXP',0.)
VL=S.view_layers[0]
def group(o,n):
    if n not in [g.name for g in VL.lightgroups]:VL.lightgroups.add(name=n)
    o.lightgroup=n
CAP=E('CAP',10.);K=CAP/87.6;LET=[0,0,0,1,1,2,2,3,3,4,5,5,6,6,7,8];TH=E('TH',3.4)
d=re.search(r' d="([^"]+)"',open('/home/claude/work/home/make/wm.svg').read()).group(1);PATH=['M'+x for x in d.split('M')[1:]]
rng=np.random.default_rng(4)
def mesh(name,v,f,smooth=False):
    m=bpy.data.meshes.new(name);m.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in q) for q in f]);m.update()
    if smooth:m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    return m
def obj(name,m,mat=None):
    o=bpy.data.objects.new(name,m);S.collection.objects.link(o)
    if mat:m.materials.append(mat)
    return o
def outline(p,st):
    g=[q for q in parse_path(p) if abs(q.end-q.start)>1e-6];r=[]
    for q in g:
        n=max(1,round(q.length()*K/st))
        for i in range(n):z=q.point(i/n);r.append(((z.real-540)*K,(777.9-z.imag)*K))
    r=np.array(r);a=np.roll(r,-1,0);area=(r[:,0]*a[:,1]-a[:,0]*r[:,1]).sum()
    return r if area>0 else r[::-1]
# rock that was split, not sawn: ridges, steps, chips
def split(P,s=0.):
    r=np.empty(len(P))
    for i,p in enumerate(P):
        v=Vector((p[0]*.55+s,p[1]*.55,p[2]*.55));a=noise.ridged_multi_fractal(v,.9,2.1,5,1.,2.) ;b=noise.voronoi(v*1.7)[0];r[i]=.30*a/2.2+.55*(b[1]-b[0])*0+.45*min(b[0],1.)+.16*noise.fractal(v*5.,1.,2.,3)
    return np.clip(r,0,1.4)
def letter(k,li,path,rock,line):
    st=.16;R=outline(path,st);n=len(R);t=np.roll(R,-1,0)-np.roll(R,1,0);t/=np.hypot(*t.T)[:,None];N=np.c_[t[:,1],-t[:,0]];ys=[0,.05,.12]+list(np.arange(.26,TH+.01,.17));V=[];F=[];poly=Polygon(R)
    # the front edge is chipped a little, the sides go in deeper behind it
    e=np.array([noise.noise(Vector((p[0]*2.2,p[1]*2.2,3.+k)))+.6*noise.noise(Vector((p[0]*6.,p[1]*6.,k)))for p in R]);chip=np.clip(e-.25,0,1)*.32
    for j,y in enumerate(ys):
        q=np.c_[R[:,0],np.full(n,y),R[:,1]];h=split(q,k*7.3);dep=chip*(1-min(y/.3,1))+h*.62*min(y/.6,1)
        for i in range(n):V.append((R[i,0]-N[i,0]*dep[i],y,R[i,1]-N[i,1]*dep[i]))
    m=len(ys)
    for j in range(m-1):
        for i in range(n):a=j*n+i;b=j*n+(i+1)%n;F.append((a,b,b+n,a+n))
    ob=obj('side%d'%k,mesh('s',V,F),rock[1])
    fr=[V[i] for i in range(n)];ob2=obj('front%d'%k,mesh('f',fr,[list(range(n))]),rock[0]);bk=[V[(m-1)*n+i] for i in range(n)];obj('back%d'%k,mesh('b',bk,[list(range(n))[::-1]]),rock[1])
    # the line of light, set into the front
    q=poly.buffer(-E('IN',.42),join_style=2,mitre_limit=3)
    for g in ([q] if q.geom_type=='Polygon' else q.geoms):
        c=np.array(g.exterior.coords)[:-1];cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=E('LW',.035);cu.bevel_resolution=2;s=cu.splines.new('POLY');s.points.add(len(c)-1);s.use_cyclic_u=True
        for i,p in enumerate(c):s.points[i].co=(p[0],-.02,p[1],1)
        o=obj('line%d'%k,cu,line);group(o,'L%d'%li)
# ------------------------------------------------ materials
class Nd:
    def __init__(s,m):m.use_nodes=True;s.t=m.node_tree;s.b=s.t.nodes.get('Principled BSDF')
    def set(s,x,a,b):
        i=x.inputs[a]
        if hasattr(b,'is_output'):s.t.links.new(b,i)
        else:i.default_value=b
    def n(s,k,ins={},**p):
        x=s.t.nodes.new('ShaderNode'+k)
        for a,b in p.items():setattr(x,a,b)
        for a,b in ins.items():s.set(x,a,b)
        return x.outputs[0]
    def ramp(s,f,*p):
        x=s.t.nodes.new('ShaderNodeValToRGB');s.set(x,0,f);e=x.color_ramp.elements
        while len(e)<len(p):e.new(.5)
        for k,(a,c) in enumerate(p):e[k].position=a;e[k].color=(c,c,c,1) if isinstance(c,(int,float)) else (*c,1)
        return x.outputs[0]
    def bs(s,**v):
        for a,x in v.items():s.set(s.b,a.replace('_',' '),x)
def M(n):m=bpy.data.materials.new(n);return m,Nd(m)
polish,n=M('polish');P=n.n('NewGeometry');big=n.n('TexNoise',{'Vector':P,'Scale':.16,'Detail':5});mid=n.n('TexNoise',{'Vector':P,'Scale':1.1,'Detail':8,'Roughness':.65});gr=n.n('TexNoise',{'Vector':P,'Scale':9.,'Detail':4,'Roughness':.8});wv=n.n('TexNoise',{'Vector':P,'Scale':.12,'Detail':2})
n.bs(Base_Color=n.ramp(gr,(.42,(.006,.006,.0065)),(.60,(.013,.0128,.013)),(.70,(.05,.049,.05))),Roughness=n.ramp(mid,(.35,.13),(.65,.19)),Specular_IOR_Level=.62,Coat_Weight=.5,Coat_Roughness=.05,Normal=n.n('Bump',{'Strength':.10,'Distance':1.2,'Height':wv}))
raw,n=M('raw');P=n.n('NewGeometry');f1=n.n('TexNoise',{'Vector':P,'Scale':2.6,'Detail':11,'Roughness':.72});f2=n.n('TexNoise',{'Vector':P,'Scale':.5,'Detail':5});n.bs(Base_Color=n.ramp(f1,(.30,(.007,.0068,.007)),(.75,(.045,.043,.043))),Roughness=n.ramp(f2,(.35,.42),(.65,.75)),Normal=n.n('Bump',{'Strength':.8,'Distance':.16,'Height':f1}))
line,n=M('line');n.bs(Base_Color=(0,0,0,1),Emission_Color=(1,1,1,1),Emission_Strength=E('LS',34.));
lampm,n=M('lamp');n.bs(Base_Color=(0,0,0,1),Emission_Color=(1,.80,.58,1),Emission_Strength=E('LP',260.))
wat,n=M('water');n.bs(Base_Color=(.0012,.0012,.0014,1),Roughness=E('WR',.012),IOR=1.33)
if E('RIP',0.)>0:P=n.n('NewGeometry');n.bs(Normal=n.n('Bump',{'Strength':E('RIP',0.),'Distance':.3,'Height':n.n('TexNoise',{'Vector':n.n('Mapping',{'Vector':P,'Scale':(.5,.5,.5)}),'Scale':1.4,'Detail':3})}))
bod,n=M('people');at=n.t.nodes.new('ShaderNodeAttribute');at.attribute_name='c';n.bs(Base_Color=at.outputs[0],Roughness=.72,Sheen_Weight=.25)
for k,p in enumerate(PATH):letter(k,LET[k],p,(polish,raw),line)
bpy.ops.mesh.primitive_plane_add(size=5000);bpy.context.object.data.materials.append(wat)
# ------------------------------------------------ broken rock at the feet: a few shapes, many copies
rocks=[]
for r in range(7):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1);o=bpy.context.object;m=o.data;c=rng.normal(size=(13,3));c/=np.linalg.norm(c,axis=1)[:,None];cut=rng.uniform(.45,.85,13)
    for v in m.vertices:
        p=np.array(v.co)
        for a,b in zip(c,cut):
            t=p@a-b
            if t>0:p=p-a*t
        p*=1+.07*noise.fractal(Vector(p*3+r*9),1.,2.,4);v.co=p
    m.materials.append(raw);rocks.append(m);bpy.data.objects.remove(o)
polys=[Polygon(outline(p,.4)) for p in PATH]
base=[(b.bounds[0],b.bounds[2]) for b in polys if b.bounds[1]<.6]
for i in range(E('ROCKS',520)):
    a,b=base[rng.integers(len(base))];x=rng.uniform(a-.6,b+.6);fr=rng.random()<.72;z=-(rng.random()**2.2)*5.5 if fr else TH+rng.random()*3;s=(.10+.85*rng.random()**3.2)*(1 if fr else 1.3)
    if fr and rng.random()<.5:x=rng.choice([a,b])+rng.normal()*.8
    o=obj('rock',rocks[rng.integers(7)]);o.location=(x,z,s*rng.uniform(-.25,.2));o.scale=(s*rng.uniform(.8,1.5),s*rng.uniform(.8,1.3),s*rng.uniform(.5,.9));o.rotation_euler=tuple(rng.uniform(0,6.3,3))
# ------------------------------------------------ people, the same figures as on Home
J=json.load(open('/home/claude/work/home/site/data/people.json'));FG={}
AL=[tuple(v*.45 for v in q) for q in [(.17,.10,.07),(.008,.008,.008),(.03,.03,.033),(.014,.014,.018),(.03,.03,.03),(.018,.018,.018)]]
for k,p in J.items():
    q=np.frombuffer(base64.b64decode(p['pos']),np.int16).reshape(p['rows'],p['n'],3)/12000;ix=np.frombuffer(base64.b64decode(p['idx']),np.uint16).reshape(-1,3);r=(p['clips'].get('standU') or p['clips']['stand'])[0];v=q[r];m=mesh(k,np.c_[v[:,0],-v[:,2],v[:,1]],ix,True);pt=np.frombuffer(base64.b64decode(p['part']),np.uint8);at=m.color_attributes.new('c','FLOAT_COLOR','POINT');col=np.array([(*AL[min(int(t+.5) if t<6 else 5,5)],1) for t in pt],float).ravel();at.data.foreach_set('color',col);m.materials.append(bod);FG[k]=(m,p.get('hand'))
KL=['m_shirt','f_long','f_bun','m_kurta'];KD=['m_hood','f_kurta','m_cap','f_bob'];HANDS=[]
yaw=math.radians(E('YAW',-36.));fov=math.radians(E('FOV',50.));cy=E('CY',1.75);tz=E('TZ',5.);half=649/2*K
def person(x,y,face,lit,s=1.):
    k=(KL if lit else KD)[rng.integers(4)];m,h=FG[k];o=obj('p',m);o.location=(x,y,0);o.rotation_euler=(0,0,face);o.scale=(s,)*3
    if lit:
        a=h[0];X,Y=a[0]*s,-(a[2]+.08)*s;c,q=math.cos(face),math.sin(face);p=(x+X*c-Y*q,y+X*q+Y*c,(a[1]+.10)*s);bpy.ops.mesh.primitive_uv_sphere_add(radius=.085,segments=12,ring_count=8,location=p);l=bpy.context.object;l.data.materials.append(lampm);group(l,'lamps');l.visible_shadow=False;HANDS.append(p)
crowd=[]
for i in range(E('CROWD',46)):
    x=rng.uniform(-half-6,half+6);y=-(3.2+16*rng.random()**1.6);
    if any(math.hypot(x-a,y-b)<1.1 for a,b in crowd):continue
    crowd.append((x,y));person(x,y,math.pi+rng.normal()*.5,rng.random()<.55,rng.uniform(.94,1.05))
# a few who stand further out in the water, closer to us
CLOSE=json.loads(os.environ.get('CLOSE','[]'))
# ------------------------------------------------ light: the last red of the day behind them, a cold high light that draws the edges
wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;t=wd.node_tree;nd=Nd.__new__(Nd);nd.t=t;bg=t.nodes['Background'];g=t.nodes.new('ShaderNodeTexCoord');sep=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(g.outputs['Generated'],sep.inputs[0]);mth=lambda op,a,b=0.:nd.n('Math',{0:a,1:b},operation=op)
sx=math.sin(-yaw+E('SUN',-.10));sy=math.cos(-yaw+E('SUN',-.10));dt=mth('ADD',mth('MULTIPLY',sep.outputs[0],sx),mth('MULTIPLY',sep.outputs[1],sy));zz=mth('ABSOLUTE',sep.outputs[2]);cl=nd.n('TexNoise',{'Vector':nd.n('Mapping',{'Vector':g.outputs['Generated'],'Scale':(2.2,2.2,13.)}),'Scale':1.6,'Detail':6});glow=mth('MULTIPLY',mth('POWER',mth('MAXIMUM',dt,0.),E('SP',22.)),mth('EXPONENT',mth('MULTIPLY',zz,-E('SH',5.5))));core=mth('MULTIPLY',mth('POWER',mth('MAXIMUM',dt,0.),E('CP',240.)),mth('EXPONENT',mth('MULTIPLY',zz,-16.)));band=mth('MULTIPLY',mth('EXPONENT',mth('MULTIPLY',zz,-26.)),mth('POWER',mth('MAXIMUM',dt,0.),3.));cc=nd.ramp(cl,(.35,.45),(.68,1.25));sum_=mth('MULTIPLY',mth('ADD',mth('MULTIPLY',glow,.34),mth('MULTIPLY',band,.30)),cc)
comb=nd.n('CombineColor',{0:mth('ADD',mth('ADD',sum_,mth('MULTIPLY',core,E('CO',.9))),.0009),1:mth('ADD',mth('ADD',mth('MULTIPLY',sum_,.022),mth('MULTIPLY',core,E('CO',.9)*.20)),.0009),2:mth('ADD',mth('ADD',mth('MULTIPLY',sum_,.032),mth('MULTIPLY',core,E('CO',.9)*.15)),.0011)});t.links.new(comb,bg.inputs[0]);bg.inputs[1].default_value=E('SKY',1.);wd.lightgroup='sky';VL.lightgroups.add(name='sky')
def area(loc,to,sx,sy,e,c,grp,gl=True):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;o.visible_glossy=gl;S.collection.objects.link(o);group(o,grp);return o
KY=E('KEY',.6);area((-95,-30,48),(0,0,5),6,60,90000*KY,(.92,.95,1),'key');area((30,60,40),(0,0,8),90,4,60000*KY,(1,.16,.14),'key',False);
# what the polished fronts mirror: a tall, very wide cloth of light in front of them, on the right. It never shows in the water
a1=2*(-math.degrees(yaw)) # the direction the fronts throw our look into
for off,wd_,h,ht,e in ((0,26,17,20,1.),(-34,10,30,34,.7),(30,16,9,8,.9)):
    t_=yaw+math.radians(off);R_=150.;area((-half*.1+math.sin(-t_)*R_,-math.cos(t_)*R_,h*1.6),(0,0,5),wd_*2.6,ht*1.6,E('CL',60000.)*e,(1,.97,.95),'cloth')
# ------------------------------------------------ camera: at eye level, far enough that the name just fills the width between A and B
cam=bpy.data.cameras.new('c');cam.sensor_fit='HORIZONTAL';cam.angle=fov;cam.clip_end=9000;co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;Aa,Bb=E('A',-.88),E('B',.86);D=130.;tx=0.;f=1/math.tan(fov/2)
R=np.array([math.cos(yaw),math.sin(yaw)]);Fw=np.array([-math.sin(yaw),math.cos(yaw)])
def px(x,y):q=np.array([x-pos[0],y-pos[1]]);return f*(q@R)/(q@Fw)
for _ in range(60):
    pos=np.array([tx,0])-Fw*D;l,r=min(px(-half,0),px(-half,TH)),px(half,0);D*=1+((r-l)/(Bb-Aa)-1)*.7;tx+=((l+r)/2-(Aa+Bb)/2)*half*.6
co.location=(pos[0],pos[1],cy);co.rotation_euler=(math.pi/2,0,yaw);cam.shift_y=E('SY',.0) # looks straight ahead: all letters stay upright
for along,side,lit in CLOSE:
    q=pos+Fw*along+R*side*along/f;person(q[0],q[1],math.pi+yaw+rng.normal()*.35,lit,1.)
json.dump({'pos':[pos[0],cy,-pos[1]],'yaw':yaw,'fov':fov,'shift':cam.shift_y,'w':W,'h':H,'hands':[[a,c,-b] for a,b,c in HANDS],'half':half,'cap':CAP},open(out+'.json','w'));print('D',D,'tx',tx,'hands',len(HANDS))
S.render.filepath=out+'.png'
if '-exr' in sys.argv:
    VL.use_pass_z=True;S.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(S.render.image_settings,'media_type') else None;S.render.image_settings.file_format='OPEN_EXR_MULTILAYER';S.render.filepath=out+'.exr'
if '-save' in sys.argv:bpy.ops.wm.save_as_mainfile(filepath=out+'.blend')
bpy.ops.render.render(write_still=True)
