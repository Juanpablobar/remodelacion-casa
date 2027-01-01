# Ideas intercambiables: cada función arma solo lo que cambia. VAR=1..5 -> s1..s4 (pared de la sala), p1..p5 (patio)
def silla_pared(y,z,m,x=.03,w=.40):
    """silla plegable cerrada, colgada de dos ganchos"""
    for s_ in(-1,1):cyl((x+.030,y+s_*w*.48,z),(x+.030,y+s_*w*.44,z+.84),.012,m);cyl((x+.062,y+s_*w*.40,z+.03),(x+.062,y+s_*w*.40,z+.60),.011,m);cyl((x-.028,y+s_*.10,z+.80),(x+.060,y+s_*.10,z+.80),.007,BLACK);cyl((x+.060,y+s_*.10,z+.80),(x+.060,y+s_*.10,z+.83),.007,BLACK)
    for k in range(3):box(x+.020,y-w*.44,z+.60+.075*k,x+.042,y+w*.44,z+.655+.075*k,m,.004)
    for k in range(5):box(x+.054,y-w*.39,z+.10+.082*k,x+.074,y+w*.39,z+.168+.082*k,m,.004)
def silla(x,y,rz):asset('furniture/outdoor_table_chair_set_01',(x,y,G),rz,1.0,['chair_01'],center=True)
def helecho(x,y,z):lathe([(0,0),(.055,0),(.07,.09),(.062,.09),(.055,.07),(0,.07)],POTT,(x,y,z));asset('nature/fern_02',(x,y,z+.065),40,.34,['02_a'],center=True)
def banca():
    for i in range(4):box(.03+.123*i,1.6,G+.37,.135+.123*i,4.1,G+.40,TK,.004)
    for y in(1.8,2.85,3.9):box(.0,y-.02,G+.12,.02,y+.02,G+.37,BLACK,.002);cyl((.02,y,G+.15),(.40,y,G+.36),.013,BLACK);box(.02,y-.015,G+.355,.50,y+.015,G+.37,BLACK)
def p1(): # mesa de pared abierta con 4 sillas
    y0,y1=2.36,3.72;n=5;w=.60/n
    for i in range(n):box(.045+w*i,y0,G+.71,.045+w*(i+1)-.008,y1,G+.735,TK,.004)
    box(.0,y0,G+.60,.040,y1,G+.735,TK,.004)
    for y in(y0+.22,y1-.22):
        box(.0,y-.02,G+.26,.022,y+.02,G+.60,BLACK,.002);box(.02,y-.014,G+.690,.60,y+.014,G+.708,BLACK);cyl((.025,y,G+.29),(.50,y,G+.69),.011,BLACK)
        cyl((.05,y-.03,G+.700),(.05,y+.03,G+.700),.009,STEEL,n=10)
    silla(.97,2.72,92);silla(.97,3.36,87);silla(.36,2.04,2);silla(.36,4.05,178);helecho(.20,3.04,G+.735)
def p2(): # la misma mesa y sillas, guardadas
    y0,y1=2.36,3.72;box(.0,y0,G+.60,.040,y1,G+.735,TK,.004)
    for i in range(5):box(.048,y0,G+.735-.118*(i+1)+.004,.072,y1,G+.735-.118*i-.004,TK,.004)
    for y in(y0+.22,y1-.22):box(.0,y-.02,G+.12,.022,y+.02,G+.60,BLACK,.002);box(.024,y-.014,G+.16,.046,y+.014,G+.60,BLACK);cyl((.05,y-.03,G+.735),(.05,y+.03,G+.735),.009,STEEL,n=10)
    for y in(1.66,2.12,3.96,4.42):silla_pared(y,G+.20,TK)
def p3(): # banca volada + dos mesas redondas plegables
    banca()
    for x,y in((.86,2.32),(.86,3.40)):
        lathe([(0,.700),(.29,.700),(.30,.706),(.30,.720),(.294,.725),(0,.725)],TK,(x,y,G),n=56)
        for s_ in(-1,1):
            cyl((x-.19,y+s_*.10,G+.005),(x+.19,y+s_*.10,G+.70),.010,BLACK);cyl((x+.19,y+s_*.10,G+.005),(x-.19,y+s_*.10,G+.70),.010,BLACK)
        for sx in(-1,1):cyl((x+sx*.19,y-.10,G+.012),(x+sx*.19,y+.10,G+.012),.010,BLACK)
    silla(1.42,2.30,95);silla(1.42,3.42,86);helecho(.86,2.32,G+.725)
