# Modela las plantas y flores del patio, calcula su luz con el sol del patio y las guarda para el visor.
# uso: python3 plantas.py [muestras]   ->  web/site/plantas.json, plantas.bin, t/*.webp
import sys,math,random,json,os,glob
SPP=int(sys.argv[1]) if len(sys.argv)>1 else 64
import numpy as np,bpy
from mathutils import Vector,Matrix
from PIL import Image
S='/root/w/web/site/';A_=lambda *a:np.array(a,float)
def nrm(v):return v/(np.linalg.norm(v)+1e-12)
def sph(az,el):return A_(math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el))
class Pl:
    def __init__(s):s.P={} # parte -> listas
    def add(s,k,v,f,t=1.):
        q=s.P.setdefault(k,dict(v=[],f=[],t=[],n=0));v=np.asarray(v,float);t=np.asarray(t,float)
        if t.ndim==0:t=np.full((len(v),3),float(t))
        elif t.ndim==1 and len(t)==3 and len(v)!=3:t=np.tile(t,(len(v),1))
        elif t.ndim==1:t=np.repeat(t[:,None],3,1)
        q['v'].append(v);q['f'].append(np.asarray(f)+q['n']);q['t'].append(t);q['n']+=len(v)
    def hoja(s,k,b,d,up,L,w,bend=.3,cup=.15,n=4,prof=None,t0=.8,t1=1.08,wav=0,m=2):
        """hoja o pétalo: crece desde b hacia d y se dobla; m = divisiones a lo ancho"""
        d=nrm(d);up=nrm(up-d*(up@d));sd=np.cross(d,up);v=[];t=[];p=np.array(b,float);a=0
        prof=prof or(lambda u:math.sin(math.pi*min(1,u*.93+.05))**.75)
        for i in range(n+1):
            u=i/n;dr=d*math.cos(a)-up*math.sin(a);nu=up*math.cos(a)+d*math.sin(a);ww=w/2*prof(u)
            for j in range(m+1):
                x=2*j/m-1;v.append(p+sd*x*ww+nu*(cup*abs(x)**1.5*ww*2+wav*ww*math.sin(u*14+x*2)*abs(x)));t.append((t0+(t1-t0)*u)*(.90+.10*abs(x)))
            p=p+dr*L/n;a+=bend/n
        f=[]
        for i in range(n):
            for j in range(m):q=i*(m+1)+j;f+=[(q,q+1,q+m+2),(q,q+m+2,q+m+1)]
        s.add(k,v,f,np.array(t))
    def tubo(s,k,pts,r0,r1,n=5,t0=1.,t1=1.):
        pts=[np.array(p,float) for p in pts];v=[];t=[];m=len(pts)
        for i,p in enumerate(pts):
            d=nrm(pts[min(i+1,m-1)]-pts[max(i-1,0)]);x=nrm(np.cross(d,A_(.3,.9,.1)));y=np.cross(d,x);r=r0+(r1-r0)*i/(m-1)
            for j in range(n):a=2*math.pi*j/n;v.append(p+(x*math.cos(a)+y*math.sin(a))*r);t.append(t0+(t1-t0)*i/(m-1))
        f=[]
        for i in range(m-1):
            for j in range(n):a,b=i*n+j,i*n+(j+1)%n;f+=[(a,b,b+n),(a,b+n,a+n)]
        s.add(k,v,f,np.array(t))
    def bola(s,k,c,r,n=7,m=5,t=1.,ax=None):
        ax=nrm(ax) if ax is not None else A_(0,0,1);x=nrm(np.cross(ax,A_(.3,.9,.1)));y=np.cross(ax,x);r=np.broadcast_to(r,3);v=[]
        for i in range(m+1):
            e=math.pi*i/m
            for j in range(n):a=2*math.pi*j/n;v.append(c+x*math.cos(a)*math.sin(e)*r[0]+y*math.sin(a)*math.sin(e)*r[1]-ax*math.cos(e)*r[2])
        f=[]
        for i in range(m):
            for j in range(n):a,b=i*n+j,i*n+(j+1)%n;f+=[(a,b,b+n),(a,b+n,a+n)]
        s.add(k,v,f,t)
