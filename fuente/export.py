import pickle,numpy as np,json,struct,os,glob,random,math,re
from PIL import Image,ImageFilter,ImageDraw
R,META,AS,caps,DEN=pickle.load(open('prep.pkl','rb'))
P0='/home/user/zuujis-cc0/';S='site/'
def s2l(x):x=np.asarray(x,'f');return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
def l2s(x):x=np.clip(x,0,1);return np.where(x<=.0031308,x*12.92,1.055*x**(1/2.4)-.055)
import sys;sys.path.insert(0,'/root/w')
def texp(n,k):
    if n.startswith('Carpet'):return P0+f'ambientcg-materials-carpet/{n}/2K-JPG/{n}_2K-JPG_{dict(diff="Color",disp="Displacement")[k]}.jpg'
    if n=='Wicker005':return P0+f'ambientcg-materials-wicker/{n}/2K-JPG/{n}_2K-JPG_{dict(diff="Color",disp="Displacement")[k]}.jpg'
    return glob.glob(P0+f'polyhaven-textures-*/{n}/2k/{n}_{k}_2k.jpg')[0]
def load(p,sz,mode='RGB'):
    im=Image.open(p)
    if mode=='L' and im.mode.startswith('I'):
        a=np.asarray(im).astype('f');im=Image.fromarray((a/65535*255).astype('uint8'))
    return im.convert(mode).resize((sz,sz),Image.LANCZOS)
MATS={};TX={}
def save(n,a,q=86):Image.fromarray((l2s(a)*255+.5).astype('uint8')).save(S+f't/{n}.jpg',quality=q,subsampling=0 if q>88 else 2);return n+'.jpg'
# ideas intercambiables (capas.py): cada una se calcula en su carpeta web3_i, con VAR=i
nC=0;RC=[];bC=[];OC={}
for d in[f'../web{g}_{v}/' for g in(3,4,5) for v in range(1,11)]: # web3: muebles y pared; web4: luz del patio (CAPAS=l)
    if not os.path.exists(d+'bC.npy'):continue
    R3,M3,A3,_,_=pickle.load(open(d+'prep.pkl','rb'));R3=[r for r in R3 if r.get('capa')];assert all(r['at']==-1 for r in R3);b_=np.load(d+'bC.npy');assert len(b_)==sum(len(r['p']) for r in R3)
    FUERA={'s1','s3','s4','p3','p4','p5','l1','l3','l4','l5','l6','l7','l8','l9','l10'} # descartadas: la familia eligió mesa y sillas plegables (p1, p2) y luz escondida (l2)
    b_=np.concatenate([q for r,q in zip(R3,np.split(b_,np.cumsum([len(r['p']) for r in R3])[:-1])) if r['capa'] not in FUERA] or [b_[:0]]);R3=[r for r in R3 if r['capa'] not in FUERA]
    if not R3:continue
    us={r['mat'] for r in R3};META.update({k:x for k,x in M3.items() if k in us and k not in META});AS.update({k:x for k,x in A3.items() if k in us and k not in AS});RC+=R3;bC.append(b_);OC.update(pickle.load(open(d+'ocupa.pkl','rb')))
def rellena(R_,b): # mezcla la luz con sus vecinos de la misma cara y da la de al lado a lo que quedó encajado en el muro
    from scipy.spatial import cKDTree
    o=0
    for c in sorted({r['capa'] for r in R_}):
        ix=[];k=0
        for r in R_:
            if r['capa']==c:ix.append(np.arange(k,k+len(r['p'])))
            k+=len(r['p'])
        ix=np.concatenate(ix);P=np.concatenate([r['p'] for r in R_ if r['capa']==c]);N=np.concatenate([r['n'] for r in R_ if r['capa']==c]);q=np.nan_to_num(b[ix]).astype('f');ok=q.max(1)>.01
        for s0,sg,ra in((1,.07,.20),(0,.09,.30)):
            d,i=cKDTree(P[ok]).query(P,k=64,distance_upper_bound=ra,workers=-1);bo=np.append(q[ok],[[0]*3],0);no=np.append(N[ok],[[0]*3],0)
            w=np.exp(-(np.minimum(d,1)/sg)**2)*np.clip(np.einsum('ijk,ik->ij',no[i],N),0,1)**4+1e-9*(d<1);s=w.sum(1);m=(s>1e-8)&(ok if s0 else ~ok);q[m]=(np.einsum('ij,ijk->ik',w,bo[i])/np.maximum(s,1e-12)[:,None])[m]
        b[ix]=q
    return np.maximum(b,.02)
