import numpy as np
def perro(w):
    D=np.load(f'/root/w/tex/perro_{w}.npz')
    def mm(n,rough,col=None,img=None):
        m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough
        if img:t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(img);m.node_tree.links.new(t.outputs['Color'],b.inputs['Base Color'])
        else:c=[int(col[i:i+2],16)/255 for i in(1,3,5)];b.inputs['Base Color'].default_value=(*[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c],1)
        return m
    o=meshobj('perro',((D['v']-[0,0,.10])*1.06+[0,0,.10]).tolist(),D['f'].tolist(),mm('perro_'+w,.85,img=f'/root/w/tex/perro_{w}.png'),True)
    u=o.data.uv_layers.new(name='UVMap');u.uv.foreach_set('vector',D['uv'].astype('f').ravel())
    K=1.06;Z=np.array([0,0,.10])
    def ball(c,r,R,m,n=20):
        vs=[];fs=[]
        for i in range(n+1):
            for j in range(n):
                a,b=math.pi*i/n,2*math.pi*j/n;p=np.array([math.sin(a)*math.cos(b)*r[0],math.cos(a)*r[1],math.sin(a)*math.sin(b)*r[2]]);vs.append(((c+R@p-Z)*K+Z).tolist())
        for i in range(n):
            for j in range(n):fs.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        V=np.array(vs);F=np.array(fs);w=np.einsum('ij,ij->i',V[F[:,0]]-V.mean(0),np.cross(V[F[:,1]]-V.mean(0),V[F[:,2]]-V.mean(0))).sum()
        return meshobj('perrobola',vs,fs if w>0 else [f[::-1] for f in fs],m,True)
    e=mm('perro_ojo_'+w,.08,str(D['eyeC']))
    for x in D['eyes']:ball(x[:3],(x[3],)*3,D['HR'],e)
    b=mm('perro_brillo',.9,'#ffffff')
    for x in D['eyes']: # brillo en los ojos
        for d,k in(((-.34,.70,.58),.20),((.30,.90,-.22),.10)):d=np.array(d)/np.linalg.norm(d);ball(x[:3]+D['HR']@d*x[3]*.96,(x[3]*k,)*3,D['HR'],b,8)
    ball(D['nose'],D['ns'],D['HR'],mm('perro_nariz_'+w,.32,str(D['noseC'])),14)
