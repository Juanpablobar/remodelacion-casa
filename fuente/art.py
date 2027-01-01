from PIL import Image,ImageDraw,ImageFilter
import numpy as np,random,math
random.seed(4)
def paper(w,h,c):
    a=np.ones((h,w,3))*np.array(c)+np.random.default_rng(1).normal(0,3,(h,w,1));return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def save(im,n): im.filter(ImageFilter.GaussianBlur(.8)).save(f'tex/{n}.png')
CR=(240,231,215);T=(190,112,78);S=(139,152,122);D=(62,58,52);O=(214,168,110);P=(222,190,165)
# arches
im=paper(900,1200,CR);d=ImageDraw.Draw(im)
for r,c in((330,T),(255,P),(180,O),(105,CR)):
    d.pieslice((450-r,620-r,450+r,620+r),180,360,fill=c);d.rectangle((450-r,618,450+r,1010),fill=c)
d.ellipse((600,130,760,290),fill=S);save(im,'art1')
# leaves
im=paper(900,1200,CR);d=ImageDraw.Draw(im);d.ellipse((150,180,690,720),fill=P)
d.line([(470,1080),(460,800),(480,500),(450,240)],fill=D,width=7)
for i,y in enumerate(range(960,240,-90)):
    s=1 if i%2 else -1;l=210-i*12;pts=[(465,y)]+[(465+s*(l*t),y-150*t-55*math.sin(math.pi*t)) for t in np.linspace(0,1,20)]+[(465+s*(l*t),y-150*t+40*math.sin(math.pi*t)) for t in np.linspace(1,0,20)];d.polygon(pts,fill=S if i%3 else (104,120,92))
save(im,'art2')
# paw
im=paper(900,1200,CR);d=ImageDraw.Draw(im)
def el(x,y,a,b,r,c):
    p=[(x+a*math.cos(t)*math.cos(r)-b*math.sin(t)*math.sin(r),y+a*math.cos(t)*math.sin(r)+b*math.sin(t)*math.cos(r)) for t in np.linspace(0,6.283,60)];d.polygon(p,fill=c)
for x,y,r in((235,560,-.35),(365,410,-.12),(535,410,.12),(665,560,.35)):el(x,y,66,98,r,T)
el(450,740,165,120,0,T);el(330,800,85,75,.3,T);el(570,800,85,75,-.3,T);save(im,'art3')
# landscape
im=paper(1200,900,CR);d=ImageDraw.Draw(im);d.ellipse((730,140,930,340),fill=T)
for k,(b,c) in enumerate(((430,P),(540,O),(640,S),(740,(104,120,92)))):
    d.polygon([(0,900)]+[(x,b+60*math.sin(x/190+k*1.7)+35*math.sin(x/83+k)) for x in range(0,1201,8)]+[(1200,900)],fill=c)
save(im,'art4')
# rug: cream w/ lines
W,H=1100,1600;im=paper(W,H,(226,214,194));d=ImageDraw.Draw(im)
for y in range(110,H-60,92):
    for x in range(110,W-60,92):
        if (x//92+y//92)%2:d.line([(x-22,y),(x,y-22),(x+22,y),(x,y+22),(x-22,y)],fill=(188,160,136),width=6)
for o,c in((35,(178,128,104)),(62,(150,158,132))):d.rectangle((o,o,W-o,H-o),outline=c,width=9)
im.save('tex/rug.png')