if RC:bC=rellena(RC,np.concatenate(bC));nC=len(bC);R=R+RC
hexes=[]
# muros interiores por zonas, para poder pintar unos sí y otros no; cortados a 1.10 m para la opción de media pared
def zona(c,n):
    x,y,z=c
    if n[0]>.9 and abs(x)<.01 and 5.6<y<11.11:return 'tele'
    if n[0]>.9 and abs(x)<.01 and 11.11<y<14.2:return 'comedor'
    if n[0]<-.9 and abs(x-W)<.01 and 6.09<y<9.31:return 'sofa'
    if n[1]>.9 and abs(y-5.64)<.01 and x<2.87:return 'entrada'
    if n[1]<-.9 and abs(y-14.18)<.01 and x<2.45:return 'fondo'
W=3.8;nuevos=[]
for r in list(R):
    if r['mat']!='white' or r['at']!=0 or r.get('capa') or r['room']not in(0,1):continue
    q=np.concatenate([r['p'],r['n'],r['u'],r['l']],1)[r['t']].astype('f8')   # triángulos (n,3,10)
    for eje,corte in((1,5.64),(1,6.10),(1,9.30),(1,11.11),(1,14.18),(2,1.10)):
        sale=[]
        for t in q:
            d=t[:,eje]-corte
            if d.max()<=1e-5 or d.min()>=-1e-5:sale.append(t);continue
            for sg in(1,-1):
                pol=[]
                for i in range(3):
                    a,b,da,db=t[i],t[(i+1)%3],d[i]*sg,d[(i+1)%3]*sg
                    if da>=0:pol.append(a)
                    if da*db<0:pol.append(a+(b-a)*da/(da-db))
                for i in range(1,len(pol)-1):sale.append(np.stack([pol[0],pol[i],pol[i+1]]))
        q=np.array(sale)
    c=q[:,:,:3].mean(1);n=q[:,:,3:6].mean(1);zs=[(zona(a,b) or '')+('_b' if a[2]<1.10 else '_a') if zona(a,b) else '' for a,b in zip(c,n)]
    R[[i for i,y in enumerate(R) if y is r][0]]=None
    for k in sorted(set(zs)):
        v=q[[i for i,y in enumerate(zs) if y==k]].reshape(-1,10);_,i_,v_=np.unique(np.round(v*np.array([5000]*3+[100]*3+[2000]*2+[40000]*2)).astype('i8'),axis=0,return_index=True,return_inverse=True);w_=v[i_].astype('f')
        mn='white'+('_'+k if k else '');META[mn]=META['white'];nuevos.append(dict(r,mat=mn,p=w_[:,:3],n=w_[:,3:6],u=w_[:,6:8],l=w_[:,8:],t=v_.ravel().reshape(-1,3).astype('i4')))
R=[r for r in R if r is not None]+nuevos;print('zonas',[(r['mat'],r['room'],len(r['t'])) for r in nuevos])
# tarja: acero satinado claro (el espejo del acero normal la dejaba negra)
for r in list(R):
    if r['mat']=='steel' and r['at']==0:
        c=r['p'][r['t']].mean(1);m=(c[:,0]>3.29)&(c[:,0]<3.69)&(c[:,1]>13.44)&(c[:,1]<13.99)&(c[:,2]>.675)&(c[:,2]<.865)
        if m.any():R.append(dict(r,mat='tarja',t=r['t'][m]));r['t']=r['t'][~m];META['tarja']=dict(META['steel'],col='#CFCDC8',metal=.15,rough=.38)
