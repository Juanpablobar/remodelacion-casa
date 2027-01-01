# usage: bake.py what(I|P|V) samples size_div
import bpy,sys,pickle,numpy as np,time,math,colorsys
A=sys.argv[sys.argv.index('--')+1:];what,spp,div=A[0],int(A[1]),int(A[2])
R,META,AS,caps,DEN=pickle.load(open('prep.pkl','rb'))
bpy.ops.wm.open_mainfile(filepath='/root/w/web4_2/all.blend')
sc=bpy.context.scene
for o in list(bpy.data.objects):
    if o.type!='LIGHT' or (bool(o.get('capa'))!=(what=='N') and not(what=='N' and o.data.type in('SPOT','POINT') and o.location.y<5.45 and o.location.x<2.5 and o.location.z>1.5)):bpy.data.objects.remove(o)
if what=='N': # noche: solo las luces del patio; los focos no se tapan a sí mismos
    sc.world.node_tree.nodes['Background'].inputs[1].default_value=0;[sc.world.node_tree.links.remove(l) for l in list(sc.world.node_tree.links) if l.to_node.type=='OUTPUT_WORLD' and 0]
    for o in bpy.data.objects:print('luz',o.data.type,[round(x,2) for x in o.location],o.data.energy,o.data.size if o.data.type=='AREA' else '')
    R=[r for r in R if META.get(r['mat'],{}).get('kind')!='emis' and r['mat'] not in('shade','jar','glass','water')]
def lin(h):
    if not isinstance(h,str):return tuple(h[:3])
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)
FIX={'boucle':'#E9DDCB','walnut':'#5a4030','pfloor':'#8a8078','rug':'#d9cdb8'}
MB={}
def bm_(mn):
    if mn in MB:return MB[mn]
    m=bpy.data.materials.new('B_'+mn);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];me=META.get(mn,{})
    c=lin(FIX.get(mn) or me.get('tint') or me.get('col') or me.get('a') or ('#C9BBA5' if me.get('kind')=='art' else '#4c5a38' if any(k in mn for k in('fern','leaves','calathea','anthurium','potted_plant_04')) else '#8a7058'))
    if me.get('kind')=='emis' or mn=='shade':
        b.inputs['Base Color'].default_value=(.5,.45,.4,1);b.inputs['Emission Color'].default_value=(*lin(me['col']),1) if mn!='shade' else (*lin('#FFD9A8'),1);b.inputs['Emission Strength'].default_value=me.get('s',1.6)
    else:
        g=sum(c)/3;c=[.55*x+.45*g for x in c];b.inputs['Base Color'].default_value=(*c,1)
    if mn in('jar','glass','water'):
        t=m.node_tree.nodes.new('ShaderNodeBsdfTransparent');m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Material Output'].inputs['Surface'])
    b.inputs['Roughness'].default_value=1;b.inputs['Specular IOR Level'].default_value=0
    MB[mn]=m;return m
def build(name,rs):
    vo=0;P=[];T=[];L=[];mi=[];ms=[]
    for r in rs:
        P.append(r['p']);T.append(r['t']+vo);vo+=len(r['p']);L.append(r['l'][r['t'].ravel()]);m=bm_(r['mat'])
        if m not in ms:ms.append(m)
        mi.append(np.full(len(r['t']),ms.index(m)))
    P=np.concatenate(P);T=np.concatenate(T);L=np.concatenate(L);mi=np.concatenate(mi)
    me=bpy.data.meshes.new(name);me.vertices.add(len(P));me.vertices.foreach_set('co',P.ravel());me.loops.add(len(T)*3);me.loops.foreach_set('vertex_index',T.ravel().astype('i'));me.polygons.add(len(T));me.polygons.foreach_set('loop_start',np.arange(0,len(T)*3,3,dtype='i'))
    for m in ms:me.materials.append(m)
    me.polygons.foreach_set('material_index',mi.astype('i'));me.update();u=me.uv_layers.new(name='l');u.uv.foreach_set('vector',L.astype('f').ravel())
    me.shade_smooth() if name in('V','V2') else me.shade_flat()
    if name in('V','V2'):me.normals_split_custom_set_from_vertices(np.concatenate([r['n'] for r in rs]).tolist())
    o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);return o
O={n:build(n,[r for r in R if r['at']==a and not(n=='V' and bool(r.get('capa')))]) for n,a in(('V',-1),('I',0),('P',1))};RF=[r for r in R if bool(r.get('capa'))];O['F']=build('V2',RF) if RF else None
o=O['P' if what=='N' else what];bpy.context.view_layer.objects.active=o;o.select_set(True)
sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=False;c.max_bounces=6;c.diffuse_bounces=6;c.sample_clamp_indirect=8;c.use_denoising=False;c.caustics_reflective=c.caustics_refractive=False
b=sc.render.bake;b.use_pass_color=False;b.use_pass_direct=b.use_pass_indirect=True;t=time.time()
if what=='F':
    a=o.data.color_attributes.new('c','FLOAT_COLOR','POINT');o.data.color_attributes.active_color=a;b.target='VERTEX_COLORS'
    bpy.ops.object.bake(type='DIFFUSE');x=np.empty(len(o.data.vertices)*4,'f');a.data.foreach_get('color',x);x=x.reshape(-1,4)[:,:3];np.save('bC.npy',x)
else:
    sz={'I':3072,'P':2048,'N':2048}[what]//div;im=bpy.data.images.new('bk',sz,sz,float_buffer=True,alpha=True);im.generated_color=(0,0,0,0)
    for m in o.data.materials:
        n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
    b.target='IMAGE_TEXTURES';b.margin=0;b.use_clear=True
    bpy.ops.object.bake(type='DIFFUSE',margin=0);x=np.empty(sz*sz*4,'f');im.pixels.foreach_get(x);x=x.reshape(sz,sz,4);np.save(f'b{what}.npy',x)
print('BAKED',what,time.time()-t,x.shape,x[...,:3].mean(),np.percentile(x[...,:3],[5,50,95,99.5]))
