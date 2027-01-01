# Modela a los dos perritos (formas suaves por distancia), los pinta y guarda malla + textura.
# uso: python3 perros.py a|b   ->  tex/perro_X.npz, tex/perro_X.png     (coordenadas de la cama: frente = -y, z=0 en la tarima)
import numpy as np,sys,math,bpy
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
from PIL import Image
W=sys.argv[1];VX=float(sys.argv[2]) if len(sys.argv)>2 else .0016
V=lambda *a:np.array(a,float)
def rot(yaw,pitch,roll=0): # marco de la cabeza: x derecha, y hocico, z arriba (columnas)
    y,p,r=map(math.radians,(yaw,pitch,roll));f=V(math.sin(y)*math.cos(p),-math.cos(y)*math.cos(p),math.sin(p));x=np.cross(f,V(0,0,1));x/=np.linalg.norm(x);z=np.cross(x,f)
    return np.stack([x*math.cos(r)+z*math.sin(r),f,z*math.cos(r)-x*math.sin(r)],1)
PR=[]
def cone(a,b,ra,rb,k=.02,fl=None):PR.append(('c',V(*a),V(*b),ra,rb,k,fl))
def ell(c,r,R=np.eye(3),k=.02,fl=None):PR.append(('e',V(*c),V(*r),R,None,k,fl))
def chain(ps,k=.02):
    q=[np.append(p,r_) for p,r_ in ps];q=[2*q[0]-q[1]]+q+[2*q[-1]-q[-2]];o=[]
    for i in range(1,len(q)-2):
        for t in(0,.33,.67):o.append(.5*(2*q[i]+(q[i+1]-q[i-1])*t+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*t*t+(3*q[i]-q[i-1]-3*q[i+1]+q[i+2])*t**3))
    ps=[(x[:3],x[3]) for x in o+[q[-2]]]
    for (a,ra),(b,rb) in zip(ps,ps[1:]):cone(a,b,ra,rb,k)
def sd(q,P):
    if q[0]=='c':
        _,a,b,ra,rb,_,_=q;ba=b-a;t=np.clip(((P-a)@ba)/(ba@ba),0,1);return np.linalg.norm(P-a-t[...,None]*ba,axis=-1)-(ra+(rb-ra)*t)
    _,c,r,R,_,_,_=q;L=(P-c)@R;k0=np.linalg.norm(L/r,axis=-1);k1=np.linalg.norm(L/r**2,axis=-1)+1e-9;return k0*(k0-1)/k1
def paw(p,d,s=1):
    d=V(*d);d/=np.linalg.norm(d);x=np.cross(d,V(0,0,1));x/=np.linalg.norm(x);p=V(*p)
    for i in(-1.5,-.5,.5,1.5):
        c=p+d*(.013-.003*abs(i))*s+x*i*.0068*s-V(0,0,.002);ell(c,V(.0046,.0105,.0068)*s,np.stack([x,d,V(0,0,1)],1),.0035);TOES.append((c+d*.0095*s-V(0,0,.0005),s))
    ell(p,V(.0135,.015,.0095)*s,np.stack([x,d,V(0,0,1)],1),.008)
TOES=[]
if W=='b': # el dorado de orejas altas: echado, cabeza en alto, patas sobre la orilla
    HC,HR=V(-.022,-.118,.272),rot(-14,-4,7)
    cone((.055,.125,.158),(.035,.02,.166),.062,.060,.03);cone((.035,.02,.166),(.0,-.072,.176),.060,.058,.03);ell((0,-.088,.165),(.046,.042,.055),k=.03)
    cone((0,-.080,.195),HC+HR@V(0,-.016,-.010),.052,.044,.03)
    for s in(-1,1):
        cx=.045;ell((cx+s*.060,.100,.142),(.030,.056,.046),rot(180+8*s,0),.018);cone((cx+s*.074,.125,.113),(cx+s*.076,.045,.108),.015,.012,.014);paw((cx+s*.077,.030,.109),(s*.15,-1,0))
        ell((s*.046,-.060,.158),(.022,.036,.045),k=.022);cone((s*.050,-.040,.122),(s*.044-.004,-.150,.131),.0175,.0125,.014);cone((s*.044-.004,-.150,.131),(s*.040-.006,-.212,.157),.0125,.0115,.008);paw((s*.040-.006,-.224,.160),(-.05,-1,-.05))
    chain([((.06,.175,.150),.020),((.105,.195,.150),.013),((.165,.170,.158),.010),((.205,.110,.165),.008),((.215,.060,.166),.0045)],.012)
    H=dict(sk=(.0415,.042,.0385),mz=((0,.020,-.013),(0,.044,-.0185),.0235,.0132),jw=((0,.012,-.022),(0,.036,-.0285),.0185,.0098),ck=(.0225,.013,-.014,.0215),eye=(.0235,.0300,-.0005,.0108),nose=(0,.0575,-.0130),ns=(.0074,.0048,.0054),ear=dict(b=(.0285,-.010,.0215),l=.068,w=.0255,out=(31,35),yaw=20,tip=(0,.25)))
