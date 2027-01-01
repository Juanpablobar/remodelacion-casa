# Cuarto exterior: muebles empotrados que ya existen y lugar para los electrodomésticos
APN=mat('ap_negro','#222325',.32);APG=mat('ap_gris','#8f9295',.3,1);APD=mat('ap_luz','#a8e0cf',.5);APV=mat('ap_vidrio','#101316',.06,Coat_Weight=1)
# mueble colgado del microondas (mismo lugar que el actual)
mx,ma,mb=3.40,14.40,14.92
for a in((mx,ma,1.30,W,ma+.018,1.99),(mx,mb-.018,1.30,W,mb,1.99),(mx,ma,1.30,W,mb,1.32),(mx,ma,1.69,W,mb,1.71),(mx,ma,1.97,W,mb,1.99),(W-.015,ma,1.30,W,mb,1.99)):box(*a,SAGEC,.002)
box(mx-.018,ma+.004,1.714,mx,mb-.004,1.986,SAGEC,.003);cyl((mx-.045,ma+.17,1.75),(mx-.045,mb-.17,1.75),.005,BRASS,n=10)
box(3.45,ma+.03,1.325,3.77,mb-.03,1.60,APN,.006);box(3.440,ma+.16,1.34,3.452,mb-.035,1.588,APV,.004);box(3.440,ma+.035,1.34,3.452,ma+.152,1.588,APN,.003)
box(3.437,ma+.05,1.545,3.441,ma+.135,1.572,APD);cyl((3.418,ma+.172,1.36),(3.418,ma+.172,1.568),.007,STEEL,n=10);[cyl((3.418,ma+.172,z),(3.445,ma+.172,z),.005,STEEL,n=8) for z in(1.375,1.553)]
for i in range(4):
    for j in range(3):box(3.437,ma+.053+.029*j,1.40+.03*i,3.441,ma+.074+.029*j,1.418+.03*i,APG)