src=open('/root/w/house4.py').read();BASEC=re.search(r"BASEC='([^']+)'",src).group(1).split()
def role(h):
    h=h.upper();return BASEC.index(h) if h in BASEC else -1
def T(m):
    n=m['t'];key=f"{n}_{int(m['gray']*100)}"
    if key not in TX:
        sz=1024 if 'veneer' in n else 512
        a=s2l(np.asarray(load(texp(n,'diff'),sz),'f')/255);mx=a.max(-1,keepdims=True);mn=a.min(-1,keepdims=True)
        g=m['gray'];a=mx-(mx-a)*(1-g)     # HSV desaturation keeps value
        if m['bs']>=.5:
            d=np.asarray(load(texp(n,'disp'),sz,'L'),'f')/255;lo,hi=np.percentile(d,[2,98]);d=np.clip((d-lo)/(hi-lo),0,1)
            gy,gx=np.gradient(np.asarray(Image.fromarray((d*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)),'f')/255);sh=np.clip(1+(gx+gy)*(3 if 'teddy' in n else 2),.6,1.4)
            c=(.62+.38*d**.7)*sh;c/=c.mean();a=a*c[...,None]
        k=float(np.percentile(a,99.7));TX[key]=(save(key,a/k),k)
    return TX[key]
def tile(nm,m):
    w,h=m['w'],m['h'];nx,ny=(4,4) if w>.3 and h>.3 else (4,8) if w>=.3 else (10,6)
    if nm=='zel' or nm.startswith('bt'):nx,ny=12,4
    W_,H_=nx*w,ny*h;px=1024;sx=px;sy=1024;rnd=random.Random(5);a=s2l([int(m['a'][i:i+2],16)/255 for i in(1,3,5)]);b=s2l([int(m['b_'][i:i+2],16)/255 for i in(1,3,5)]);g=s2l([int(m['grout'][i:i+2],16)/255 for i in(1,3,5)])
    A=np.zeros((sy,sx,3),'f')+g;rng=np.random.default_rng(3)
    no=np.zeros((sy,sx),'f')
    for o in(4,8,16,32,64):
        z=rng.random((o,o));z=np.pad(z,((0,1),(0,1)),mode='wrap');no+=np.asarray(Image.fromarray(z.astype('f')).resize((sx,sy),Image.BICUBIC))/(o**.45)
    no=(no-no.mean())/no.std();gp=m['gap']/2
    for j in range(ny):
        for i in range(-1,nx+1):
            of=(m['offset'] if j%2 else 0);x0,x1=(i+of)*w+gp,(i+1+of)*w-gp;y0,y1=j*h+gp,(j+1)*h-gp;X0,X1=max(0,round(x0/W_*sx)),min(sx,round(x1/W_*sx));Y0,Y1=round(y0/H_*sy),round(y1/H_*sy)
            if X1<=X0:continue
            r_=random.Random((i%nx)*99+j).random();A[Y0:Y1,X0:X1]=a*(1-r_)+b*r_
            e=max(1,round(.0015/W_*sx));A[Y0:Y1,X1-e:X1]*=.93;A[Y1-e:Y1,X0:X1]*=.93
    A*=(1+no*.035*m['noise_col']*1.6)[...,None];rt=A/a;k=float(rt.max());rl=role(m['a'])
    return save('tile_'+nm,(rt/k)[::-1],84),k,[W_,H_]