Z=A_(0,0,1);R=random.Random(11);U=R.uniform
ov=lambda u:max(.02,math.sin(math.pi*u**.8))**.8
pt=lambda u:max(.02,math.sin(math.pi*(u*.72+.06)))*(1 if u<.97 else .75)
def curva(b,d,L,g,n=5):
    p=[np.array(b,float)];d=nrm(d)
    for i in range(n):p.append(p[-1]+d*L/n);d=nrm(d+Z*g/n)
    return p
def flor5(o,c,ax,r,k='flor',n=5,t=1.,el=.35,w=.95,seg=2):
    x=nrm(np.cross(ax,A_(.3,.9,.1)));y=np.cross(ax,x);a0=U(0,6)
    for i in range(n):
        a=a0+2*math.pi*i/n;d=(x*math.cos(a)+y*math.sin(a))*math.cos(el)+ax*math.sin(el);o.hoja(k,c,d,ax,r,r*w,.5,.12,seg,lambda u:.35+.75*math.sin(math.pi*min(1,u*.8+.1)),t*.82,t*1.05,m=2)
def bugambilia():
    o=Pl()
    for i in range(19):
        a=i*2.4;L=U(.50,.95)*(1 if i%3 else .8);p=curva((U(-.04,.04),U(-.04,.04),0),sph(a,U(.85,1.45)),L,-U(.5,1.7),8);o.tubo('tallo',p,.009,.003,5)
        for k in range(1,9):
            c=p[k]
            for q in range(3):
                az=U(0,6.3);o.hoja('hoja',c+A_(U(-.03,.03),U(-.03,.03),U(-.02,.02)),sph(az,U(-.1,.7)),Z,U(.05,.075),U(.03,.042),.5,.1,3,ov,.75,1.1)
            if k>=3:
                for q in range(3 if k<7 else 5):
                    c2=c+A_(U(-.055,.055),U(-.055,.055),U(-.01,.06));ax=sph(U(0,6.3),U(.2,1.4));tt=U(.85,1.12)
                    x=nrm(np.cross(ax,A_(.3,.9,.1)));y=np.cross(ax,x)
                    for w in range(3):b=w*2.094+a;o.hoja('flor',c2,(x*math.cos(b)+y*math.sin(b))*.75+ax*.65,ax,.036,.030,.35,.18,2,ov,tt*.8,tt*1.08)
                    o.bola('centro',c2+ax*.014,.0035,4,2)
    return o
def rosa(o,c,ax,r,tt=1.):
    x=nrm(np.cross(ax,A_(.3,.9,.1)));y=np.cross(ax,x);n=17
    for i in range(n):
        u=i/(n-1);a=i*2.4;el=1.42-1.05*u**1.2;L=r*(.62+.42*u);d=(x*math.cos(a)+y*math.sin(a))*math.cos(el)+ax*math.sin(el);b=c+(x*math.cos(a)+y*math.sin(a))*r*.10*u
        o.hoja('flor',b,d,-(x*math.cos(a)+y*math.sin(a))+ax*.2,L,L*(.75+.35*u),-.55+1.5*u*.9 if u>.5 else -.9,.30,3,lambda q:.45+.6*math.sin(math.pi*min(1,q*.75+.1)),tt*(.62+.2*u),tt*(.92+.16*u),m=2)
def hojacomp(o,c,d,L,t=1.):
    d=nrm(d);s=nrm(np.cross(d,Z));p=c+d*L*.5
    for q,(x,y) in enumerate(((1.,0),(.62,1),(.62,-1),(.28,1),(.28,-1))):o.hoja('hoja',c+d*L*x*.55,nrm(d*(.45 if y else 1)+s*y*.9),Z,L*.42,L*.27,.45,.12,3,ov,.72*t,1.08*t)
def rosal():
    o=Pl()
    for i in range(9):
        a=i*2.4;L=U(.45,.68);p=curva((U(-.03,.03),U(-.03,.03),0),sph(a,U(1.0,1.4)),L,U(-.1,.3),6);o.tubo('tallo',p,.007,.0035,5)
        for k in range(1,7):
            for q in range(3):hojacomp(o,p[k],sph(a+q*2.2+k,U(.0,.6)),U(.09,.13),U(.85,1.1))
        ax=nrm(p[-1]-p[-2]+sph(a,0)*.3);rosa(o,p[-1],ax,U(.042,.052),U(.9,1.08))
        if i%2==0:q=p[4]+sph(a+1.5,.9)*.10;o.tubo('tallo',[p[4],q],.003,.0025,4);rosa(o,q,nrm(sph(a+1.5,.9)),.032,1)
    return o
