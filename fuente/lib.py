import bpy,bmesh,math,random,glob,os
from mathutils import Vector,Matrix,noise
P='/home/user/zuujis-cc0/'
PT=P+'polyhaven-textures-'
WOOD=PT+'wood/%s/2k/%s_%s_2k.jpg'
def tex(n,k):
    if n.startswith('Carpet'): return P+f'ambientcg-materials-carpet/{n}/2K-JPG/{n}_2K-JPG_{ {"diff":"Color","disp":"Displacement","rough":"Roughness"}[k]}.jpg'
    if n=='Wicker005': return P+f'ambientcg-materials-wicker/{n}/2K-JPG/{n}_2K-JPG_{ {"diff":"Color","disp":"Displacement","rough":"Roughness"}[k]}.jpg'
    if n=='Wicker010A': return P+f'ambientcg-materials-wicker/{n}/1K-JPG/{n}_1K-JPG_{ {"diff":"Color","disp":"Displacement","rough":"Roughness"}[k]}.jpg'
    return glob.glob(PT+f'*/{n}/2k/{n}_{k}_2k.jpg')[0]
def srgb(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
MATS={}
def mat(name,col='#ffffff',rough=.5,metal=0,**k):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;MATS[name]=m
    b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=srgb(col);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def emis(name,col,s):
    m=mat(name,'#000000',1);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=srgb(col);b.inputs['Emission Strength'].default_value=s;return m
def N(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for a,v in k.items(): setattr(n,a,v)
    return n
def L(m,a,b): m.node_tree.links.new(a,b)
def coords(m,scale=1,rot=(0,0,0),obj=True):
    c=N(m,'ShaderNodeTexCoord');mp=N(m,'ShaderNodeMapping');s=scale if isinstance(scale,tuple) else(scale,)*3
    mp.inputs['Scale'].default_value=s;mp.inputs['Rotation'].default_value=rot;L(m,c.outputs['Object'],mp.inputs['Vector']);return mp.outputs['Vector']
def img(m,path,vec,non=False):
    t=N(m,'ShaderNodeTexImage',projection='BOX',projection_blend=.15);t.image=bpy.data.images.load(path,check_existing=True)
    if non:t.image.colorspace_settings.name='Non-Color'
    L(m,vec,t.inputs['Vector']);return t.outputs['Color']
def bump(m,h,strength=.3,dist=.003):
    b=N(m,'ShaderNodeBump');b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=dist;L(m,h,b.inputs['Height']);L(m,b.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Normal'])
def texmat(name,t,size=1.,tint=None,gray=0,bright=1,rough=None,bs=.4,bd=.002,rot=(0,0,0),sheen=0,mean=None,**k):
    """photo texture, box projected; gray=desaturate, tint multiplies"""
    if name in MATS:return MATS[name]
    m=mat(name,'#ffffff',rough or .6,0,**k);b=m.node_tree.nodes['Principled BSDF'];v=coords(m,1/size,rot)
    c=img(m,tex(t,'diff'),v)
    h=N(m,'ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=1-gray;h.inputs['Value'].default_value=bright;L(m,c,h.inputs['Color']);c=h.outputs[0]
    if tint:
        x=N(m,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');x.inputs[0].default_value=1;L(m,c,x.inputs[6]);x.inputs[7].default_value=srgb(tint);c=x.outputs[2]
    L(m,c,b.inputs['Base Color'])
    if rough is None:L(m,img(m,tex(t,'rough'),v,True),b.inputs['Roughness'])
    if bs: bump(m,img(m,tex(t,'disp'),v,True),bs,bd)
    if sheen: b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Sheen Roughness'].default_value=.4
    return m
def wallpaint(name,col,b=.12,scale=60,rough=.85,var=.04):
    if name in MATS:return MATS[name]
    m=mat(name,col,rough);v=coords(m);n=N(m,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=6;L(m,v,n.inputs['Vector']);bump(m,n.outputs[0],b,.003)
    n2=N(m,'ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.6;n2.inputs['Detail'].default_value=5;L(m,v,n2.inputs['Vector'])
    h=N(m,'ShaderNodeHueSaturation');h.inputs['Color'].default_value=srgb(col);mr=N(m,'ShaderNodeMapRange');mr.inputs[3].default_value=1-var*2;mr.inputs[4].default_value=1+var*2;L(m,n2.outputs[0],mr.inputs[0]);L(m,mr.outputs[0],h.inputs['Value']);L(m,h.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']);return m
def tiles(name,a,b_,grout,w,h,offset=0,gap=.004,rough=.25,axes='xy',bs=.5,noise_col=.5,org=(0,0)):
    if name in MATS:return MATS[name]
    m=mat(name,a,rough);c=N(m,'ShaderNodeTexCoord');s=N(m,'ShaderNodeSeparateXYZ');cb=N(m,'ShaderNodeCombineXYZ');L(m,c.outputs['Object'],s.inputs[0])
    for i,x in enumerate(axes):
        ad=N(m,'ShaderNodeMath',operation='ADD');ad.inputs[1].default_value=org[i]+50*(w if i==0 else h);L(m,s.outputs['xyz'.index(x)],ad.inputs[0]);L(m,ad.outputs[0],cb.inputs[i])
    t=N(m,'ShaderNodeTexBrick',offset=offset,squash=1);t.inputs['Color1'].default_value=srgb(a);t.inputs['Color2'].default_value=srgb(b_);t.inputs['Mortar'].default_value=srgb(grout)
    for k,v in dict(Scale=1,**{'Mortar Size':gap/2,'Mortar Smooth':.3,'Brick Width':w,'Row Height':h}).items():t.inputs[k].default_value=v
    L(m,cb.outputs[0],t.inputs['Vector'])
    n=N(m,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=8;L(m,c.outputs['Object'],n.inputs['Vector'])
    x=N(m,'ShaderNodeHueSaturation');mr=N(m,'ShaderNodeMapRange');mr.inputs[3].default_value=1-noise_col*.25;mr.inputs[4].default_value=1+noise_col*.25;L(m,n.outputs[0],mr.inputs[0]);L(m,mr.outputs[0],x.inputs['Value']);L(m,t.outputs['Color'],x.inputs['Color'])
    B=m.node_tree.nodes['Principled BSDF'];L(m,x.outputs[0],B.inputs['Base Color'])
    inv=N(m,'ShaderNodeMath',operation='SUBTRACT');inv.inputs[0].default_value=1;L(m,t.outputs['Fac'],inv.inputs[1]);bump(m,inv.outputs[0],bs,.002);return m

COL=[None]
def link(o):
    (COL[0] or bpy.context.scene.collection).objects.link(o);return o
def meshobj(name,verts,faces,m=None,smooth=False,uv=None):
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
    if smooth: me.shade_smooth()
    o=bpy.data.objects.new(name,me);link(o)
    if m:me.materials.append(m)
    return o
def box(x0,y0,z0,x1,y1,z1,m,bev=0,name='box',seg=2):
    c=Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));a,b,d=(x1-x0)/2,(y1-y0)/2,(z1-z0)/2
    v=[(sx*a,sy*b,sz*d) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]
    o=meshobj(name,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m);o.location=c
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=min(bev,a*.98,b*.98,d*.98);q.segments=seg;q.limit_method='NONE';o.data.shade_smooth()
        w=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def wallbox(*a,**k):
    """box whose object coords = world (for tiles/paint continuity)"""
    o=box(*a,**k);o.data.transform(Matrix.Translation(o.location));o.location=(0,0,0);return o
def wall(ax,p0,p1,a0,a1,z0,z1,m,opens=()):
    """ax 'x': runs along x from a0..a1, thickness y p0..p1. opens (a,b,zlo,zhi)"""
    cuts=sorted({a0,a1,*[v for o in opens for v in o[:2] if a0<v<a1]})
    for u,v in zip(cuts,cuts[1:]):
        mid=(u+v)/2;z=z0
        for o in sorted([o for o in opens if o[0]<mid<o[1]],key=lambda o:o[2]):
            if o[2]>z: _w(ax,p0,p1,u,v,z,o[2],m)
            z=o[3]
        if z<z1:_w(ax,p0,p1,u,v,z,z1,m)
def _w(ax,p0,p1,u,v,z0,z1,m):
    return wallbox(u,p0,z0,v,p1,z1,m) if ax=='x' else wallbox(p0,u,z0,p1,v,z1,m)
def prism(pts,z0,z1,m,name='prism'):
    n=len(pts);v=[(x,y,z0) for x,y in pts]+[(x,y,z1) for x,y in pts]
    o=meshobj(name,v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();return o
def extr(profile,ax,a0,a1,m):
    """2D profile (u,z) extruded; ax='y' -> u is x"""
    n=len(profile);f=(lambda u,z,a:(u,a,z)) if ax=='y' else (lambda u,z,a:(a,u,z))
    o=meshobj('ex',[f(u,z,a0) for u,z in profile]+[f(u,z,a1) for u,z in profile],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();return o
def lathe(prof,m,loc=(0,0,0),n=48,solid=0,sx=1,sy=1,name='lathe'):
    v=[];f=[];k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for r,z in prof:v.append((r*math.cos(a)*sx,r*math.sin(a)*sy,z))
    for i in range(n):
        for j in range(k-1):f.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    o=meshobj(name,v,f,m,True);o.location=loc
    if solid:q=o.modifiers.new('s','SOLIDIFY');q.thickness=solid
    q=o.modifiers.new('e','EDGE_SPLIT');q.split_angle=math.radians(40)
    return o
def cyl(p,q,r,m,r2=None,n=20):
    p,q=Vector(p),Vector(q);d=q-p;h=d.length;r2=r if r2 is None else r2
    o=lathe([(0,0),(r,0),(r2,h),(0,h)],m,n=n);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');o.location=p;return o
def tube(pts,r,m,cyclic=False):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for b,p in zip(s.bezier_points,pts):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    s.use_cyclic_u=cyclic;c.bevel_depth=r;c.bevel_resolution=4;c.use_fill_caps=True;o=bpy.data.objects.new('t',c);c.materials.append(m);return link(o)
def soft(w,d,h,m,r=.05,puff=.02,wr=.006,seed=0,n=26,name='soft'):
    """upholstered cushion centred at origin"""
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=2);bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=n,use_grid_fill=True)
    H=Vector((w/2,d/2,h/2));r=min(r,*(x*.98 for x in H));I=H-Vector((r,r,r));off=Vector((seed*7.3,seed*3.1,seed*1.7))
    def sp(t): return math.copysign(1-(1-abs(t))**1.35,t)
    for v in bm.verts:
        u=Vector([sp(c) for c in v.co]);p=Vector((u.x*H.x,u.y*H.y,u.z*H.z))
        q=Vector([max(-I[i],min(I[i],p[i])) for i in range(3)]);e=p-q
        if e.length>1e-7:p=q+e.normalized()*r
        big=[abs(c)>.999 for c in v.co]
        a=[(1-min(1,abs(c))**2.4) for c in u]
        k=noise.noise(p*7+off)*wr+noise.noise(p*19+off)*wr*.35
        dr=e.normalized() if e.length>1e-7 else Vector((0,0,0))
        p.z+=math.copysign(1,u.z)*puff*a[0]*a[1]*(abs(p.z)/H.z);p.x+=math.copysign(1,u.x)*puff*.6*a[1]*a[2]*(abs(p.x)/H.x);p.y+=math.copysign(1,u.y)*puff*.6*a[0]*a[2]*(abs(p.y)/H.y)
        v.co=p+dr*k
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();me.shade_smooth();me.materials.append(m);return link(bpy.data.objects.new(name,me))
def pillow(s,t,m,seed=0,sy=None):
    n=40;v=[];f=[];sy=sy or s
    for side in(1,-1):
        for j in range(n+1):
            for i in range(n+1):
                a,b=2*i/n-1,2*j/n-1;e=max(0,(1-a**6)*(1-b**6))**.55*(1-.18*(a*a+b*b)/2)
                pin=1-.07*(1-a*a) if abs(b)>0 else 1
                x=a*s/2*(1-.07*(1-b*b)*abs(a)**3);y=b*sy/2*(1-.07*(1-a*a)*abs(b)**3)
                z=side*t/2*e;k=noise.noise(Vector((x*6+seed*5,y*6,side*2+seed)))*.013*e
                v.append((x,y,z+side*k))
    M=(n+1)**2
    for s_ in(0,1):
        for j in range(n):
            for i in range(n):
                q=(s_*M+j*(n+1)+i,s_*M+j*(n+1)+i+1,s_*M+(j+1)*(n+1)+i+1,s_*M+(j+1)*(n+1)+i);f.append(q if s_==0 else q[::-1])
    o=meshobj('pillow',v,f,m,True);q=o.modifiers.new('w','WELD');q.merge_threshold=.0005;return o
def place(o,loc,rot=(0,0,0),sc=None):
    o.location=loc;o.rotation_mode='XYZ';o.rotation_euler=[math.radians(a) for a in rot]
    if sc:o.scale=(sc,)*3 if not isinstance(sc,tuple) else sc
    return o
class Group:
    """collects objects created inside with-block, parents to empty"""
    def __init__(s,loc=(0,0,0),rz=0,sc=1):s.loc,s.rz,s.sc=loc,rz,sc
    def __enter__(s):s.b=set(bpy.data.objects);return s
    def __exit__(s,*a):
        e=bpy.data.objects.new('grp',None);link(e)
        for o in set(bpy.data.objects)-s.b-{e}:
            if o.parent is None:o.parent=e
        e.location=s.loc;e.rotation_euler=(0,0,math.radians(s.rz));e.scale=(s.sc,)*3;s.e=e
LIB={}
def asset(path,loc=(0,0,0),rz=0,sc=1,pick=None,res='2k',center=False,rx=0,ry=0):
    """path 'furniture/x'; pick = list of name substrings"""
    key=(path,res)
    if key not in LIB:
        f=glob.glob(P+f'polyhaven-models-{path}/{res}/*.gltf') or glob.glob(P+f'polyhaven-models-{path}/*/*.gltf')
        b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f[0]);new=[o for o in bpy.data.objects if o not in b];bpy.context.view_layer.update()
        LIB[key]=[(o.name,o.data,o.matrix_world.copy()) for o in new if o.type=='MESH']
        for o in new:bpy.data.objects.remove(o)
    e=bpy.data.objects.new('a_'+path.split('/')[1],None);link(e);it=[x for x in LIB[key] if pick is None or any(p in x[0] for p in pick)]
    sh=Vector((0,0,0))
    if center:
        pts=[mw@Vector(c) for _,d,mw in it for c in _bb(d)];sh=Vector([-(min(p[i] for p in pts)+max(p[i] for p in pts))/2 for i in(0,1)]+[-min(p.z for p in pts)])
    for n,d,mw in it:
        o=bpy.data.objects.new(n,d);link(o);o.parent=e;o.matrix_local=Matrix.Translation(sh)@mw
    e.location=loc;e.rotation_euler=(math.radians(rx),math.radians(ry),math.radians(rz));e.scale=(sc,)*3;return e
def _bb(d):
    a=[v.co for v in d.vertices];lo=[min(v[i] for v in a) for i in range(3)];hi=[max(v[i] for v in a) for i in range(3)]
    return [(x,y,z) for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])]
def light(kind,loc,power,col='#ffd9b0',size=.1,rot=(0,0,0),sy=None,spot=70,cam=False,spread=180):
    l=bpy.data.lights.new('l',kind);l.energy=power;l.color=[.5*c+.5*(srgb('#FFF4E6')[i]) for i,c in enumerate(srgb(col)[:3])]
    if kind=='AREA':
        l.size=size;l.spread=math.radians(spread)
        if sy:l.shape='RECTANGLE';l.size_y=sy
    elif kind=='SUN':l.angle=math.radians(size)
    else:l.shadow_soft_size=size
    if kind=='SPOT':l.spot_size=math.radians(spot);l.spot_blend=.6
    o=bpy.data.objects.new('l',l);link(o);o.location=loc;o.rotation_euler=[math.radians(a) for a in rot];o.visible_camera=cam;return o
def curtain(x0,x1,y,z0,z1,m,folds=9,amp=.035,ax='x',seed=0):
    nx=folds*14;nz=24;v=[];f=[]
    for j in range(nz+1):
        t=j/nz
        for i in range(nx+1):
            s=i/nx;a=amp*(.75+.35*(1-t))*(1+.35*noise.noise(Vector((s*folds*.5+seed,t*.8,seed))));ph=2*math.pi*folds*s+.5*noise.noise(Vector((s*3,t*1.5,seed+4)))
            u=x0+(x1-x0)*s+.012*noise.noise(Vector((s*5,t*2,seed)));w=y+a*math.sin(ph);z=z0+(z1-z0)*t
            v.append((u,w,z) if ax=='x' else(w,u,z))
    for j in range(nz):
        for i in range(nx):f.append((j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i))
    return meshobj('curtain',v,f,m,True)
