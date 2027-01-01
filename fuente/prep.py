import pickle,numpy as np,math,json,collections
OUT,META,AS=pickle.load(open('geo.pkl','rb'))
W=3.8
def densa(o,L=.10):
    # parte los triángulos grandes: la luz de las capas va por vértice
    t=o['tl'];A={k:o[k][t] for k in('w','n','loc')};A['uv']=o['uv'][t] if o['uv'] is not None else None;tp,mi=o['tp'],o['mi']
    for _ in range(14):
        w=A['w'];e=np.stack([np.linalg.norm(w[:,(i+1)%3]-w[:,i],axis=1) for i in range(3)],1);m=e.max(1)>L
        if not m.any():break
        ix=e.argmax(1);r=np.arange(len(w));a,b,c=ix,(ix+1)%3,(ix+2)%3;B={}
        for k,v in A.items():
            if v is None:B[k]=None;continue
            h=(v[r,a]+v[r,b])/2;t1=np.stack([v[r,a],h,v[r,c]],1)[m];t2=np.stack([h,v[r,b],v[r,c]],1)[m];B[k]=np.concatenate([v[~m],t1,t2])
        tp=np.concatenate([tp[~m],tp[m],tp[m]]);mi=np.concatenate([mi[~m],mi[m],mi[m]]);A=B
    for k in('w','n','loc'):o[k]=A[k].reshape(-1,3)
    if A['uv'] is not None:o['uv']=A['uv'].reshape(-1,2)
    o['tl']=np.arange(len(tp)*3).reshape(-1,3);o['tp'],o['mi']=tp,mi
for o in OUT:
    if o.get('capa'):densa(o)
print('tris V',sum(len(o['tl']) for o in OUT if not o['lm']),'LM objs',sum(o['lm'] for o in OUT))
c=collections.Counter()
for o in OUT:
    if not o['lm']:c[o['name'].split('.')[0]]+=len(o['tl'])
print(c.most_common(14))
SKIP={'jar','glass','water'}
def room(p):
    x,y,z=p
    if y<5.5:return 4 if(x>2.86 and y>4.33 and z<2.4) else 3
    if x>2.86 and y<5.97 and z<2.5:return 4
    return 0 if y<11.12 else 1 if y<14.26 else 2 if y<17.17 else 3
def rotm(r):
    a,b,c=r;ca,sa,cb,sb,cc,sc=math.cos(a),math.sin(a),math.cos(b),math.sin(b),math.cos(c),math.sin(c)
    X=np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]]);Y=np.array([[cb,0,sb],[0,1,0],[-sb,0,cb]]);Z=np.array([[cc,-sc,0],[sc,cc,0],[0,0,1]]);return Z@Y@X
def surfuv(o,li,tri_n,mn):
    """li: loops (n,3) of tris ; returns uv (n,3,2)"""
    m=META.get(mn);L=o['loc'][li];ax=np.argmax(abs(tri_n),1)
    if m is None or m['kind']=='art' : 
        return o['uv'][li] if o['uv'] is not None else np.zeros(li.shape+(2,),'f')
    if m['kind']=='tiles':
        a={'x':0,'y':1,'z':2};i,j=(a[q] for q in m['axes']);W3=o['w'][li];ox,oy=m['org'];return np.stack([(W3[...,i]+ox),(W3[...,j]+oy)],-1)
    if mn=='pfloor':return o['w'][li][...,:2]/.66
    if m['kind']!='texmat':return np.zeros(li.shape+(2,),'f')
    P=(L/m['size'])@rotm(m['rot']).T
    U=np.empty(li.shape+(2,),'f')
    for a,(i,j) in((0,(1,2)),(1,(0,2)),(2,(0,1))):
        q=ax==a;U[q]=P[q][...,(i,j)]
    return U
