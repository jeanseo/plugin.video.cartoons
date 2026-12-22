import random,math,sys
from dessin import *
from vieillir import vieillir
from PIL import Image
R=random.Random(5)
A=lambda s,o=1:f'<g filter="url(#aqua)" opacity="{o}">{s}</g>'
P=lambda d,f,x='':f'<path d="{d}" fill="{f}" {x}/>'
_g=0
def grad(*cs,v=1):
    global _g;_g+=1
    st=''.join(f'<stop offset="{i/(len(cs)-1)}" stop-color="{c}"/>' for i,c in enumerate(cs))
    return f'<linearGradient id="g{_g}" x1="0" y1="0" x2="{0 if v else 1}" y2="{v}">{st}</linearGradient>',f'url(#g{_g})'
def ciel(*cs):
    d,u=grad(*cs);return d+f'<rect x="-40" y="-40" width="2000" height="1160" fill="{u}"/>'
def nuage(x,y,s,c='#fbecc8',o=.9):
    b=''.join(f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r*.8}"/>' for a,b,r in((-120,10,55),(-55,-25,75),(35,-45,90),(115,-5,65),(170,20,40)))
    return A(f'<g transform="translate({x},{y}) scale({s})" fill="{c}">{b}<rect x="-170" y="10" width="370" height="42" rx="21"/></g>',o)
def touches(x0,x1,y0,y1,c,n,l=60,w=5,o=.35,ang=0):
    return f'<g stroke="{c}" stroke-linecap="round" fill="none" opacity="{o}">'+''.join((lambda x,y,L:f'<path d="M{x:.0f} {y:.0f} q{L/2:.0f} {-L*.15:.0f} {L:.0f} {L*ang:.0f}" stroke-width="{w*R.uniform(.5,1.4):.1f}"/>')(R.uniform(x0,x1),R.uniform(y0,y1),l*R.uniform(.4,1.3)) for _ in range(n))+'</g>'
def rayons_():
    s=rayons(960,1180,2400,'#d8a04e','#b9402c',30)
    return A(s)+f'<radialGradient id="ry" cx=".5" cy="1.05" r=".75"><stop offset="0" stop-color="#fff0be" stop-opacity=".95"/><stop offset="1" stop-color="#fff0be" stop-opacity="0"/></radialGradient><rect width="1920" height="1080" fill="url(#ry)"/>'+nuage(230,930,1.5)+nuage(1650,960,1.7)+nuage(900,1075,2.1)
def iris():
    cs=['#1d3f48','#27606a','#37837f','#6aa88f','#e2b65f','#dd8b3c','#c1482d','#8c2a26','#3a171d']
    s='<rect x="-40" y="-40" width="2000" height="1160" fill="#1d3f48"/>'
    for i,c in enumerate(cs[1:]): s+=A(f'<circle cx="960" cy="540" r="{1010-i*118}" fill="{c}"/>')
    return s
def rideau():
    s='<rect x="-40" y="-40" width="2000" height="1160" fill="#3b0f16"/>'
    f=''
    for i in range(17):
        x=-30+i*118;d,u=grad('#4e1118','#c03a2b','#d9573a','#a32a24','#4e1118',v=0)
        f+=d+P(f'M{x} -20 C{x+18} 300 {x-22} 640 {x+R.randint(-12,12)} 935 Q{x+60} 965 {x+124} 935 C{x+104} 640 {x+140} 300 {x+120} -20Z',u)
    s+=A(f)
    d,u=grad('#e7b45c','#b8742f');v=''
    for i in range(6):
        x=-60+i*345;dd,uu=grad('#8e2220','#c8432e','#7a1a1c')
        v+=dd+P(f'M{x} -30 H{x+350} V60 Q{x+175} 330 {x} 60Z',uu)+f'<path d="M{x} 62 Q{x+175} 332 {x+350} 62" fill="none" stroke="#e7b45c" stroke-width="20"/><path d="M{x} 80 Q{x+175} 350 {x+350} 80" fill="none" stroke="#c98a3a" stroke-width="16" stroke-dasharray="5 6"/>'
    s+=A(v)
    s+=A(d+P('M-40 950 H1960 V1120 H-40Z',u))+A(''.join(f'<path d="M{960+(i-10)*95} 960 L{960+(i-10)*190} 1100" stroke="#7a4722" stroke-width="6"/>' for i in range(21)),.7)
    for i in range(9):
        x=120+i*210; s+=f'<radialGradient id="l{i}"><stop offset="0" stop-color="#fff2b8" stop-opacity=".75"/><stop offset="1" stop-color="#ffd878" stop-opacity="0"/></radialGradient><circle cx="{x}" cy="1010" r="190" fill="url(#l{i})"/>'+A(f'<path d="M{x-60} 1100 C{x-62} 1020 {x-34} 996 {x} 996 C{x+34} 996 {x+62} 1020 {x+60} 1100Z" fill="#e0a648"/>'+''.join(f'<path d="M{x} 1105 L{x+k*22} {1006+abs(k)*9}" stroke="#7d4a20" stroke-width="5"/>' for k in(-2,-1,0,1,2)))
    return s