else: # el de hocico canoso: enroscado, barbilla sobre la orilla
    HC,HR=V(-.022,-.150,.186),rot(-16,2,-6)
    chain([((.082,-.045,.150),.056),((.108,.030,.158),.060),((.055,.098,.164),.062),((-.030,.100,.166),.061),((-.090,.040,.163),.057),((-.095,-.030,.160),.053)],.03)
    ell((-.005,.030,.138),(.075,.070,.045),k=.03);cone((-.088,-.045,.158),HC+HR@V(0,-.018,-.008),.046,.032,.03)
    ell((.083,-.055,.152),(.040,.058,.050),rot(150,0),.014);cone((.060,-.100,.118),(-.005,-.096,.112),.0155,.0125,.012);paw((-.012,-.100,.113),(-1,-.25,0))
    cone((-.080,-.075,.135),(-.045,-.135,.150),.032,.024,.02);ell((-.085,-.060,.138),(.028,.040,.036),rot(20,0),.02);cone((-.060,-.080,.118),(.030,-.160,.120),.0165,.0125,.014);cone((.030,-.160,.120),(.050,-.198,.148),.0125,.0115,.008);paw((.053,-.208,.152),(.2,-1,-.05));cone((-.085,-.085,.125),(-.045,-.195,.140),.0165,.0120,.014);paw((-.040,-.207,.147),(.2,-1,-.05))
    chain([((.110,-.070,.135),.018),((.148,-.085,.146),.0125),((.176,-.045,.156),.011),((.190,.010,.157),.0095),((.190,.060,.156),.005)],.010)
    H=dict(sk=(.0430,.042,.0385),mz=((0,.020,-.013),(0,.042,-.0180),.0245,.0145),jw=((0,.012,-.022),(0,.035,-.0285),.0190,.0105),ck=(.0230,.013,-.014,.0220),eye=(.0245,.0300,-.0010,.0112),nose=(0,.0565,-.0120),ns=(.0076,.0048,.0055),ear=dict(b=(.0320,-.010,.0165),l=.062,w=.0250,out=(50,46),yaw=22,tip=(.25,-.9)))
# cuerpo más chico que la cabeza, como cachorro
BS=.74;A0=V(0,-.10,.10);sc_=lambda p:A0+(p-A0)*BS
PR=[(q[0],sc_(q[1]),sc_(q[2]) if q[0]=='c' else q[2]*BS,q[3]*BS if q[0]=='c' else q[3],None if q[4] is None else q[4]*BS,q[5]*BS,q[6]) for q in PR]
HC=sc_(HC)+(V(0,-.004,.016) if W=='a' else V(0,-.006,.022))
hp=lambda p:HC+HR@V(*p)
ex,ey,ez,er=H['eye']
nb=len(PR)
ell(HC,H['sk'],HR,.02);m=H['mz'];cone(hp(m[0]),hp(m[1]),m[2],m[3],.014);j=H['jw'];cone(hp(j[0]),hp(j[1]),j[2],j[3],.006)
cx,cy,cz,cr=H['ck']
for s in(-1,1):
    ell(hp((s*cx,cy,cz)),(cr,)*3,HR,.014);ell(hp((s*ex*.93,ey-.003,ez+.0005)),(er*1.38,er*1.16,er*1.22),HR,.007)
    ell(hp((s*.0065,m[1][1]+.001,m[1][2]-.003)),(.0085,.0115,.0085),HR,.006) # belfos
    e=H['ear'];a_=math.radians(e['out'][0]);cone(hp((s*e['b'][0]*.75,e['b'][1]-.012,e['b'][2]-.013)),hp((s*(e['b'][0]+math.sin(a_)*.012),e['b'][1]-.0165,e['b'][2]+math.cos(a_)*.012)),.0150,.0060,.016)