for r in R:
    mn=r['mat']
    if mn in MATS:continue
    d=dict(r=.6);MATS[mn]=d
    if mn in META:
        m=META[mn];kd=m['kind'];d['r']=m.get('rough') or .7;d['m']=m.get('metal',0)
        if kd=='texmat':t,k=T(m);d.update(tex=t,k=k,c=m['tint'] or '#FFFFFF')
        elif kd=='tiles':t,k,rp=tile(mn,m);d.update(tex=t,k=k,c=m['a'],rep=rp)
        elif kd=='art':d.update(art=m['file'][:-4],c='#FFFFFF')
        elif kd=='emis':d.update(e=m['s'],c=m['col'])
        else:d.update(c=m['col'])
        if mn=='shade':d['e']=1.6
        if mn=='pfloor':
            Image.open('/root/w/tex/patio.jpg').convert('RGB').resize((1024,1024),Image.LANCZOS).save(S+'t/patio.jpg',quality=84);d.update(tex='patio.jpg',c='#FFFFFF')
        if mn in('jar','glass','water'):d['a']=.3 if mn!='water' else .55
        if mn=='glass':d['a']=.40;d['c']='#DFEAEE';d['r']=.15 # techo de policarbonato
        i=role(d['c'])
        if i>=0:d['p']=i
    elif mn in AS:
        a=AS[mn];d['r']=.55 if any(x in mn for x in('leav','cala','anth','plant')) else .5 if 'wine' not in mn else .15;d['ds']=int(any(x in mn for x in('leav','cala','anth','fern','plant_04')))
        if mn.startswith('perro_'):d['r']=a['rough'];d['ds']=0
        if a['tex']:
            b=os.path.basename(a['tex']);n=re.sub(r'_diff.*','',b);dr=os.path.dirname(a['tex']);al=[f for f in glob.glob(dr+f'/{n}_alpha*')+glob.glob(dr+f'/{n}_opacity*')]
            sz=1024 if any(x in mn for x in('perro_','pachira_aquatica_01_l','calathea','fern')) else 512;im=load(a['tex'],sz)
            if al and 'wine' not in mn:
                im.putalpha(load(al[0],sz,'L'));im.save(S+f't/{n}.webp',quality=82);d.update(tex=n+'.webp',at=1)
            else:im.save(S+f't/{n}.jpg',quality=82);d['tex']=n+'.jpg'
            d['c']='#FFFFFF'
        else:d['c']='#%02x%02x%02x'%tuple((l2s(np.array(a['col'][:3]))*255).astype(int))
# label-map art
src_a=open('/root/w/art.py').read()
cols=dict(CR='(0,)*3',T='(1,)*3',S='(2,)*3',D='(3,)*3',O='(4,)*3',P='(5,)*3')
a=re.sub(r"def paper.*?\n    .*\n",'def paper(w,h,c):\n    return Image.new("RGB",(w,h),tuple(c))\n',src_a);a=re.sub(r"def save.*\n","def save(im,n): im.convert('RGB').split()[0].resize((im.width*3//4,im.height*3//4),Image.NEAREST).save(f'OUT/{n}.png')\n",a)
a=a.replace("CR=(240,231,215);T=(190,112,78);S=(139,152,122);D=(62,58,52);O=(214,168,110);P=(222,190,165)","CR=(0,0,0);T=(1,1,1);S=(2,2,2);D=(3,3,3);O=(4,4,4);P=(5,5,5)").replace('(104,120,92)','(6,6,6)').replace('(226,214,194)','(7,7,7)').replace('(188,160,136)','(5,5,5)').replace('(178,128,104)','(1,1,1)').replace('(150,158,132)','(2,2,2)').replace("im.save('tex/rug.png')","im.split()[0].resize((im.width*3//4,im.height*3//4),Image.NEAREST).save('OUT/rug.png')").replace('OUT',S+'t')
exec(compile(a,'art','exec'),{})
import glob as gl
for n in('art1','art2','art3','art4'):print(n,sorted(set(np.asarray(Image.open(S+f't/{n}.png')).ravel())))
# lightmaps
MX=dict(I=4.,P=6.,V=6.)
def dil(x,m,n=6):
    x=x.copy();m=m.copy()
    for _ in range(n):
        ac=np.zeros_like(x);c=np.zeros(m.shape,'f')
        for d in((0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)):
            mm=np.roll(m,d,(0,1));ac+=np.roll(x,d,(0,1))*mm[...,None];c+=mm
        nw=(~m)&(c>0);x[nw]=ac[nw]/c[nw][...,None];m|=nw
    return x
