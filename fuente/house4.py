import sys;sys.path.insert(0,'/root/w')
import lib,os
META={}
def _rec(fn,kind):
    import inspect;sig=inspect.signature(fn)
    def w(*a,**k):
        b=sig.bind(*a,**k);b.apply_defaults();nm=b.arguments['name'];new=nm not in lib.MATS;m=fn(*a,**k)
        if new:META[m.name]=dict(kind=kind,**{x:v for x,v in b.arguments.items() if x!='name'})
        return m
    return w
for _n in('mat','emis','texmat','wallpaint','tiles'):setattr(lib,_n,_rec(getattr(lib,_n),_n))
from lib import *
PAL=os.environ.get('PAL','')
BASEC='#EFE7DA #A3AB90 #B78269 #E9DDC7 #8C9779 #EBD5B6 #F3E6D2 #C39478 #B9795F #93A07F #F1E6D3 #CDA469 #97A286 #B56C49 #8F9A80 #A7AF95 #98A186 #C4714B #CF9A4B #D9A878'.split()
#       muro     acento  muro2   patio   gabin   madera  sofa    cama2   cojin1  cojin2  crema   cojin3  sofa2   maceta  acento2 loseta  loseta2 pelota1 pelota2 teca
PALS={'azul':'#ECEAE4 #9DB0BC #C9A57E #E6E0D3 #657987 #EBD5B6 #EFE8DC #A9B7C0 #6F8CA0 #C9A57E #F1EBDF #3F5668 #7892A5 #E8E0D2 #6F8CA0 #9DB0BC #8CA1AF #6F8CA0 #C9A57E #D9A878'.split(),
'terra':'#F2E6D3 #D8A98A #CDA27C #EFDCBF #9F6C59 #E6C9A2 #F4E8D3 #D2A05C #A5654F #CBA05C #F5E8D0 #7D7F52 #CF9B4C #A9553A #C98B4B #D8A98A #CB9778 #A9553A #D09A45 #CF9A68'.split(),
'bosque':'#E8E3D8 #6E8272 #8B6A50 #E3DBCB #36493E #8E7355 #E9E2D5 #8C8478 #9A5A3C #4F6656 #EDE6D9 #B08A5A #52695A #E4DCCD #4F6656 #6E8272 #60745F #9A5A3C #B08A5A #8E7355'.split()}
if PAL:
    _M=dict(zip(BASEC,PALS[PAL]));_s0=lib.srgb
    def srgb(h):return _s0(_M.get(h.upper(),h))
    lib.srgb=srgb
bpy.ops.wm.read_factory_settings(use_empty=True)
random.seed(3)
ROOM=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'all'
def on(*r): return ROOM=='all' or ROOM.replace('cuarto2','cuarto') in r
OAK=texmat('oak','ash_veneer',1.,tint='#EBD5B6',gray=.1,bright=1.6,bs=.15)
OAKV=texmat('oakv','ash_veneer',1.,tint='#EBD5B6',gray=.1,bright=1.6,bs=.15,rot=(0,math.pi/2,0))
WAL=texmat('walnut','black_walnut_veneer_02',1.2,bright=1.0,bs=.15)
TREAD=texmat('tread','cherry_veneer',1.2,tint='#D8BC9C',gray=.35,bright=1.05,rough=.35,bs=.1)
WHITE=wallpaint('white','#EFE7DA');CEIL=wallpaint('ceil','#F5F1E9',.08);SAGE=wallpaint('sagewall','#A3AB90');TERRA=wallpaint('terra','#B78269',.12,var=.07)
CREAM=wallpaint('cream','#E9DDC7',.35,45)
SAGEC=mat('sagecab','#8C9779',.42);BLACK=mat('black','#17171a',.38,.6);BLK=mat('blackp','#1c1b1b',.45);BRASS=mat('brass','#B98F52',.28,1);STEEL=mat('steel','#B9BABB',.28,1)
CERAM=mat('ceram','#F4F1EB',.16,Coat_Weight=.4);QUARTZ=mat('quartz','#EFEBE3',.2);BASEB=mat('base','#F3EFE7',.45)
FLOOR=tiles('floor','#BDBAB4','#C7C4BE','#9A968F',.4,.4,gap=.006,rough=.28,noise_col=.6,org=(0,-.04))
SOFA=texmat('sofa','cotton_jersey',.35,gray=1,tint='#F3E6D2',bright=2.0,bs=.5,bd=.0015,sheen=.25,rough=.95)
BOUCLE=texmat('boucle','curly_teddy_natural',.45,bright=1.15,bs=.8,bd=.0045,rough=.95,sheen=.3)
BOUCT=texmat('bouclet','curly_teddy_natural',.45,gray=.9,tint='#C39478',bright=1.3,bs=.9,bd=.008,rough=.95,sheen=.3)
def fab(n,c,b=1.9,s=.3,t='waffle_pique_cotton'):return texmat(n,t,s,gray=1,tint=c,bright=b,bs=.6,bd=.003,rough=.95,sheen=.2)
PT_=fab('p_terra','#B9795F');PS=fab('p_sage','#93A07F');PC=fab('p_cream','#F1E6D3');PM=fab('p_must','#CDA469')
LINEN=mat('linen','#F1E8D8',.9);_b=LINEN.node_tree.nodes['Principled BSDF']
def _lin():
    m=LINEN;t=N(m,'ShaderNodeBsdfTranslucent');t.inputs['Color'].default_value=srgb('#F6EAD6');x=N(m,'ShaderNodeMixShader');x.inputs[0].default_value=.45;L(m,_b.outputs[0],x.inputs[1]);L(m,t.outputs[0],x.inputs[2]);L(m,x.outputs[0],m.node_tree.nodes['Material Output'].inputs['Surface'])
_lin()
SHADE=mat('shade','#F5E7D0',.9,Emission_Color=srgb('#FFD9A8'),Emission_Strength=1.6)
GLASS=mat('glass','#ffffff',.02,Transmission_Weight=1,IOR=1.45)
WICK=texmat('wick','Wicker005',.35,tint='#E6CFAC',gray=.2,bright=1.35,bs=.8,bd=.004)
LED=emis('led','#FFCE93',9);DISC=emis('disc','#FFE0B8',7);SCREEN=mat('screen','#050506',.3,Specular_IOR_Level=.15);JAR=mat('jar','#eef3f0',.05,Alpha=.18)
JUTE=texmat('jute','Carpet016',.6,tint='#E2D6C2',gray=.55,bright=1.05,bs=1,bd=.006)
def pic(name,f,w,h,wx=False):
    if name in lib.MATS:return lib.MATS[name]
    m=mat(name,'#ffffff',.6);META[m.name]=dict(kind='art',file=f);t=N(m,'ShaderNodeTexImage');t.image=bpy.data.images.load(f'/root/w/tex/'+(PAL+'_' if PAL else '')+f);c=N(m,'ShaderNodeTexCoord');L(m,c.outputs['UV'],t.inputs[0]);L(m,t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);return m
def quad(vs,m):
    o=meshobj('q',vs,[(0,1,2,3)],m);u=o.data.uv_layers.new();[setattr(u.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))];return o
def frame(ax,p,c,z,w,h,art,sgn=1,fm=None):
    """framed art on wall plane; ax 'x' wall normal is x"""
    fm=fm or OAK;t=.025;d=.028*sgn
    def b(u0,u1,z0,z1,d0,d1,m):
        a=sorted((p+d0,p+d1));return box(a[0],u0,z0,a[1],u1,z1,m,.002) if ax=='x' else box(u0,a[0],z0,u1,a[1],z1,m,.002)
    b(c-w/2,c-w/2+t,z,z+h,0,d,fm);b(c+w/2-t,c+w/2,z,z+h,0,d,fm);b(c-w/2+t,c+w/2-t,z,z+t,0,d,fm);b(c-w/2+t,c+w/2-t,z+h-t,z+h,0,d,fm)
    q=p+.012*sgn;u0,u1=c-w/2+t,c+w/2-t
    if ax=='x' and sgn>0: vs=[(q,u1,z+t),(q,u0,z+t),(q,u0,z+h-t),(q,u1,z+h-t)];vs=[(q,u0,z+t),(q,u1,z+t),(q,u1,z+h-t),(q,u0,z+h-t)]
    elif ax=='x': vs=[(q,u1,z+t),(q,u0,z+t),(q,u0,z+h-t),(q,u1,z+h-t)]
    elif sgn>0: vs=[(u1,q,z+t),(u0,q,z+t),(u0,q,z+h-t),(u1,q,z+h-t)]
    else: vs=[(u0,q,z+t),(u1,q,z+t),(u1,q,z+h-t),(u0,q,z+h-t)]
    quad(vs,pic(art,art+'.png',w,h))
W=3.8;t=.14;H1=2.55;H2=2.36;YB=8.45
# ---------- shell
F=box(-t,5.5,-.1,W+t,14.25,0,FLOOR);F.data.transform(Matrix.Translation(F.location));F.location=(0,0,0);wallbox(2.95,4.25,-.1,W+.05,5.5,0,FLOOR);wallbox(-t,5.48,-.2,0,5.5,2.6,CREAM)
wallbox(-t,5.5,0,0,14.32,2.9,WHITE)                       # west
wallbox(W,4.2,0,W+t,9.3,2.9,WHITE);wallbox(W,9.3,0,W+t,11.11,1.0 if 0 else 2.9,TERRA if 1 else WHITE);wallbox(W,11.11,0,W+t,17.16,2.9,WHITE)
FW=(.45,1.65,.55,2.05);FD=(1.85,2.7,0,2.08)
wall('x',5.52,5.64,0,2.9,0,2.9,WHITE,[FW,FD])
wall('x',5.5,5.52,0,2.9,-.16,2.6,CREAM,[FW,FD])
BD=(3.07,3.73,0,2.05)
wall('x',5.96,6.1,2.86,W,0,2.9,WHITE,[BD]);wallbox(2.86,4.2,0,3.0,6.1,2.9,WHITE)
KP=[(0-.01,2.1,0,2.16)]
wall('x',11.04,11.18,0,W,0,2.9,WHITE,KP)
KW=(.65,1.75,1.0,2.05);KD=(2.4,3.25,-.1,2.1);KS=(3.34,3.72,1.1,2.05)
wall('x',14.18,14.32,-t,W,-.1,2.9,WHITE,[KW,KD,KS])
wallbox(0,5.64,H1,W,YB,2.9,CEIL);wallbox(0,YB,H2,W,9.5,2.9,CEIL);wallbox(0,9.5,H2,2.1,11.04,2.9,CEIL);wallbox(0,11.18,H2,W,14.18,2.9,CEIL)
# baseboards
for a in((0,5.64,0,.012,11.04,.09),(W-.012,6.1,0,W,9.5,.09),(0,11.18,0,.012,14.18,.09),(0,5.64,0,1.80,5.652,.09),(2.1,11.028,0,2.1,11.04,.09),(2.75,5.64,0,2.86,5.652,.09)):
    if a[3]>a[0]:box(*a,BASEB,.002)
