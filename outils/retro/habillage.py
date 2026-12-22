"""Fabrique toutes les images de l'habillage : papier, boutons, bandeaux, lettres, icônes."""
import os,json,shutil,sys
from dessin import *
from vieillir import vieillir
from decors import D
from PIL import Image,ImageDraw,ImageFont
A='../../plugin.video.cacartoon/resources/';M=A+'media/';S=A+'skins/Default/media/'
for d in(M+'decors',M+'menus',S+'lettres'): os.makedirs(d,exist_ok=True)
def patine(nom,dest,**k):
    i=Image.open(nom+'.png').convert('RGBA');a=i.getchannel('A')
    f=Image.new('RGBA',i.size,INK);f.alpha_composite(i)
    o=vieillir(f,**dict(dict(vign=0,rayures=False,decalage=False,force=.7),**k)).convert('RGBA');o.putalpha(a);o.save(dest)
def papier(nom,w,h,cadre=RED,fond='#f3e0b4'):
    rendre('p',w,h,f'<g filter="url(#encre2)"><rect x="14" y="16" width="{w-22}" height="{h-22}" rx="10" fill="{INK}" opacity=".55"/><rect x="8" y="8" width="{w-24}" height="{h-24}" rx="10" fill="{fond}" stroke="{INK}" stroke-width="6"/><rect x="22" y="22" width="{w-52}" height="{h-52}" rx="4" fill="none" stroke="{cadre}" stroke-width="3"/></g>')
    patine('p',S+nom+'.png')
def bouton(nom,w,txt,focus):
    c,t=((GOLD,INK) if focus else (DTEAL,CREAM))
    rendre('p',w,92,f'<g filter="url(#encre2)"><rect x="12" y="15" width="{w-20}" height="68" rx="34" fill="{INK}"/><rect x="8" y="8" width="{w-20}" height="66" rx="33" fill="{c}" stroke="{INK}" stroke-width="6"/><rect x="18" y="17" width="{w-40}" height="48" rx="24" fill="none" stroke="{t}" stroke-width="2" opacity=".7"/><text x="{w/2-2}" y="53" font-family="lobster" font-size="35" text-anchor="middle" fill="{t}">{txt}</text></g>')
    patine('p',S+nom+'.png')
def bandeau(nom,txt,c):
    w=int(ImageFont.truetype('lobster.ttf',38).getlength(txt))+80
    rendre('p',600,72,f'<g filter="url(#encre2)"><path d="M10 10 H{w} L{w-22} 35 L{w} 60 H10Z" fill="{c}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><text x="34" y="48" font-family="lobster" font-size="36" fill="#fff3d2">{txt}</text></g>')
    patine('p',S+nom+'.png')
def lettres():
    """Chaque caractère en deux couches (relief, puis face) pour composer les titres dans Kodi."""
    C=100;f=ImageFont.truetype('chango.ttf',C*3);Hh=170;pad=20;met={}
    car=[chr(c) for c in list(range(33,127))+list(range(0xc0,0x100))+[0x152,0x153,0x178,0x2019,0x2026,0x2013,0xab,0xbb,0xa1,0xbf] if chr(c) not in '<>\\^`{|}~×÷']
    cm=set(__import__('fontTools.ttLib',fromlist=['TTFont']).TTFont('chango.ttf').getBestCmap())
    haut,bas=(0xff,0xf4,0xcf),(0xe3,0x90,0x30)
    for c in car:
        if ord(c) not in cm: print('absent',c);continue
        adv=f.getlength(c)/3;w=int(adv)+pad*2+6
        def couche(coul,st,dx=0,dy=0,im=None):
            im=im or Image.new('RGBA',(w*3,Hh*3));ImageDraw.Draw(im).text((pad*3+dx*3,128*3+dy*3),c,font=f,fill=coul,stroke_width=st*3,stroke_fill=coul,anchor='ls');return im
        r=None
        for k in range(9,-1,-1): r=couche(INK,8,k*.8,k,r)
        for k in range(5,-1,-1): r=couche('#a32a1d',5,k*.8,k,r)
        r.resize((w,Hh),Image.LANCZOS).save(S+f'lettres/{ord(c):04x}r.png')
        g=Image.new('RGBA',(1,Hh*3))
        for y in range(Hh*3):
            t=min(1,max(0,(y/3-45)/88));g.putpixel((0,y),tuple(int(a+(b-a)*t) for a,b in zip(haut,bas))+(255,))
        g=g.resize((w*3,Hh*3));g.putalpha(couche('white',0).getchannel('A'));g.resize((w,Hh),Image.LANCZOS).save(S+f'lettres/{ord(c):04x}f.png')
        met[f'{ord(c):04x}']=round(adv,1)
    json.dump({'hauteur':Hh,'marge':pad,'espace':round(f.getlength(' ')/3,1),'avances':met},open(A+'data/lettres.json','w'))