def lavanda():
    o=Pl()
    for i in range(120):a=U(0,6.3);e=U(.35,1.35);o.hoja('hoja',A_(U(-.05,.05),U(-.05,.05),0),sph(a,e),Z,U(.14,.24),.007,.35,.1,3,lambda u:1-.6*u,.7,1.1,m=1)
    for i in range(52):
        a=i*2.4;rr=.085*math.sqrt(i/52);p=curva((rr*math.cos(a),rr*math.sin(a),.03),sph(a,1.5-rr*6),U(.36,.48),U(-.05,.1),3);o.tubo('tallo',p,.0022,.0016,3);d=nrm(p[-1]-p[-2])
        for k in range(7):
            c=p[-1]+d*.0115*k;r=.0088*(1-.075*k)
            for q in range(3):b=q*2.1+k*.9;x=nrm(np.cross(d,A_(.3,.9,.1)));y=np.cross(d,x);o.bola('flor',c+(x*math.cos(b)+y*math.sin(b))*r*.62,(r*.62,r*.62,r*.95),4,2,U(.75,1.15),nrm(d+x*math.cos(b)*.6+y*math.sin(b)*.6))
    return o
def geranio():
    o=Pl()
    for i in range(46):
        a=i*2.4;rr=.15*math.sqrt(i/46);z=.10+.10*(1-i/46)+U(-.02,.02);c=A_(rr*math.cos(a),rr*math.sin(a),z);o.tubo('tallo',[A_(rr*.3*math.cos(a),rr*.3*math.sin(a),0),c],.003,.002,3)
        r=U(.032,.045);ax=nrm(A_(math.cos(a)*rr*4,math.sin(a)*rr*4,1)+A_(U(-.2,.2),U(-.2,.2),0));x=nrm(np.cross(ax,A_(.3,.9,.1)));y=np.cross(ax,x);v=[c];t=[.72];n=14
        for j in range(n):b=2*math.pi*j/n;w=r*(1+.07*math.cos(7*b));v.append(c+(x*math.cos(b)+y*math.sin(b))*w*.6+ax*.006);t.append(.72)
        for j in range(n):b=2*math.pi*j/n;w=r*(1+.10*math.cos(7*b));v.append(c+(x*math.cos(b)+y*math.sin(b))*w+ax*.010*(1+.5*math.cos(3*b)));t.append(1.1)
        f=[(0,1+j,1+(j+1)%n) for j in range(n)]
        for j in range(n):f+=[(1+j,1+n+j,1+n+(j+1)%n),(1+j,1+n+(j+1)%n,1+(j+1)%n)]
        o.add('hoja',v,f,np.array(t))
    for i in range(9):
        a=i*2.4;rr=.11*math.sqrt((i+.3)/9);h=U(.25,.33);p=curva((rr*.5*math.cos(a),rr*.5*math.sin(a),.08),sph(a,1.35-rr*2),h-.08,.1,3);o.tubo('tallo',p,.003,.0022,4);c=p[-1]
        for k in range(15):ax=sph(k*2.4,1.45-1.9*k/15);flor5(o,c+ax*.020,ax,.0155,t=U(.88,1.1),seg=2)
    return o
def hortensia():
    o=Pl()
    for i in range(10):
        a=i*2.4;rr=.21*math.sqrt(i/10);p=curva((rr*.2*math.cos(a),rr*.2*math.sin(a),0),sph(a,1.45-rr*2.4),.42-rr*.45,.1,4);o.tubo('tallo',p,.006,.004,5)
        for k in(1,2,3,4):
            for q in range(2):o.hoja('hoja',p[k],sph(a+q*math.pi+k*1.57,U(.1,.45)),Z,U(.12,.16),U(.075,.095),.7,.10,5,ov,.72,1.08,.02)
        c=p[-1]+Z*.035;ct=U(.9,1.08)
        for k in range(46):
            ax=sph(k*2.4,1.5-2.0*k/46);flor5(o,c+ax*A_(.062,.062,.052),ax,.0215,n=4,t=ct*U(.85,1.1),el=.10,w=1.15,seg=1)
        o.bola('flor',c,(.057,.057,.047),8,5,.62)
    return o