def p4(): # barra abatible con bancos
    y0,y1=2.20,4.06;z=G+1.00
    for i in range(3):box(.03+.118*i,y0,z,.03+.118*i+.110,y1,z+.026,TK,.004)
    box(.0,y0,z-.09,.028,y1,z+.026,TK,.004)
    for y in(y0+.25,(y0+y1)/2,y1-.25):box(.0,y-.018,z-.38,.020,y+.018,z-.09,BLACK,.002);box(.02,y-.013,z-.018,.37,y+.013,z-.001,BLACK);cyl((.02,y,z-.36),(.33,y,z-.018),.010,BLACK)
    for y in(2.50,3.13,3.76):
        x=.66;lathe([(0,.665),(.155,.665),(.165,.672),(.165,.690),(.158,.697),(0,.697)],TK,(x,y,G),n=40)
        for k in range(4):a=math.pi/4+k*math.pi/2;cyl((x+.11*math.cos(a),y+.11*math.sin(a),G+.665),(x+.18*math.cos(a),y+.18*math.sin(a),G+.002),.011,BLACK)
        tube([(x+.158*math.cos(a),y+.158*math.sin(a),G+.24) for a in[k*math.pi/8 for k in range(16)]],.008,BLACK,True)
    for y in(2.42,3.20):lathe([(0,0),(.032,0),(.038,.11),(.035,.11),(.030,.006),(0,.006)],CERAM if y<3 else POTT,(.25,y,z+.026),n=26)
def p5(): # comedor grande de antes
    for i in range(6):box(.62+.125*i,1.9,G+.71,.735+.125*i,3.8,G+.735,TK,.004)
    for y in(2.1,3.6):
        for x in(.68,1.30):cyl((x,y,G),(x,y,G+.70),.018,BLACK)
        box(.66,y-.015,G+.68,1.32,y+.015,G+.71,BLACK)
    banca();helecho(.98,2.85,G+.735)
    for y,a_ in((2.25,88),(2.85,93),(3.45,90)):silla(1.66,y,a_)
# ---- pared de la sala: x=0, y 9.25..10.75, libre de z 0 a 1.60
def s1(): # galería de fotos
    frame('x',0,9.56,.66,.56,.745,'art1',1);frame('x',0,10.065,1.06,.34,.45,'art2',1);frame('x',0,10.065,.60,.34,.42,'art3',1);frame('x',0,10.54,.98,.50,.385,'art4',1);frame('x',0,10.54,.60,.50,.345,'art4',1)
def s2(): # escritorio abatible
    y0,y1,z0,z1,d=9.56,10.48,.72,1.34,.15
    for a in((.0,y0,z0,d,y0+.018,z1),(.0,y1-.018,z0,d,y1,z1),(.0,y0+.018,z1-.018,d,y1-.018,z1),(.0,y0+.018,z0,d,y1-.018,z0+.018)):box(*a,OAKV,.002)
    box(.0,y0+.018,z0+.018,.008,y1-.018,z1-.018,SAGEC);box(.008,y0+.018,1.10,d-.01,y1-.018,1.114,OAKV);box(.008,10.16,1.114,d-.01,10.172,z1-.018,OAKV)
    box(d,y0,z0-.002,d+.46,y1,z0+.018,OAKV,.003)   # la puerta es la mesa
    for y in(y0+.03,y1-.03):cyl((d-.02,y,1.06),(d+.30,y,z0+.02),.004,BRASS,n=8)
    asset('office-and-stationery/book_encyclopedia_set_01',(.075,9.72,1.114),90,.66,['book01','book02','book03','book04']);lathe([(0,0),(.030,0),(.033,.085),(.030,.085),(.027,.005),(0,.005)],POTT,(.075,10.30,1.114),n=24)
    for k in range(4):cyl((.075+.010*math.cos(k*1.6),10.30+.010*math.sin(k*1.6),1.12),(.075+.022*math.cos(k*1.6),10.30+.022*math.sin(k*1.6),1.265),.0035,(OAKV,PS,PC,BLACK)[k],n=8)
    Group_=Group((.36,10.02,z0+.018),90)
    with Group_:
        box(-.16,-.11,0,.16,.11,.010,STEEL,.004);place(box(-.16,-.003,0,.16,.003,.21,BLACK,.003),(0,-.13,.113),(14,0,0)) if 0 else None
    box(.215,9.86,z0+.029,.222,10.18,z0+.235,SCREEN,.002)
    box(d-.03,y0+.10,z1-.022,d-.02,y1-.10,z1-.0185,LED);light('AREA',(d-.02,10.02,z1-.03),1.6,'#FFD2A0',.03,(0,0,0),sy=.8)
    x,y=.90,10.02;lathe([(0,.425),(.16,.425),(.17,.432),(.17,.452),(.163,.458),(0,.458)],OAK,(x,y,0),n=44)
    for k in range(4):a=math.pi/4+k*math.pi/2;cyl((x+.10*math.cos(a),y+.10*math.sin(a),.425),(x+.17*math.cos(a),y+.17*math.sin(a),0),.013,OAKV,.010)
