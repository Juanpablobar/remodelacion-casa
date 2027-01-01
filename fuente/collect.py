# builds the whole scene, extracts evaluated geometry to numpy, makes two bake meshes, bakes light
import sys;sys.argv=['x','--','all']
exec(open('/root/w/house4.py').read())
import numpy as np,json,pickle,time
CAP={'persona':1e9,'perro':1e9,'perrobola':1e9,'sillon':2600,'sillon2':2600,'potted_plant_02_dirt':250,'wicker_basket_01':3000,'wicker_basket_02_base':2500,'wicker_basket_02_lid':1200,'soft':1900,'pillow':1500,'pachira_aquatica_01_leaves_d':16000,'potted_plant_02_leaves':3500,'calathea_orbifolia_01_a':4000,'calathea_orbifolia_01_b':3400,'outdoor_table_chair_set_01_chair_01':3752,'fern_02_b':2400,'fern_02_c':2300,'anthurium_botany_01_a':9000,'bed':4608,'curtain':4400,'t':900,'lathe':5000,'back':1344,'box':1e9,'potted_plant_04_plant':1800,'potted_plant_04_ground':150,'throw':1300,'pot_enamel_01_base':2000,'jug_01':3000,'wooden_bowl_01':1500}
def lm(o):
    k=o.name.split('.')[0]
    if o.get('capa'):return False
    if k not in('box','prism','ex','q'):return False
    d=o.dimensions;c=o.matrix_world@(sum((Vector(b) for b in o.bound_box),Vector())/8)
    if c.x<-.3 or c.x>4.1 or c.y<-.3 or c.y>17.4 or max(d)>12.5:return False
    return max(d)>=.28
bpy.context.view_layer.update()
objs=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]
for o in objs:
    k=o.name.split('.')[0];o['lm']=lm(o)
    if o['lm']:
        for m in o.modifiers:m.show_viewport=m.show_render=False
    elif k=='soft' :pass
dg=bpy.context.evaluated_depsgraph_get();dg.update()
need=[]
for o in objs:
    if o['lm']:continue
    k=o.name.split('.')[0];e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles();n=len(m.loop_triangles);e.to_mesh_clear();c=CAP.get(k,1500)
    if n>c*1.1 and o.type=='MESH':need.append((o,c/n))
for o,rt in need:
    q=o.modifiers.new('dec','DECIMATE');q.ratio=rt;q.use_collapse_triangulate=True
dg=bpy.context.evaluated_depsgraph_get();dg.update()
OUT=[]
for o in objs:
    e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles();nl_=len(m.loops)
    if not nl_:e.to_mesh_clear();continue
    co=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    li=np.empty(nl_,'i');m.loops.foreach_get('vertex_index',li)
    cn=np.empty(nl_*3,'f');m.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3)
    nt=len(m.loop_triangles);tl=np.empty(nt*3,'i');m.loop_triangles.foreach_get('loops',tl);tp=np.empty(nt,'i');m.loop_triangles.foreach_get('polygon_index',tp);mi=np.empty(nt,'i');m.loop_triangles.foreach_get('material_index',mi)
    uv=None
    if m.uv_layers:
        u=m.uv_layers.active or m.uv_layers[0];uv=np.empty(nl_*2,'f');u.uv.foreach_get('vector',uv);uv=uv.reshape(-1,2)
    mw=np.array(e.matrix_world);R=mw[:3,:3];w=co@R.T+mw[:3,3];N3=np.linalg.inv(R).T;n=cn@N3.T;n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    if np.linalg.det(R)<0:tl=tl.reshape(-1,3)[:,::-1].ravel()
    ms=[s.material.name if s.material else None for s in e.material_slots]
    fn=np.empty(len(m.polygons)*3,'f');m.polygons.foreach_get('normal',fn);fn=fn.reshape(-1,3)
    OUT.append(dict(name=o.name,capa=o.get('capa',''),lm=bool(o['lm']),loc=co[li],w=w[li].astype('f'),n=n.astype('f'),ln=fn,uv=uv,tl=tl.reshape(-1,3),tp=tp,mi=mi,mats=ms))
    e.to_mesh_clear()
print('tris',sum(len(o['tl']) for o in OUT),'V',sum(len(o['tl']) for o in OUT if not o['lm']),'LM objs',sum(o['lm'] for o in OUT))
# asset textures
AS={}
for m in bpy.data.materials:
    if m.name in META:continue
    b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None);p=None;al=False
    if b:
        l=b.inputs['Base Color'].links
        nd=l[0].from_node if l else None
        while nd and nd.type!='TEX_IMAGE':
            nn=[i.links[0].from_node for i in nd.inputs if i.links];nd=nn[0] if nn else None
        if nd:p=bpy.path.abspath(nd.image.filepath) 
        al=bool(b.inputs['Alpha'].links)
        AS[m.name]=dict(tex=p,alpha=al,rough=b.inputs['Roughness'].default_value,col=list(b.inputs['Base Color'].default_value),packed=bool(nd and nd.image.packed_file))
for k,v in META.items():
    v.pop('k',None) if False else None
pickle.dump((OUT,META,AS),open('geo.pkl','wb'))
print(json.dumps(AS,indent=0)[:1500])
bpy.ops.wm.save_as_mainfile(filepath='/root/w/web/all.blend',compress=False)