def mesa(x,y,w,h,c):
    return P(f'M{x-w*.75} {y} L{x-w*.5} {y-h*.38} L{x-w*.42} {y-h*.42} L{x-w*.36} {y-h*.95} L{x-w*.2} {y-h} L{x+w*.3} {y-h*.97} L{x+w*.38} {y-h*.45} L{x+w*.5} {y-h*.36} L{x+w*.8} {y}Z',c)
def cactus(x,y,s,c):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{c}" stroke-linecap="round" stroke-linejoin="round"><path d="M0 0 V-260" stroke-width="58"/><path d="M0 -90 H-80 V-170" stroke-width="38"/><path d="M0 -130 H78 V-215" stroke-width="38"/><path d="M-10 -10 V-255 M10 -10 V-255" stroke="#1f3a30" stroke-width="4" opacity=".6"/></g>'
def desert():
    s=A(ciel('#3f8f96','#8fc0a6','#f3dc9d','#f0a95a'))+A('<circle cx="1420" cy="330" r="120" fill="#fff0c0"/>')+nuage(420,210,1.1,o=.75)+nuage(1010,130,.7,o=.6)
    s+=A(mesa(250,760,330,260,'#d98a55')+mesa(980,750,240,190,'#dd955f')+mesa(1700,760,300,300,'#d5834f'),.85)
    s+=A(mesa(620,830,300,430,'#b9502f')+mesa(1420,840,420,330,'#bf5a34'))+touches(480,760,480,780,'#6f2420',26,70,5,.35)+touches(1230,1600,590,800,'#6f2420',30,80,5,.35)
    s+=A(P('M-40 770 Q500 725 1000 765 T1960 750 V1120 H-40Z','#e2a254'))+A(P('M930 768 C1100 850 700 900 1000 960 C1200 1000 900 1060 800 1120 H1500 C1500 1050 1500 1010 1200 960 C940 900 1180 850 965 768Z','#8a5a4a'))
    s+=A(P('M-40 930 Q300 860 640 960 T760 1120 H-40Z','#b8622f')+P('M1960 900 Q1600 900 1480 1010 T1420 1120 H1960Z','#a9542b'))+touches(0,1900,870,1060,'#6b2c1c',90,90,4,.3)
    return s+A(cactus(200,1010,1.35,'#3f7355')+cactus(1750,990,1.0,'#477c5a')+cactus(1190,850,.4,'#57835c'))
def arbre(x,y,s,c1,c2,tr='#5b3326'):
    f=''.join(f'<circle cx="{a}" cy="{b}" r="{r}"/>' for a,b,r in((-95,-330,85),(0,-400,110),(95,-335,90),(-30,-300,95),(55,-290,80)))
    h=''.join(f'<circle cx="{a}" cy="{b}" r="{r}"/>' for a,b,r in((-110,-355,45),(-15,-440,65),(85,-370,45)))
    return f'<g transform="translate({x},{y}) scale({s})">'+A(P('M-34 8 C-10 -80 -40 -160 -14 -300 L24 -300 C4 -160 34 -90 44 8Z',tr))+A(f'<g fill="{c1}">{f}</g>')+A(f'<g fill="{c2}">{h}</g>',.75)+'</g>'
def campagne():
    s=A(ciel('#4f9fa4','#9ccbb0','#f7e6b0'))+nuage(360,230,1.4)+nuage(1230,170,1.1)+nuage(1700,330,.8,o=.7)
    s+=A(P('M-40 640 Q250 430 620 600 T1300 560 T1960 600 V1120 H-40Z','#8fb489'),.9)+A(P('M-40 740 Q500 560 980 730 T1960 680 V1120 H-40Z','#7ba05a'))
    s+=touches(0,1900,690,800,'#38582f',80,60,5,.3)
    s+=A('<path d="M1370 700 L1380 520 L1470 440 L1590 505 L1585 700Z" fill="#b8402c"/>')+A('<path d="M1355 535 L1470 425 L1615 512 L1600 535 L1472 465 L1375 552Z" fill="#4b2a2c"/><rect x="1440" y="590" width="80" height="112" fill="#f2deb0"/><path d="M1440 590 L1520 702 M1520 590 L1440 702" stroke="#b8402c" stroke-width="10"/>')
    s+=A(P('M-40 850 Q620 700 1200 860 T1960 800 V1120 H-40Z','#a9b04e'))+A(P('M1060 800 C960 880 1240 930 1020 1010 C920 1050 900 1080 880 1120 H1330 C1330 1060 1360 1020 1330 960 C1290 900 1060 880 1110 800Z','#e4c07c'))
    s+=touches(0,900,850,1050,'#4d5f24',90,50,5,.35)+touches(1350,1900,860,1050,'#4d5f24',60,50,5,.35)
    s+=arbre(250,980,1.55,'#4e8050','#83ab5c')+arbre(1730,930,1.15,'#578a55','#8fb562')+arbre(760,760,.45,'#5d8c5a','#8fb562')
    b=''.join(f'<path d="M{x} {y} L{x+R.randint(-8,8)} {y-110} L{x+17} {y-128} L{x+34} {y-110} L{x+34} {y}Z"/>' for x,y in((420+i*85,1060-i*7) for i in range(6)))
    return s+A(f'<g fill="#f3e2b8">{b}<path d="M400 1000 L900 955 V975 L400 1022Z M400 960 L900 915 V935 L400 982Z"/></g>')