# bote de basura con pedal y tapa, debajo del microondas
bx,by=3.50,14.66
lathe([(0,0),(.150,0),(.158,.02),(.160,.56),(.150,.562),(0,.562)],STEEL,(bx,by,z0+.02),n=56);lathe([(.155,0),(.168,0),(.168,.025),(.155,.025),(.155,0)],APN,(bx,by,z0+.005),n=56)
lathe([(.166,0),(.166,.035),(.150,.062),(.09,.078),(0,.083)],APN,(bx,by,z0+.582),n=56);box(bx-.235,by-.045,z0+.03,bx-.13,by+.045,z0+.045,APN,.006)
# freidora de aire
ax,ay=3.33,15.16;box(ax-.15,ay-.14,.832,ax+.15,ay+.14,1.13,APN,.05,seg=6);box(ax-.162,ay-.115,.85,ax-.145,ay+.115,1.00,APN,.02,seg=4);box(ax-.235,ay-.022,.905,ax-.155,ay+.022,.94,STEEL,.01)
box(ax-.156,ay-.07,1.035,ax-.147,ay+.07,1.085,APV,.003);box(ax-.158,ay-.03,1.05,ax-.155,ay+.03,1.07,APD)
# licuadora
bl=(3.36,15.47,.82);lathe([(0,0),(.085,0),(.085,.02),(.070,.11),(.055,.125),(0,.125)],STEEL,bl,n=40);lathe([(.048,.125),(.055,.135),(.075,.33),(.071,.33),(.050,.14),(0,.137)],JAR,bl,n=40);lathe([(0,.33),(.077,.33),(.077,.35),(.035,.355),(.035,.375),(0,.377)],APN,bl,n=40)
tube([(bl[0],bl[1]+.066,1.13),(bl[0],bl[1]+.115,1.11),(bl[0],bl[1]+.105,1.0),(bl[0],bl[1]+.058,.985)],.009,APN);cyl((bl[0]-.082,bl[1],.865),(bl[0]-.095,bl[1],.865),.016,APN)
# horno tostador
oy0,oy1=15.66,16.10;box(3.17,oy0,.835,3.50,oy1,1.08,APG,.012);box(3.160,oy0+.02,.86,3.172,oy1-.12,1.055,APV,.004);cyl((3.135,oy0+.05,1.035),(3.135,oy1-.15,1.035),.007,STEEL);[cyl((3.135,y,1.035),(3.165,y,1.035),.005,STEEL,n=8) for y in(oy0+.07,oy1-.17)]
for z in(.90,.96,1.02):cyl((3.172,oy1-.055,z),(3.150,oy1-.055,z),.017,APN)
for y in(15.05,15.55,16.05):box(3.632,y-.035,1.0,3.641,y+.035,1.05,CERAM,.002) # contactos en la repisa
asset('food-and-kitchen/jug_01',(3.71,15.05,1.125),0,.7);asset('nature-5/potted_plant_02',(3.71,16.1,1.125),0,.28)
# barra chica bajo la ventana de la cocina, con garrafones
wallbox(.5,14.32,.86,1.36,14.86,.965,WHITE);wallbox(1.26,14.32,z0,1.36,14.86,.86,WHITE);box(.5,14.32,.965,1.38,14.88,.985,OAK,.004)
# dispensador de agua con filtro (en lugar de garrafones): equipo sobre la barra y filtros abajo
dx,dy,dz=.99,14.56,.985;DW=mat('disp_blanco','#f0f0ee',.35)
box(dx-.135,dy-.17,dz,dx+.135,dy+.17,dz+.035,APN,.008);box(dx-.135,dy-.17,dz+.035,dx+.135,dy-.02,dz+.40,DW,.014);box(dx-.135,dy-.03,dz+.255,dx+.135,dy+.145,dz+.40,DW,.014);box(dx-.118,dy-.022,dz+.04,dx+.118,dy-.015,dz+.26,APN,.002)
box(dx-.110,dy+.143,dz+.30,dx+.110,dy+.148,dz+.375,APV,.002);box(dx-.030,dy+.1475,dz+.325,dx+.030,dy+.1495,dz+.350,APD)
for k,(u,c) in enumerate(((-.055,'#3f7fc0'),(.055,'#c0483c'))):cyl((dx+u,dy+.07,dz+.262),(dx+u,dy+.07,dz+.215),.011,STEEL,n=14);box(dx+u-.016,dy+.082,dz+.215,dx+u+.016,dy+.090,dz+.258,mat('disp_%d'%k,c,.4),.003)
for k in range(9):box(dx-.10+.0235*k,dy+.01,dz+.035,dx-.088+.0235*k,dy+.15,dz+.038,STEEL)
lathe([(0,0),(.030,0),(.036,.11),(.033,.11),(.028,.006),(0,.006)],JAR,(dx-.055,dy+.07,dz+.039),n=28);lathe([(0,.007),(.0285,.007),(.0315,.07),(0,.07)],mat('agua','#bcdcec',.05),(dx-.055,dy+.07,dz+.039),n=28)
FV=mat('filtro_vaso','#8fbfe0',.2);box(.62,14.322,.50,1.14,14.336,.60,STEEL,.002)
for k,x in enumerate((.70,.88,1.06)):
    lathe([(0,0),(.035,0),(.050,.012),(.052,.26),(0,.26)],(FV,DW,DW)[k],(x,14.40,.24),n=40);lathe([(0,.26),(.060,.26),(.060,.315),(.045,.335),(0,.335)],APN if k==0 else mat('filtro_tapa','#2f6fb0',.4),(x,14.40,.24),n=40)
    if k:tube([(x-.12,14.40,.545),(x-.06,14.40,.545)],.008,DW)
tube([(1.11,14.40,.545),(1.17,14.40,.58),(1.19,14.38,.72),(1.19,14.37,.855)],.007,DW);tube([(.65,14.40,.545),(.58,14.39,.50),(.56,14.36,.20),(.56,14.34,z0+.02)],.007,DW)
# mueble nuevo junto a la barra, hasta la puerta de la cocina: con patas, para barrer abajo
nx,nX,ny=1.385,2.27,14.855;box(nx,14.325,z0+.14,nX,ny,.965,SAGEC,.003);box(nx-.004,14.32,.965,nX+.02,14.88,.985,OAK,.004)
for x in(nx+.05,nX-.05):
    for y in(14.38,14.80):cyl((x,y,z0),(x,y,z0+.14),.016,BLACK,n=16)
nm=(nx+nX)/2
for a,b_ in((nx+.005,nm-.002),(nm+.002,nX-.005)):
    box(a,ny,.785,b_,ny+.018,.958,SAGEC,.003);box(a,ny,z0+.147,b_,ny+.018,.780,SAGEC,.003);c_=(a+b_)/2
    cyl((c_-.07,ny+.045,.872),(c_+.07,ny+.045,.872),.005,BRASS,n=10);[cyl((c_+s_*.06,ny+.016,.872),(c_+s_*.06,ny+.045,.872),.004,BRASS,n=8) for s_ in(-1,1)]
    hx=b_-.04 if a<nm-.1 else a+.04;cyl((hx,ny+.045,.58),(hx,ny+.045,.72),.005,BRASS,n=10);[cyl((hx,ny+.016,z),(hx,ny+.045,z),.004,BRASS,n=8) for z in(.595,.705)]