# stairs
R=.185;SW=WHITE
for i in range(4): wallbox(2.1+.24*i,10.29,0,2.34+.24*i if i<3 else 3.06,11.04,(i+1)*R-.03,SW);box(2.08+.24*i,10.27,(i+1)*R-.03,2.34+.24*i,11.04,(i+1)*R,TREAD,.004)
def wed(P0,a0,a1,z,yc,thick=.2):
    import math as M
    def hit(a):
        dx,dy=M.cos(a),M.sin(a);ts=[]
        if dx>1e-6:ts.append((W-P0[0])/dx)
        if dy>1e-6:ts.append((11.04-P0[1])/dy)
        if dy<-1e-6:ts.append((9.5-P0[1])/dy)
        t_=min(ts);return(P0[0]+dx*t_,P0[1]+dy*t_)
    pts=[P0,hit(a0)];c=[a0,a1]
    for cx,cy in((W,11.04),(W,9.5)):
        an=M.atan2(cy-P0[1],cx-P0[0])
        if min(c)<an<max(c):pts.append((cx,cy))
    pts.append(hit(a1));prism(pts,z-thick,z-.03,SW);prism(pts,z-.03,z,TREAD)
q=math.pi/2
for k in range(3):wed((3.06,10.27),q-k*q/3,q-(k+1)*q/3,(5+k)*R,0)
for k in range(3):wed((3.06,10.27),-k*q/3,-(k+1)*q/3,(8+k)*R,0)
for j in range(4):
    x1=3.06-.24*j;z=(11+j)*R;box(x1-.24,9.5,z-.03,x1+.02,10.25,z,TREAD,.004)
def sof(x):return 1.70+(3.06-x)*.77
extr([(3.06,sof(3.06)),(2.1,sof(2.1)),(2.1,14*R-.03),(2.34,14*R-.03)]+[p for j in(2,1,0) for p in((3.06-.24*(j+1),(11+j)*R-.03),(3.06-.24*j,(11+j)*R-.03))],'y',9.5,10.25,SW)
extr([(2.1,2.6),(2.1,sof(2.1)),(3.06,sof(3.06)),(3.06,10*R-.2),(3.5046,10*R-.2),(3.5046,9*R-.2),(W,9*R-.2),(W,2.6)],'y',9.462,9.4995,WHITE)
# stairwell above
for a in((2.0,9.4,2.9,W+t,9.5,5),(2.0,11.04,2.9,W+t,11.18,5),(1.96,9.4,2.9,2.1,11.18,5),(W,9.4,2.9,W+t,11.18,5),(1.96,9.4,5,W+t,11.2,5.1)):wallbox(*a,WHITE)
light('AREA',(2.9,10.3,4.9),45,'#FFE6C8',.8)
for j in range(6):cyl((3.0-.15*j,9.53,2.0+.115*j),(3.0-.15*j,9.53,2.9),.008,BLACK,n=10)
# oak slat screen between nook and lower flight
if on('sala','sala2','perros','cocina','cocina2','refri','patio'):
    x=2.13
    while x<3.78:
        zt=sof(x)-.0 if x<3.06 else (1.63 if x<3.4 else 1.27)
        box(x,10.235,.15,x+.03,10.268,zt,OAKV,.003);x+=.062
    box(2.1,10.232,.15,3.8,10.27,.18,OAKV,.003)
# ---------- windows/doors
def window(ax,p,u0,u1,z0,z1,m=BLACK,mull=1,th=.035,glass=True):
    def b(a,b_,c,d):
        return box(a,p-.02,c,b_,p+.02,d,m,.002) if ax=='x' else box(p-.02,a,c,p+.02,b_,d,m,.002)
    b(u0,u0+th,z0,z1);b(u1-th,u1,z0,z1);b(u0+th,u1-th,z0,z0+th);b(u0+th,u1-th,z1-th,z1)
    for i in range(mull):
        c=u0+(u1-u0)*(i+1)/(mull+1);b(c-th/2,c+th/2,z0+th,z1-th)
