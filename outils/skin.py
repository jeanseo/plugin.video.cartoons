D='plugin.video.cacartoon/resources/skins/Default/1080i/'
CREAM,INK,RED,GOLD='FFF7E8C8','FF26181C','FFC43226','FFECAA3C'
def img(x,y,w,h,tex='blanc.png',col=None,extra=''):
    c=f' colordiffuse="{col}"' if col else ''
    return f'<control type="image"><left>{x}</left><top>{y}</top><width>{w}</width><height>{h}</height><texture{c}>{tex}</texture>{extra}</control>\n'
def pic(x,y,w,h,src,asp='keep',extra=''):
    return f'<control type="image"><left>{x}</left><top>{y}</top><width>{w}</width><height>{h}</height><aspectratio>{asp}</aspectratio><fadetime>250</fadetime><texture background="true">{src}</texture>{extra}</control>\n'
def lab(x,y,w,h,t,font='font13',col=CREAM,al='left',extra=''):
    return f'<control type="label"><left>{x}</left><top>{y}</top><width>{w}</width><height>{h}</height><font>{font}</font><textcolor>{col}</textcolor><align>{al}</align><aligny>center</aligny><label>{t}</label>{extra}</control>\n'
def btn(i,x,w,t,l,r):
    return f'''<control type="button" id="{i}"><left>{x}</left><top>262</top><width>{w}</width><height>92</height><label></label><texturefocus>{t}-focus.png</texturefocus><texturenofocus>{t}.png</texturenofocus><onleft>{l}</onleft><onright>{r}</onright><onup>9200</onup><ondown>9100</ondown></control>
'''
W='Window.Property(%s)'
def carte(focus):
    return (img(0,0,1216,346,'papier-carte.png')+(img(0,0,1216,346,'papier-carte-focus.png',extra='<visible>Control.HasFocus(9100)</visible>') if focus else '')
      +img(24,24,600,72,'$INFO[ListItem.Art(thumb)]')
      +lab(960,36,200,44,'$INFO[ListItem.Label2]','font13','FF7A4A30','right')
      +f'<control type="textbox"><left>48</left><top>104</top><width>1110</width><height>208</height><font>font13</font><textcolor>{INK}</textcolor><label>$INFO[ListItem.Property(texte)]</label><autoscroll delay="6000" time="2500" repeat="6000">true</autoscroll></control>\n')
def vig(focus):
    s=img(0,0,300,216,'photo.png')+(img(0,0,300,216,'photo-focus.png',extra='<visible>Control.HasFocus(9200)</visible>') if focus else '')
    return s+pic(19,19,254,170,'$INFO[ListItem.Art(thumb)]','scale')
fiche=f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
<defaultcontrol always="true">9001</defaultcontrol>
<coordinates><left>0</left><top>0</top></coordinates>
<controls>
{img(0,0,1920,1080,col='FF180E12')}{pic(0,0,1920,1080,'$INFO['+W%'fond'+']','scale')}{img(0,0,1920,1080,col='30180E12')}
{img(54,60,540,800,'papier-affiche.png')}{pic(88,94,464,722,'$INFO['+W%'affiche'+']')}
{img(632,196,1216,60,'ruban.png')}{lab(676,198,1128,54,'$INFO['+W%'ligne'+']','font13','FFFFF0CC')}
{btn(9001,634,270,'lire',9003,9002)}{btn(9002,908,400,'affiches',9001,9004)}{btn(9004,1312,270,'voir',9002,9003)}{btn(9003,1588,256,'fermer',9004,9001)}
<control type="fixedlist" id="9100"><left>632</left><top>358</top><width>1216</width><height>346</height><onup>9001</onup><ondown>9200</ondown><onleft>9100</onleft><onright>9100</onright><orientation>horizontal</orientation><focusposition>0</focusposition><movement>0</movement><scrolltime>250</scrolltime>
<itemlayout width="1216" height="346">{carte(False)}</itemlayout>
<focusedlayout width="1216" height="346">{carte(True)}</focusedlayout>
</control>
<control type="list" id="9200"><left>632</left><top>728</top><width>1216</width><height>216</height><onup>9100</onup><ondown>9001</ondown><onleft>9200</onleft><onright>9200</onright><orientation>horizontal</orientation><scrolltime>200</scrolltime>
<itemlayout width="304" height="216">{vig(False)}</itemlayout>
<focusedlayout width="304" height="216">{vig(True)}</focusedlayout>
</control>
{img(632,962,540,60,'plaque.png',extra='<visible>[Control.HasFocus(9100) + Integer.IsGreater(Container(9100).NumItems,1)] | [Control.HasFocus(9200) + !String.IsEmpty(Container(9200).ListItem.Label)]</visible>')}
{lab(660,962,480,54,'Gauche et droite pour changer','font12',CREAM,'center','<visible>Control.HasFocus(9100) + Integer.IsGreater(Container(9100).NumItems,1)</visible>')}
{lab(660,962,480,54,'$INFO[Container(9200).ListItem.Label]','font12',CREAM,'center','<visible>Control.HasFocus(9200)</visible>')}
{img(54,868,540,166,'papier-mots.png',extra='<visible>!String.IsEmpty(Window.Property(mots))</visible>')}
<control type="textbox"><left>84</left><top>890</top><width>476</width><height>112</height><font>font12</font><textcolor>{INK}</textcolor><label>$INFO[Window.Property(mots)]</label><autoscroll delay="5000" time="2500" repeat="5000">true</autoscroll></control>
{img(1300,962,540,60,'plaque.png',extra='<visible>!String.IsEmpty(Window.Property(etat))</visible>')}{lab(1326,962,486,54,'$INFO['+W%'etat'+']','font12',GOLD,'center','<scroll>true</scroll>')}
</controls></window>
'''
vis=f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
<defaultcontrol always="true">9300</defaultcontrol>
<controls>
{img(0,0,1920,1080,col='FF0C0709')}{pic(0,0,1920,1080,'$INFO['+W%'fond'+']','scale')}{img(0,0,1920,1080,col='B0120A0D')}
<control type="fixedlist" id="9300"><left>0</left><top>0</top><width>1920</width><height>1000</height><onleft>9300</onleft><onright>9300</onright><orientation>horizontal</orientation><focusposition>0</focusposition><movement>0</movement><scrolltime>300</scrolltime>
<itemlayout width="1920" height="1000">{pic(60,40,1800,940,'$INFO[ListItem.Art(thumb)]')}</itemlayout>
<focusedlayout width="1920" height="1000">{pic(60,40,1800,940,'$INFO[ListItem.Art(thumb)]')}</focusedlayout>
</control>
{lab(60,1005,1400,50,'$INFO[Container(9300).ListItem.Label]')}{lab(1460,1005,400,50,'$INFO[Container(9300).ListItem.Label2]','font13',GOLD,'right')}
</controls></window>
'''
open(D+'cacartoon-fiche.xml','w').write(fiche);open(D+'cacartoon-visionneuse.xml','w').write(vis)
