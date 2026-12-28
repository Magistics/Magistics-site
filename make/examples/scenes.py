# Example works for Spotlight, rendered with Blender (pip install bpy): a chair, three pots, a small rover, a tiny island. python scenes.py chair|pots|rover|island [samples]. The pictures go into the folder renders, then shoot.py puts the tag on them
import bpy,math,os,sys,random
from mathutils import Vector
R=math.radians;what=sys.argv[1];SM=int(sys.argv[2]) if len(sys.argv)>2 else 96
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=bpy.context
def srgb(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(n,c,rough=.5,metal=0,bump=None,speck=None,wood=None,emit=0,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=srgb(c);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12
    if emit:b.inputs['Emission Color'].default_value=srgb(c);b.inputs['Emission Strength'].default_value=emit
    N=t.nodes.new;L=t.links.new
    if wood:
        co=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=wood[1];w=N('ShaderNodeTexNoise');w.inputs['Scale'].default_value=3.2;w.inputs['Detail'].default_value=9;w.inputs['Distortion'].default_value=1.4;r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].color=srgb(c);r.color_ramp.elements[1].color=srgb(wood[0]);r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].position=.66
        L(co.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],w.inputs['Vector']);L(w.outputs['Fac'],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color'])
    if speck:
        co=N('ShaderNodeTexCoord');w=N('ShaderNodeTexNoise');w.inputs['Scale'].default_value=speck[1];w.inputs['Detail'].default_value=2;r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.645;e[1].position=.675;e[0].color=srgb(c);e[1].color=srgb(speck[0]);L(co.outputs['Object'],w.inputs['Vector']);L(w.outputs['Fac'],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color'])
    if bump:
        w=N('ShaderNodeTexNoise');w.inputs['Scale'].default_value=bump[0];w.inputs['Detail'].default_value=6;k=N('ShaderNodeBump');k.inputs['Strength'].default_value=bump[1];k.inputs['Distance'].default_value=.02;L(w.outputs['Fac'],k.inputs['Height']);L(k.outputs[0],b.inputs['Normal'])
    return m
def add(o,m=None,smooth=True,bev=0,seg=4):
    if m:o.data.materials.append(m)
    if bev:
        d=o.modifiers.new('b','BEVEL');d.width=bev;d.segments=seg;d.limit_method='ANGLE'
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    if bev:
        w=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def box(x,y,z,sx,sy,sz,m,bev=.01,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot);o=C.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return add(o,m,True,bev)
def rod(a,b,r1,r2,m,n=40,bev=0):
    a,b=Vector(a),Vector(b);d=b-a;bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r1,radius2=r2,depth=d.length,location=(a+b)/2);o=C.object;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');return add(o,m,True,bev,3)
def cyl(x,y,z,r,h,m,rot=(0,0,0),n=64,bev=.01):
    bpy.ops.mesh.primitive_cylinder_add(vertices=n,radius=r,depth=h,location=(x,y,z),rotation=rot);return add(C.object,m,True,bev)
def lathe(P,x,y,m,n=128,sub=2):
    V=[];F=[]
    for k in range(n):
        a=2*math.pi*k/n
        for r,z in P:V.append((r*math.cos(a),r*math.sin(a),z))
    q=len(P)
    for k in range(n):
        for i in range(q-1):F.append((k*q+i,((k+1)%n)*q+i,((k+1)%n)*q+i+1,k*q+i+1))
    me=bpy.data.meshes.new('l');me.from_pydata(V,[],F);o=bpy.data.objects.new('l',me);o.location=(x,y,0);S.collection.objects.link(o);C.view_layer.objects.active=o
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=1e-5);bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT');return add(o,m)
def curve(P,n=90):# a smooth line through points
    P=[P[0]]+P+[P[-1]];out=[]
    for i in range(1,len(P)-2):
        for t in[k/n*len(P) for k in range(int(n/len(P))+1)]:
            if t>=1:break
            a,b,c,d=P[i-1],P[i],P[i+1],P[i+2];out.append(tuple(.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    out.append(P[-2]);return out
def back(c,r=3.2,rough=.9):# a floor that bends up into a wall
    V=[];F=[];pts=[(-9,0)]+[(3+r*math.sin(a),r-r*math.cos(a)) for a in[math.pi/2*k/24 for k in range(25)]]+[(3+r,14)]
    for y,z in pts:V+=[(-16,y,z),(16,y,z)]
    for i in range(len(pts)-1):F.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('bk');me.from_pydata(V,[],F);o=bpy.data.objects.new('bk',me);S.collection.objects.link(o);add(o,mat('bk',c,rough))
def area(x,y,z,size,pw,to=(0,0,.6),c=(1,1,1),sy=None):
    d=bpy.data.lights.new('a','AREA');d.energy=pw;d.size=size;d.color=c
    if sy:d.shape='RECTANGLE';d.size_y=sy
    o=bpy.data.objects.new('a',d);o.location=(x,y,z);o.rotation_mode='QUATERNION';o.rotation_quaternion=(Vector(to)-Vector((x,y,z))).to_track_quat('-Z','Y');S.collection.objects.link(o)
def cam(p,to,lens=70,ortho=None,shift=(0,0)):
    d=bpy.data.cameras.new('c');d.lens=lens;d.sensor_fit='VERTICAL';d.sensor_height=36
    if ortho:d.type='ORTHO';d.ortho_scale=ortho
    d.shift_x,d.shift_y=shift;o=bpy.data.objects.new('c',d);o.location=p;o.rotation_mode='QUATERNION';o.rotation_quaternion=(Vector(to)-Vector(p)).to_track_quat('-Z','Y');S.collection.objects.link(o);S.camera=o
def world(c,k):
    w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=srgb(c);w.node_tree.nodes['Background'].inputs[1].default_value=k;S.world=w
W,H=800,1000
if what=='chair':
    back('#d9765a');oak=mat('oak','#d8a56a',.42,wood=('#a86f3c',(1.2,9,9)),bump=(40,.05));oak2=mat('oak2','#d8a56a',.42,wood=('#a86f3c',(9,9,1.2)),bump=(40,.05))
    # the seat: a soft square, a little hollow
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=48,y_subdivisions=48,size=1,location=(0,0,.46));o=C.object
    for v in o.data.vertices:
        x,y=v.co.x*2,v.co.y*2;k=(abs(x)**4.5+abs(y)**4.5)**(1/4.5);m=max(abs(x),abs(y))
        if k>1e-6:x,y=x*m/k,y*m/k
        r=min(1,(x*x+y*y)**.5);v.co=(x*.245*(1-.05*(y)),y*.235,-.018*(1-r**2)-.012*max(0,-y)**3)
    sd=o.modifiers.new('s','SOLIDIFY');sd.thickness=.034;sd.offset=-1;add(o,oak,True,.008,4)
    for sx in(-1,1):
        rod((sx*.175,-.16,.45),(sx*.225,-.215,0),.019,.0125,oak2);rod((sx*.17,.165,.45),(sx*.205,.235,0),.019,.0125,oak2)
        rod((sx*.185,.185,.44),(sx*.215,.275,.90),.0165,.0135,oak2,bev=.004)
        rod((sx*.200,-.187,.225),(sx*.187,.200,.225),.0095,.0095,oak2)
    rod((-.193,.01,.225),(.193,.01,.225),.0095,.0095,oak2)
    # three bent boards for the back
    for z,h,by in((.62,.050,.214),(.735,.054,.237),(.855,.070,.262)):
        V=[];F=[];n=40
        for k in range(n+1):
            t=k/n*2-1;x=t*.232;y=by+.052*(1-t*t);hh=h*(.5-.10*t**4)
            for zz,yy in((-hh,-.0065),(hh,-.0065+.006),(hh,.0065+.006),(-hh,.0065)):V.append((x,y+yy,z+zz))
        for k in range(n):
            for j in range(4):F.append((k*4+j,k*4+(j+1)%4,(k+1)*4+(j+1)%4,(k+1)*4+j))
        F+=[(0,1,2,3),(n*4+3,n*4+2,n*4+1,n*4)];me=bpy.data.meshes.new('s');me.from_pydata(V,[],F);o=bpy.data.objects.new('s',me);S.collection.objects.link(o);C.view_layer.objects.active=o;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT');add(o,oak,True,.004,3)
    area(-2.0,-2.2,3.0,1.6,150,(0,0,.4),(1,.95,.88));area(2.6,-1.2,1.6,2.2,26,(0,0,.5),(.86,.92,1));world('#ffd9c8',.42);cam((1.55,-2.75,1.18),(.015,.02,.452),86)
if what=='pots':
    back('#c9d2c4');cr=mat('cream','#efe6d3',.34,speck=('#7a5a3c',95),coat=.3);bl=mat('blue','#1f3f73',.20,coat=.6,bump=(26,.05));tc=mat('clay','#b4583a',.80,bump=(60,.14));dk=mat('dark','#22201e',.5)
    def pot(P,x,y,m,t=.012):
        P=curve(P,120);inn=[(max(.001,r-t),z) for r,z in reversed(P) if z>.03];lathe([(.001,P[0][1])]+P+inn+[(.001,.035)],x,y,m)
    pot([(.085,0),(.120,.05),(.172,.18),(.186,.30),(.150,.43),(.070,.52),(.050,.59),(.052,.66),(.076,.705)],-.10,.10,cr)
    pot([(.075,0),(.125,.03),(.182,.11),(.196,.19),(.166,.27),(.128,.305),(.134,.335)],.235,-.085,bl)
    pot([(.060,0),(.076,.02),(.098,.10),(.100,.155),(.086,.205),(.088,.225)],-.235,-.215,tc,.010)
    for a,l,b in((-.12,.40,.2),(.04,.50,.9),(.20,.34,2.2)):# three dry stems in the tall one
        p=[(-.10,.10,.55)];d=Vector((math.sin(a)*.8,math.cos(b)*.12,1)).normalized()
        for k in range(8):q=Vector(p[-1])+d*l/8;d=(d+Vector((math.sin(a)*.10,.01,-.03))).normalized();p.append(tuple(q))
        for i in range(8):rod(p[i],p[i+1],.0035,.0032,dk,12)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.021,location=p[-1]);o=C.object;o.scale=(.8,.8,1.7);add(o,mat('bud'+str(a),'#c9853f',.8))
    area(-1.9,-1.5,2.3,1.1,82,(0,0,.3),(1,.96,.9));area(2.4,-1.6,1.2,1.8,14,(0,0,.3),(.84,.92,1));world('#e9f0e6',.42);cam((.62,-2.85,1.06),(.01,.0,.545),70)
