# Escurridor de trastes apoyado sobre la orilla de la tarja: el agua cae directo en ella
ex0,ex1,ey0,ey1,ez=3.272,3.706,13.835,14.155,.908
def aro(z,r=.0045):
    e=.03;p=[]
    for cx,cy,a0 in((ex1-e,ey1-e,0),(ex0+e,ey1-e,90),(ex0+e,ey0+e,180),(ex1-e,ey0+e,270)):
        for k in range(4):a=math.radians(a0+30*k);p.append((cx+e*math.cos(a),cy+e*math.sin(a),z))
    for u,v in zip(p,p[1:]+p[:1]):cyl(u,v,r,BLACK,n=8)
aro(ez);aro(ez+.095)
for x in(ex0+.03,(ex0+ex1)/2,ex1-.03):
    for y in(ey0,ey1):cyl((x,y,ez),(x,y,ez+.095),.0035,BLACK,n=8)
for y in(ey0+.08,ey0+.16,ey0+.24):
    for x in(ex0,ex1):cyl((x,y,ez),(x,y,ez+.095),.0035,BLACK,n=8)
for k in range(13):y=ey0+.024*k+.016;cyl((ex0,y,ez),(ex1,y,ez),.0024,BLACK,n=6)
for x in(ex0+.13,ex1-.06):cyl((x,ey0,ez-.002),(x,ey1,ez-.002),.003,BLACK,n=6)
# separadores y platos parados
for k in range(7):
    y=ey0+.040+.034*k
    for x in(3.47,3.63):cyl((x,y,ez),(x,y,ez+.060),.0024,BLACK,n=6)
for k in range(6):
    R_=.112 if k<4 else .088;y=ey0+.057+.034*k
    o=lathe([(0,0),(R_*.55,0),(R_*.62,.004),(R_,.013),(R_-.002,.016),(R_*.60,.008),(0,.005)],(CERAM,CERAM,POTT,CERAM,CERAM,POTT)[k],n=40);place(o,(3.552,y,ez+R_+.004),(82,0,0))
# tazas boca abajo y cubiertos al frente
for y,m in((ey0+.062,CERAM),(ey0+.150,POTT)):
    lathe([(.040,0),(.038,.045),(.032,.072),(0,.076)],m,(3.335,y,ez+.004),n=28);tube([(3.335+.034,y+.016,ez+.060),(3.335+.040,y+.046,ez+.042),(3.335+.036,y+.018,ez+.020)],.0045,m)
cx_,cy_=3.332,ey1-.052;lathe([(0,0),(.036,0),(.038,.105),(.035,.105),(.033,.006),(0,.006)],STEEL,(cx_,cy_,ez+.004),n=28)
for k,(a,l,mm) in enumerate(((10,.20,STEEL),(95,.19,OAKV),(170,.205,STEEL),(250,.185,STEEL),(310,.20,OAKV))):
    c_,s_=math.cos(math.radians(a)),math.sin(math.radians(a));t_=(cx_+c_*.034,cy_+s_*.030,ez+l);cyl((cx_+c_*.012,cy_+s_*.012,ez+.012),t_,.0035,mm,n=8);place(soft(.022,.008,.038,mm,.004,.001,0,k,6),(t_[0],t_[1],t_[2]+.012))
