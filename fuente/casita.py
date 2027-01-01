# Mueble a la medida en el hueco de la escalera: casitas de los perros abajo, guardado encima
CZ=.10;CT=.76;TT=1.22;Y0c,Y1c=9.50,10.205;XS=(2.12,2.76,3.40,3.78)
CRM=mat('cas_int','#F1E6D3',.7)
wallbox(2.10,Y1c,0,W,10.230,TT+.02,WHITE)                         # respaldo liso hacia la escalera
box(2.14,Y0c+.05,0,W,Y1c,CZ-.02,BLK)                              # zoclo cerrado: no entra polvo
box(2.12,Y0c+.02,CZ-.02,W,Y1c,CZ,OAK,.002)
wallbox(2.14,Y1c-.012,CZ,W,Y1c,CT,CRM);box(2.12,Y0c+.02,CT-.02,W,Y1c,CT,OAKV)
for x in XS[:1]+XS[1:3]+(W-.02,):wallbox(x,Y0c+.02,0 if x<2.2 else CZ,x+.02,Y1c,CT-.02,OAKV)
def arco(x0,x1,a,b,top,r):
    """frente con una entrada en arco: marco x0..x1, hueco a..b"""
    n=14;c=(a+b)/2;k=(b-a)/2;p=[(x0,0),(x0,CT),(x1,CT),(x1,0),(b,0) if 0 else (x1,CZ+.03),(b,CZ+.03)]
    p+=[(c+k*math.cos(math.pi*i/n),top-r+r*math.sin(math.pi*i/n)) for i in range(n+1)]+[(a,CZ+.03),(x0,CZ+.03)]
    extr([q_ for q_ in p if q_ not in((x0,0),(x1,0))],'y',Y0c,Y0c+.02,SAGEC)
    box(x0,Y0c,0,x1,Y0c+.02,CZ+.03,SAGEC)
arco(2.12,2.77,2.17,2.72,.70,.25);arco(2.77,3.41,2.82,3.37,.70,.25);arco(3.41,W,3.46,3.76,.66,.15)
# guardado con puertas sobre las casitas
wallbox(2.12,Y0c+.02,CT,W,Y1c,TT-.02,OAKV);box(2.105,Y0c-.012,TT-.02,W,10.230,TT+.02,OAK,.004)
for a,b_,s_ in((2.12,2.538,1),(2.538,2.957,-1),(2.957,3.376,1),(3.376,W-.002,-1)):
    box(a+.002,Y0c,CT+.003,b_-.002,Y0c+.02,TT-.023,OAKV,.002);xx=b_-.04 if s_>0 else a+.04
    cyl((xx,Y0c-.025,CT+.17),(xx,Y0c-.025,CT+.31),.005,BRASS,n=10);[cyl((xx,Y0c-.025,z),(xx,Y0c,z),.004,BRASS,n=8) for z in(CT+.185,CT+.295)]
# luz cálida dentro de cada casita
for a,b_ in((2.18,2.72),(2.82,3.36)):
    box(a+.06,Y0c+.045,CT-.032,b_-.06,Y0c+.06,CT-.021,LED);light('AREA',((a+b_)/2,Y0c+.12,CT-.04),1.5,'#FFD2A0',b_-a-.1,(0,0,0),sy=.04)
light('AREA',(3.60,Y0c+.12,CT-.04),.5,'#FFD2A0',.2,(0,0,0),sy=.04)
with Group((2.45,9.865,CZ),12):dogbed(BOUCLE,PT_,.285,1)
with Group((3.09,9.865,CZ),-14):dogbed(BOUCT,PC,.285,5)
with Group((2.45,9.865,CZ),-14):perro('a')
with Group((3.09,9.865,CZ),-10):perro('b')
bowl(3.60,9.66,CZ+.002,.075,KIB);bowl(3.60,9.90,CZ+.002,.075,WATER)
# repisa ligera que sigue la pendiente
box(2.14,9.93,1.60,2.98,10.225,1.628,OAK,.003)
for x in(2.25,2.85):box(x-.01,9.95,1.51,x+.01,10.225,1.60,BLACK)
asset('nature-5/potted_plant_02',(2.36,10.06,1.628),20,.40);asset('decor-and-art/ceramic_vase_01',(2.66,10.07,1.628),0,.8)
asset('containers-and-storage/wicker_basket_02',(2.40,9.90,TT+.02),15,.9);asset('nature-5/potted_plant_04',(3.52,9.84,TT+.02),0,.01) if 0 else None
frame('x',2.12,9.86,.36,.34,.44,'art3',-1)