if what=='rover':
    back('#5f86a8');wh=mat('white','#f1efe8',.32,coat=.4);orr=mat('orange','#f0672b',.34,coat=.5);bk=mat('black','#15161a',.62,bump=(70,.1));gl=mat('glass','#0a0d12',.05,coat=1);st=mat('steel','#aab2ba',.28,1);le=mat('led','#7dffd0',.4,emit=7)
    box(0,0,.30,.44,.60,.17,wh,.045);box(0,-.02,.395,.36,.46,.05,orr,.022);box(0,-.302,.295,.26,.02,.085,bk,.012)
    for k in range(4):box(-.075+k*.05,-.316,.295,.026,.008,.018,le if k<3 else orr,.003)
    for sx in(-1,1):
        for y in(-.21,.02,.25):
            cyl(sx*.285,y,.125,.125,.095,bk,(0,R(90),0),72,.022);cyl(sx*.338,y,.125,.066,.012,orr,(0,R(90),0),48,.004);cyl(sx*.347,y,.125,.020,.014,st,(0,R(90),0),32,.003)
            for k in range(20):
                a=2*math.pi*k/20;box(sx*.285,y+math.cos(a)*.126,.125+math.sin(a)*.126,.094,.017,.012,bk,.003,(a+math.pi/2,0,0))
        rod((sx*.23,-.21,.20),(sx*.23,.02,.23),.014,.014,st);rod((sx*.23,.02,.23),(sx*.23,.25,.20),.014,.014,st)
    rod((0,-.10,.41),(0,-.11,.60),.026,.020,st);cyl(0,-.13,.70,.105,.17,wh,(R(90),0,0),96,.030);box(.0,-.02,.70,.12,.10,.12,orr,.03);box(.128,-.12,.70,.050,.11,.075,bk,.012);box(-.128,-.12,.70,.050,.11,.075,bk,.012)
    cyl(0,-.222,.70,.078,.030,bk,(R(90),0,0),96,.008);cyl(0,-.240,.70,.056,.014,gl,(R(90),0,0),96,.006);cyl(-.020,-.2475,.722,.011,.002,le,(R(90),0,0),32,0)
    box(0,.18,.436,.30,.20,.014,mat('panel','#16264f',.15,coat=1),.004,(R(-9),0,0));rod((.15,.24,.41),(.17,.27,.78),.0045,.0035,bk,16);bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.016,location=(.17,.27,.79));add(C.object,orr)
    area(-2.0,-2.0,2.7,1.5,120,(0,0,.3),(1,.97,.92));area(2.4,-1.4,1.4,2.0,24,(0,0,.3),(.8,.9,1));area(.4,2.2,2.6,1.2,40,(0,0,.5));world('#dceaf5',.42);cam((1.65,-2.65,1.22),(0,.0,.365),80)