ell(hp((0,H['nose'][1]-.005,H['nose'][2])),(.0085,.006,.0068),HR,.005)
# ---- campo
lo=V(-.24,-.27,.085);hi=V(.25,.235,.37);n=np.ceil((hi-lo)/VX).astype(int);F=np.full(n,.05,'f')
ax=[lo[i]+np.arange(n[i])*VX for i in range(3)]
def box_(q):
    if q[0]=='c':a=np.minimum(q[1]-q[3],q[2]-q[4]);b=np.maximum(q[1]+q[3],q[2]+q[4])
    else:r=max(q[2]);a=q[1]-r;b=q[1]+r
    return a,b
def grid(a,b):
    i0=np.clip(((a-lo)/VX).astype(int),0,n);i1=np.clip(((b-lo)/VX).astype(int)+2,0,n);s=tuple(slice(x,y) for x,y in zip(i0,i1));return s,np.stack(np.meshgrid(*[ax[i][s[i]] for i in range(3)],indexing='ij'),-1)
for q in PR:
    k=q[5];a,b=box_(q);s,P=grid(a-.035,b+.035);d=sd(q,P);f=F[s];h=np.clip(.5+.5*(f-d)/k,0,1);F[s]=f*(1-h)+d*h-k*h*(1-h)
def cut(q,k): # resta suave
    a,b=box_(q);s,P=grid(a-.01,b+.01);d=-sd(q,P);f=F[s];h=np.clip(.5-.5*(f-d)/k,0,1);F[s]=f*(1-h)+d*h+k*h*(1-h)
for s in(-1,1):
    c=hp((s*(ex+.0025),ey+er*.85,ez));o=np.stack([HR@V(math.cos(.55*s),-math.sin(.55*s),0),HR@V(math.sin(.55*s),math.cos(.55*s),0),HR[:,2]],1)
    ell(c,(er*.98,er*.95,er*.62),o);cut(PR.pop(),.0015)
v,f,_,_=marching_cubes(F,0,spacing=(VX,)*3);v+=lo;f=f[:,::-1]
# ---- mallas en blender: cuerpo reducido, orejas, ojos, nariz
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mk(nm,v,f):
    me=bpy.data.meshes.new(nm);me.from_pydata(np.asarray(v).tolist(),[],np.asarray(f).tolist());me.update();o=bpy.data.objects.new(nm,me);sc.collection.objects.link(o);return o
