# coloca un muñeco ya modelado por persona.py
import numpy as np
def persona(w,esp=False):
    D=np.load(f'/root/w/tex/fam_{w}.npz',allow_pickle=True);MM={}
    for n,c,r,t in D['mats']:
        m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=float(r)
        if t:x=m.node_tree.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(t);m.node_tree.links.new(x.outputs['Color'],b.inputs['Base Color'])
        else:k=[int(c[i:i+2],16)/255 for i in(1,3,5)];b.inputs['Base Color'].default_value=(*[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in k],1)
        MM[n]=m
    for i in range(int(D['n'])):
        f=D[f'f{i}'];v=D[f'v{i}']*([-1,1,1] if esp else [1,1,1]);f=f[:,::-1] if esp else f;o=meshobj('persona',v.tolist(),f.tolist(),MM[str(D[f'm{i}'])],True)
        if D[f'u{i}'].size:u=o.data.uv_layers.new(name='UVMap');u.uv.foreach_set('vector',(D[f'u{i}'][:,::-1] if esp else D[f'u{i}']).astype('f').ravel())
        else:o.modifiers.new('e','EDGE_SPLIT').split_angle=math.radians(50)