def cempasuchil():
    o=Pl()
    for i in range(70):
        a=i*2.4;rr=.13*math.sqrt(i/70);c=A_(rr*math.cos(a),rr*math.sin(a),U(.06,.24)*(1.1-rr*2));d=sph(a+U(-.6,.6),U(.1,.9));L=U(.06,.09);s=nrm(np.cross(d,Z))
        for q in range(3):
            for y in(-1,1):o.hoja('hoja',c+d*L*q*.3,nrm(d*.7+s*y*.8),Z,.028,.008,.3,.1,2,ov,.75,1.1,m=1)
        o.hoja('hoja',c+d*L*.8,d,Z,.03,.009,.3,.1,2,ov,.8,1.1,m=1)
    for i in range(15):
        a=i*2.4;rr=.12*math.sqrt(i/15);h=.34-rr*.9+U(-.03,.03);e=A_(rr*1.15*math.cos(a),rr*1.15*math.sin(a),h);o.tubo('tallo',[A_(rr*.5*math.cos(a),rr*.5*math.sin(a),0),e],.0032,.0028,4);o.bola('hoja',e+Z*.002,(.009,.009,.011),6,3,.9);ax=nrm(e-A_(0,0,-.15));c=e+ax*.010;rf=U(.026,.034);x=nrm(np.cross(ax,A_(.3,.9,.1)));y=np.cross(ax,x)
        for g,(n,el,l) in enumerate(((13,.12,1.),(12,.48,.9),(10,.85,.74),(7,1.2,.55))):
            for k in range(n):b=2*math.pi*(k+.5*(g%2))/n+U(-.1,.1);o.hoja('flor',c+ax*.002*g,(x*math.cos(b)+y*math.sin(b))*math.cos(el)+ax*math.sin(el),ax,rf*l,rf*.55,.55,.2,2,pt,.70+.06*g,1.02+.02*g,.10)
    return o
def girasol():
    o=Pl()
    for i,(x0,y0,h) in enumerate(((0,0,1.32),(.13,.10,1.05),(-.12,.09,1.16),(.05,-.14,.88))):
        b=sph(i*1.7,1.45);p=curva((x0,y0,0),b,h,.05,7);ax=nrm(A_(-.85,-.25+.3*(i%2),.38));p[-1]=p[-1]+ax*.03;o.tubo('tallo',p,.011,.008,6)
        for k in range(1,7):
            a=k*2.4+i;L=U(.17,.22)*(1-.05*k);e=p[k]+sph(a,.5)*.07;o.tubo('tallo',[p[k],e],.004,.003,4);o.hoja('hoja',e,sph(a,.15),Z,L,L*.78,.8,.12,5,lambda u:max(.02,math.sin(math.pi*min(1,u**.62)))**.9,.72,1.08,.02)
        c=p[-1];x=nrm(np.cross(ax,A_(.3,.9,.1)));y=np.cross(ax,x);r=.055;o.bola('hoja',c-ax*.006,(r*1.1,r*1.1,.014),12,4,.85,ax)
        for g,(n,el,L) in enumerate(((17,.10,.085),(16,.30,.074))):
            for k in range(n):q=2*math.pi*(k+.5*g)/n+U(-.05,.05);d=(x*math.cos(q)+y*math.sin(q));o.hoja('flor',c+d*r*.85+ax*.004*g,d*math.cos(el)+ax*math.sin(el),ax,L*U(.92,1.08),.027,.25,.15,3,ov,.78,1.08)
        v=[c+ax*.016];t=[A_(.55,.45,.30)];n=18
        for q,(rr,hh,tt) in enumerate(((.35,.018,.6),(.7,.015,1.0),(1.,.004,1.5))):
            for k in range(n):b=2*math.pi*(k+.5*(q%2))/n;v.append(c+(x*math.cos(b)+y*math.sin(b))*r*rr+ax*hh);t.append(A_(1,1,1)*tt)
        f=[(0,1+k,1+(k+1)%n) for k in range(n)]
        for q in(0,1):
            for k in range(n):a_,b_=1+q*n+k,1+q*n+(k+1)%n;f+=[(a_,a_+n,b_+n),(a_,b_+n,b_)]
        o.add('disco',v,f,np.array(t))
    return o