WB=np.array([.94,1,1.08]);WP=np.array([1.03,1,.90])  # interior más neutro; patio menos azul en la sombra
def enc(x,mx,wb=WB):return (np.clip(x*wb/mx,0,1)**.5*255+.5).astype('uint8')
for w in('I','P'):
    if not os.path.exists(f'b{w}.npy'):continue
    b=np.load(f'b{w}.npy');m=b[...,3]>.5
    x=dil(b[...,:3].astype('f'),m,8)
    try:
        import pyoidn as o
        dv=o.Device();dv.commit();f=o.Filter(dv,'RTLightmap');x=np.ascontiguousarray(x,'f');y=np.zeros_like(x)
        f.set_image('color',x,o.OIDN_FORMAT_FLOAT3,x.shape[1],x.shape[0]);f.set_image('output',y,o.OIDN_FORMAT_FLOAT3,x.shape[1],x.shape[0]);f.commit();f.execute();print('oidn',dv.get_error() if hasattr(dv,'get_error') else '',y.mean(),x.mean())
        if y.mean()>.3*x.mean():x=y
    except Exception as e:print('OIDN FAIL',repr(e))
    x=x.copy()
    for at,(X,Y,w_,h_),_ in pickle.load(open('esq.pkl','rb')):
        if at==0 and w=='I':
            q=x[Y:Y+h_,X:X+w_];L=q.mean(2);ax=int(L.std(0).mean()>L.std(1).mean());pr=L.mean(1-ax);print('esquina',w_,h_,pr[::max(1,len(pr)//8)].round(2));pr=np.median(L,1) if h_<w_ else np.median(L,0);k=int(np.argmax(pr))
            if h_<w_:q[:]=q[k:k+1]
            else:q[:]=q[:,k:k+1]
    for at,(X,Y,w_,h_) in pickle.load(open('rects.pkl','rb')): #  la orilla de cada cara toma el valor de adentro (evita juntas oscuras)
        if at!=(w=='P') or b.shape[0]<2000:continue
        q=x[Y:Y+h_,X:X+w_]
        for e in(1,0) if min(w_,h_)>16 else (0,):
            if h_>4:q[e]=q[e+1];q[-1-e]=q[-2-e]
            if w_>4:q[:,e]=q[:,e+1];q[:,-1-e]=q[:,-2-e]
    for at,(X,Y,w_,h_) in pickle.load(open('rects.pkl','rb')): # y el margen repite la orilla
        if at!=(w=='P') or b.shape[0]<2000:continue
        for e in(1,2):
            x[Y-e,X:X+w_]=x[Y,X:X+w_];x[Y+h_-1+e,X:X+w_]=x[Y+h_-1,X:X+w_]
        for e in(1,2):
            x[Y-2:Y+h_+2,X-e]=x[Y-2:Y+h_+2,X];x[Y-2:Y+h_+2,X+w_-1+e]=x[Y-2:Y+h_+2,X+w_-1]
    print(w,'cover',m.mean(),'clip',(x[m]>MX[w]).mean());Image.fromarray(enc(x,MX[w],WP if w=='P' else WB)[::-1]).save(S+f'luz-{w}.jpg',quality=90,subsampling=0)
MN=3.
for v in(2,): # luz de noche del patio, una por idea
    if not os.path.exists(f'../web4_{v}/bN.npy'):continue
    b=np.load(f'../web4_{v}/bN.npy');m=b[...,3]>.5;x=dil(b[...,:3].astype('f'),m,6);import pyoidn as o
    dv=o.Device();dv.commit();f=o.Filter(dv,'RTLightmap');x=np.ascontiguousarray(x,'f');y=np.zeros_like(x);f.set_image('color',x,o.OIDN_FORMAT_FLOAT3,x.shape[1],x.shape[0]);f.set_image('output',y,o.OIDN_FORMAT_FLOAT3,x.shape[1],x.shape[0]);f.commit();f.execute()
    print('noche',v,x[m].mean(),y[m].mean(),(x[m]>MN).mean());Image.fromarray(enc(y if y.mean()>.3*x.mean() else x,MN,np.ones(3))[::-1]).save(S+f'luz-N{v}.jpg',quality=88,subsampling=0)
bV=np.load('bV.npy');bV=np.concatenate([bV,bC]) if nC else bV;assert len(bV)==sum(len(r['p']) for r in R if r['at']==-1);bV=np.nan_to_num(bV);# alambres del escurridor: sus puntas quedan dentro del aro sin luz; toman la del vértice iluminado más cercano
from scipy.spatial import cKDTree as _K
_P=np.concatenate([r['p'] for r in R if r['at']==-1]);_i=np.nonzero(((_P>[3.255,13.82,.90])&(_P<[3.725,14.17,1.16])).all(1))[0];_l=bV[_i].max(1)>.05
_d,_j=_K(_P[_i[_l]]).query(_P[_i[~_l]],k=6);bV[_i[~_l]]=bV[_i[_l]][_j].mean(1)*.7
print('V zero frac',(bV.max(1)<1e-4).mean(),bV.mean())
# glb
vo=0
for dest,Rs_ in(("casa.glb",[r for r in R if not r.get("capa")]),("capas.glb",[r for r in R if r.get("capa")])): # las ideas van aparte para que la casa abra igual de rápido
    J=dict(asset=dict(version='2.0',generator='casa'),extensionsUsed=['KHR_mesh_quantization'],extensionsRequired=['KHR_mesh_quantization'],scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name='casa',rotation=[-math.sqrt(.5),0,0,math.sqrt(.5)],children=[])],meshes=[],materials=[],accessors=[],bufferViews=[]);B=bytearray();mid={}
    def add(a,ct,ty,norm=False,tgt=34962,mm=None):
        while len(B)%4:B.append(0)
        st=a.strides[0] if a.ndim>1 else a.itemsize;v=dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes,target=tgt)
        if tgt==34962:v['byteStride']=st
        J['bufferViews'].append(v);B.extend(a.tobytes());c=dict(bufferView=len(J['bufferViews'])-1,componentType=ct,count=len(a),type=ty)
        if norm:c['normalized']=True
        if mm:c['min'],c['max']=mm
        J['accessors'].append(c);return len(J['accessors'])-1
    def lin(h):return [float(x) for x in s2l([int(h[i:i+2],16)/255 for i in(1,3,5)])]
    mn_is=lambda r:r['mat'] in('jar','glass','water')
    for r in Rs_:
        irr=None
        if r['at']==-1:irr=bV[vo:vo+len(r['p'])];vo+=len(r['p'])
        if mn_is(r):irr=np.full((len(r['p']),3),.6)
        if r['room']==5:irr=np.repeat((.45+.5*np.clip(r['n'][:,2],0,1)+.3*abs(r['n'][:,1]))[:,None],3,1)
        mn=r['mat']
        if mn not in mid:
            mid[mn]=len(J['materials']);d=MATS[mn];J['materials'].append(dict(name=mn,pbrMetallicRoughness=dict(baseColorFactor=[*[min(1,x*d.get('k',1)) for x in lin(d['c'])],1],metallicFactor=d.get('m',0),roughnessFactor=d['r']),extras=d))
        if r['at']==-1 and r['room']!=5 and 'p' in r: # quita caras interiores que nunca reciben luz ni se ven
            z=irr.max(1)<.004;keep=~z[r['t']].all(1) if MATS[mn].get('e') is None else np.ones(len(r['t']),bool)
            if keep.sum()>3 and mn not in('soil',):
                t=r['t'][keep];us_=np.unique(t);mp=np.full(len(z),-1);mp[us_]=np.arange(len(us_));r=dict(r,p=r['p'][us_],n=r['n'][us_],u=r['u'][us_],l=r['l'][us_],t=mp[t].astype('i4'));irr=irr[us_]
        if r.get('capa'): # las capas vienen con los vértices sueltos: se sueldan los iguales
            _,i_,v_=np.unique(np.round(np.concatenate([r['p']*5000,r['n']*100,r['u']*2000],1)).astype('i4'),axis=0,return_index=True,return_inverse=True);t=v_.ravel()[r['t']];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
            r=dict(r,p=r['p'][i_],n=r['n'][i_],u=r['u'][i_],l=r['l'][i_],t=t.astype('i4'));irr=irr[i_]
        p=r['p'];lo=p.min(0);sc=float((p.max(0)-lo).max()) or 1;n=len(p);q=np.zeros((n,4),'<u2');q[:,:3]=np.round((p-lo)/sc*65535)
        nn=np.zeros((n,4),'i1');nn[:,:3]=np.round(r['n']*127);at=dict(POSITION=add(q,5123,'VEC3',True,mm=([0,0,0],[int(x) for x in q[:,:3].max(0)])),NORMAL=add(nn,5120,'VEC3',True))
        ex=dict(room=r['room'],at=r['at'])
        if r.get('capa'):ex['capa']=r['capa']
        if 'tex' in MATS[mn] or 'art' in MATS[mn]:
            rp=np.array(MATS[mn].get('rep',[1,1]));u=r['u']/rp;ul=np.floor(u.min(0));us=float((u-ul).max()) or 1;at['TEXCOORD_0']=add(np.round((u-ul)/us*65535).astype('<u2'),5123,'VEC2',True);ex['uv']=[us,*[float(x)%1 for x in ul]]
        if r['at']>=0:at['TEXCOORD_1']=add(np.round(r['l']*65535).astype('<u2'),5123,'VEC2',True)
        if irr is not None:
            c=np.full((n,4),255,'u1');c[:,:3]=enc(irr,MX['V'],WP if r['room'] in(3,5) else WB);at['COLOR_0']=add(c,5121,'VEC4',True)
        t=r['t'].ravel();ix=add(t.astype('<u2') if n<65536 else t.astype('<u4'),5123 if n<65536 else 5125,'SCALAR',tgt=34963)
        J['meshes'].append(dict(primitives=[dict(attributes=at,indices=ix,material=mid[mn])],extras=ex));J['nodes'].append(dict(mesh=len(J['meshes'])-1,translation=[float(x) for x in lo],scale=[sc]*3));J['nodes'][0]['children'].append(len(J['nodes'])-1)
    J['buffers']=[dict(byteLength=len(B))]
    js=json.dumps(J,separators=(',',':')).encode();js+=b' '*(-len(js)%4);B+=b'\0'*(-len(B)%4)
    open(S+dest,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(B))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(B),b'BIN\0')+B)
w=np.load('walk.npy');o=np.load('occ.npy')
g=[''.join('2' if w[y,x] else '1' if o[y,x] else '0' for x in range(w.shape[1])) for y in range(w.shape[0])]
def ancho(o):
    D=o.copy()
    for dy in range(-3,4):
        for dx in range(-3,4):
            if dx*dx+dy*dy<=10:D|=np.roll(np.roll(o,dy,0),dx,1)
    return D
pies={k:[[int(i) for i in np.nonzero((ancho(v)&w).ravel())[0]],[int(i) for i in np.nonzero((v&~o).ravel())[0]]] for k,v in OC.items()}
json.dump(dict(cell=.05,grid=g,caps=caps,max=dict(MX,N=MN),capas=pies,focos={k:v for k,v in json.load(open('focos.json')).items() if k=='l2'}),open(S+'plano.json','w'),separators=(',',':'))
ns={};i=src.index('BASEC=');exec(src[i:src.index('if PAL:',i)],ns);json.dump(ns['PALS'],open('pals.json','w'));print(BASEC);print(ns['PALS'])
os.system('du -sh site site/t; ls -la site')