def immeuble(x,y,w,h,p,c,fen):
    s=P(f'M{x} {y} L{x+p} {y-h} L{x+w+p*1.6} {y-h+R.randint(-25,25)} L{x+w} {y}Z',c)
    for i in range(int(h//75)-1):
        for j in range(int(w//62)):
            if R.random()<.55: X=x+22+j*60+p*(i+1)*75/h;Y=y-60-i*75;s+=f'<rect x="{X:.0f}" y="{Y:.0f}" width="28" height="40" rx="3" fill="{fen}" opacity="{R.uniform(.55,1):.2f}"/>'
    return s
def ville():
    s=A(ciel('#142c44','#1f5561','#4c8a84','#d99a5b'))+'<radialGradient id="lu"><stop offset="0" stop-color="#fff3c4" stop-opacity=".7"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></radialGradient><circle cx="1390" cy="280" r="420" fill="url(#lu)"/>'+A('<circle cx="1390" cy="280" r="150" fill="#fdeebb"/><circle cx="1345" cy="250" r="26" fill="#e3c98a"/><circle cx="1430" cy="320" r="36" fill="#e3c98a"/>')
    s+='<g fill="#fff3cf">'+''.join(f'<circle cx="{R.randint(0,1900)}" cy="{R.randint(0,480)}" r="{R.uniform(1.5,4):.1f}"/>' for _ in range(80))+'</g>'
    s+=A(''.join(immeuble(-60+i*175,1000,170,R.randint(330,560),R.randint(-25,25),'#2c6068','#e9b765') for i in range(12)),.8)
    s+=A(''.join(immeuble(x,1040,w,h,p,c,'#ffd877') for x,w,h,p,c in((-60,300,640,26,'#7e2f30'),(290,230,430,-22,'#3a3551'),(560,260,360,20,'#8d4630'),(1120,240,370,-20,'#45375a'),(1390,250,470,24,'#93422f'),(1690,300,690,-34,'#4a2a3c'))))
    s+=A('<path d="M880 1000 V640" stroke="#1d1a24" stroke-width="16"/><path d="M850 640 L862 560 H898 L910 640Z" fill="#ffe08a"/><path d="M845 562 Q880 520 915 562Z" fill="#1d1a24"/>')+'<radialGradient id="rv"><stop offset="0" stop-color="#ffe9a0" stop-opacity=".6"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient><circle cx="880" cy="600" r="230" fill="url(#rv)"/>'
    return s+A(P('M-40 985 Q900 950 1960 985 V1120 H-40Z','#3b2b38'))+A(P('M-40 1030 Q900 1000 1960 1030 V1120 H-40Z','#6b4a48'))+touches(0,1900,1000,1070,'#ffd58a',50,120,4,.25)
def maison():
    d,u=grad('#e8b95f','#d98f43');s=A(d+f'<rect x="-40" y="-40" width="2000" height="900" fill="{u}"/>'+''.join(f'<path d="M{i*120} -40 V860" stroke="#c9743a" stroke-width="42" opacity=".55"/>' for i in range(17)))
    s+='<g fill="#8f3a28" opacity=".55">'+''.join(f'<path d="M{i*120+60} {60+j*130+(i%2)*65} q-22 -26 0 -44 q22 18 0 44 q-28 -8 -34 10 q24 12 34 -10 q28 -8 34 10 q-24 12 -34 -10"/>' for i in range(16) for j in range(6))+'</g>'
    s+=A('<rect x="1180" y="130" width="430" height="330" rx="10" fill="#7a4a2a"/><rect x="1215" y="165" width="360" height="260" fill="#7fb0a0"/><path d="M1215 425 V350 Q1320 270 1400 340 T1575 320 V425Z" fill="#6d8f4c"/>')
    s+=A('<path d="M270 90 C230 330 200 560 215 800 H20 V90Z M680 90 C720 330 750 560 735 800 H930 V90Z" fill="#a83428"/><rect x="0" y="66" width="950" height="34" rx="17" fill="#6b3d25"/>')+A('<rect x="268" y="110" width="414" height="520" fill="#f6e4b6"/><rect x="292" y="134" width="172" height="225" fill="#6fb0b4"/><rect x="486" y="134" width="172" height="225" fill="#6fb0b4"/><rect x="292" y="382" width="172" height="225" fill="#9cc8ae"/><rect x="486" y="382" width="172" height="225" fill="#9cc8ae"/>')
    s+=A('<rect x="-40" y="800" width="2000" height="85" fill="#7b4527"/><rect x="-40" y="792" width="2000" height="18" fill="#a8683a"/>')+A('<path d="M1340 885 V835 A48 52 0 0 1 1436 835 V885Z" fill="#231015"/>')
    d,u=grad('#a9642f','#6d3420');s+=A(d+P('M-40 882 H1960 V1120 H-40Z',u)+''.join(f'<path d="M{960+(i-14)*75} 885 L{960+(i-14)*190} 1110" stroke="#4d2317" stroke-width="5"/>' for i in range(29)))
    return s+A('<ellipse cx="930" cy="1010" rx="640" ry="72" fill="#2f6e6c"/><ellipse cx="930" cy="1008" rx="560" ry="54" fill="#e3b45c"/><ellipse cx="930" cy="1006" rx="480" ry="40" fill="#a83428"/>')+touches(0,1900,900,1070,'#f0b870',70,130,4,.18)
def foret():
    s=A(ciel('#e8c274','#d9c98a','#8fb39a'))+'<radialGradient id="so"><stop offset="0" stop-color="#fff4c8"/><stop offset="1" stop-color="#fff4c8" stop-opacity="0"/></radialGradient><circle cx="960" cy="420" r="520" fill="url(#so)"/>'
    def tronc(x,w,c,y): return P(f'M{x-w*1.1} {y} C{x-w*.4} {y-120} {x-w*.6} 300 {x-w*.45} -40 H{x+w*.45} C{x+w*.35} 300 {x+w*.5} {y-140} {x+w*1.2} {y}Z',c)
    s+=A(''.join(tronc(x,R.randint(34,60),'#9aa67c',830) for x in range(60,1900,150)),.75)
    s+=A(P('M-40 800 Q500 740 960 800 T1960 780 V1120 H-40Z','#7f9a58'))+A(''.join(tronc(x,w,'#6f5a42',900) for x,w in((160,85),(520,70),(1330,75),(1610,90))))
    s+=A(P('M-40 890 Q400 840 960 900 T1960 860 V1120 H-40Z','#5c7a43'))+touches(0,1900,880,1060,'#273c22',130,50,6,.35)
    s+=A(tronc(20,170,'#4a2d27',1080)+tronc(1880,190,'#4a2d27',1080))+touches(-20,110,100,950,'#1f1012',30,40,6,.4,.9)+touches(1790,1900,100,950,'#1f1012',30,40,6,.4,.9)
    f=lambda n,c,y,q:''.join(f'<circle cx="{R.randint(-20,1940)}" cy="{R.randint(-60,y)}" r="{R.randint(60,q)}" fill="{c}"/>' for _ in range(n))
    s+=A(f(34,'#3f6b49',60,120))+A(f(26,'#6d9150',10,90),.9)
    return s+A(''.join(f'<path d="M{x-14} {y} V{y-40} H{x+14} V{y}Z" fill="#f3e2b8"/><path d="M{x-50} {y-34} A50 46 0 0 1 {x+50} {y-34}Z" fill="#b93a28"/><circle cx="{x-18}" cy="{y-54}" r="8" fill="#f3e2b8"/><circle cx="{x+16}" cy="{y-60}" r="7" fill="#f3e2b8"/>' for x,y in((360,1010),(440,1040),(1500,1015))))
D=dict(rayons=rayons_,iris=iris,rideau=rideau,desert=desert,campagne=campagne,ville=ville,maison=maison,foret=foret)
if __name__=='__main__':
    for n in sys.argv[1:] or D:
        rendre('d_'+n,1920,1080,D[n](),'#d8b070'); vieillir(Image.open(f'd_{n}.png'),vign=.45,graine=len(n)).save(f'{n}.jpg',quality=86)
    p=Image.new('RGB',(1920,2160))
    for i,n in enumerate(D): p.paste(Image.open(n+'.jpg').resize((960,540)),(960*(i%2),540*(i//2)))
    p.save('planche.jpg',quality=85)