def alcatraz():
    o=Pl()
    for i in range(20):
        a=i*2.4;L=U(.24,.42);p=curva((.03*math.cos(a),.03*math.sin(a),0),sph(a,U(1.0,1.35)),L,-U(.1,.5),3);o.tubo('hoja',p,.006,.0035,4,.9,.9);d=nrm(p[-1]-p[-2])
        o.hoja('hoja',p[-1]-d*.02,nrm(d*A_(1,1,.35)),Z,U(.19,.25),U(.10,.13),.8,.18,6,lambda u:max(.02,math.sin(math.pi*min(1,u**.6)))**.85,.75,1.08,.015)
    for i in range(7):
        a=i*2.4+.5;rr=.05+.02*i;p=curva((.03*math.cos(a),.03*math.sin(a),0),sph(a,1.5-rr*1.3),U(.52,.68),.05,4);o.tubo('tallo',p,.006,.005,6);c=p[-1];ax=nrm(p[-1]-p[-2]);fr=nrm(A_(-1,U(-.5,.5),0));fr=nrm(fr-ax*(fr@ax));s=np.cross(ax,fr);v=[];t=[];n,m=7,14
        for k in range(n+1):
            u=k/n
            for j in range(m+1):
                b=-math.pi*1.06+2*math.pi*1.06*j/m;cb=math.cos(b) # b=0 es el frente con la punta
                rad=.007+.040*u**1.7*(1+.55*max(0,cb)**2);h=.105*u*(1-.20*u*max(0,-cb))-.018*max(0,u-.72)*4*(.4+max(0,cb));tipx=.030*max(0,cb)**8*u**3
                v.append(c+ax*h+fr*(cb*rad+tipx)+s*math.sin(b)*rad);t.append(A_(.80,.90,.68)+(A_(1,1,1)-A_(.80,.90,.68))*min(1,u*2))
        f=[]
        for k in range(n):
            for j in range(m):q=k*(m+1)+j;f+=[(q,q+1,q+m+2),(q,q+m+2,q+m+1)]
        o.add('flor',v,f,np.array(t));o.bola('centro',c+ax*.050,(.0055,.0055,.034),6,6,1,ax)
    return o
def agave():
    o=Pl();n=34
    for i in range(n):
        u=i/n;a=i*2.39996;el=.22+1.15*u**.9;L=.40-.13*u;w=.085-.02*u;d=nrm(sph(a,el));s=np.cross(d,nrm(Z-d*d[2]));up=np.cross(s,d);v=[];t=[];b=sph(a,0)*.045*(1-u)+Z*.02;m=7;up=up if up[2]>0 else -up;p=b.copy();an=0
        for k in range(m+1):
            q=k/m;ww=w/2*(.72+.55*math.sin(math.pi*min(1,q*.9+.1)) if q<.99 else .02)*(1-q**4)+.0008;dr=d*math.cos(an)+up*math.sin(an);nu=up*math.cos(an)-d*math.sin(an)
            for x,h in((-1,.30),(-.5,.05),(0,-.06),(.5,.05),(1,.30),(0,-.42)):v.append(p+s*x*ww+nu*h*ww*1.1);t.append(A_(1,1,1)*(.78+.25*q)*(1.12 if abs(x)==1 else 1) if q<.95 else A_(.5,.32,.25))
            p=p+dr*L/m;an+=.35/m
        f=[]
        for k in range(m):
            for j in range(6):
                A,B=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)][j];a_,b_=k*6+A,k*6+B;f+=[(a_,b_,b_+6),(a_,b_+6,a_+6)]
        o.add('hoja',v,f,np.array(t))
    return o
def limonero():
    o=Pl();o.tubo('tronco',[A_(0,0,0),A_(.01,0,.3),A_(-.01,.01,.62),A_(.0,.0,.85)],.022,.014,8);tips=[]
    for i in range(11):
        a=i*2.4;p=curva((0,0,.55+.028*i),sph(a,U(.35,1.1)),U(.32,.48),.5,5);o.tubo('tronco',p,.009,.003,5);tips+=p[2:]
        for q in range(2):b=curva(p[3],sph(a+(-1)**q*.9,U(.2,1.0)),.2,.3,3);o.tubo('tronco',b,.004,.002,4);tips+=b[1:]
    for c in tips:
        for q in range(9):d=sph(U(0,6.3),U(-.5,1.1));b=c+d*U(.0,.05)+A_(U(-.05,.05),U(-.05,.05),U(-.03,.06));o.hoja('hoja',b,d,Z+d*.2,U(.065,.09),U(.030,.040),.45,.15,3,ov,.72,1.12)
    for i in range(15):c=tips[(i*5+2)%len(tips)]+A_(U(-.05,.05),U(-.05,.05),-.055);o.bola('limon',c,(.021,.021,.028),8,6,U(.9,1.05));o.tubo('tallo',[c+Z*.026,c+Z*.06],.0015,.0015,3)
    for i in range(18):c=tips[(i*7+1)%len(tips)]+sph(U(0,6),U(0,1.4))*.07;flor5(o,c,sph(U(0,6),U(.2,1.4)),.014,t=1.)
    return o