def s5(): # escritorio cerrado, con el banco debajo
    y0,y1,z0,z1,d=9.56,10.48,.72,1.34,.15
    for a in((.0,y0,z0,d,y0+.018,z1),(.0,y1-.018,z0,d,y1,z1),(.0,y0+.018,z1-.018,d,y1-.018,z1),(.0,y0+.018,z0,d,y1-.018,z0+.018)):box(*a,OAKV,.002)
    box(d,y0+.002,z0+.002,d+.018,y1-.002,z1-.002,OAKV,.003);box(d+.017,9.94,z1-.07,d+.030,10.10,z1-.055,BRASS,.002)
    x,y=.20,10.02;lathe([(0,.425),(.16,.425),(.17,.432),(.17,.452),(.163,.458),(0,.458)],OAK,(x,y,0),n=44)
    for k in range(4):a=math.pi/4+k*math.pi/2;cyl((x+.10*math.cos(a),y+.10*math.sin(a),.425),(x+.17*math.cos(a),y+.17*math.sin(a),0),.013,OAKV,.010)
def s3(): # entrada: zapatera volada, espejo y ganchos
    for a,b_ in((9.34,9.99),(10.01,10.66)):
        box(0,a,.26,.17,b_,1.00,SAGEC,.003)
        for z0,z1 in((.264,.628),(.632,.996)):box(.17,a+.003,z0,.188,b_-.003,z1,SAGEC,.003);cyl((.198,(a+b_)/2-.06,z1-.045),(.198,(a+b_)/2+.06,z1-.045),.005,BRASS,n=10);[cyl((.186,(a+b_)/2+s_*.05,z1-.045),(.198,(a+b_)/2+s_*.05,z1-.045),.004,BRASS,n=8) for s_ in(-1,1)]
    box(0,9.33,1.00,.195,10.67,1.022,OAK,.003)
    o=lathe([(0,0),(.235,0),(.235,.010),(0,.010)],mat('espejo','#dfe5e6',.04,1),n=72);o.rotation_euler=(0,math.pi/2,0);o.location=(.008,10.0,1.315)
    tube([(.016,10.0+.240*math.cos(a),1.315+.240*math.sin(a)) for a in[k*math.pi/20 for k in range(40)]],.011,OAKV,True)
    for y in(9.42,9.56,10.44,10.58):cyl((0,y,1.44),(.05,y,1.44),.009,OAKV,n=12);cyl((.05,y,1.44),(.056,y,1.44),.016,OAKV,n=16)
    place(soft(.07,.24,.26,PT_,.03,.02,.006,71),(.055,10.51,1.19));tube([(.055,10.44,1.30),(.045,10.45,1.445),(.045,10.57,1.445),(.055,10.58,1.30)],.006,PT_)
    tube([(.052,9.42,1.44),(.055,9.405,1.25),(.050,9.42,1.10),(.055,9.437,1.25),(.048,9.424,1.437)],.006,PS);tube([(.052,9.56,1.44),(.055,9.545,1.28),(.050,9.56,1.16),(.055,9.577,1.28),(.048,9.564,1.437)],.006,PC)
    asset('food-and-kitchen/wooden_bowl_02',(.10,9.62,1.022),0,.75);lathe([(0,0),(.045,0),(.055,.07),(.049,.07),(.045,.055),(0,.055)],POTW,(.10,10.20,1.022),n=28);asset('nature/fern_02',(.10,10.20,1.07),10,.26,['02_a'],center=True)
def s4(): # jardín vertical
    for i in range(6):box(.018,9.34,.50+.185*i,.040,10.66,.565+.185*i,OAKV,.003)
    for y in(9.50,10.0,10.50):box(0,y-.02,.46,.018,y+.02,1.52,BLACK)
    L_=[(9.56,1.13,'f'),(10.02,1.20,'c'),(10.46,1.10,'f'),(9.50,.66,'c'),(9.99,.72,'f'),(10.50,.62,'c')]
    for i,(y,z,k) in enumerate(L_):
        lathe([(0,0),(.060,0),(.082,.13),(.074,.13),(.069,.11),(0,.11)],(POTT,POTW,PGR)[i%3],(.125,y,z),n=32);lathe([(0,.108),(.069,.108)],SOIL,(.125,y,z),n=20);cyl((.03,y,z+.10),(.05,y,z+.10),.012,BLACK,n=10)
        asset('nature/fern_02',(.135,y,z+.105),40*i,.42,['02_b'],center=True) if k=='f' else cala(.135,y,z+.10,.62,'_b',50*i)