# axis aligned boxes for culling + caps
bx=[];bi=[]
for k,o in enumerate(OUT):
    if o['name'].startswith('box') and o['lm']:
        lo,hi=o['w'].min(0),o['w'].max(0)
        if len(o['tl'])==12 and all(max(abs(n))>.999 for n in o['n'][:24]):bx.append((*lo,*hi));bi.append(k)
bx=np.array(bx);bi=np.array(bi)
rects=[[],[]] # atlas I,P
faces=[]
for k,o in enumerate(OUT):
    if not o['lm']:continue
    for p in np.unique(o['tp']):
        t=o['tl'][o['tp']==p];mn=o['mats'][o['mi'][o['tp']==p][0]];l=t.ravel();v=o['w'][l];n=np.cross(v[1]-v[0],v[2]-v[0]);ar=np.linalg.norm(n)
        if ar<1e-9:continue
        n/=ar;c=v.mean(0);u1=np.unique(l);poly=o['w'][u1]
        # cull
        if (c[0]<-.12 and n[0]<-.9) or (c[0]>W+.12 and n[0]>.9) or (c[1]>17.15 and n[1]>.9) or (c[2]<-.02 and n[2]<-.9 and c[1]>5) :continue
        if mn in SKIP:continue
        mid=poly.mean(0);S=np.array([mid+(q-mid)*f for q in poly for f in(.05,.5,.94)])+n*.004
        ins=((S[:,None]>bx[None,:,:3]-1e-5)&(S[:,None]<bx[None,:,3:]+1e-5)).all(2);ins[:,bi==k]=False
        if ins.any(1).all():continue
        # 2d basis along longest edge
        e=[(np.linalg.norm(poly[a]-poly[b]),a,b) for a in range(len(poly)) for b in range(a)]
        ed=[];q=o['w'][o['tl'][o['tp']==p]]
        E=np.concatenate([q[:,1]-q[:,0]]) if len(poly)<4 else q[:,(1,2,0)].reshape(-1,3)-q.reshape(-1,3)
        dd=[]
        for x in E:
            x=x/np.linalg.norm(x);y=np.cross(n,x);a,b=poly@x,poly@y;dd.append((np.ptp(a)*np.ptp(b),tuple(x)))
        x=np.array(min(dd)[1]);y=np.cross(n,x);A=poly@x;B=poly@y
        if np.ptp(B)>np.ptp(A):x,y=y,-x;A=poly@x;B=poly@y
        at=1 if room(c+n*.05)==3 or c[2]>2.95 else 0
        faces.append(dict(o=k,t=t,mn=mn,n=n,x=x,y=y,a0=A.min(),b0=B.min(),w=np.ptp(A),h=np.ptp(B),at=at,c=c))
print('faces',len(faces),'area',[sum(f['w']*f['h'] for f in faces if f['at']==a) for a in(0,1)])
SZ=[3072,2048];DEN=[]
def pack(fs,den,sz,PAD=3):
    # shelf packing
    q=[(max(2,math.ceil(f['w']*den*f.get('q',1)))+PAD*2,max(2,math.ceil(f['h']*den*f.get('q',1)))+PAD*2,f) for f in fs];q.sort(key=lambda z:(-z[1],-z[0]));sh=[];Y=0
    for w,h,f in q:
        if w>sz:return False
        for s in sh:
            if s[0]+w<=sz and h<=s[2]:break
        else:
            if Y+h>sz:return False
            s=[0,Y,h];sh.append(s);Y+=h
        f['px']=(s[0]+PAD,s[1]+PAD,w-PAD*2,h-PAD*2);s[0]+=w
    return True
for f in faces:
    f['q']=1
    if f['at']==0 and (f['c'][2]>2.9 or f['mn'] in('grd','street')):f['q']=.25
    if f['at']==1 and f['c'][2]>2.7:f['q']=.5
    if f['at']==0 and f['mn']=='ceil':f['q']=.6
for a in(0,1):
    fs=[f for f in faces if f['at']==a];lo,hi=10,900
    while hi-lo>2:
        m=(lo+hi)/2
        if pack(fs,m,SZ[a]):lo=m
        else:hi=m
    pack(fs,lo,SZ[a]);DEN.append(lo)