o=mk('c',v,f);bpy.context.view_layer.objects.active=o
sm=o.modifiers.new('s','SMOOTH');sm.factor=.5;sm.iterations=3
# la cabeza conserva más detalle
L=(v-HC)@HR;g=o.vertex_groups.new(name='h');wt=np.clip((.085-np.linalg.norm(L-V(0,.02,0),axis=1))/.02,0,1)
for w_ in np.unique(np.round(wt,1)):g.add(np.nonzero(np.round(wt,1)==w_)[0].tolist(),float(1-.72*w_),'REPLACE')
d=o.modifiers.new('d','DECIMATE');d.ratio=19000/len(f);d.vertex_group='h';d.vertex_group_factor=1.;d.use_collapse_triangulate=True
e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();e.calc_loop_triangles()
bv=np.array([x.co[:] for x in e.vertices]);bf=np.array([t.vertices[:] for t in e.loop_triangles]);print('tris',len(f),'->',len(bf))
vol=np.einsum('ij,ij->i',bv[bf[:,0]],np.cross(bv[bf[:,1]],bv[bf[:,2]])).sum();bf=bf if vol>0 else bf[:,::-1];print('vol',vol)
E=H['ear'];parts=[(bv,bf,np.zeros((len(bv),3)))]
for s in(-1,1):
    ns_,nt=22,14;VV=[];A=[];i_=0 if s<0 else 1;tip=E['tip'][i_]
    a=math.radians(E['out'][i_]);yw=math.radians(E['yaw'])
    up=V(s*math.sin(a),-.10,math.cos(a));up/=np.linalg.norm(up);fw=V(s*math.sin(yw),math.cos(yw),0);fw-=up*(fw@up);fw/=np.linalg.norm(fw);sd_=np.cross(fw,up)
    for side in(1,-1):
        for i in range(ns_+1):
            u=i/ns_;w=E['w']*(np.interp(u,[0,.12,.3,.5,.7,.85,.95,1],[.86,.97,1,.95,.74,.48,.25,.03]))
            tw=tip*max(0,u-.45)**1.5*2.2
            for j in range(nt+1):
                t=2*j/nt-1;th=(.0013*(1-t*t)+.00025)*(1-.5*u);cup=.55*w*(t*t)*(1-.35*u)-.0035*math.sin(u*3.1)
                x=sd_*math.cos(tw)+fw*math.sin(tw);y=fw*math.cos(tw)-sd_*math.sin(tw)
                p=V(s*E['b'][0],E['b'][1],E['b'][2])+up*(u*E['l']-.008)+x*(t*w*(1-.12*t*t))+y*(cup+side*th)+V(s*.010*u*u,0,0)
                VV.append(HC+HR@p);A.append((1 if side>0 else 2,u,t))
    M=(ns_+1)*(nt+1);FF=[]
    for q in(0,1):
        for i in range(ns_):
            for j in range(nt):
                a_=q*M+i*(nt+1)+j;r=[a_,a_+1,a_+nt+2,a_+nt+1];r=r if q==0 else r[::-1];FF+=[(r[0],r[1],r[2]),(r[0],r[2],r[3])]
        
    VV=np.array(VV);FF=np.array(FF);nn=np.cross(VV[FF[0][1]]-VV[FF[0][0]],VV[FF[0][2]]-VV[FF[0][0]])
    if nn@(HR@fw)<0:FF=FF[:,::-1]
    parts.append((VV,FF,np.array(A)))
off=0;VA=[];FA=[];AA=[]
for a,b,c in parts:VA.append(a);FA.append(b+off);AA.append(c);off+=len(a)
VA=np.concatenate(VA);FA=np.concatenate(FA);AA=np.concatenate(AA)
o2=mk('p',VA,FA);o2.data.shade_smooth();bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=o2;o2.select_set(True)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(70),island_margin=.004);bpy.ops.object.mode_set(mode='OBJECT')
me=o2.data;UV=np.array([x.uv[:] for x in me.uv_layers[0].data]).reshape(-1,3,2);FA=np.array([p.vertices[:] for p in me.polygons]);VN=np.array([x.normal[:] for x in me.vertices])
# ---- textura: posición por texel
N=1024;PM=np.zeros((N,N,3));NM=np.zeros((N,N,3));AM=np.zeros((N,N,3));OK=np.zeros((N,N),bool)
for t in range(len(FA)):
    q=UV[t]*N-.5;x0,y0=np.maximum(np.floor(q.min(0)-1.5),0).astype(int);x1,y1=np.minimum(np.ceil(q.max(0)+1.5),N-1).astype(int);X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));a,b,c=q;D=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
    if abs(D)<1e-9:continue
    l0=((b[1]-c[1])*(X-c[0])+(c[0]-b[0])*(Y-c[1]))/D;l1=((c[1]-a[1])*(X-c[0])+(a[0]-c[0])*(Y-c[1]))/D;l2=1-l0-l1;mn=np.minimum(np.minimum(l0,l1),l2);inn=mn>-.001
    near=(mn>-.6)&~OK[Y,X]|inn;Yy,Xx=Y[near],X[near];l=np.stack([l0,l1,l2],-1)[near];l=np.clip(l,0,1);l/=l.sum(1,keepdims=True)
    PM[Yy,Xx]=l@VA[FA[t]];NM[Yy,Xx]=l@VN[FA[t]];AM[Yy,Xx]=l@AA[FA[t]];OK[Y[inn],X[inn]]=True