# ---- luz del patio. Todo para exterior; las lámparas solo cuentan en el cálculo de noche (bake.py N)
def l1(): # guirnaldas de focos
    BLB=emis('sb','#FFC47E',9)
    for (x0,y0,z0_),(x1,y1,z1_) in(((0.02,.3,2.35),(3.3,4.18,2.45)),((W-.05,.3,2.35),(.3,4.88,2.5)),((.02,2.3,2.4),(3.78,2.5,2.4))):
        pts=[(x0+(x1-x0)*s,y0+(y1-y0)*s,z0_+(z1_-z0_)*s-.38*4*s*(1-s)*.55) for s in[i/12 for i in range(13)]];tube(pts,.004,BLK)
        for p in pts[1:-1]:lathe([(0,-.075),(.018,-.065),(.026,-.045),(.02,-.02),(.01,0)],BLB,p,n=14);light('POINT',(p[0],p[1],p[2]-.05),2.2,'#FFC47E',.03)
    for x,y in((0.02,.3),(W-.05,.3),(.02,2.3),(3.78,2.5)):cyl((x,y,1.7),(x,y,2.42),.012,BLACK)
def l2(): # luz escondida: tiras LED
    T_=emis('tira','#FFD09A',6)
    def t(a,l,p,rot,sx,sy):box(*a,T_,.002);light('AREA',l,p,'#FFC98C',sx,rot,sy=sy)
    t((3.052,.30,.312,3.066,2.96,.324),(3.045,1.63,.30),9,(0,-35,0),.03,2.6)        # bajo la orilla de la jardinera
    t((.026,2.12,.300,.040,4.18,.312),(.045,3.15,.31),7,(0,160,0),.03,2.0)          # detrás de la madera, hacia arriba
    t((.026,2.12,1.475,.040,4.18,1.487),(.045,3.15,1.49),6,(0,170,0),.03,2.0)
    t((1.76,4.970,-.040,2.84,4.982,-.030),(2.3,4.965,-.045),3,(30,0,0),1.05,.03)     # bajo el escalón
    t((.08,5.455,2.575,1.95,5.467,2.587),(1.0,5.40,2.56),9,(0,0,0),1.8,.03)          # baña la fachada
def farol(x,y,z,s=1,cuelga=False):
    FL=emis('vela','#FFB45E',7);w,h=.075*s,.24*s
    box(x-w,y-w,z,x+w,y+w,z+.012*s,BLACK,.002);box(x-w,y-w,z+h,x+w,y+w,z+h+.012*s,BLACK,.002)
    for a in(-1,1):
        for b in(-1,1):box(x+a*w-.006*s,y+b*w-.006*s,z,x+a*w+.006*s,y+b*w+.006*s,z+h,BLACK,.001)
    lathe([(w*1.25,0),(.03*s,.06*s),(.022*s,.075*s),(0,.078*s)],BLACK,(x,y,z+h+.012*s),n=4).rotation_euler=(0,0,math.pi/4)
    tube([(x+.032*s*math.cos(a),y,z+h+.10*s+.032*s*math.sin(a)) for a in[k*math.pi/8 for k in range(16)]],.003,BLACK,True)
    lathe([(0,0),(.034*s,0),(.034*s,.11*s),(0,.112*s)],mat('cera','#F4E6CC',.6),(x,y,z+.012*s),n=24);lathe([(0,0),(.008*s,.008*s),(.006*s,.022*s),(0,.036*s)],FL,(x,y,z+.125*s),n=12)
    light('POINT',(x,y,z+.17*s),5*s,'#FFB45E',.03)
def l3(): # faroles
    for x,y,s in((3.13,.62,1.0),(3.13,1.55,.8),(3.13,2.72,1.15)):farol(x,y,.366,s)
    farol(2.98,4.06,-.15,1.5);farol(.24,4.66,-.15,1.35)
    for y in(1.72,4.46):
        cyl((0,y,1.52),(.17,y,1.52),.007,BLACK);cyl((0,y,1.42),(.11,y,1.52),.005,BLACK);cyl((.15,y,1.52),(.15,y,1.452),.003,BLACK,n=8);farol(.15,y,1.07,1.05)
