import bpy,json,math,numpy as np
from mathutils import Vector
S={}
for v in range(1,11):
    bpy.ops.wm.open_mainfile(filepath=f'/root/w/web4_{v}/all.blend');P=[]
    for o in bpy.data.objects:
        if o.type!='LIGHT':continue
        l=o.data;p=o.location
        if o.get('capa'):pass
        elif l.type in('SPOT','POINT') and p.y<5.45 and p.x<2.5 and p.z>1.5:pass
        else:continue
        if l.type=='AREA':
            M=o.matrix_world.to_3x3();sx,sy=l.size,(l.size_y if l.shape=='RECTANGLE' else l.size);ax=M@Vector((1,0,0)) if sx>sy else M@Vector((0,1,0));L_=max(sx,sy);n=3 if L_>1.5 else 1
            for k in range(n):q=p+ax*L_*((k+.5)/n-.5)+M@Vector((0,0,-.06));P.append([*q,l.energy/n*1.6])
        else:P.append([p.x,p.y,p.z-(.0 if l.type!='SPOT' else .03),l.energy])
    P=np.array(P)
    while len(P)>10: # junta los más cercanos
        d=np.linalg.norm(P[:,None,:3]-P[None,:,:3],axis=2)+np.eye(len(P))*99;i,j=np.unravel_index(d.argmin(),d.shape);w=P[i,3]+P[j,3];P[i,:3]=(P[i,:3]*P[i,3]+P[j,:3]*P[j,3])/w;P[i,3]=w;P=np.delete(P,j,0)
    P[:,3]/=4*math.pi**2;S['l%d'%v]=P.round(3).tolist();print(v,len(P),P[:,3].sum().round(2))
json.dump(S,open('/root/w/web/focos.json','w'))