US=np.abs(PM).sum(2)>0;P=PM[US];Nn=NM[US];Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)+1e-9;A=AM[US]
# pelo: ruido arrastrado en la dirección del pelo
wf=np.zeros((len(P),3));ws=np.zeros(len(P))
for i,q in enumerate(PR):
    d=np.clip(sd(q,P),0,None);w=np.exp(-d/.006)
    if q[0]=='c':x=(q[2]-q[1]);x=x/np.linalg.norm(x)
    elif i>=nb:x=-HR[:,1]
    else:x=V(.9,.25,-.3) if W=='a' else V(.2,.9,-.35)
    if i>=nb:x=-HR[:,1]+HR[:,2]*.3
    wf+=w[:,None]*x;ws+=w
fl=wf/(ws[:,None]+1e-9)+V(0,0,-.25);er_=A[:,0]>.5;fl[er_]=HR[:,2]
fl-=Nn*(fl*Nn).sum(1,keepdims=True);fl/=np.linalg.norm(fl,axis=1,keepdims=True)+1e-9
rng=np.random.default_rng(4);Z=rng.random((96,96,96)).astype('f')
def lic(cell,L_,k=13):
    s=0
    for j in np.linspace(-1,1,k):s=s+map_coordinates(Z,((P+fl*j*L_)/cell).T,order=1,mode='grid-wrap')
    s=s/k;return (s-s.mean())/s.std()
fur=.65*lic(.0007,.0045)+.35*lic(.0016,.009);blot=map_coordinates(Z,(P/.022).T,order=3,mode='grid-wrap');blot=(blot-blot.mean())/blot.std()
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def mixc(C,h,w):return C+(hx(h)-C)*np.clip(w,0,1)[:,None]
h_=(P-HC)@HR;hx_,hy,hz=h_.T;head=ss(.075-np.linalg.norm(h_-V(0,.02,-.005),axis=1),0,.018)*(~er_);jit=fur*.0008+blot*.0014
def near(p,r0,r1,asp=(1,1,1)):return 1-ss(np.linalg.norm((h_-V(*p))*V(*asp),axis=1)+jit,r0,r1)
dn=-Nn[:,2];Pb=A0+(P-A0)/BS
if W=='b':
    C=np.repeat(hx('#BE8246')[None],len(P),0);C=mixc(C,'#A66C36',ss(Nn[:,2]+blot*.15,.5,1)*.55);C=mixc(C,'#D3A26B',ss(dn+blot*.12,-.1,.7)*.7)
    fr=ss(-(Pb[:,1]+.078)+jit*2,0,.03)*(Pb[:,2]<.27);C=mixc(C,'#D9B184',fr*.55*(1-head))  # pecho claro
    ch=1-ss(np.linalg.norm((Pb-V(-.002,-.125,.165))*V(1,1,.8),axis=1)+jit*3,.022,.040);C=mixc(C,'#F1E6DB',ch*(1-head)*(abs(Pb[:,0])<.045));C=mixc(C,'#E2B9A8',ch*ss(blot,.4,1.3)*.55*(1-head))
    C=mixc(C,'#C2864A',head*.8);C=mixc(C,'#A9703A',head*ss(hz,.012,.030)*.6)
    C=mixc(C,'#D8AE7C',near((0,.040,-.026),.016,.034)*.8);C=mixc(C,'#EFE3D3',near((0,.044,-.028),.013,.025)*.9)
    for s in(-1,1):C=mixc(C,'#DDB587',near((s*.016,.033,.0190),.002,.013,(.8,1,1.2))*.4);C=mixc(C,'#E0BC92',near((s*.026,.030,-.014),.003,.014)*.4)
    eyeC,rim,noseC,earI,toe='#1c120c','#1d1613','#171415','#B98070','#E9D9C6'