def l4(): # arbotantes y luz en las plantas
    def arb(x,y,sg):
        box(min(x,x+sg*.012),y-.035,1.10,max(x,x+sg*.012),y+.035,1.34,BLACK,.002);cx=x+sg*.055;lathe([(.036,0),(.036,.19),(.031,.19),(.031,0)],BLACK,(cx,y,1.125),n=28);e=emis('arbo','#FFD6A2',6)
        for z in(1.15,1.29):lathe([(0,0),(.030,0)],e,(cx,y,z),n=20)
        light('SPOT',(cx,y,1.315),8,'#FFCF98',.02,(180,0,0),spot=95);light('SPOT',(cx,y,1.12),12,'#FFCF98',.02,(0,0,0),spot=95)
    for y in(1.72,4.50):arb(0,y,1)
    for y in(.16,1.63,3.30):arb(W,y,-1)
    for y in(.48,1.30,1.97,2.75,3.85):
        x=3.27;cyl((x,y,.255),(x,y,.30),.006,BLACK,n=8);o=lathe([(0,0),(.026,0),(.026,.07),(.022,.07),(.022,.05),(0,.05)],BLACK,(x,y,.30),n=20);o.rotation_euler=(0,math.radians(28),0);q=lathe([(0,.052),(.021,.052)],emis('arbo','#FFD6A2',6),(x,y,.30),n=16);q.rotation_euler=(0,math.radians(28),0)
        light('SPOT',(x+.05,y,.39),7,'#FFD9AC',.02,(0,180+28,0),spot=85)
def l5(): # fuente de pared iluminada
    y0,y1=4.64,5.04;yc=(y0+y1)/2;COB=mat('cobre','#B9714A',.32,1);e=emis('tira','#FFD09A',6)
    box(0,y0-.03,-.15,.030,y1+.03,1.14,MATS['tw'],.006);box(.030,y0,.22,.040,y1,1.08,MATS['btpx'],.001)
    box(.03,y0+.06,.90,.13,y1-.06,.925,COB,.003);box(.04,y0+.07,.885,.10,y1-.07,.898,e,.001)
    q=curtain(0,1,0,0,1,MATS['glass'],3) if 0 else None
    for k in range(9):yy=y0+.085+k*(y1-y0-.17)/8;tube([(.128,yy,.915),(.140,yy,.88),(.146,yy+.003*(-1)**k,.60),(.150,yy,.17)],.0055,WATER)
    for a in((.03,y0-.03,-.15,.34,y0+.01,.20),(.03,y1-.01,-.15,.34,y1+.03,.20),(.30,y0+.01,-.15,.34,y1-.01,.20),(.03,y0+.01,-.15,.30,y1-.01,-.02)):box(*a,MATS['tw'],.005)
    for a in((.03,y0-.04,.20,.35,y0+.02,.222),(.03,y1-.02,.20,.35,y1+.04,.222),(.29,y0+.02,.20,.35,y1-.02,.222)):box(*a,QUARTZ,.003)
    box(.03,y0+.01,.148,.30,y1-.01,.152,WATER);box(.285,y0+.03,.10,.297,y1-.03,.112,e,.001)
    for k,(x,y) in enumerate(((.10,y0+.08),(.16,yc),(.09,y1-.09),(.22,y0+.13))):o=lathe([(0,-.02),(.03,-.012),(.038,0),(.028,.014),(0,.02)],mat('piedra','#B9B2A6',.8),(x,y,.0+.004*k),n=14)
    light('AREA',(.10,yc,.875),7,'#FFD2A0',.05,(0,12,0),sy=.26);light('POINT',(.17,yc,.26),3.5,'#FFD2A0',.05)
# ---- segunda ronda de luz del patio
def l6(): # lámparas tejidas sobre la mesa, con brazo a la pared
    W_=texmat('tejido','Wicker005',.35,tint='#C79F6B',gray=.2,bright=1.1,bs=.8,bd=.004,rough=.7);e=emis('foco6','#FFD09A',7)
    for y in(2.66,3.42):
        cyl((.030,y,1.40),(.030,y,2.16),.011,BLACK);tube([(.030,y,2.10),(.12,y,2.19),(.30,y,2.215),(.47,y,2.20)],.010,BLACK);cyl((.47,y,2.20),(.47,y,1.93),.003,BLACK,n=8)
        for z in(1.44,1.70):box(0,y-.03,z-.02,.03,y+.03,z+.02,BLACK,.002)
        lathe([(.035,.215),(.075,.20),(.13,.15),(.165,.08),(.175,0)],W_,(.47,y,1.72),n=56,solid=.005);tube([(.47+.175*math.cos(a),y+.175*math.sin(a),1.72) for a in[k*math.pi/12 for k in range(24)]],.006,W_,True)
        lathe([(0,-.045),(.028,-.03),(.036,0),(.026,.03),(0,.045)],e,(.47,y,1.80),n=18);light('SPOT',(.47,y,1.76),24,'#FFCF98',.05,(0,0,0),spot=150);light('POINT',(.47,y,1.72),5,'#FFCF98',.05)