def nochebuena():
    o=Pl()
    for i in range(11):
        a=i*2.4;rr=.15*math.sqrt(i/11);p=curva((rr*.3*math.cos(a),rr*.3*math.sin(a),0),sph(a,1.45-rr*2.2),.44-rr*.7,.1,5);o.tubo('tallo',p,.006,.004,5)
        for k in range(1,6):
            for q in range(3):o.hoja('hoja',p[k],sph(a+q*2.1+k*1.1,U(-.05,.4)),Z,U(.10,.13),U(.055,.07),.6,.1,4,ov,.75,1.08)
        c=p[-1];ax=nrm(Z*1.5+sph(a,0)*rr*3);x=nrm(np.cross(ax,A_(.3,.9,.1)));y=np.cross(ax,x)
        for g,(n,el,L) in enumerate(((7,.02,.115),(6,.28,.085),(5,.6,.055))):
            for k in range(n):b=2*math.pi*(k+.5*g)/n+U(-.12,.12);o.hoja('flor',c+ax*.003*g,(x*math.cos(b)+y*math.sin(b))*math.cos(el)+ax*math.sin(el),ax,L*U(.9,1.1),L*.46,.35,.12,4,ov,.82,1.08)
        for k in range(6):o.bola('centro',c+ax*.014+(x*math.cos(k*1.05)+y*math.sin(k*1.05))*.008,.0045,5,3)
    return o
# id: (modelo, colores de las partes)
ESP=dict(bugambilia=(bugambilia,dict(hoja='#5E7F3C',tallo='#6E5236',flor='#C92A7E',centro='#F4EBCB')),rosal=(rosal,dict(hoja='#47693A',tallo='#56703A',flor='#C4283A')),
 cempasuchil=(cempasuchil,dict(hoja='#4F7436',tallo='#5E7F3C',flor='#F08A1C')),girasol=(girasol,dict(hoja='#5A8038',tallo='#6B8C44',flor='#F5B81E',disco='#4A2E1B')),
 lavanda=(lavanda,dict(hoja='#8A9C80',tallo='#869A72',flor='#7E62B4')),geranio=(geranio,dict(hoja='#5E873F',tallo='#6E8C4A',flor='#D5303A')),hortensia=(hortensia,dict(hoja='#4C7539',tallo='#5E7F3C',flor='#7C93D6')),
 alcatraz=(alcatraz,dict(hoja='#3F6B38',tallo='#5E8544',flor='#FAF6EC',centro='#F0B823')),nochebuena=(nochebuena,dict(hoja='#3F6636',tallo='#5E7F3C',flor='#C81E2B',centro='#E3BE3A')),
 agave=(agave,dict(hoja='#8FA79A')),limonero=(limonero,dict(hoja='#4B7733',tronco='#7C6650',tallo='#5E7F3C',limon='#F2D233',flor='#FBF7EE')))