if what=='island':
    W,H=1000,800;random.seed(7);world('#7ccfc9',1.0);gr=mat('grass','#8cc152',.85);g2=mat('grass2','#74ab42',.85);rk=mat('rock','#9b7a63',.9);r2=mat('rock2','#7d5f4d',.9);sn=mat('sand','#f0d79a',.95);wd=mat('wood','#8a5a36',.8);lf=mat('leaf','#2f8f63',.85);l2=mat('leaf2','#3fa873',.85);wl=mat('wall','#fff3e0',.8);rf=mat('roof','#e4572e',.7);wt=mat('water','#35b7c4',.10,coat=1);lm=mat('lamp','#ffd27a',.5,emit=9)
    def slab(r,z0,z1,m,r1=None,n=11,j=.16,seed=1):
        random.seed(seed);A=[2*math.pi*(k+random.uniform(-.25,.25))/n for k in range(n)];Q=[r*random.uniform(1-j,1+j) for _ in range(n)];r1=r if r1 is None else r1;V=[(Q[k]*math.cos(A[k]),Q[k]*math.sin(A[k]),z1) for k in range(n)]+[(Q[k]*r1/r*math.cos(A[k])*random.uniform(.85,1.1),Q[k]*r1/r*math.sin(A[k])*random.uniform(.85,1.1),z0) for k in range(n)];F=[tuple(range(n))]+[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)]+[tuple(range(2*n-1,n-1,-1))];me=bpy.data.meshes.new('i');me.from_pydata(V,[],F);o=bpy.data.objects.new('i',me);S.collection.objects.link(o);return add(o,m,False)
    slab(1.62,-.10,0,gr,1.58,13,.10,3);slab(1.60,-.55,-.10,rk,1.12,13,.10,3);slab(1.10,-1.15,-.55,r2,.34,11,.14,8)
    slab(.62,.0,.20,g2,.70,9,.12,5).location=(-.62,.48,0);slab(.34,.20,.40,gr,.42,8,.12,9).location=(-.72,.60,0)
    o=slab(.46,.004,.014,wt,.46,10,.10,12);o.location=(.62,-.62,0);o=slab(.56,.001,.006,sn,.56,10,.10,12);o.location=(.62,-.62,0)
    def tree(x,y,z,s,m):
        rod((x,y,z),(x,y,z+.16*s),.03*s,.025*s,wd,7)
        for k in range(3):
            bpy.ops.mesh.primitive_cone_add(vertices=7,radius1=(.20-.045*k)*s,radius2=0 if k==2 else .05*s,depth=.24*s,location=(x,y,z+(.24+.15*k)*s),rotation=(0,0,k*.5+x));add(C.object,m,False)
    for x,y,z,s,m in((-.95,-.35,0,1.15,lf),(-1.12,-.02,0,.85,l2),(-.66,-.72,0,.95,l2),(-.30,-1.10,0,.75,lf),(-.86,.62,.40,1.0,lf),(-.58,.76,.40,.8,l2),(.10,1.12,0,1.1,lf),(.52,1.05,0,.8,l2),(1.22,.35,0,1.0,lf)):tree(x,y,z,s,m)
    box(.42,.36,.17,.50,.40,.34,wl,.0);V=[(.12,.12,.34),(.72,.12,.34),(.72,.60,.34),(.12,.60,.34),(.12,.36,.60),(.72,.36,.60)];me=bpy.data.meshes.new('r');me.from_pydata(V,[],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)]);o=bpy.data.objects.new('r',me);S.collection.objects.link(o);add(o,rf,False)
    box(.42,.155,.12,.11,.02,.23,wd,0);box(.58,.155,.20,.08,.02,.08,lm,0);box(.26,.155,.20,.08,.02,.08,lm,0);box(.62,.46,.55,.07,.07,.20,rk,0)
    for k in range(5):box(.42-.05*k,.02-.11*k,.008,.12,.075,.016,rk,0,(0,0,.3*k))
    box(1.02,-.62,.05,.44,.13,.02,wd,0);[box(1.02+d,-.62,.02,.02,.15,.08,wd,0) for d in(-.18,.0,.18)]
    for x,y,s in((-.10,-.55,.10),(1.05,.0,.13),(-.42,-.12,.08),(.98,-.20,.07)):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=s,location=(x,y,s*.4));add(C.object,rk,False)
    for x,y,z,s in((-1.75,.55,1.0,.22),(1.35,1.75,.75,.24)):
        for k,(dx,q) in enumerate(((0,1),(.30,.72),(-.28,.66))):bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=s*q,location=(x+dx*s*4,y,z));o=C.object;o.scale=(1.25,.8,.62);add(o,mat('cl'+str(k)+str(x),'#ffffff',.9),False)
    d=bpy.data.lights.new('s','SUN');d.energy=3.6;d.angle=.03;d.color=(1,.94,.84);o=bpy.data.objects.new('s',d);o.rotation_euler=(R(48),R(8),R(-42));S.collection.objects.link(o);cam((6.2,-6.2,5.6),(.06,-.06,-.10),50,3.75)
r=S.render;r.resolution_x,r.resolution_y=W,H;r.film_transparent=False;c=S.cycles;c.samples=SM;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.max_bounces=6;c.use_denoising=True
try:c.denoiser='OPENIMAGEDENOISE'
except Exception as e:print('no denoiser',e)
S.view_settings.view_transform='AgX' if what!='island' else 'Standard';S.view_settings.look='AgX - Medium High Contrast' if what!='island' else 'None';S.view_settings.exposure=.25 if what!='island' else 0
r.image_settings.file_format='PNG';r.filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)),'renders',what+'.png');bpy.ops.render.render(write_still=True);print('done',what)