def l7(): # esferas luminosas
    e=emis('esfera','#FFDCB0',2.2)
    for x,y,z,r in((.34,4.86,-.15,.20),(.70,5.12,-.15,.12),(2.98,3.30,-.15,.15),(3.42,.52,.255,.13),(3.36,1.62,.255,.10),(3.45,2.80,.255,.15),(3.35,4.00,.255,.11)):
        lathe([(r*math.sin(math.pi*k/22),r-r*math.cos(math.pi*k/22)) for k in range(23)],e,(x,y,z+.012),n=40);lathe([(0,0),(r*.42,0),(r*.42,.014),(0,.014)],POTB,(x,y,z),n=28);light('POINT',(x,y,z+r),60*r,'#FFD7A4',r*.9)
def l8(): # cortina de lucecitas en la pared de las plantas
    e=emis('mini8','#FFCB85',8);rr=random.Random(4)
    for a,b_ in((.30,2.95),):
        cyl((W-.022,a,1.70),(W-.022,b_,1.70),.004,BLACK,n=8);n=20
        for i in range(n+1):
            y=a+(b_-a)*i/n;L_=1.30*(.78+.22*math.sin(i*1.9));tube([(W-.020,y+.006*math.sin(k*2+i),1.70-L_*k/6) for k in range(7)],.0013,BRASS)
            for k in range(1,11):
                z=1.70-L_*(k+rr.uniform(-.2,.2))/10.4;lathe([(0,-.011),(.0065,0),(0,.010)],e,(W-.026,y+rr.uniform(-.006,.006),z),n=6)
    for i in range(8):
        for z in(1.45,.95):light('POINT',(W-.05,.45+.335*i,z),1.3,'#FFC67E',.05)
def l9(): # antorchas LED de llama
    e=emis('llama','#FF9A3C',6)
    for x,y,z,h in((3.24,.42,.255,.95),(3.24,1.14,.255,.80),(3.24,1.86,.255,.95),(3.24,2.70,.255,.80),(3.20,3.80,.255,.85),(.10,4.72,-.15,1.30),(.10,1.56,-.15,1.30)):
        cyl((x,y,z),(x,y,z+h),.011,BLACK,n=12);t=z+h
        lathe([(.012,0),(.040,.025),(.046,.05),(.046,.056),(0,.056)],BLACK,(x,y,t),n=24)
        for k in range(8):a=k*math.pi/4;tube([(x+.044*math.cos(a),y+.044*math.sin(a),t+.05),(x+.056*math.cos(a),y+.056*math.sin(a),t+.12),(x+.040*math.cos(a),y+.040*math.sin(a),t+.20)],.0026,BLACK)
        lathe([(0,.235),(.012,.228),(.046,.202),(.044,.196),(0,.20)],BLACK,(x,y,t),n=24);lathe([(0,.056),(.022,.060),(.030,.085),(.022,.120),(.010,.155),(0,.185)],e,(x,y,t),n=18)
        light('POINT',(x,y,t+.12),6.5,'#FFA04A',.04)
def l10(): # estrellas de hojalata
    e=emis('estrella','#FFC070',2.4);HO=mat('hojalata','#6b625a',.35,1)
    def est(x,y,z,R):
        f=(1+5**.5)/2;V=[Vector(p).normalized() for p in[(0,a,b*f) for a in(-1,1) for b in(-1,1)]+[(a,b*f,0) for a in(-1,1) for b in(-1,1)]+[(b*f,0,a) for a in(-1,1) for b in(-1,1)]]
        F=[(i,j,k) for i in range(12) for j in range(i+1,12) for k in range(j+1,12) if all((V[p]-V[q]).length<1.06 for p,q in((i,j),(j,k),(i,k)))];c=Vector((x,y,z));v=[];t=[]
        for i,j,k in F:
            A,B_,C=[V[q]*R*.46 for q in(i,j,k)];P=(A+B_+C).normalized()*R
            if (B_-A).cross(C-A).dot(P)<0:B_,C=C,B_
            for a,b in((A,B_),(B_,C),(C,A)):
                n_=len(v);g=(a+b+P)/3;v+=[tuple(c+g+(q-g)*.90) for q in(a,b,P)];t.append((n_,n_+1,n_+2))
            for q in(A,B_,C):cyl(tuple(c+q),tuple(c+P),.0035,HO,n=6)
        meshobj('estrella',v,t,e,False);light('POINT',(x,y,z),8.5*(R/.17),'#FFBE72',.08)
    for x,y,z,R,t_ in((.62,5.12,1.98,.17,2.6),(1.28,5.16,2.16,.13,2.6),(2.42,4.62,2.16,.15,2.52)):cyl((x,y,z+R*.8),(x,y,t_),.003,BLACK,n=8);est(x,y,z,R)
    for xw,y in((0,1.90),(W,2.30)):
        s_=1 if xw==0 else -1;cyl((xw,y,1.62),(xw+s_*.26,y,1.70),.008,BLACK);cyl((xw,y,1.48),(xw+s_*.17,y,1.67),.006,BLACK);cyl((xw+s_*.25,y,1.70),(xw+s_*.25,y,1.55),.003,BLACK,n=8);est(xw+s_*.25,y,1.42,.15)