if __name__=='__main__':
    exec(open('/root/w/lib.py').read())
    bpy.ops.wm.open_mainfile(filepath='/tmp/all_ok.blend' if os.path.exists('/tmp/all_ok.blend') else '/root/w/web/all.blend');sc=bpy.context.scene
    for ob in list(bpy.data.objects):
        if not(ob.type=='LIGHT' and ob.data.type=='SUN'):bpy.data.objects.remove(ob)
    COL[0]=None;OUT=[]
    def reg(id,parts):OUT.append((id,parts))
    for id,(fn,cs) in ESP.items():
        o=fn();parts=[]
        for k,q in o.P.items():parts.append(dict(k=k,c=cs[k],v=np.concatenate(q['v']),f=np.concatenate(q['f']),t=np.concatenate(q['t'])))
        reg(id,parts)
    def deasset(id,path,pick,tris):
        e=asset(path,(0,0,0),0,1,pick,center=True);bpy.context.view_layer.update();parts=[]
        for ob in [x for x in bpy.data.objects if x.parent==e]:
            cap=tris.get(next((k for k in tris if k in ob.name),''),3000);n=sum(len(p.vertices)-2 for p in ob.data.polygons)
            if n>cap:m=ob.modifiers.new('d','DECIMATE');m.ratio=cap/n;m.use_collapse_triangulate=True
            dg=bpy.context.evaluated_depsgraph_get();ev=ob.evaluated_get(dg);m=ev.to_mesh();m.calc_loop_triangles();mw=np.array(ob.matrix_world);co=np.array([x.co[:] for x in m.vertices])@mw[:3,:3].T+mw[:3,3];uv=m.uv_layers.active.data
            L=np.array([t.loops[:] for t in m.loop_triangles]).ravel();vi=np.array([m.loops[i].vertex_index for i in L]);u=np.array([uv[i].uv[:] for i in L]);key=np.concatenate([vi[:,None],np.round(u*4096)],1).astype(int);_,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True)
            nd=next(x for x in ob.data.materials[0].node_tree.nodes if x.type=='TEX_IMAGE' and 'diff' in x.image.filepath);parts.append(dict(k=ob.name,c='#FFFFFF',v=co[vi[ix]],f=inv.reshape(-1,3),t=np.ones((len(ix),3)),uv=u[ix],tex=bpy.path.abspath(nd.image.filepath)))
        for ob in [x for x in bpy.data.objects if x.parent==e]+[e]:bpy.data.objects.remove(ob)
        reg(id,parts)
    deasset('helecho','nature/fern_02',['fern_02_b'],{'fern':2400});deasset('calatea','nature/calathea_orbifolia_01',['_b'],{'cal':3600});deasset('pachira','nature-3/pachira_aquatica_01',['bark_d','leaves_d'],{'bark':900,'leaves':9000})
    lin=lambda h:np.array([x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in[int(h[i:i+2],16)/255 for i in(1,3,5)]])
    def bm(c):
        m=bpy.data.materials.new('b');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*(lin(c)*.8 if c!='#FFFFFF' else lin('#4f6a38')),1);b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0;return m
    g=meshobj('piso',[(-9,-9,-.001),(80,-9,-.001),(80,9,-.001),(-9,9,-.001)],[(0,1,2,3)],bm('#6b6258'))
    P=[];T=[];mi=[];ms=[];vo=0
    for i,(id,parts) in enumerate(OUT):
        for q in parts:P.append(q['v']+[i*4.5,0,0]);T.append(q['f']+vo);vo+=len(q['v']);ms.append(bm(q['c']));mi.append(np.full(len(q['f']),len(ms)-1))
    P=np.concatenate(P);T=np.concatenate(T);mi=np.concatenate(mi);ob=meshobj('pl',P.tolist(),T.tolist(),None,True);[ob.data.materials.append(m) for m in ms];ob.data.polygons.foreach_set('material_index',mi.astype('i'));print('tris',len(T),'verts',len(P))
    N=np.array([x.normal[:] for x in ob.data.vertices])
    bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=ob;ob.select_set(True);sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=SPP;c.use_adaptive_sampling=False;c.max_bounces=4;c.diffuse_bounces=4
    b=sc.render.bake;b.use_pass_color=False;b.use_pass_direct=b.use_pass_indirect=True;a=ob.data.color_attributes.new('c','FLOAT_COLOR','POINT');ob.data.color_attributes.active_color=a;b.target='VERTEX_COLORS'
    bpy.ops.object.bake(type='DIFFUSE');x=np.empty(len(P)*4,'f');a.data.foreach_get('color',x);I1=x.reshape(-1,4)[:,:3].copy()
    ob.data.flip_normals();ob.data.update();bpy.ops.object.bake(type='DIFFUSE');a.data.foreach_get('color',x);I2=x.reshape(-1,4)[:,:3];I=.55*np.maximum(I1,I2)+.45*(I1+I2)/2 # las hojas dejan pasar luz
    print('luz',I.mean(0),np.percentile(I,[5,50,95]))
    WB=np.array([1.03,1,.90]);MX=6.;B=bytearray();J=[];o_=0
    def put(a):
        while len(B)%4:B.append(0)
        z=len(B);B.extend(a.tobytes());return z
    for i,(id,parts) in enumerate(OUT):
        E=dict(id=id,partes=[])
        for q in parts:
            n=len(q['v']);v=q['v'];lo=v.min(0);s=float((v.max(0)-lo).max());d=dict(k=q['k'],c=q['c'],n=n,lo=[round(float(x),5) for x in lo],s=s)
            pq=np.zeros((n,4),'<u2');pq[:,:3]=np.round((v-lo)/s*65535);nn=np.zeros((n,4),'i1');nn[:,:3]=np.round(N[o_:o_+n]*127);cc=np.full((n,4),255,'u1');cc[:,:3]=np.round(np.clip(I[o_:o_+n]*WB*q['t']/MX,0,1)**.5*255);o_+=n
            d['p']=put(pq);d['nr']=put(nn);d['l']=put(cc);d['i']=put(q['f'].ravel().astype('<u2'));d['ni']=int(q['f'].size);assert n<65536
            if 'uv' in q:
                u=q['uv'];ul=np.floor(u.min(0));us=float((u-ul).max());d['uv']=put(np.round((u-ul)/us*65535).astype('<u2'));d['us']=us;nm=os.path.basename(q['tex']).split('_diff')[0];f=next((S+'t/'+nm+e for e in('.webp','.jpg') if os.path.exists(S+'t/'+nm+e)),None);assert f,nm;d['tex']=os.path.basename(f)
            E['partes'].append(d)
        J.append(E);print(id,sum(len(q['f']) for q in parts),'alto',round(float(max(q['v'][:,2].max() for q in parts)),2),'ancho',round(float(max(np.abs(q['v'][:,:2]).max() for q in parts)),2))
    open(S+'plantas.bin','wb').write(B);json.dump(dict(max=MX,especies=J),open(S+'plantas.json','w'),separators=(',',':'));print('MB',len(B)/1e6)
    # hoja de muestra
    if len(sys.argv)>2:
        bpy.data.objects.remove(ob);c.samples=12;c.use_denoising=True;sc.view_settings.view_transform='AgX';sc.view_settings.exposure=.3;sc.render.resolution_x=480;sc.render.resolution_y=480;sc.render.film_transparent=True;bpy.data.objects.remove(g);os.makedirs(S+'p',exist_ok=True)
        key=bpy.data.lights.new('k','SUN');key.energy=2.5;ko=bpy.data.objects.new('k',key);sc.collection.objects.link(ko);ko.rotation_euler=(.9,0,-1.0)
        for i,(id,parts) in enumerate(OUT):
            hs=max(q['v'][:,2].max() for q in parts);obs=[]
            for q in parts:
                m=meshobj('x',q['v'].tolist(),q['f'].tolist(),None,True);mm=bpy.data.materials.new('m');mm.use_nodes=True;bb=mm.node_tree.nodes['Principled BSDF'];bb.inputs['Roughness'].default_value=.6;at=m.data.color_attributes.new('t','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.concatenate([np.clip(q['t']*lin(q['c'] if q['c']!='#FFFFFF' else '#5f8044'),0,1),np.ones((len(q['v']),1))],1).astype('f').ravel());nd=mm.node_tree.nodes.new('ShaderNodeVertexColor');nd.layer_name='t';mm.node_tree.links.new(nd.outputs[0],bb.inputs['Base Color']);m.data.materials.append(mm);obs.append(m)
            cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);cd.lens=50;dist=max(hs,.45)*2.0;co.location=(-dist*.75,-dist*.75,hs*.5+dist*.45);co.rotation_euler=(Vector((0,0,hs*.48))-co.location).to_track_quat('-Z','Y').to_euler();sc.camera=co;sc.render.filepath=f'/root/w/pl/{id}.png';bpy.ops.render.render(write_still=True)
            for m in obs+[co]:bpy.data.objects.remove(m)
        
        for id,_ in OUT:
            m=Image.open(f'/root/w/pl/{id}.png').convert('RGBA');q=m.getbbox();l=max(q[2]-q[0],q[3]-q[1]);z=Image.new('RGBA',(l,l));z.paste(m.crop(q),((l-q[2]+q[0])//2,l-q[3]+q[1]));z.resize((128,128),Image.LANCZOS).save(S+f'p/{id}.webp',quality=84)
        ims=[Image.open(f'/root/w/pl/{id}.png').convert('RGB') for id,_ in OUT];W_=Image.new('RGB',(480*5,480*3))
        for i,m in enumerate(ims):W_.paste(m,(i%5*480,i//5*480))
        W_.save('/root/w/pl/sheet.png')