asset('food-and-kitchen/wooden_bowl_01',(1.98,14.60,.985),0,.95)
for i in range(3):asset('food-and-kitchen/food_apple_01',(1.93+.07*i,14.60+.03*(i%2),1.015),i*50,1)
for i in range(4):lathe([(0,0),(.030,0),(.036,.11),(.033,.11),(.028,.006),(0,.006)],JAR,(1.50+.085*(i%2),14.50+.09*(i//2),.985),n=28)
# mueble de madera bajo la ventana
sx,sa,sb=.92,15.50,16.80;box(.5,sa,z0+.06,sx,sb,.70,OAKV,.004);box(.5,sa+.02,z0,sx-.04,sb-.02,z0+.06,OAKV);box(.5,sa-.02,.70,sx+.03,sb+.02,.735,CERAM,.005)
for i in range(3):
    a=sa+.02+i*.42;b_=a+.415;box(sx,a,.53,sx+.018,b_,.685,OAKV,.004);box(sx,a,z0+.08,sx+.018,b_,.515,OAKV,.004);box(sx+.018,a+.06,z0+.15,sx+.022,b_-.06,.445,OAKV,.003)
    cyl((sx+.042,a+.14,.61),(sx+.042,b_-.14,.61),.006,BLACK,n=10);[cyl((sx+.042,y,.61),(sx+.015,y,.61),.004,BLACK,n=8) for y in(a+.16,b_-.16)]
    yy=b_-.035 if i!=2 else a+.035;cyl((sx+.045,yy,.28),(sx+.045,yy,.42),.006,BLACK,n=10);[cyl((sx+.045,yy,z),(sx+.015,yy,z),.004,BLACK,n=8) for z in(.295,.405)]
# cafetera y tazas
cf=(.72,16.48);box(cf[0]-.12,cf[1]-.10,.735,cf[0]+.13,cf[1]+.10,.765,APN,.01);box(cf[0]-.12,cf[1]-.10,.765,cf[0]-.02,cf[1]+.10,1.03,APN,.01);box(cf[0]-.12,cf[1]-.10,.97,cf[0]+.12,cf[1]+.10,1.06,APN,.015)
lathe([(0,0),(.055,0),(.068,.03),(.068,.09),(.050,.13),(.046,.13),(.062,.09),(.062,.03),(0,.008)],JAR,(cf[0]+.055,cf[1],.768),n=36);lathe([(0,.004),(.060,.03),(.060,.07),(0,.07)],mat('cafe','#2b1710',.3),(cf[0]+.055,cf[1],.769),n=30)
for i in range(3):lathe([(0,0),(.03,0),(.036,.04),(.036,.085),(.032,.085),(.032,.04),(0,.008)],(CERAM,POTT,CERAM)[i],(.66+.07*(i%2),16.22-.085*i,.735),n=28)
for i,c in enumerate((PC,PS,PT_)):place(soft(.3,.34,.055,c,.025,.006,.004,i),(.72,15.74,.765+.056*i))
# repisas colgadas para los frascos, arriba del piso libre
for z in(1.30,1.66):
    box(.5,14.55,z,.76,15.45,z+.026,OAK,.003)
    for y in(14.65,15.35):box(.5,y-.01,z-.09,.74,y+.01,z,BLACK)
for i in range(6):
    lathe([(0,0),(.05,0),(.05,.16),(0,.16)],JAR,(.64,14.65+.14*i,1.326),n=28);lathe([(0,.162),(.052,.162),(.052,.185),(0,.185)],OAK,(.64,14.65+.14*i,1.326),n=28);lathe([(0,.004),(.046,.004),(.046,.08+.01*(i*2%5)),(0,.08+.01*(i*2%5))],mat('gs%d'%i,['#E7D9B8','#A34B32','#D9B98A','#3d2a1c','#C9A24B','#EFE6D2'][i],.9),(.64,14.65+.14*i,1.326),n=20)
asset('containers-and-storage/wicker_basket_02',(.64,14.80,1.686),90,.85);asset('food-and-kitchen/pot_enamel_01',(.64,15.22,1.686),90,.9)