# ---- asador de carbón con ruedas
def carro(baja=False):
    AZ=mat('esmalte','#2b2f33',.32,.3);HU=mat('llanta','#1b1b1c',.85);g0,g1=.38,1.10;z0=G+.87;xa,xb=.075,.565;xc=(xa+xb)/2;R=(xb-xa)/2
    # caja de lámina en media caña, con sus tapas
    arc=[(xc-R*math.cos(a),z0-.25*math.sin(a)**.8) for a in[math.pi*k/18 for k in range(19)]];inn=[(xc-(R-.010)*math.cos(a),z0-.238*math.sin(a)**.8) for a in[math.pi*k/18 for k in range(19)]]
    extr(arc+inn[::-1],'y',g0,g1,AZ)
    for y in(g0-.004,g1-.004):extr(arc,'y',y,y+.008,AZ)
    extr([(xc-R*.80*math.cos(a),z0-.13-.06*math.sin(a)) for a in[math.pi*k/10 for k in range(11)]],'y',g0+.02,g1-.02,BLK)
    # estructura, ruedas grandes de un lado y ruedas con freno del otro
    for x in(.11,.53):
        cyl((x,g0+.05,G+(.13 if 1 else 0)),(x,g0+.05,z0-.10),.013,BLACK);cyl((x,g1-.05,G+.085),(x,g1-.05,z0-.10),.013,BLACK);cyl((x,g0+.05,G+.235),(x,g1-.05,G+.235),.011,BLACK)
        o=tube([(x+(-.035 if x<.3 else .035),g0+.05+.088*math.cos(a),G+.103+.088*math.sin(a)) for a in[k*math.pi/16 for k in range(32)]],.015,HU,True);xx=x+(-.035 if x<.3 else .035)
        for k in range(6):a=k*math.pi/3;cyl((xx,g0+.05,G+.103),(xx,g0+.05+.085*math.cos(a),G+.103+.085*math.sin(a)),.005,STEEL,n=8)
        q=lathe([(0,-.011),(.036,-.011),(.040,-.006),(.040,.006),(.036,.011),(0,.011)],HU,(0,0,0),n=28);q.rotation_euler=(0,math.pi/2,0);q.location=(x,g1-.05,G+.041);box(x-.016,g1-.066,G+.045,x+.016,g1-.034,G+.088,STEEL,.003);box(x+.016,g1-.060,G+.070,x+.045,g1-.040,G+.076,mat('freno','#B5533C',.5),.002)
    cyl((.065,g0+.05,G+.103),(.575,g0+.05,G+.103),.008,STEEL)
    for y in(g0+.05,g1-.05):cyl((.11,y,G+.235),(.53,y,G+.235),.011,BLACK)
    for k in range(7):box(.105+.0625*k,g0+.03,G+.246,.158+.0625*k,g1-.03,G+.262,TK,.003)
    # repisa lateral de madera con ganchos y asa para empujar
    if baja: # repisa abatida
        for k in range(5):box(.125+.080*k,g1+.008,z0-.375,.197+.080*k,g1+.024,z0-.055,TK,.003)
        return
    for k in range(5):box(.095+.092*k,g1+.015,z0-.035,.178+.092*k,g1+.335,z0-.015,TK,.003)
    for x in(.13,.51):box(x-.010,g1-.01,z0-.055,x+.010,g1+.32,z0-.035,BLACK);cyl((x,g1+.30,z0-.05),(x,g1-.045,z0-.28),.007,BLACK,n=10)
    cyl((.10,g1+.365,z0-.045),(.54,g1+.365,z0-.045),.012,STEEL);[cyl((x,g1+.30,z0-.045),(x,g1+.365,z0-.045),.007,BLACK,n=10) for x in(.13,.51)]