else:
    C=np.repeat(hx('#A67A50')[None],len(P),0);C=mixc(C,'#96602F',ss(Nn[:,2]+blot*.2,.45,1)*.55);C=mixc(C,'#CDA57A',ss(dn+blot*.12,-.1,.7)*.8)
    nk=ss(.10-np.linalg.norm(P-hp((0,-.01,-.055)),axis=1)+jit,.02,.07)*(1-head);C=mixc(C,'#CFAE88',nk*.6*ss(dn,-.5,.3))
    C=mixc(C,'#A06E42',head*.85);C=mixc(C,'#8C5630',head*ss(hz,.010,.030)*.8);C=mixc(C,'#7E4824',near((0,.030,.020),.002,.014)*.5)
    C=mixc(C,'#D3B793',head*ss(-hz+hy*.15+jit,.000,.014)*ss(hy,-.01,.02)*.8)
    C=mixc(C,'#EEE7DE',near((0,.048,-.020),.019,.034)*.93)
    for s in(-1,1):C=mixc(C,'#DCC7A8',near((s*.016,.033,.0190),.002,.014,(.8,1,1.2))*.55);C=mixc(C,'#E4D6C4',near((s*.030,.026,-.016),.004,.015)*.7)
    C=mixc(C,'#9A6A44',near((0,.056,.000),.003,.011,(1.3,.5,1))*.55)
    eyeC,rim,noseC,earI,toe='#3a2012','#3a241a','#43302a','#CFA590','#D8C0A2'
for s in(-1,1): # párpado oscuro y lagrimal
    e_=V(s*(ex+.002),ey+er*.5,ez);dd=np.linalg.norm((h_-e_)*V(1,.8,1.30),axis=1);C=mixc(C,rim,(1-ss(dd+jit*.25,er*.90,er*1.08))*(~er_))
y1=m[1][1];mw=np.exp(-((hz-(-.0245 if W=='b' else -.0258)+.0022*np.cos(hx_*260)*(hy>y1-.004)-abs(hx_)*.22)/.0011)**2)*ss(hy,y1-.026,y1-.006)*(~er_)*(Nn@HR[:,2]<.5);mw=mw*(1-ss(abs(hx_),.012,.0185));C=mixc(C,'#4a3026',mw*.7) # boca
C=mixc(C,noseC,near(H['nose'],.0078,.0100,(1,1,1.2))*.8)
C=mixc(C,'#35211a',np.exp(-(hx_/.0007)**2)*(hz<H['nose'][2]-.004)*(hz>-.0245)*(hy>y1+.004)*.7)
for c,s in TOES:
    d=np.linalg.norm(Pb-c,axis=1);C=mixc(C,toe,(1-ss(d+jit,.012,.026))*.5*(~er_));C=mixc(C,'#2b1e18',(1-ss(d,.0036,.0050))*.85)
if er_.any():
    u,t=A[er_,1],A[er_,2];inn=A[er_,0]<1.5;c=np.repeat(hx('#B47A42' if W=='b' else '#9A6840')[None],er_.sum(),0);c=mixc(c,earI,inn*(1-ss(abs(t)+blot[er_]*.05,.55,.95))*(1-ss(u,.72,.98))*.92);c=mixc(c,'#7d4a3c',inn*(1-ss(u,.05,.42))*(1-ss(abs(t),.2,.75))*.6);c=mixc(c,'#D9B48C',inn*ss(abs(t)+fur[er_]*.07,.78,.95)*.5);C[er_]=c
amp=np.where(er_,.045,.075);C=np.clip(C*(1+fur*amp+blot*.02)[:,None],0,1)
g_=C@V(.3,.59,.11);C=np.clip(g_[:,None]+(C-g_[:,None])*.76,0,1)*1.03;C=np.clip(C,0,1) # el pelo real es menos naranja
IM=np.zeros((N,N,3));IM[:]=C.mean(0);IM[US]=C;Image.fromarray((IM[::-1]*255+.5).astype('uint8')).save(f'/root/w/tex/perro_{W}.png')
eyes=[(hp((s*(ex-.0005),ey-.0014,ez)),er*1.0) for s in(-1,1)]
np.savez(f'/root/w/tex/perro_{W}.npz',v=VA,f=FA,uv=UV,eyes=np.array([(*c,r) for c,r in eyes]),eyeC=eyeC,noseC=noseC,nose=hp(H['nose']),ns=np.array(H['ns']),HR=HR,HC=HC)
