"""Vignettes des thèmes et boutons ajoutés en 0.3.0. À lancer après decors.py."""
import sys
sys.argv = ['x']
from habillage import *
rendre('p',540,166,f'<g filter="url(#encre2)"><rect x="14" y="16" width="518" height="144" rx="10" fill="{INK}" opacity=".55"/><rect x="8" y="8" width="516" height="142" rx="10" fill="#f3e0b4" stroke="{INK}" stroke-width="6"/><rect x="20" y="20" width="492" height="118" rx="4" fill="none" stroke="{GOLD}" stroke-width="3"/></g>');patine('p',S+'papier-mots.png')
for n,w,t in(('fermer',256,'Fermer'),('voir',270,'Voir aussi')):
    bouton(n,w,t,0);bouton(n+'-focus',w,t,1)
os.makedirs(M+'themes',exist_ok=True)
G=[('personnages','maison',500,60,.6,['PERSON-','NAGES']),('themes','campagne',300,60,.52,['THÈMES'])]
for n,d,x,y,z,l in G: carre(n,d,x,y,z,[(t,110) for t in l],M+f'menus/{n}.jpg')
TH=dict(musique=('iris',420,['MUSIQUE']),noel=('foret',500,['NOËL']),cinema=('rideau',500,['CINÉMA']),celebrites=('ville',900,['STARS']),western=('desert',350,['WESTERN']),guerre=('rayons',500,['GUERRE']),sport=('campagne',900,['SPORT']),espace=('ville',850,['ESPACE']),epouvante=('foret',100,['BROUUU !']),contes=('campagne',0,['IL ÉTAIT','UNE FOIS']),prehistoire=('desert',900,['PRÉ-','HISTOIRE']),moyen_age=('rideau',100,['CHEVA-','LIERS']),chasse=('foret',900,['CHASSE']),cirque=('rayons',560,['CIRQUE']),mer=('iris',100,['MER ET','PIRATES']),hiver=('ville',300,['BRRRR !']),nourriture=('maison',850,['À TABLE !']),magie=('iris',420,['MAGIE']),police=('ville',100,['HAUT LES','MAINS !']),reve=('ville',950,['RÊVES']),livres=('maison',850,['LIVRES']),bebe=('maison',100,['BÉBÉS']),amour=('rideau',800,['AMOUR']),histoire=('rayons',200,['HISTOIRE']),voyage=('desert',0,['VOYAGES']),technologie=('iris',800,['INVEN-','TIONS']),ferme=('campagne',900,['LA FERME']))
for n,(d,x,l) in TH.items():
    x=min(x,1920-int(512/.52)-5); carre(n,d,x,30,.52,[(t,110) for t in l],M+f'themes/{n}.jpg')
    i=Image.open(M+f'themes/{n}.jpg');i.resize((400,400),Image.LANCZOS).save(M+f'themes/{n}.jpg',quality=85)
fs=sorted(os.listdir(M+'themes'));p=Image.new('RGB',(7*200,1000),INK)
for i,f in enumerate(['../menus/personnages.jpg','../menus/themes.jpg']+fs): p.paste(Image.open(M+'themes/'+f).resize((195,195)),(200*(i%7),200*(i//7)))
p.save('themes.jpg')
