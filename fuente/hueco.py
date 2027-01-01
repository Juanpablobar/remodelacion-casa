# Hueco bajo la escalera para los perros: sin mueble, todo queda en el piso bajo los escalones
HC_=SAGEC
wallbox(3.062,11.030,.0,W,11.0395,.724,HC_);wallbox(W-.008,10.275,.0,W,11.030,.724,HC_);wallbox(3.061,10.295,.0,3.069,11.030,.708,HC_)   # interior pintado del color de los gabinetes
box(3.10,10.300,.711,W-.03,10.318,.7235,LED,.002);light('AREA',(3.43,10.36,.70),2.2,'#FFD2A0',.6,(0,0,0),sy=.05)   # luz cálida bajo el escalón
light('AREA',(2.9,9.75,1.5),2.0,'#FFD9B0',.5,(0,0,0),sy=.05)
with Group((3.43,10.675,0),8):dogbed(BOUCLE,PT_,.285,1)
with Group((2.84,9.93,0),-14):dogbed(BOUCT,PC,.285,5)
with Group((3.43,10.675,0),-24):perro('a')
with Group((2.84,9.93,0),-16):perro('b')
bowl(2.30,9.74,.002,.075,KIB);bowl(2.30,9.96,.002,.075,WATER)
# repisa ligera que sigue la pendiente
box(2.14,9.93,1.60,2.98,10.225,1.628,OAK,.003)
for x in(2.25,2.85):box(x-.01,9.95,1.51,x+.01,10.225,1.60,BLACK)
asset('nature-5/potted_plant_02',(2.36,10.06,1.628),20,.40);asset('decor-and-art/ceramic_vase_01',(2.66,10.07,1.628),0,.8)
frame('x',W,9.86,.80,.34,.44,'art3',-1)