print('texels/m',DEN)
# build groups: key (mat,room,atlas or -1)
G=collections.defaultdict(lambda:dict(p=[],n=[],u=[],l=[],nm=[]))
for f in faces:
    o=OUT[f['o']];P=o['w'][f['t']];nt=len(f['t']);ln=o['ln'][o['tp'][(o['tl']==f['t'][0]).all(1)][0]]
    u=surfuv(o,f['t'],np.repeat(ln[None],nt,0),f['mn']);X,Y,w,h=f['px'];sz=SZ[f['at']]
    l=np.stack([(X+.5+((P@f['x']-f['a0'])/max(f['w'],1e-6))*(w-1))/sz,(Y+.5+((P@f['y']-f['b0'])/max(f['h'],1e-6))*(h-1))/sz],-1)
    f['esq']=bool(f['n'][1]>.9 and abs(f['c'][1]-6.1)<.002 and f['c'][0]<3.06)
    if f['esq'] and f['c'][0]<2.94:continue # cara repetida en la esquina del baño
    g=G[(f['mn'],room(f['c']+f['n']*.05),f['at'],'')];sg=lambda v,lo,l:np.where(v-lo>l*.5+1e-6,1.,np.where(v-lo<l*.5-1e-6,-1.,0.));P2=P+(sg(P@f['x'],f['a0'],f['w'])[...,None]*f['x']+sg(P@f['y'],f['b0'],f['h'])[...,None]*f['y'])*.0006;g['p'].append(P2.reshape(-1,3));g['n'].append(np.repeat(f['n'][None],nt*3,0));g['u'].append(u.reshape(-1,2));g['l'].append(l.reshape(-1,2))
seenout=0
for o in OUT:
    if o['lm']:continue
    tn=o['ln'][o['tp']];c=(o['w'].min(0)+o['w'].max(0))/2;r=room(c);k=o['name'].split('.')[0]
    if k in('box','prism') and (c[0]<-.3 or c[0]>4.1 or c[1]<-.3 or c[1]>17.4 or max(np.ptp(o['w'],0))>12.5):
        if c[1]>17.5 and abs(c[0]-2.5)<.1:
            seenout+=1
            if seenout>1:continue
        r=5
    for m in np.unique(o['mi']):
        mn=o['mats'][m] if m<len(o['mats']) else None
        if mn is None:continue
        s=o['mi']==m;t=o['tl'][s];g=G[(mn,r,-1,o.get('capa',''))];g['p'].append(o['w'][t].reshape(-1,3));g['n'].append(o['n'][t].reshape(-1,3));u=surfuv(o,t,tn[s],mn);g['u'].append(u.reshape(-1,2));g['l'].append(np.zeros((len(t)*3,2)))
        if k in('lathe','curtain','throw','q','back','roofp') and META.get(mn,{}).get('kind')!='emis':
            t2=t[:,::-1];g['p'][-1]=g['p'][-1]+g['n'][-1]*.0002;n2=-o['n'][t2].reshape(-1,3);g['p'].append(o['w'][t2].reshape(-1,3)+n2*.0002);g['n'].append(n2);g['u'].append(surfuv(o,t2,tn[s],mn).reshape(-1,2));g['l'].append(np.zeros((len(t)*3,2)))
R=[]
for (mn,r,at,cp),g in G.items():
    P=np.concatenate(g['p']);N=np.concatenate(g['n']);U=np.concatenate(g['u']);Lm=np.concatenate(g['l'])
    # weld
    K=np.concatenate([np.round(P*8000),np.round(N*24),np.round(U*2000),np.round(Lm*20000)],1).astype(np.int64)
    _,ix,inv=np.unique(K,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();T=inv.reshape(-1,3);T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]
    # order by first use
    order=np.full(len(ix),-1);fl=T.ravel();_,fi=np.unique(fl,return_index=True);seq=fl[np.sort(fi)];order[seq]=np.arange(len(seq))
    R.append(dict(capa=cp,mat=mn,room=r,at=at,p=P[ix][seq].astype('f'),n=N[ix][seq].astype('f'),u=U[ix][seq].astype('f'),l=Lm[ix][seq].astype('f'),t=order[T].astype(np.int32)))