def cadre(w,h,m): return f'<rect x="{m}" y="{m}" width="{w-2*m}" height="{h-2*m}" rx="{m}" fill="none" stroke="{INK}" stroke-width="{m*.75}"/><rect x="{m*1.75}" y="{m*1.75}" width="{w-3.5*m}" height="{h-3.5*m}" rx="{m*.6}" fill="none" stroke="{CREAM}" stroke-width="{m*.28}"/>'
def carre(nom,decor,x,y,z,lignes,dest,w=512,h=512,ext=''):
    ims=f'<image href="d_{decor}.png" x="{-x*z}" y="{-y*z}" width="{1920*z}" height="{1080*z}"/>'
    f=ImageFont.truetype('chango.ttf',100)
    lignes=[(l,min(s,(w-84)/(f.getlength(l)/100+.2))) for l,s in lignes]
    n=len(lignes);t=''
    for i,(l,s) in enumerate(lignes): t+=titre(l,w/2,h/2+s*.36+(i-(n-1)/2)*s*1.18,s,8,w*1.4,int(s*.13))
    rendre('p',w,h,ims+ext+t+cadre(w,h,14))
    vieillir(Image.open('p.png'),vign=.45,graine=len(nom)).save(dest,quality=88)
if __name__=='__main__':
    for n in D: shutil.copy(n+'.jpg',M+f'decors/{n}.jpg')
    papier('papier-carte',1216,346);papier('papier-carte-focus',1216,346,GOLD,'#fff0c6')
    papier('papier-affiche',540,800,TEAL);papier('photo',300,216,'#f3e0b4');papier('photo-focus',300,216,RED,'#f0ae3c')
    rendre('p',1216,60,f'<g filter="url(#encre2)"><path d="M8 8 H1206 L1186 30 L1206 52 H8 L28 30Z" fill="{DTEAL}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>');patine('p',S+'ruban.png')
    rendre('p',540,60,f'<g filter="url(#encre2)"><rect x="8" y="8" width="522" height="42" rx="21" fill="{INK}"/></g>');patine('p',S+'plaque.png')
    for n,w,t in(('lire',270,'Lire'),('affiches',400,'Affiches en grand'),('fermer',270,'Fermer')):
        bouton(n,w,t,0);bouton(n+'-focus',w,t,1)
    for n,t,c in(('apparition','Première apparition',RED),('celebrite','Célébrité',TEAL),('film',"Clin d’œil",'#7d3f62'),('prix','Palmarès','#b9741f'),('musique','Musique','#3f6d3c'),('coulisses','Coulisses','#4b4a7c'),('resume','Résumé',DTEAL),('wiki','Note du wiki (en anglais)','#6b4a3a')): bandeau('bandeau-'+n,t,c)
    if 'lettres' in sys.argv: lettres()
    for n,d,x,y,z,l in(('tous','rideau',500,300,.62,[('TOUS',118)]),('annees','rayons',560,200,.6,[('ANNÉES',88)]),('dossiers','maison',850,60,.55,[('DOSSIERS',72)]),('anecdotes','iris',420,0,.474,[('LE SAVIEZ-',62),('VOUS ?',82)]),
      ('apparition','rideau',100,200,.6,[('PREMIÈRE',72),('FOIS',92)]),('celebrite','ville',900,0,.55,[('STARS',104)]),('film','ville',200,100,.52,[('CLINS',94),('D’ŒIL',94)]),('prix','rayons',100,200,.6,[('PRIX',122)]),('coulisses','rideau',900,250,.62,[('COULISSES',66)]),('musique','iris',420,0,.474,[('MUSIQUE',80)]),
      ('recherche','foret',500,60,.52,[('CHERCHER',70)]),('hasard','desert',350,60,.52,[('AU',94),('HASARD',84)]),('telecharger','campagne',900,60,.52,[('VISUELS',82)]),('relire','campagne',0,60,.52,[('RELIRE',90)]),('choisir','maison',100,60,.52,[('CHOISIR',82)])):
        carre(n,d,x,y,z,l,M+f'menus/{n}.jpg')
    carre('icone','rayons',533,100,.6,[('ÇA',190),('CARTOON',78)],M+'icone.png')
    carre('affiche','rideau',560,0,.8335,[('ÇA',190),('CARTOON',94)],M+'affiche-retro.jpg',600,900)
    shutil.copy('rideau.jpg',M+'fond.jpg')
    # écran titre, pour présenter l'habillage
    rendre('t',1920,1080,'<image href="d_rideau.png" width="1920" height="1080"/>'+titre('ÇA',960,430,300,0,900,34)+titre('CARTOON',960,760,250,40,1700,32)+ruban(960,900,900,96,'Affiches, images et anecdotes',54)+cadre(1920,1080,22))
    vieillir(Image.open('t.png')).save('titre.jpg',quality=90)
    fs=sorted(os.listdir(M+'menus'));p=Image.new('RGB',(5*300,900+0),INK)
    for i,f in enumerate(fs): p.paste(Image.open(M+'menus/'+f).resize((290,290)),(5+300*(i%5),5+300*(i//5)))
    p.save('menus.jpg')