def arch(x0,x1,z1,rise,y0,y1,m):
    c=(x0+x1)/2;hw=(x1-x0)/2;n=24
    pr=[(c+hw*math.cos(math.pi*i/n),z1-rise+rise*math.sin(math.pi*i/n)) for i in range(n+1)]
    for s in(0,1):
        half=pr[:n//2+1] if s==0 else pr[n//2:];k=(x1,z1+.01) if s==0 else (x0,z1+.01)
        pts=half+([(c,z1+.01),k] if s==0 else [k,(c,z1+.01)]);pts=pts if s==0 else half+[k,(c,z1+.01)]
        extr(pts,'y',y0,y1,m)
arch(.45,1.65,2.05,.36,5.52,5.645,WHITE);arch(.45,1.65,2.05,.36,5.495,5.52,CREAM)
window('x',5.56,.45,1.65,.55,2.06,mull=1)
for z in(1.0,1.45):box(.45,5.545,z-.012,1.65,5.575,z+.012,BLACK)
window('x',14.25,.65,1.75,1.0,2.05,mat('alu','#2a2a2b',.4,.7),1);window('x',14.25,3.34,3.72,1.1,2.05,MATS['alu'],0)
box(.42,5.63,.52,1.68,5.72,.55,OAK,.004);box(.6,14.06,.97,1.8,14.2,1.0,OAK,.004)
def door(ax,u0,u1,z1,p,m,hand=1,deg=0,catflap=False):
    g=[box(u0+.005,p-.02,.008,u1-.005,p+.02,z1-.005,m,.003)]
    for i in range(1,5):box(u0+.06,p-.024,z1*i/5-.004,u1-.06,p+.024,z1*i/5+.004,BLACK)
    hx=u1-.08 if hand>0 else u0+.08
    for s in(-1,1):cyl((hx,p+s*.02,1.0),(hx,p+s*.07,1.0),.011,BRASS);cyl((hx,p+s*.065,1.0),(hx-hand*.12,p+s*.065,1.0),.009,BRASS)
    if catflap:
        for s in(-1,1):box(u0+.3,p+s*.022-.006,.06,u0+.52,p+s*.022+.006,.34,mat('flap','#d9d6cf',.3),.004)
DOORM=mat('doorm','#23231F',.45)
if ROOM=='all':
    with Group((1.87,5.62,0),0) as _g:
        door('x',0,.85,2.08,0,DOORM,1,catflap=True)
    _g.e.rotation_euler=(0,0,math.radians(88))
    with Group((3.74,6.12,0),0) as _g:
        door('x',-.66,0,2.05,0,DOORM,-1)
    _g.e.rotation_euler=(0,0,math.radians(-88))
else:door('x',1.85,2.7,2.08,5.58,DOORM,1,catflap=True)
if on('bano','sala3'):pass
else:door('x',3.07,3.73,2.05,6.06,DOORM,-1)
def pot(x,y,r,h,m,taper=.75):return lathe([(0,0),(r*taper,0),(r,h),(r*.92,h),(r*.9,h-.03),(0,h-.03)],m,(x,y,0))
SOIL=mat('soil','#2b2018',1);POTW=mat('potw','#E8E1D4',.7);POTT=wallpaint('pott','#B56C49',.2,40);POTB=mat('potb','#2c2b2a',.6);POTS=mat('pots','#8f9a80',.55)
def cala(x,y,z=0,s=1,which='_a',rz=0):asset('nature/calathea_orbifolia_01',(x,y,z),rz,s,[which],center=True)
def pach(x,y,z,s=1,v='d',rz=0):asset('nature-3/pachira_aquatica_01',(x,y,z),rz,s,['bark_'+v,'leaves_'+v],center=True)
def drum(x,y,z,r,h,m=None,pw=8):lathe([(r,0),(r,h)],m or SHADE,(x,y,z),solid=.003);light('POINT',(x,y,z+h/2),pw,'#FFCB94',.05)
def spot(x,y,z,p=9):lathe([(0,0),(.045,0)],DISC,(x,y,z-.003),n=24);lathe([(.045,-.004),(.06,-.004),(.06,0)],BASEB,(x,y,z),n=24);light('SPOT',(x,y,z-.02),p*3,'#FFD3A0',.04,spot=110)
def macrame(x,y,zc,ztop,r=.12,h=.17,m=None,kind='pach',s=.5,rz=0):
    """hanging planter: pot base at zc, ceiling ztop"""
    m=m or POTW;RP=mat('rope','#E9DCC4',.9)
    lathe([(0,0),(r*.72,0),(r*.95,h*.55),(r,h),(r*.92,h),(r*.9,h-.02),(0,h-.02)],m,(x,y,zc));lathe([(0,h-.022),(r*.9,h-.022)],SOIL,(x,y,zc))
    for k in range(4):
        a=math.pi/4+k*math.pi/2;c,q_=math.cos(a),math.sin(a);tube([(x,y,zc-.02),(x+c*r*.8,y+q_*r*.8,zc+.005),(x+c*r*1.06,y+q_*r*1.06,zc+h),(x+c*.03,y+q_*.03,zc+h+.42),(x,y,zc+h+.5)],.004,RP)
    cyl((x,y,zc+h+.48),(x,y,ztop),.004,RP);lathe([(0,-.03),(.03,-.03),(.03,0)],BRASS,(x,y,ztop));lathe([(0,0),(.012,0),(.02,-.05),(.022,-.13),(0,-.13)],RP,(x,y,zc-.01))
    if kind=='pach':pach(x,y,zc+h-.05,s,'c',rz)
    elif kind=='fern':asset('nature/fern_02',(x,y,zc+h-.02),rz,s,['fern_02_b'],center=True)
    elif kind:cala(x,y,zc+h-.03,s,'_b',rz)
def shelf(ax,p,u0,u1,z,d,m=None,th=.03):
    m=m or OAK
    if ax=='x+':box(p,u0,z,p+d,u1,z+th,m,.003)
    elif ax=='x-':box(p-d,u0,z,p,u1,z+th,m,.003)
    elif ax=='y-':box(u0,p-d,z,u1,p,z+th,m,.003)
    else:box(u0,p,z,u1,p+d,z+th,m,.003)
def hungchair(y,z,m,x=.0):
    """folding chair hung flat on west wall"""
    for s_ in(-1,1):cyl((x+.05,y+s_*.20,z),(x+.05,y+s_*.17,z+.86),.013,OAKV);cyl((x+.085,y+s_*.165,z+.02),(x+.085,y+s_*.165,z+.62),.012,OAKV)
    for k in range(3):box(x+.04,y-.18,z+.62+.075*k,x+.06,y+.18,z+.675+.075*k,m,.004)
    box(x+.078,y-.155,z+.10,x+.098,y+.155,z+.52,m,.01)
    for s_ in(-1,1):cyl((x,y+s_*.09,z+.83),(x+.09,y+s_*.09,z+.83),.008,BLACK);cyl((x+.09,y+s_*.09,z+.83),(x+.09,y+s_*.09,z+.86),.008,BLACK)
# ---------- SALA
def sillon(m,cj,wd=.80):
    # respaldo envolvente sobre patas delgadas; frente = -y
    R=wd/2;n,k=64,20;v=[];f=[];A=math.radians(128)
    for i in range(n+1):
        t=i/n;a=-A+2*A*t;e=abs(2*t-1);top=.76-.20*(e**2.2);bot=.20;th=.055;en=max(0,min(1,(1-e)/.06));en=(1-(1-en)**2)**.5
        c=Vector((math.sin(a)*(R-th)*1.0,math.cos(a)*(R-th)*.97,0))
        for j in range(k):
            b=2*math.pi*j/k;cs,sn=math.cos(b),math.sin(b);sq=lambda x,p:math.copysign(abs(x)**p,x)
            rr=th*sq(cs,.75)*max(.25,en);z=(top+bot)/2+(top-bot)/2*sq(sn,.38)*(.90+.10*en);q_=c*(1+(rr+.05*(z-bot)*.6)/(R-th));v.append((q_.x,q_.y,z))
    for i in range(n):
        for j in range(k):f.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
    f.append(tuple(range(k))[::-1]);f.append(tuple(n*k+j for j in range(k)));meshobj('sillon',v,f,m,True)
    def disc(r0,z0,z1,rd,yy,sy):
        pr=[(0,z0),(r0-rd,z0)]+[(r0-rd+rd*math.sin(u*q/8),z0+rd-rd*math.cos(u*q/8)) for u in range(1,9)]+[(r0-rd+rd*math.cos(u*q/8),z1-rd+rd*math.sin(u*q/8)) for u in range(0,9)]+[(r0*.5,z1+.012),(0,z1+.016)]
        o=lathe(pr,m,(0,yy,0),n=56,sy=sy,name='sillon2')
    disc(R-.075,.19,.30,.03,-.01,1.0);disc(R-.085,.30,.45,.055,-.045,1.05)
    for sx in(-1,1):
        for y in(-.22,.20):cyl((sx*.21,y,.20),(sx*.27,y*1.22,0),.016,OAKV,.010)
    place(pillow(.38,.14,cj,61,.30),(.02,.135,.585),(68,0,6))
def sofa(m,wd=2.0,dp=.92,nc=2):
    # local: x along width, front = -y
    box(-wd/2+.06,-dp/2+.05,.17,wd/2-.06,dp/2-.03,.26,m,.03)
    for sx in(-1,1):
        for y in(-dp/2+.1,dp/2-.1):cyl((sx*(wd/2-.12),y,0),(sx*(wd/2-.14),y,.19),.014,OAKV,.02)
        place(soft(.17,dp-.02,.40,m,.06,.012,.004,seed=sx+2),(sx*(wd/2-.085),0,.38))
    cw=(wd-.36)/nc
    for i,sx in enumerate([2*k-(nc-1) for k in range(nc)]):
        place(soft(cw,.72,.17,m,.05,.03,.008,seed=4+i),(sx*cw/2,-.08,.335))
        place(soft(cw-.02,.2,.46,m,.07,.045,.012,seed=7+i),(sx*cw/2,.25,.60),(-12,0,0))
    place(soft(wd-.1,.15,.58,m,.05,.01,.004,seed=9),(0,dp/2-.09,.47))
def dogbed(m,inner,r=.31,seed=0):
    # donut: lumpy torus + cushion
    v=[];f=[];n,k=96,24;Rr=.072
    for i in range(n):
        a=2*math.pi*i/n;s=1-.16*math.exp(-((a-4.71)/.35)**2)*1.6
        for j in range(k):
            b=2*math.pi*j/k;rr=Rr*(1+.10*noise.noise(Vector((math.cos(a)*3+seed,math.sin(a)*3,b*.4))))*(1+.03*math.sin(a*14+seed))
            v.append(((r-Rr+rr*math.cos(b))*math.cos(a),(r-Rr+rr*math.cos(b))*math.sin(a),max(.004,.080*s+rr*s*.95*math.sin(b))))
        for j in range(k):f.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
    meshobj('bed',v,f,m,True)
    lathe([(0,.10),(.08,.102),(.16,.095),(.22,.07),(.24,.03),(.24,.004)],inner,n=48)
exec(open('/root/w/perros_mesh.py').read())
def bowl(x,y,z,r=.07,fill=None):
    lathe([(0,.004),(r*.8,.004),(r*1.08,.0),(r,.055),(r*1.02,.058),(r*.94,.055),(r*.8,.012),(0,.01)],STEEL,(x,y,z))
    if fill:lathe([(0,.045),(r*.93,.043)],fill,(x,y,z))
KIB=wallpaint('kib','#7A4B2A',1,160);WATER=mat('water','#dfeef2',.02,Transmission_Weight=.9,IOR=1.33)
if on('sala','sala2','perros','cocina','cocina2','refri','patio'):
    # rug
    q0=box(.72,6.95,0,2.72,8.95,.014,JUTE,.005)
    o=quad([(.86,7.1,.016),(2.58,7.1,.016),(2.58,8.8,.016),(.86,8.8,.016)],pic('rug','rug.png',1,1))
    o.data.uv_layers[0].data[0].uv=(0,0);b=MATS['rug'];bump(b,img(b,tex('Carpet014','disp'),coords(b,2.5),True),1,.006);MATS['rug'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.95
    with Group((3.32,7.85,0),90) as g:pass
    with Group((.93,6.31,0),180):
        sofa(fab('sofa2','#97A286',1.9,.25,'cotton_jersey'),1.62)
        place(pillow(.44,.16,PC,21),(-.50,.02,.62),(68,6,12));place(pillow(.44,.16,PT_,22),(.50,.02,.62),(68,-6,-12))
    with Group((.70,9.10,0),42):sillon(fab('sillon','#CDA469',1.75,.3,'cotton_jersey'),PC)
    for x,y,m,s_ in((.27,7.42,BOUCT,31),(.27,8.0,BOUCLE,32)):place(soft(.42,.42,.34,m,.075,.015,.003,s_),(x,y,.175))
    with Group((3.32,7.88,0),-90):
        sofa(SOFA,2.3,nc=3)
        place(pillow(.46,.17,PT_,1),(-.80,.02,.63),(68,8,14));place(pillow(.42,.15,PC,2),(-.54,-.06,.60),(62,-10,-6));place(pillow(.46,.17,PS,3),(.79,.02,.63),(68,-6,-14));place(pillow(.5,.13,PM,4,.3),(.50,-.08,.545),(60,0,8))
        # throw over seat front
        n=40;k=16;v=[];f=[];pr=[(.17,.80),(.14,.62),(.06,.475),(-.1,.462),(-.3,.458),(-.42,.44),(-.462,.37),(-.47,.29),(-.472,.21)]
        import bisect
        ds=[0];[ds.append(ds[-1]+math.dist(a,b_)) for a,b_ in zip(pr,pr[1:])]
        for i in range(n+1):
            s=ds[-1]*i/n;a=min(bisect.bisect_right(ds,s)-1,len(pr)-2);u=(s-ds[a])/(ds[a+1]-ds[a]);y=pr[a][0]*(1-u)+pr[a+1][0]*u;z=pr[a][1]*(1-u)+pr[a+1][1]*u
            for j in range(k+1):
                x=.02+.36*(j/k-.5)+.02*noise.noise(Vector((i*.12,j*.3,2)));w=.012*math.sin(j*1.3+i*.05)+.01*noise.noise(Vector((i*.2,j*.5,9)));v.append((x+.05*i/n,y-abs(w)*.8,z+abs(w)+.012))
        for i in range(n):
            for j in range(k):f.append((i*(k+1)+j,i*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j))
        o=meshobj('throw',v,f,PT_,True);o.modifiers.new('s','SOLIDIFY').thickness=.008
    # coffee table: two round nesting tables
    for x,y,r,h,m in((1.78,7.85,.40,.38,OAK),):
        lathe([(0,h-.03),(r-.01,h-.03),(r,h-.02),(r,h-.006),(r-.006,h),(0,h)],m,(x,y,0),n=72)
        cyl((x,y,.012),(x,y,h-.03),.035,BLACK);lathe([(0,0),(.17,0),(.17,.008),(.03,.018),(0,.018)],BLACK,(x,y,.014))
    asset('decor-and-art/ceramic_vase_02',(1.66,7.95,.38),0,.62);BR=mat('stem','#6b4a30',.9)
    LEAFE=mat('euc','#7E8F77',.7)
    for i in range(9):
        a=i*2.4;l=.30+.05*(i%3);p=Vector((1.66,7.95,.55));e=p+Vector((.16*math.cos(a),.16*math.sin(a),l));tube([p,(p+e)/2+Vector((0,0,.05)),e],.0025,BR)
        for j in range(9):
            c=p.lerp(e,.25+.75*j/8)+Vector((0,0,.05*math.sin(math.pi*(.25+.75*j/8))))
            for s_ in(-1,1):
                w=lathe([(0,0),(.018,.001),(.022,.0)],LEAFE,n=10);w.location=c+Vector((-math.sin(a)*s_*.022,math.cos(a)*s_*.022,.004));w.rotation_euler=(random.uniform(-.9,.9),random.uniform(-.9,.9),0)
    for i,(c,z) in enumerate((('#C9B79C',0),('#8f9a80',.022))):box(1.80,7.58,.38+z,2.0,7.72,.40+z,mat('bk%d'%i,c,.6),.002)
    asset('food-and-kitchen/wooden_bowl_02',(1.93,8.0,.38),0,1.1)
    # TV wall: slats + console
    box(.0,6.98,.0,.012,9.02,H1 if 0 else 2.55,WAL)if 0 else None
    y=6.80
    while y<8.63:
        box(.012,y,.02,.036,y+.028,2.53,OAKV,.003);y+=.045
    box(0,6.78,0,.012,8.66,2.55,mat('felt','#24211e',.95))
    box(.037,6.90,.44,.40,8.54,.70,SAGEC,.006);box(.037,6.89,.70,.42,8.55,.725,OAK,.004)
    for k in range(3):
        a=6.90+.5467*k;box(.40,a+.004,.447,.418,a+.543,.695,SAGEC,.003);box(.414,a+.19,.685,.424,a+.35,.697,BRASS,.002)
    box(.08,6.95,.432,.10,8.50,.44,LED);light('AREA',(.12,7.72,.425),2.2,'#FFC98C',.03,(0,0,0),sy=1.3)
    box(.045,6.834,.93,.085,8.606,1.93,BLACK,.004);box(.0851,6.842,.938,.0855,8.598,1.922,SCREEN)
    box(.13,7.25,.725,.22,8.19,.785,BLK,.008) # barra de sonido
    light('AREA',(.06,7.72,.91),2.2,'#FFC98C',1.6,(0,25,0),sy=.02)
    asset('nature-5/potted_plant_04',(.25,7.03,.725),0,.8);asset('food-and-kitchen/wooden_bowl_02',(.24,8.38,.725),0,.9)
    # plant corner by TV
    # wall bay: floating shelves, hung folding chairs for guests
    for z in(1.62,1.96):
        shelf('x+',0,9.25,10.75,z,.22)
    asset('office-and-stationery/book_encyclopedia_set_01',(.12,9.5,1.65),90,.8,['book01','book02','book03','book04','book05']);asset('decor-and-art/ceramic_vase_04',(.12,9.95,1.65),20,.75)
    asset('nature-5/potted_plant_02',(.12,10.45,1.65),0,.34);asset('containers-and-storage/wicker_basket_02',(.12,9.55,1.99),0,.62,['base']);asset('decor-and-art/ceramic_vase_01',(.12,10.05,1.99),0,.5);asset('nature-5/potted_plant_04',(.12,10.5,1.99),0,.8)
    for y_,m in((9.5,PT_),(10.0,PC),(10.5,PS)):hungchair(y_,.62,m)
    # entry: shelf, hooks, bag, leashes on the bath wall (faces the sala)
    box(2.835,5.70,1.50,2.86,6.08,1.58,OAK,.003);shelf('x-',2.86,5.70,6.08,1.78,.16)
    asset('containers-and-storage/wicker_basket_02',(2.78,5.9,1.81),0,.5,['base'])
    for i,m in enumerate((PT_,PS)):
        y_=5.76+.07*i;cyl((2.835,y_,1.54),(2.79,y_,1.54),.007,BLACK);tube([(2.80,y_,1.54),(2.805,y_-.02,1.25),(2.80,y_,1.02),(2.805,y_+.02,1.25),(2.795,y_+.004,1.535)],.006,m)
    cyl((2.835,5.98,1.54),(2.78,5.98,1.54),.007,BLACK);place(soft(.08,.26,.30,PM,.03,.02,.006,71),(2.79,5.98,1.08));tube([(2.79,5.90,1.2),(2.785,5.98,1.545),(2.79,6.06,1.2)],.007,PM)
    # art over sofa
    frame('x',W,7.42,1.28,.56,.75,'art1',-1);frame('x',W,8.2,1.28,.56,.75,'art2',-1)
    # reading nook at window
    #asset('furniture/mid_century_lounge_chair',(.62,6.42,0),140 if 0 else 35+180-60+0,.86)
    curtain(.06,.46,5.74,.14,2.32,LINEN,7,.035,seed=1);curtain(1.52,1.84,5.74,.14,2.32,LINEN,6,.035,seed=5)
    cyl((.02,5.74,2.36),(1.84,5.74,2.36),.011,BLACK)
    lathe([(0,0),(.13,0),(.13,.015),(.012,.02),(0,.02)],BLACK,(.2,7.0-.05,0)) if 0 else None
    cyl((0,6.45,1.50),(.17,6.45,1.50),.009,BLACK);cyl((0,6.45,1.50),(.012,6.45,1.50),.05,BLACK);drum(.17,6.45,1.46,.12,.19,pw=6)
    # entry: bench? hooks + mirror
    box(1.82,5.75,0.004,2.72,6.3,.014,fab('mat','#8d7a62',1.3,.25),.004)
    # ceiling lights
    lathe([(0,-.13),(.235,-.13),(.235,0)],SHADE,(1.9,7.4,H1),n=64);light('POINT',(1.9,7.4,H1-.3),24,'#FFCF9A',.2)
    for x,y in((1.0,9.4),(1.0,10.5),(2.6,8.95)):spot(x,y,H2,5)
    for x,y in((.9,6.3),(2.6,6.7)):spot(x,y,H1,5)
    # DOG NOOK
    box(2.11,9.54,.15,3.79,10.225,.19,OAK,.006);box(2.13,9.56,.143,3.77,9.57,.15,LED);light('AREA',(2.95,9.75,.14),1.2,'#FFC98C',1.5,(0,0,0),sy=.03)
    with Group((2.80,9.88,.19),12):dogbed(BOUCLE,PT_,.30,1)
    with Group((3.42,9.88,.19),-20):dogbed(BOUCT,PC,.33,5)
    with Group((2.80,9.88,.19),-16):perro('a')
    with Group((3.42,9.88,.19),-24):perro('b')
    bowl(2.29,9.72,.192,.075,KIB);bowl(2.29,9.98,.192,.075,WATER)
    shelf('x-',W,9.12,9.46,.92,.22);asset('containers-and-storage/wicker_basket_01',(3.68,9.29,.95),90,.7)
    for i,(c,x,y) in enumerate((('#C4714B',3.66,9.27),('#8f9a80',3.71,9.33),('#CF9A4B',3.68,9.22))):lathe([(0,-.035),(.02,-.03),(.035,0),(.02,.03),(0,.035)],mat('ball%d'%i,c,.8),(x,y,1.05))
    frame('x',W,9.86,.68,.34,.44,'art3',-1)
    # leash hooks on the sala side of partition end x=2.1
    light('AREA',(3.0,9.6,1.55),3.2,'#FFC68A',.9,(0,0,0),sy=.04);box(3.772,9.87,1.262,3.79,10.2,1.272,LED)
# ---------- COCINA
def cab(y0,y1,z0,z1,xf,m,doors=1,handle='h',depth=.6):
    wallbox(xf,y0,z0,W,y1,z1,m);n=doors;w=(y1-y0)/n
    for i in range(n):
        a,b=y0+i*w+.002,y0+(i+1)*w-.002;box(xf-.02,a,z0+.002,xf,b,z1-.002,m,.002)
        r=.055;box(xf-.0215,a+r,z0+r,xf-.02,b-r,z1-r,m)
        for q_ in((a+r-.004,a+r,z0+r,z1-r),(b-r,b-r+.004,z0+r,z1-r),(a+r,b-r,z0+r-.004,z0+r),(a+r,b-r,z1-r,z1-r+.004)):pass
        if handle=='h':cyl((xf-.045,(a+b)/2-.07,z1-.05),(xf-.045,(a+b)/2+.07,z1-.05),.005,BRASS,n=10);[cyl((xf-.045,(a+b)/2+s*.06,z1-.05),(xf-.02,(a+b)/2+s*.06,z1-.05),.004,BRASS,n=8) for s in(-1,1)]
        elif handle=='v':
            yy=b-.05 if i%2==0 else a+.05;cyl((xf-.045,yy,z0+.05),(xf-.045,yy,z0+.19),.005,BRASS,n=10)
if on('cocina','cocina2','refri','sala','cuarto','perros'):
    TILE=tiles('zel','#F1EBDF','#E6DFD0','#D8D0C2',.065,.2,gap=.003,rough=.12,axes='yz',noise_col=.35,bs=.8)
    X=3.2;Y0=12.12;Y1=14.17
    # toe kick + base
    ZB=.22
    for a,b_ in((Y0,12.5),(13.3,Y1)):box(3.60,a+.02,.212,3.62,b_-.02,.22,LED);light('AREA',(3.6,(a+b_)/2,.205),.9,'#FFD09A',.03,(0,0,0),sy=b_-a)
    cab(Y0,12.52,ZB,.43,X,SAGEC);cab(Y0,12.52,.434,.645,X,SAGEC);cab(Y0,12.52,.649,.86,X,SAGEC)
    cab(13.28,14.17,ZB,.86,X,SAGEC,2,'v')
    # range
    wallbox(X,12.52,.09,W,13.28,.88,BLK);box(X-.025,12.53,.2,X,13.27,.74,BLK,.006);box(X-.027,12.60,.3,X-.024,13.20,.62,SCREEN,.002);cyl((X-.055,12.58,.70),(X-.055,13.22,.70),.009,STEEL);[cyl((X-.055,s,.70),(X-.02,s,.70),.007,STEEL) for s in(12.62,13.18)]
    box(X-.025,12.53,.76,X,13.27,.87,STEEL,.004);[cyl((X-.05,12.63+.12*i,.815),(X-.02,12.63+.12*i,.815),.02,BLK) for i in range(5)]
    box(X-.02,12.52,.88,W-.02,13.28,.902,mat('hob','#0c0c0d',.08,Coat_Weight=1),.004)
    for x,y,r in((3.36,12.71,.09),(3.36,13.09,.075),(3.62,12.71,.075),(3.62,13.09,.09)):
        lathe([(r*.5,0),(r*.5,.012),(0,.014)],BLK,(x,y,.902))
        for a in range(4):c,s=math.cos(a*q+.78),math.sin(a*q+.78);cyl((x+c*r*.3,y+s*r*.3,.925),(x+c*r*1.2,y+s*r*1.2,.925),.005,BLK,n=6)
        lathe([(r*1.2-.005,.02),(r*1.2,.02),(r*1.2,.028),(r*1.2-.005,.028),(r*1.2-.005,.02)],BLK,(x,y,.90))
    # counter with sink hole
    SY0,SY1,SX0,SX1=13.45,13.98,3.30,3.68
    for a in((X-.03,Y0,W,12.52),(X-.03,13.28,W,SY0),(X-.03,SY1,W,Y1+.01),(X-.03,SY0,SX0,SY1),(SX1,SY0,W,SY1)):wallbox(a[0],a[1],.86,a[2],a[3],.90,QUARTZ)
    for a in((SX0,SY0,.68,SX1,SY1,.685),(SX0-.004,SY0,.68,SX0,SY1,.86),(SX1,SY0,.68,SX1+.004,SY1,.86),(SX0,SY0-.004,.68,SX1,SY0,.86),(SX0,SY1,.68,SX1,SY1+.004,.86)):box(*a,STEEL)
    tube([(3.73,13.71,.90),(3.73,13.71,1.18),(3.66,13.71,1.27),(3.56,13.71,1.24),(3.54,13.71,1.16)],.012,BLACK);cyl((3.73,13.78,.90),(3.73,13.78,.98),.012,BLACK);cyl((3.73,13.78,.97),(3.68,13.80,1.0),.006,BLACK)
    wallbox(W-.008,Y0,.90,W,Y1,1.5,TILE);wallbox(W-.008,12.52,1.5,W,13.28,H2,TILE)
    # uppers
    U=3.45
    cab(Y0,12.52,1.5,2.2,U,OAKV,1,None);cab(13.28,13.74,1.5,2.2,U,OAKV,1,None)
    box(3.44,13.74,1.5,W,13.76,2.2,OAKV);
    for z in(1.5,1.85,2.18):box(3.5,13.76,z,W,14.17,z+.022,OAK,.002)
    # utensil rail (nothing on the counter)
    cyl((3.755,12.56,1.40),(3.755,13.24,1.40),.007,BLACK);[cyl((3.79,y,1.40),(3.755,y,1.40),.006,BLACK) for y in(12.6,13.2)]
    for i,(l,wd_,mm) in enumerate(((.30,.030,OAKV),(.27,.034,STEEL),(.31,.026,OAKV),(.26,.036,BLK),(.29,.03,STEEL))):
        y=12.66+.12*i;cyl((3.752,y,1.40),(3.752,y,1.40-l*.65),.006,mm);place(soft(.012,wd_*2,.09,mm,.005,.001,0,i,8),(3.752,y,1.40-l*.65-.04))
    # hanging mugs under the open shelf
    for i in range(3):
        y=13.82+.12*i;cyl((3.64,y,1.5),(3.64,y,1.47),.004,BLACK);lathe([(.032,-.085),(.036,-.04),(.036,0),(.032,0),(.03,-.08),(0,-.08)],(CERAM,POTT,CERAM)[i],(3.64,y,1.465))
    # hood : plaster/oak box
    extr([(3.33,1.605),(W-.01,1.605),(W-.01,1.715),(3.42,1.715),(3.33,1.645)],'y',12.53,13.27,STEEL);box(3.37,12.57,1.600,3.76,13.23,1.606,BLK)
    for i in range(4):box(3.366,13.02+.035*i,1.668,3.376,13.04+.035*i,1.678,BLK)
    box(3.44,12.60,1.597,3.50,12.72,1.601,DISC);box(3.44,13.08,1.597,3.50,13.20,1.601,DISC)
    cab(12.522,13.278,1.72,2.2,U,OAKV,2,None)
    for y in(12.868,12.932):cyl((U-.045,y,1.76),(U-.045,y,1.90),.005,BRASS,n=10);[cyl((U-.045,y,z),(U-.02,y,z),.004,BRASS,n=8) for z in(1.775,1.885)]
    for a,b_ in((Y0,12.5),(13.3,14.15)):box(3.74,a,1.488,3.76,b_,1.4985,LED);light('AREA',(3.66,(a+b_)/2,1.48),2.0,'#FFD09A',b_-a,(0,0,90),sy=.03)
    light('AREA',(3.6,12.9,1.6),1.6,'#FFE0B8',.4)
    # props
    asset('food-and-kitchen/wooden_cutting_board',(3.735,12.30,1.03),0,1.15,rx=0,ry=82);asset('food-and-kitchen/jug_01',(3.6,12.24,.90),200,.85)
    asset('food-and-kitchen/pot_enamel_01',(3.62,12.72,.932),70,1.05)
    asset('food-and-kitchen/ceramic_pot',(3.62,14.05,.90),0,.0001) if 0 else None
    asset('nature-5/potted_plant_04',(3.66,14.08,.90),40,.95);lathe([(0,0),(.033,0),(.033,.12),(.012,.14),(.012,.17),(0,.17)],mat('amber','#6b3a16',.1,Transmission_Weight=.7),(3.72,13.38,.90))
    for i in range(4):lathe([(.022,.0),(.038,.03),(.04,.075),(.037,.075),(.034,.03),(0,.012)],CERAM if i%2 else POTT,(3.66,13.83+.1*i,1.523))
    for i in range(6):lathe([(0,i*.012),(.05,i*.012),(.095,.02+i*.012),(.05,.005+i*.012)],CERAM,(3.65,13.88,1.873))
    asset('decor-and-art/ceramic_vase_01',(3.66,14.07,1.873),0,.62)
    # refrigerador suelto: 3-4 cm a los lados, 10 arriba, sale de frente sin desmontar nada
    FA,FB=11.235,12.075;FM=(FA+FB)/2;box(3.1,FA,.03,W-.05,FB,1.80,STEEL,.01);xf=3.075
    ST2=mat('steel2','#85878B',.3,1)
    box(xf-.03,FA+.004,.62,3.1,FM-.003,1.795,ST2,.012);box(xf-.03,FM+.003,.62,3.1,FB-.004,1.795,ST2,.012);box(xf-.03,FA+.004,.05,3.1,FB-.004,.61,ST2,.012)
    for y in(FM-.03,FM+.03):cyl((xf-.07,y,.80),(xf-.07,y,1.5),.010,STEEL);[cyl((xf-.07,y,z),(xf-.03,y,z),.008,STEEL,n=8) for z in(.84,1.46)]
    cyl((xf-.07,FM-.30,.54),(xf-.07,FM+.30,.54),.010,STEEL);[cyl((xf-.07,y,.54),(xf-.03,y,.54),.008,STEEL,n=8) for y in(FM-.26,FM+.26)]
    for y in(FA+.08,FB-.08):
        for x in(3.16,3.68):cyl((x,y-.015,.022),(x,y+.015,.022),.022,BLK,n=14)
    wallbox(3.08,11.19,1.90,W,12.11,H2,OAKV);box(3.06,11.195,1.905,3.08,11.65,H2-.005,OAKV,.002);box(3.06,11.655,1.905,3.08,12.105,H2-.005,OAKV,.002)
    # gabinetes altos sobre el paso: el refrigerador pasa por debajo
    wallbox(2.12,11.18,1.90,3.04,11.52,2.3,SAGEC)
    for a,b_ in((2.122,2.578),(2.582,3.038)):box(a,11.52,1.902,b_,11.54,2.297,SAGEC,.003);cyl(((a+b_)/2-.08,11.565,1.94),((a+b_)/2+.08,11.565,1.94),.005,BRASS,n=10)
    # dining
    TX0,TX1,TY0,TY1=.50,1.26,12.05,14.172
    box(TX0,TY0,.715,TX1,TY1,.745,OAK if 1 else WAL,.008)
    for x in(TX0+.1,TX1-.1):
        for y in(TY0+.12,):cyl((x,y,.72),(x+(.05 if x>.8 else -.05),y+(.05 if y>13 else -.05),0),.03,OAKV,.016)
    # bench at wall
    box(TX0+.03,14.05,.675,TX1-.03,14.172,.715,BLACK,.003);box(.012,11.95,.33,.44,14.14,.40,OAK,.004)
    for y in(12.2,13.05,13.9):box(.012,y-.02,.13,.03,y+.02,.33,BLACK,.002);cyl((.03,y,.15),(.34,y,.325),.012,BLACK)
    place(soft(.42,2.11,.08,PS,.03,.012,.004,3),(.235,13.015,.44))
    for i,(y,m) in enumerate(((12.25,PT_),(12.72,PC),(13.3,PM),(13.78,PT_))):place(pillow(.42,.14,m,i+10),(.13,y,.68),(0,74,0) if 1 else 0)
    def chair():
        place(soft(.45,.44,.07,BOUCLE,.03,.012,.002,2),(0,0,.45))
        v=[];f=[];n,k=24,14
        for s in(0,1):
            for j in range(k+1):
                for i in range(n+1):
                    a=math.radians(-62+124*i/n);tz=j/k;edge=(1-(2*i/n-1)**6)*(1-(2*tz-1)**6);th=.028*edge**.5;r=.255+(th if s else -th)+.03*tz;zz=.60+.24*tz-.0*abs(a)
                    v.append((r*math.sin(a),r*math.cos(a)*1.0-.02,zz))
        M=(n+1)*(k+1)
        for s in(0,1):
            for j in range(k):
                for i in range(n):b0=s*M+j*(n+1)+i;f.append((b0,b0+1,b0+n+2,b0+n+1))
        o=meshobj('back',v,f,BOUCLE,True);o.modifiers.new('w','WELD').merge_threshold=.001
        for sx in(-1,1):
            cyl((sx*.17,-.17,.43),(sx*.2,-.2,0),.018,OAKV,.012);cyl((sx*.21,.13,.72),(sx*.2,.2,0),.016,OAKV,.012)
        box(-.19,-.18,.40,.19,.18,.425,OAKV,.004)
    for y_,a_ in((12.42,-88),(13.01,-92),(13.60,-90)):
        with Group((1.50,y_,0),a_):chair()
    with Group((.89,11.80,0),178):chair()
    # pendant rattan
    for cy in(12.52,13.48):
        cx=.88;zc=1.52;lathe([(.04,.20),(.08,.187),(.14,.14),(.175,.075),(.182,0)],WICK,(cx,cy,zc),n=64,solid=.006);cyl((cx,cy,zc+.19),(cx,cy,H2),.003,BLACK);lathe([(0,.0),(.05,.0),(.05,.02),(0,.02)],BLACK,(cx,cy,H2-.02));lathe([(0,-.04),(.03,-.025),(.04,0),(.03,.03),(0,.04)],emis('bulb','#FFD29A',18),(cx,cy,zc+.1));light('POINT',(cx,cy,zc+.03),7,'#FFC78C',.04)
    for x,y in((2.5,12.2),(2.5,13.4),(1.2,11.7)):spot(x,y,H2,6)
    light('AREA',(2.2,12.7,H2-.01),16,'#FFE0BC',1.2)
    # table setting
    asset('food-and-kitchen/wooden_bowl_01',(.88,12.71,.745),0,.8)
    for i,(x,y,z) in enumerate(((.85,12.69,.775),(.92,12.70,.775),(.88,12.76,.775),(.88,12.71,.825))):asset('food-and-kitchen/lemon' if i%2 else 'food-and-kitchen/food_apple_01',(x,y,z+(.035 if i%2 else -.01)),i*70,.95)
    for y in(12.42,13.01,13.60):
        for x_,s_ in((.68,-1),(1.08,1)):
            lathe([(0,.002),(.155,.002),(.155,.005),(0,.006)],JUTE,(x_,y,.745));lathe([(0,.008),(.08,.008),(.125,.022),(.12,.025),(.08,.013),(0,.012)],CERAM,(x_,y,.745));lathe([(.03,.0),(.034,.09),(.031,.09),(.027,.006),(0,.006)],JAR,(x_-s_*.02,y+.21,.745))
    frame('x',0,12.72,1.3,.62,.47,'art4',1);frame('x',0,13.42,1.24,.44,.58,'art2',1)
    # roman blind & window sill plants
    for i in range(4):box(.63,14.13+.004*i,1.86-.05*i+.03,1.77,14.15+.004*i,2.09,LINEN,.004)
    asset('nature-5/potted_plant_02',(1.45,14.12,1.0),0,.36);asset('nature-5/potted_plant_04',(.92,14.12,1.0),0,.8)
    macrame(2.07,13.98,1.42,H2,.11,.16,POTT,'fern',.36,10)
    macrame(.22,11.62,1.42,H2,.12,.17,POTW,'cala',.7,30)
    box(2.0,12.55,.001,2.75,13.75,.009,JUTE,.003)
# ---------- CUARTO EXTERIOR
CF=wallbox(-t,14.25,-.2,W+t,18.4,-.1,tiles('cfloor','#A9A59E','#959189','#7d7a74',.60,.2,offset=.5,gap=.004,rough=.35,noise_col=.8))
wallbox(.36,14.32,-.1,.5,15.6,2.9,SAGE) if 0 else None
CW=(15.55,16.7,.95,1.95)
wall('y',.36,.5,14.32,17.16,-.1,2.9,WHITE,[CW]);BDR=(1.05,1.85,-.1,2.05);BW=(2.6,3.55,1.15,2.05)
wall('x',17.02,17.16,.36,W+t,-.1,2.9,SAGE,[BDR,BW]);wallbox(.36,14.3,2.42,W,17.16,2.9,CEIL);wallbox(.5,14.32,2.2,W,14.5,2.45,WHITE)
window('y',.43,15.55,16.7,.95,1.95,BASEB,1);window('x',17.09,2.6,3.55,1.15,2.05,BASEB,1)
if on('cuarto','cocina','cocina2','refri'):
    z0=-.1
    # glazed back door
    window('x',17.09,1.05,1.85,-.1,2.05,BASEB,0,.07);box(1.1,17.08,-.05,1.8,17.1,.5,BASEB,.004);[box(1.1,17.08,z-.012,1.8,17.1,z+.012,BASEB) for z in(.95,1.5)]
if on('cuarto','cocina'):
    TB=tiles('ctile','#F1EBDF','#E9E2D3','#CFC6B6',.1,.1,gap=.003,rough=.15,axes='yz',noise_col=.3)
    # counter over masonry
    wallbox(3.12,14.95,z0,W,15.02,.78,WHITE);wallbox(3.12,15.55,z0,W,15.62,.78,WHITE);wallbox(3.12,16.13,z0,W,16.2,.78,WHITE);wallbox(3.14,15.0,.28,W,16.15,.33,OAK);box(3.08,14.93,.78,W,16.22,.82,OAK,.005);wallbox(W-.01,14.93,.82,W,17.02,1.45,TB)
    for i,(y,z) in enumerate(((15.28,.33),(15.88,.33))):asset('containers-and-storage/wicker_basket_01',(3.42,y,z),90,1.15)
    # lavadero
    wallbox(3.12,16.22,.70,W,16.27,.86,QUARTZ);wallbox(3.12,16.97,.70,W,17.02,.86,QUARTZ);wallbox(3.12,16.27,.70,3.17,16.97,.86,QUARTZ);wallbox(3.12,16.22,.66,W,17.02,.70,QUARTZ);wallbox(3.14,16.24,z0,3.18,17.0,.66,SAGEC)
    tube([(3.78,16.62,1.08),(3.68,16.62,1.10),(3.62,16.62,1.08),(3.61,16.62,1.02)],.011,BLACK)
    for z in(1.55,1.88):
        box(3.55,14.97,z,W,16.2,z+.028,OAK,.003)
        for y in(15.1,16.07):box(3.57,y-.01,z-.09,W,y+.01,z,BLACK)
    for i in range(7):
        g=lathe([(0,0),(.045,0),(.045,.14),(0,.14)],JAR,(3.68,15.12+.14*i,1.578),n=28);lathe([(0,.142),(.047,.142),(.047,.165),(0,.165)],OAK,(3.68,15.12+.14*i,1.578),n=28);lathe([(0,.004),(.041,.004),(.041,.06+.012*(i*3%5)),(0,.06+.012*(i*3%5))],mat('gr%d'%i,['#D9B98A','#7A4B2A','#EFE6D2','#A34B32','#C9A24B','#5b6146','#E7D9B8'][i],.9),(3.68,15.12+.14*i,1.578),n=20)
    asset('nature-5/potted_plant_02',(3.66,15.3,1.908),0,.42);asset('containers-and-storage/wicker_basket_02',(3.64,15.78,1.908),90,.9)
    asset('food-and-kitchen/jug_01',(3.6,15.1,.82),0,1);asset('food-and-kitchen/wooden_cutting_board',(3.76,15.5,.95),0,1.1,ry=82);asset('food-and-kitchen/wooden_bowl_01',(3.42,15.75,.82),0,.95)
    for i in range(3):asset('food-and-kitchen/food_apple_01',(3.37+.07*i,15.75+.03*(i%2),.85),i*50,1)
    # washer (left wall under window)
    wx=1.09;box(.5,15.72,z0+.015,wx,16.32,.76,mat('wash','#F2F0EC',.3),.012);cc=(wx,16.02,.31)
    def ring(r0,r1,d,m,x):
        o=lathe([(r0,0),(r1,0),(r1,d),(r0,d),(r0,0)] if r0 else [(0,0),(r1,0),(r1,d),(0,d)],m,n=56);o.rotation_euler=(0,math.pi/2,0);o.location=(x,cc[1],cc[2]);return o
    ring(.165,.215,.025,STEEL,wx);ring(0,.166,.012,mat('porth','#14181b',.05,Coat_Weight=1),wx);box(wx,15.78,.63,wx+.004,16.26,.72,SCREEN,.001);box(.5,15.62,.80,1.12,16.62,.83,OAK,.005)
    box(.5,16.34,.12,1.10,16.6,.8,SAGEC,.004)
    for i,c in enumerate((PC,PS,PT_)):place(soft(.3,.36,.055,c,.025,.006,.004,i),(.82,15.95,.86+.056*i))
    lathe([(0,0),(.045,0),(.045,.19),(.018,.21),(.018,.25),(0,.25)],MATS.get('amber') or mat('amber2','#6b3a16',.15),(.70,16.4,.83))
    # shelves left wall: pantry oak
    for a in((.5,14.36,.10,.86,14.385,2.15),(.5,15.40,.10,.86,15.425,2.15)):box(*a,OAKV,.002)
    for z in(.10,.46,.84,1.26,1.68,2.12):box(.5,14.385,z,.85,15.40,z+.025,OAK,.002)
    for y,z in((14.65,.125),(15.1,.125),(14.65,.485)):asset('containers-and-storage/wicker_basket_01',(.68,y,z),90,1.05)
    asset('containers-and-storage/wicker_basket_02',(.68,15.1,.485),0,1,['base'])
    for i in range(6):
        lathe([(0,0),(.055,0),(.055,.17),(0,.17)],JAR,(.68,14.5+.16*i,.865),n=28);lathe([(0,.172),(.057,.172),(.057,.195),(0,.195)],OAK,(.68,14.5+.16*i,.865),n=28);lathe([(0,.004),(.05,.004),(.05,.09+.01*(i*2%5)),(0,.09+.01*(i*2%5))],mat('gs%d'%i,['#E7D9B8','#A34B32','#D9B98A','#3d2a1c','#C9A24B','#EFE6D2'][i],.9),(.68,14.5+.16*i,.865),n=20)
    asset('food-and-kitchen/wine_bottles_01',(.68,14.5,1.285),90,.95);asset('food-and-kitchen/ceramic_pot',(.68,15.15,1.285) if 0 else (.67,14.62,1.705),90,.55);asset('food-and-kitchen/pot_enamel_01',(.67,15.15,1.705),90,1.1)
    for i in range(5):lathe([(0,i*.014),(.06,i*.014),(.11,.024+i*.014),(.06,.006+i*.014)],CERAM,(.68,15.22,1.285))
    # rail with aprons / rug
    box(1.75,15.2,z0+.001,2.65,16.6,z0+.012,JUTE,.004)
    lathe([(0,-.09),(.16,-.09),(.16,0)],SHADE,(2.2,15.8,2.42));light('POINT',(2.2,15.8,2.15),22,'#FFD6A6',.15);light('AREA',(2.2,15.8,2.40),14,'#FFE3C4',1.2)
    # ceiling pulley drying rack
    for x in(1.42,1.58,1.74,1.90):cyl((x,14.75,2.22),(x,16.35,2.22),.011,OAKV)
    for y in(14.95,16.15):
        box(1.38,y-.012,2.20,1.94,y+.012,2.24,BLACK,.002)
        for x in(1.42,1.90):cyl((x,y,2.23),(1.66,y,2.41),.003,PC)
    # broom, mop and dustpan hung by the back door
    box(2.05,17.0,1.35,2.5,17.02,1.43,OAK,.004)
    for i,m in enumerate((PT_,PS)):
        x=2.15+.2*i;cyl((x,16.97,1.62),(x,16.97,.42),.011,OAKV);cyl((x,17.0,1.39),(x,16.95,1.39),.014,BLACK)
        if i==0:box(x-.12,16.945,.36,x+.12,16.99,.43,OAK,.006);box(x-.115,16.95,.24,x+.115,16.985,.365,PM,.01)
        else:place(soft(.2,.05,.30,PC,.02,.02,.02,77),(x,16.965,.30))
# ---------- BANO
if on('bano'):
    wall('x',4.2,4.34,2.86,W+t,0,2.9,WHITE,[(3.1,3.7,1.5,2.1)]);window('x',4.27,3.1,3.7,1.5,2.1,BLACK,1);box(3.12,4.255,1.52,3.68,4.262,2.08,emis('frost','#EEF4F6',1.5));wallbox(2.9,4.2,2.35,W,6.0,2.9,CEIL)
    BT=tiles('bt','#A7AF95','#98A186','#D6D3C4',.075,.22,gap=.003,rough=.12,axes='yz',noise_col=.5,bs=.9);BX=tiles('btx','#A7AF95','#98A186','#D6D3C4',.075,.22,gap=.003,rough=.12,axes='xz',noise_col=.5,bs=.9)
    for a,m in(((W-.01,4.34,0,W,5.96,1.2),BT),((3.0,4.34,0,3.01,5.96,1.2),BT),((3.0,4.34,0,W,4.35,1.2),BX)):wallbox(*a,m)
    for a in((W-.022,4.34,1.2,W,5.96,1.222),(3.0,4.34,1.2,3.022,5.96,1.222),(3.0,4.34,1.2,W,4.362,1.222)):box(*a,OAK,.002)
    # vanity
    box(3.46,4.98,.52,W-.01,5.62,.80,OAK,.006);box(3.44,4.97,.80,W-.01,5.63,.825,QUARTZ,.004);cyl((3.452,5.18,.70),(3.452,5.42,.70),.005,BRASS)
    lathe([(0,.012),(.10,.012),(.135,.06),(.15,.12),(.158,.122),(.15,.06),(.11,0),(0,0)],CERAM,(3.60,5.30,.825),n=64)
    tube([(3.755,5.30,.825),(3.755,5.30,1.06),(3.72,5.30,1.10),(3.66,5.30,1.09),(3.65,5.30,1.05)],.010,BRASS)
    lathe([(0,0),(.03,0),(.03,.11),(.01,.125),(.01,.15),(0,.15)],mat('amber','#6b3a16',.12,Transmission_Weight=.6),(3.70,5.52,.825));asset('nature-5/potted_plant_04',(3.70,5.06,.825),0,.85)
    # round mirror backlit
    o=lathe([(0,0),(.27,0),(.27,.02),(0,.02)],mat('mirror','#ffffff',.01,1),n=96);o.rotation_euler=(0,-math.pi/2,0);o.location=(W-.03,5.30,1.60)
    o=lathe([(.262,0),(.278,0),(.278,.026),(.262,.026),(.262,0)],BRASS,n=96);o.rotation_euler=(0,-math.pi/2,0);o.location=(W-.028,5.30,1.60)
    o=lathe([(.24,0),(.255,0)],emis('led2','#FFD6A0',14),n=96);o.rotation_euler=(0,math.pi/2,0);o.location=(W-.018,5.30,1.60)
    # WC facing +y, tank at y 4.36
    box(3.20,4.365,.40,3.60,4.55,.76,CERAM,.03,seg=5);box(3.19,4.36,.755,3.61,4.56,.785,CERAM,.012,seg=4);cyl((3.40,4.46,.785),(3.40,4.46,.792),.022,STEEL)
    def ell(prof,y,m):
        v=[];f=[];n=56
        for (a,b_,dy,z) in prof:
            for i in range(n):
                an=2*math.pi*i/n;v.append((3.40+a*math.cos(an),y+dy+b_*math.sin(an)*(1.12 if math.sin(an)>0 else .92),z))
        for j in range(len(prof)-1):
            for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
        f.append(tuple(range(n)));f.append(tuple(range((len(prof)-1)*n,len(prof)*n)));o=meshobj('wc',v,f,m,True);q=o.modifiers.new('e','EDGE_SPLIT');q.split_angle=math.radians(45)
    ell([(.115,.20,-.04,0),(.11,.19,-.04,.12),(.13,.19,-.03,.24),(.18,.225,.0,.36),(.185,.235,0,.395)],4.76,CERAM);ell([(.188,.238,0,.397),(.192,.243,0,.405),(.192,.243,0,.425),(.182,.232,0,.437),(.10,.13,0,.441)],4.76,CERAM)
    # shelf over WC + art + towels
    box(3.05,4.35,.0,3.0501,4.3501,.0001,OAK) if 0 else None
    box(3.08,4.352,1.30,3.72,4.47,1.325,OAK,.003);asset('nature-5/potted_plant_02',(3.22,4.43,1.325),0,.30);lathe([(0,0),(.04,0),(.04,.08),(0,.08)],POTT,(3.55,4.42,1.325))
    cyl((3.03,5.42,1.05),(3.03,5.80,1.05),.007,BRASS)
    for i in range(3):
        z=.62+.14*i;cyl((3.01,4.86,z),(3.09,4.86,z),.007,BRASS);cyl((3.025,4.86,z),(3.125,4.86,z),.052,PC)
    box(3.06,5.02,.001,3.42,5.62,.014,PC,.006)
    lathe([(0,-.05),(.12,-.05),(.12,0)],SHADE,(3.4,5.0,2.35));light('POINT',(3.35,5.1,2.1),9,'#FFD6A6',.1);light('AREA',(3.35,5.3,2.33),7,'#FFE3C4',.5)
# ---------- PATIO
if on('patio') or ROOM in('sala','sala2','perros','bano','cocina','cocina2','refri'):
    PF=mat('pfloor','#ffffff',.5);t_=N(PF,'ShaderNodeTexImage');t_.image=bpy.data.images.load('/root/w/tex/patio.jpg');L(PF,coords(PF,1/.66),t_.inputs[0]);B=PF.node_tree.nodes['Principled BSDF'];L(PF,t_.outputs[0],B.inputs['Base Color']);bump(PF,t_.outputs[0],.35,.003)
    g=box(-t,-.2,-.25,W+t,5.5,-.15,PF);g.data.transform(Matrix.Translation(g.location));g.location=(0,0,0);wallbox(1.75,5.0,-.16,2.86,5.5,-.01,PF)
    wallbox(-t,-.2,-.2,0,5.5,1.75,CREAM);wallbox(W,-.2,-.2,W+t,4.2,1.75,CREAM);wallbox(-20,-1.2,-.3,20,-.2,-.25,mat('street','#8b8985',.9))
if on('patio'):
    G=-.15
    wallbox(0,5.49,-.2,2.9,5.6,.001,CREAM);wallbox(1.74,4.985,-.16,2.86,5.0,-.022,TERRA);wallbox(1.735,4.985,-.16,1.75,5.5,-.022,TERRA)
    wallbox(-3,18.6,-.3,8,18.8,4,CREAM)
    wallbox(2.86,4.18,G,W+t,4.2,2.6,CREAM);wallbox(2.84,4.18,G,2.86,5.5,2.6,CREAM)
    # upper floor
    wallbox(-t-.01,4.9,2.6,2.0,5.6,5.2,CREAM);BRK=tiles('brk','#B5694A','#A85D41','#8d5a45',.30,.15,offset=.5,gap=.01,rough=.85,axes='xz',noise_col=.6);wallbox(2.0,4.15,2.6,W+t+.01,5.6,5.2,BRK);wallbox(1.98,4.13,2.52,W+t+.02,5.6,2.6,CEIL);window('x',4.17,3.1,3.7,1.5,2.1,BLACK,1);box(3.1,4.165,1.5,3.7,4.17,2.1,mat('wind','#28343c',.05))
    window('x',4.88,.5,1.6,3.5,4.7,BLACK,3);[box(.5,4.87,z-.012,1.6,4.89,z+.012,BLACK) for z in(3.9,4.3)];box(.5,4.885,3.5,1.6,4.899,4.7,mat('wind','#28343c',.05));lathe([(0,0),(.05,0)],BLK,(-5,-5,-5));box(.42,4.8,3.4,1.68,4.92,3.5,CREAM,.02)
    for z in(0,1): pass
    # planters re-plastered with oak seat
    TW=wallpaint('tw','#EFE7DA',.25,50)
    def planter(y0,y1):
        for a in((3.1,y0,3.18,y1),(3.18,y0,W,y0+.08),(3.18,y1-.08,W,y1)):wallbox(a[0],a[1],G,a[2],a[3],.33,TW)
        wallbox(3.18,y0+.08,G,W,y1-.08,.26,SOIL)
    planter(.25,3.0);planter(3.65,4.18)
    for a in((3.04,.25,.33,3.24,3.0,.365),):box(*a,QUARTZ,.006)
    # comedor de exterior: aluminio y madera sintética, todo lavable con manguera
    TK=texmat('teak','cherry_veneer',1.,tint='#D9A878',gray=.15,bright=1.0,rough=.55,bs=.15,rot=(0,0,math.pi/2))
    for i in range(6):box(.62+.125*i,1.9,G+.71,.735+.125*i,3.8,G+.735,TK,.004)
    for y in(2.1,3.6):
        for x in(.68,1.30):cyl((x,y,G),(x,y,G+.70),.018,BLACK)
        box(.66,y-.015,G+.68,1.32,y+.015,G+.71,BLACK)
    # banca volada de lamas (escurre) sin cojines: se moja y se seca
    for i in range(4):box(.03+.123*i,1.6,G+.37,.135+.123*i,4.1,G+.40,TK,.004)
    for y in(1.8,2.85,3.9):box(.0,y-.02,G+.12,.02,y+.02,G+.37,BLACK,.002);cyl((.02,y,G+.15),(.40,y,G+.36),.013,BLACK);box(.02,y-.015,G+.355,.50,y+.015,G+.37,BLACK)
    # zócalo de loseta: la orina y el lodo se enjuagan, no llegan a la pintura
    ZX=tiles('btpx','#A7AF95','#98A186','#D6D3C4',.15,.15,gap=.004,rough=.2,axes='yz',noise_col=.5,bs=.6,org=(0,.15));ZY=tiles('btpy','#A7AF95','#98A186','#D6D3C4',.15,.15,gap=.004,rough=.2,axes='xz',noise_col=.5,bs=.6,org=(0,.15))
    zh=G+.45
    wallbox(0,-.18,G-.01,.014,5.49,zh,ZX);wallbox(W-.014,-.18,G-.01,W,.25,zh,ZX);wallbox(W-.014,3.0,G-.01,W,3.65,zh,ZX)
    wallbox(.014,5.476,G-.01,1.735,5.49,zh,ZY);wallbox(2.826,4.166,G-.01,2.84,4.985,zh,ZX)
    wallbox(2.826,4.166,G-.01,3.1,4.18,zh,ZY)
    for y0,y1 in((.25,3.0),(3.65,4.166)):wallbox(3.086,y0-.014,G-.01,3.1,y1+(.014 if y1<4 else 0),.325,ZX)
    wallbox(3.1,.236,G-.01,W-.014,.25,.325,ZY);wallbox(3.1,3.0,G-.01,W-.014,3.014,.325,ZY);wallbox(3.1,3.636,G-.01,W-.014,3.65,.325,ZY)
    # canaleta con rejilla para lluvia y lavado
    box(2.90,.1,G-.004,3.02,4.12,G+.004,BLK)
    for i in range(100):box(2.91,.13+.04*i,G+.003,3.01,.152+.04*i,G+.007,STEEL)
    # baño de los perros: pasto sintético con charola, poste y llave con manguera
    PA=texmat('pasto','curly_teddy_natural',.22,gray=1,tint='#7E9A57',bright=1.7,bs=.9,bd=.006,rough=.95)
    box(3.12,3.04,G,3.77,3.61,G+.035,POTB,.006);box(3.15,3.07,G+.03,3.74,3.58,G+.052,PA,.008)
    RJ=mat('poste','#C4714B',.35);box(3.515,3.385,G+.05,3.585,3.455,G+.31,RJ,.006)
    cyl((W-.014,3.34,.52),(W-.075,3.34,.52),.011,BRASS);cyl((W-.07,3.34,.525),(W-.07,3.34,.46),.009,BRASS);cyl((W-.05,3.31,.555),(W-.05,3.37,.555),.007,BRASS)
    cyl((W-.0,3.16,.92),(W-.10,3.16,.92),.03,BLACK)
    for i in range(5):tube([(W-.03-.017*i,3.16+(.125+.004*(i%2))*math.cos(a),.86+(.155+.004*(i%2))*math.sin(a)) for a in[j*math.pi/6 for j in range(12)]],.009,mat('manguera','#4F6B4C',.45),True)
    tube([(W-.07,3.34,.46),(W-.08,3.33,.40),(W-.07,3.26,.55),(W-.06,3.20,.71)],.009,MATS['manguera'])
    lathe([(0,0),(.055,0),(.07,.09),(.062,.09),(.055,.07),(0,.07)],POTT,(.98,2.85,G+.735));asset('nature/fern_02',(.98,2.85,G+.80),40,.34,['02_a'],center=True)
    # asador de obra: base forrada de loseta, puertas de acero y tapa que lo protege de la lluvia
    A0,A1=.10,1.38;wallbox(0,A0,G-.01,.60,A1,G+.72,TW);wallbox(.60,A0-.014,G-.01,.614,A1+.014,G+.84,ZX);wallbox(.014,A0-.014,G-.01,.60,A0,G+.84,ZY);wallbox(.014,A1,G-.01,.60,A1+.014,G+.84,ZY)
    g0,g1=.38,1.10
    wallbox(0,A0,G+.72,.60,g0,G+.84,TW);wallbox(0,g1,G+.72,.60,A1,G+.84,TW)
    for a in((0,A0-.03,.64,g0),(0,g1,.64,A1+.03),(0,g0,.07,g1),(.57,g0,.64,g1)):wallbox(a[0],a[1],G+.84,a[2],a[3],G+.88,QUARTZ)
    for a,b_ in((.22,.72),(.76,1.26)):
        box(.614,a,G+.10,.628,b_,G+.66,STEEL,.004);yy=b_-.05 if a<.5 else a+.05;cyl((.655,yy,G+.30),(.655,yy,G+.50),.007,BLK,n=10);[cyl((.655,yy,z),(.628,yy,z),.006,BLK,n=8) for z in(G+.33,G+.47)]
    for a in((.07,g0,.078,g1),(.562,g0,.57,g1),(.07,g0,.57,g0+.008),(.07,g1-.008,.57,g1)):box(a[0],a[1],G+.722,a[2],a[3],G+.895,STEEL)
    box(.078,g0+.008,G+.722,.562,g1-.008,G+.73,BLK)
    CB=mat('carbon','#2a2624',1);BR_=emis('brasa','#FF6A2A',3);rr_=random.Random(8)
    for i in range(70):
        o=lathe([(0,-.018),(.022,-.010),(.026,.006),(.014,.02),(0,.022)],BR_ if i%6==0 else CB,(rr_.uniform(.11,.53),rr_.uniform(g0+.05,g1-.05),G+.75+rr_.uniform(0,.03)),n=6);o.rotation_euler=(rr_.uniform(0,3),rr_.uniform(0,3),0)
    for i in range(27):y=g0+.03+.0254*i;cyl((.08,y,G+.872),(.56,y,G+.872),.0032,STEEL,n=6)
    for x in(.16,.32,.48):cyl((x,g0+.01,G+.866),(x,g1-.01,G+.866),.004,STEEL,n=6)
    th=math.radians(48);c_,s_=math.cos(th),math.sin(th);pv=(.075,G+.90)
    def tp(u,z):return(pv[0]+u*c_-z*s_+.055,pv[1]+u*s_+z*c_)
    arc=[(.25-.25*math.cos(b),.25*math.sin(b)**.8) for b in[math.pi*i/16 for i in range(17)]];inn=[(.25-.238*math.cos(b),.238*math.sin(b)**.8) for b in[math.pi*i/16 for i in range(17)]]
    LM_=STEEL
    extr([tp(*p) for p in arc]+[tp(*p) for p in inn[::-1]],'y',g0+.01,g1-.01,LM_)
    for y0 in(g0+.01,g1-.016):extr([tp(*p) for p in arc],'y',y0,y0+.006,LM_)
    h0=tp(.43,.25);cyl((h0[0],g0+.14,h0[1]),(h0[0],g1-.14,h0[1]),.011,BLK,n=12)
    for y in(g0+.18,g1-.18):h1=tp(.39,.19);cyl((h1[0],y,h1[1]),(h0[0],y,h0[1]),.007,BLK,n=8)
    cyl((.0,.16,1.42),(.03,.16,1.42),.006,BLK);cyl((.0,.34,1.42),(.03,.34,1.42),.006,BLK);cyl((.03,.13,1.42),(.03,.37,1.42),.006,BLK)
    for i,y in enumerate((.17,.25,.33)):cyl((.034,y,1.42),(.034,y,1.10),.005,STEEL,n=8);cyl((.034,y,1.42),(.034,y,1.28),.010,OAKV,n=10);box(.030,y-(.03 if i==0 else .012),1.0,.036,y+(.03 if i==0 else .012),1.10,STEEL,.002)
    for y,a_ in((2.25,88),(2.85,93),(3.45,90)):asset('furniture/outdoor_table_chair_set_01',(1.66,y,G),a_,1.0,['chair_01'],center=True)
    # oak battens on left wall
    for i in range(7):box(.0,2.1,.35+.17*i,.025,4.2,.44+.17*i,OAK,.003)
    for y in(2.2,3.15,4.1):box(-.0,y-.02,.3,.02,y+.02,1.5,BLACK)
    for i,(y,z) in enumerate(((2.4,1.12),(2.9,1.12),(3.4,1.12),(3.9,1.12))):
        lathe([(0,0),(.07,0),(.095,.15),(.085,.15),(.08,.13),(0,.13)],POTT if i%2 else POTW,(.13,y,z));lathe([(0,.128),(.08,.128)],SOIL,(.13,y,z))
    # entry pots
    macrame(.24,5.12,1.18,2.6,.13,.19,POTT,None);macrame(1.76,5.14,1.42,2.6,.12,.17,POTW,None)
    box(1.88,5.06,-.009,2.72,5.44,.004,mat('hule','#2f302f',.8),.004)
    for i in range(20):box(1.90+.0405*i,5.08,.003,1.925+.0405*i,5.42,.010,MATS['hule'])
    # wall sconce black near door + string lights
    for x in(1.75,):lathe([(0,0),(.05,0),(.05,.2),(0,.2)],BLACK,(x,5.44,1.62));light('SPOT',(x,5.42,1.6),14,'#FFC68A',.03,spot=100)
    lathe([(0,-.05),(.11,-.05),(.11,0)],SHADE,(2.4,4.9,2.52));light('POINT',(2.4,4.9,2.35),10,'#FFC68A',.08)
    BLB=emis('sb','#FFC47E',9)
    for (x0,y0,z0_),(x1,y1,z1_) in(((0.02,.3,2.35),(3.3,4.18,2.45)),((W-.05,.3,2.35),(.3,4.88,2.5)),((.02,2.3,2.4),(3.78,2.5,2.4))):
        pts=[(x0+(x1-x0)*s,y0+(y1-y0)*s,z0_+(z1_-z0_)*s-.38*4*s*(1-s)*.55) for s in[i/12 for i in range(13)]];tube(pts,.004,BLK)
        for p in pts[1:-1]:lathe([(0,-.075),(.018,-.065),(.026,-.045),(.02,-.02),(.01,0)],BLB,p,n=14)
    for x,y in((0.02,.3),(W-.05,.3),(.02,2.3),(3.78,2.5)):cyl((x,y,1.7),(x,y,2.42),.012,BLACK)
if ROOM!='patio':
    wallbox(-30,-30,-.4,40,50,-.3,mat('grd','#8d8a80',.9));wallbox(-.3,-.2,-.2,W+.3,-.12,1.75,BLK)
    for i in range(6):wallbox(-9+4*i,-13,-.3,-5.05+4*i,-9,5.2,CREAM);wallbox(-7.0+4*i,-9.2,-.3,-5.05+4*i,-8.9,5.4,mat('nb','#B5694A',.9));wallbox(-8.6+4*i,-8.99,2.9,-7.6+4*i,-8.95,4.2,mat('wd','#2a3138',.2))
    wallbox(-3,18.6,-.3,8,18.8,3.2,CREAM);wallbox(-2.0,14,-.3,-1.8,19,3.2,CREAM)
ENAM=mat('enam','#E9E2D2',.2,Coat_Weight=.6)
for (p_,_),L_ in lib.LIB.items():
    if 'pot_enamel' in p_:
        for _,d,_ in L_:d.materials.clear();d.materials.append(ENAM)
wallbox(W,14.2,-.2,W+t,17.16,0,WHITE)
if ROOM in('sala2','sala','bano'):
    pach(1.0,1.2,-.15,1.3,'d',40);pach(3.4,1.0,-.1,1.1,'c',0);light('SUN',(0,0,12),4.5,'#FFF1DC',1,(-48,0,12))
# ---------- light & sky
sc=bpy.context.scene
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];sky=nt.nodes.new('ShaderNodeTexSky')
sky.sun_elevation=math.radians(38);sky.sun_rotation=math.radians(200);sky.sun_disc=False
nt.links.new(sky.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.16
if ROOM=='patio':
    bg.inputs[1].default_value=.13;light('SUN',(0,0,10),2.6,'#FFE2BC',1.5,(48,0,-35))
else:
    light('SUN',(0,0,10),2.4,'#FFE6C6',1.2,(56,0,-22))
    light('AREA',(1.05,5.3,1.35),45,'#FFF3E2',1.1,(90,0,0),sy=1.4)   # front window daylight -> +y
    light('AREA',(.2,16.1,1.45),16,'#F3F5FF',1.0,(0,-90,0),sy=.9)
    light('AREA',(1.45,17.35,1.2),18,'#F3F5FF',.7,(-90,0,0),sy=1.7);light('AREA',(3.07,17.35,1.6),14,'#F3F5FF',.8,(-90,0,0),sy=.8)
    light('AREA',(1.2,14.6,1.5),12,'#FFF3E2',1.0,(-90,0,0),sy=.9)
    if ROOM=='bano':light('AREA',(3.4,4.38,1.8),14,'#F6F8FF',.55,(90,0,0),sy=.55)
CAMS={ # loc, yaw(deg from +y, + = toward +x), shift_y, portrait, extra exposure
 'sala':((1.12,5.92,1.40),10,-.10,0,.2),
 'sala2':((1.62,10.3,1.40),180,-.10,0,.2),
 'perros':((1.98,7.95,1.02),24,-.10,0,.2),
 'cocina':((1.35,11.02,1.45),22,-.08,0,.2),
 'cocina2':((3.05,11.70,1.45),-60,-.09,0,.2),
 'refri':((1.42,13.98,1.45),133,-.09,0,.2),
 'cuarto':((2.95,14.45,1.38),-48,-.03,0,0),
 'cuarto2':((1.0,14.62,1.38),50,-.10,0,0),
 'bano':((3.31,6.47,1.42),178,-.13,1,.1),
 'patio':((1.75,-1.25,1.45),3,.02,0,0)}
def setcam(n):
    loc,yaw,sh,por,ev=CAMS[n];c=bpy.data.cameras.new(n);c.sensor_width=36;c.sensor_fit='HORIZONTAL';c.lens=27.2 if not por else 18/math.tan(math.radians(26.7))
    c.shift_y=sh;c.clip_start=.02;o=bpy.data.objects.new(n,c);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(math.pi/2,0,-math.radians(yaw));sc.camera=o
    A=sys.argv[sys.argv.index('--')+1:];Wd=int(A[1]);S=int(A[2]);h=Wd*3//4
    sc.render.resolution_x,sc.render.resolution_y=(Wd,h) if not por else (h,Wd)
    sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.015
    sc.cycles.max_bounces=10;sc.cycles.diffuse_bounces=6;sc.cycles.transparent_max_bounces=16;sc.cycles.sample_clamp_indirect=6;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False
    sc.view_settings.use_white_balance=True;sc.view_settings.white_balance_temperature=5300 if ROOM!='patio' else 6300;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=ev+(float(A[4]) if len(A)>4 else 0)
    sc.render.image_settings.file_format='PNG';sc.render.filepath=A[3];bpy.ops.render.render(write_still=True)