print('groups',len(R),'verts',sum(len(r['p']) for r in R),'tris',sum(len(r['t']) for r in R))
for a in(-1,0,1):print(a,sum(len(r['p']) for r in R if r['at']==a),sum(len(r['t']) for r in R if r['at']==a))
# caps at the maqueta cut
ZC=2.0;caps=[]
for k,o in enumerate(OUT):
    if o['lm'] and o['name'].startswith('box'):
        lo,hi=o['w'].min(0),o['w'].max(0)
        if lo[2]<ZC-.05 and hi[2]>ZC and lo[1]>-1 and hi[1]<17.4 and lo[0]>-1 and hi[0]<4.5 and o['mats'][0] not in SKIP and len(o['tl'])==12:caps.append([round(float(v),3) for v in(lo[0],lo[1],hi[0],hi[1])]+[o['mats'][0]])
print('caps',len(caps))
pickle.dump((R,META,AS,caps,DEN),open('prep.pkl','wb'));pickle.dump([(f['at'],f['px'],[float(v) for v in(*f['x'],*f['y'],f['a0'],f['b0'],f['w'],f['h'])]) for f in faces if f['esq'] and f['c'][0]>=2.94],open('esq.pkl','wb'));pickle.dump([(f['at'],f['px']) for f in faces],open('rects.pkl','wb'))
# walk grid
C=.05;gx,gy=int(4.2/C),int(17.6/C);occ=np.zeros((gy,gx),bool);OC=collections.defaultdict(lambda:np.zeros((gy,gx),bool));flo=np.zeros((gy,gx),bool)
def fl_h(y):return np.where(y<5.5,-.15,np.where(y<14.25,0,-.1))
for o in OUT:
    P=o['w'][o['tl']];k=o['name'].split('.')[0]
    lo,hi=P.min(1),P.max(1);f=fl_h(P[...,1].mean(1));s=(hi[:,2]>f+.17)&(lo[:,2]<f+1.6)&(lo[:,1]>-.6)&(hi[:,1]<17.6)
    for a,b in zip(lo[s],hi[s]):
        x0,x1=int(max(a[0],0)/C),int(min(max(b[0]-1e-4,0),4.19)/C);y0,y1=int(max(a[1],0)/C),int(min(max(b[1]-1e-4,0),17.55)/C)
        # rasterise coarse: bbox of small tris; for big tris in vertical plane bbox is thin
        (OC[o['capa']] if o.get('capa') else occ)[y0:y1+1,x0:x1+1]|=True
import pickle as pk
X=(np.arange(gx)+.5)*C;occ[:,X>3.8]=True;occ[:4]=True;occ[int(17.0/C):]=True
r=3;D=occ.copy()
for dy in range(-r,r+1):
    for dx in range(-r,r+1):
        if dx*dx+dy*dy<=r*r+1:D|=np.roll(np.roll(occ,dy,0),dx,1)
seen=np.zeros_like(D);st=[(int(9.9/C),int(1.5/C))];assert not D[st[0]],'start blocked'
while st:
    y,x=st.pop()
    if seen[y,x] or D[y,x]:continue
    seen[y,x]=True
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        if 0<=y+a<gy and 0<=x+b<gx:st.append((y+a,x+b))
pickle.dump({k:v for k,v in OC.items()},open('ocupa.pkl','wb'));np.save('walk.npy',seen);np.save('occ.npy',occ)
for y in range(gy-1,-1,-6):print('%5.2f '%(y*C)+''.join('.' if seen[y,x] else '#' if occ[y,x] else '-' for x in range(0,gx,2)))
