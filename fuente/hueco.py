# Rincón de los perros bajo la escalera: dos camas juntas, una frente a la otra, con respaldo acolchado y luz cálida
HC_=SAGEC
wallbox(3.062,11.030,.0,W,11.0395,.724,HC_);wallbox(W-.008,10.275,.0,W,11.030,.724,HC_);wallbox(3.061,10.295,.0,3.069,11.030,.708,HC_)
light('AREA',(3.43,10.47,.70),2.6,'#FFC98C',.6,(0,0,0),sy=.05)
light('AREA',(2.9,9.75,1.5),2.0,'#FFD9B0',.5,(0,0,0),sy=.05)
# respaldo de rollos acolchados, desmontable y lavable: sigue la pared y da vuelta al fondo del hueco
for i in range(13):
    y=9.63+.108*i;place(soft(.052,.110,.34,BOUCLE,.024,.012,.003,90+i),(W-.030,y,.205))
for i in range(6):place(soft(.110,.052,.34,BOUCLE,.024,.012,.003,120+i),(3.125+.108*i,11.002,.205))
CA_,CB_=(3.425,10.335),(2.855,9.985)
with Group((*CA_,0),8):dogbed(BOUCLE,PT_,.285,1)
with Group((*CB_,0),-14):dogbed(BOUCT,PC,.285,5)
with Group((*CA_,0),-48):perro('a')
with Group((*CB_,0),54):perro('b')
bowl(2.30,9.74,.002,.075,KIB);bowl(2.30,9.96,.002,.075,WATER)
# cojines y cobija al fondo
for (x,y,z),m,r,s_ in(((3.24,10.86,.155),PS,(-16,0,8),11),((3.56,10.87,.150),PT_,(-18,0,-10),12)):place(soft(.27,.10,.27,m,.045,.03,.006,s_),(x,y,z),r)
for k,m in enumerate((PC,BOUCT,PC)):place(soft(.30,.16,.040,m,.018,.010,.003,40+k),(3.42,10.735,.022+.036*k))
# guirnalda chiquita bajo el escalón
MB_=emis('mini','#FFD08A',8)
P_=[(3.09+.68*s,10.288,.700-.085*math.sin(math.pi*((s*2)%1 if s<1 else 1))) for s in[i/24 for i in range(25)]];tube(P_,.0022,BRASS)
for p in P_[1:-1:2]:lathe([(0,-.020),(.007,-.014),(.008,-.006),(.004,0),(0,.001)],MB_,p,n=10)
# repisa ligera que sigue la pendiente
box(2.14,9.93,1.60,2.98,10.225,1.628,OAK,.003)
for x in(2.25,2.85):box(x-.01,9.95,1.51,x+.01,10.225,1.60,BLACK)
asset('nature-5/potted_plant_02',(2.36,10.06,1.628),20,.40);asset('decor-and-art/ceramic_vase_01',(2.66,10.07,1.628),0,.8)
frame('x',W,9.86,.80,.34,.44,'art3',-1)