def a1(): # en uso, separado de la pared
    with Group((.10,0,0),0):
        carro();g0,g1=.38,1.10;z0=G+.87
        CB=mat('carbon','#2a2624',1);BR_=emis('brasa','#FF6A2A',3);rr_=random.Random(8)
        for i in range(70):
            o=lathe([(0,-.018),(.022,-.010),(.026,.006),(.014,.02),(0,.022)],BR_ if i%6==0 else CB,(rr_.uniform(.15,.49),rr_.uniform(g0+.05,g1-.05),z0-.115+rr_.uniform(0,.03)),n=6);o.rotation_euler=(rr_.uniform(0,3),rr_.uniform(0,3),0)
        for i in range(27):y=g0+.03+.0254*i;cyl((.085,y,z0+.002),(.555,y,z0+.002),.0032,STEEL,n=6)
        for x in(.10,.32,.54):cyl((x,g0+.01,z0-.004),(x,g1-.01,z0-.004),.004,STEEL,n=6)
        th=math.radians(48);c_,s_=math.cos(th),math.sin(th)
        def tp(u,z):return(.075+u*c_-z*s_+.055,z0+.02+u*s_+z*c_)
        arc=[(.25-.25*math.cos(b),.25*math.sin(b)**.8) for b in[math.pi*i/16 for i in range(17)]];inn=[(.25-.238*math.cos(b),.238*math.sin(b)**.8) for b in[math.pi*i/16 for i in range(17)]];AZ=MATS['esmalte']
        extr([tp(*p) for p in arc]+[tp(*p) for p in inn[::-1]],'y',g0,g1,AZ)
        for y0 in(g0,g1-.006):extr([tp(*p) for p in arc],'y',y0,y0+.006,AZ)
        h0=tp(.43,.25);cyl((h0[0],g0+.14,h0[1]),(h0[0],g1-.14,h0[1]),.012,TK,n=12)
        for y in(g0+.18,g1-.18):h1=tp(.39,.19);cyl((h1[0],y,h1[1]),(h0[0],y,h0[1]),.007,STEEL,n=8)
        for i,x in enumerate((.20,.32,.44)):cyl((x,g1+.395,z0-.055),(x,g1+.395,z0-.30),.005,STEEL,n=8);cyl((x,g1+.395,z0-.06),(x,g1+.395,z0-.17),.010,TK,n=10);cyl((x,g1+.365,z0-.04),(x,g1+.395,z0-.055),.003,STEEL,n=6);box(x-(.03 if i==0 else .012),g1+.392,z0-.38,x+(.03 if i==0 else .012),g1+.398,z0-.29,STEEL,.002)
        lathe([(0,0),(.085,0),(.105,.014),(.102,.017),(.083,.005),(0,.005)],CERAM,(.31,g1+.17,z0-.015),n=36)
def a2(): # guardado en la esquina, con funda
    with Group((-.03,-.20,0),0):
        carro(True);F_=mat('funda','#CDA469',.85);g0,g1=.36,1.12;z0=G+.50;v=[];f=[];N_=64;Z_=[0,.10,.22,.34,.44,.53,.585,.60]
        for k,z in enumerate(Z_):
            for i in range(N_):
                a=2*math.pi*i/N_;e=.42;cx=abs(math.cos(a))**e*(1 if math.cos(a)>=0 else -1);sy=abs(math.sin(a))**e*(1 if math.sin(a)>=0 else -1)
                t=max(0,(z-.34)/.26);w=.288*(1-.55*t**2.6)+.006*math.sin(a*11+z*3)*(1-t)*(1.4-z);l=.435*(1-.10*t**2.6)+.006*math.sin(a*9+1)*(1-t);v.append((.32+w*cx,(g0+g1)/2+l*sy,z0+z+.010*math.sin(a*5)*(k==0)))
        for k in range(len(Z_)-1):
            for i in range(N_):f.append((k*N_+i,k*N_+(i+1)%N_,(k+1)*N_+(i+1)%N_,(k+1)*N_+i))
        v.append((.32,(g0+g1)/2,z0+.606));c0=len(v)-1;f+=[((len(Z_)-1)*N_+i,(len(Z_)-1)*N_+(i+1)%N_,c0) for i in range(N_)]
        meshobj('funda',v,f,F_,True)
def capa(n,f):
    a=set(bpy.data.objects);f()
    for o in set(bpy.data.objects)-a:
        if o.type in('MESH','CURVE','LIGHT'):o['capa']=n
PGR=mat('maceta_salvia','#8FA083',.6)
TK=MATS['teak']
