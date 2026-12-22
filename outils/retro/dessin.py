import math,subprocess,sys,os
INK='#231518';CREAM='#f6e6bd';RED='#c23a26';GOLD='#e9a53a';TEAL='#2f7f7c';DTEAL='#1b4f52'
CSS="".join(f"@font-face{{font-family:{n};src:url({n}.ttf)}}" for n in('chango','lobster'))
DEFS=f'''<defs>
<filter id="encre" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter>
<filter id="encre2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4"/></filter>
<radialGradient id="peau" cx=".4" cy=".32" r=".8"><stop offset="0" stop-color="#fff6da"/><stop offset=".65" stop-color="{CREAM}"/><stop offset="1" stop-color="#d9b77c"/></radialGradient>
<radialGradient id="jante" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#8d6c5c"/><stop offset=".6" stop-color="#5a3f3a"/><stop offset="1" stop-color="#38242a"/></radialGradient>
<radialGradient id="gilet" cx=".35" cy=".25" r=".95"><stop offset="0" stop-color="#5fb0a6"/><stop offset=".6" stop-color="{TEAL}"/><stop offset="1" stop-color="{DTEAL}"/></radialGradient>
<radialGradient id="soulier" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="#e9744f"/><stop offset=".6" stop-color="{RED}"/><stop offset="1" stop-color="#7d1f1a"/></radialGradient>
<linearGradient id="lettre" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff4cf"/><stop offset=".55" stop-color="#f4c75f"/><stop offset="1" stop-color="#df8a2c"/></linearGradient>
<filter id="aqua" x="-3%" y="-3%" width="106%" height="106%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".013" numOctaves="3" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="17" xChannelSelector="R" yChannelSelector="G" result="s"/><feTurbulence type="fractalNoise" baseFrequency=".006 .011" numOctaves="5" seed="21"/><feColorMatrix values="0 .75 0 0 .60 0 .78 0 0 .575 0 .72 0 0 .60 0 0 0 0 1" result="p"/><feBlend in="s" in2="p" mode="multiply" result="m"/><feComposite in="m" in2="s" operator="in" result="c"/><feGaussianBlur in="s" stdDeviation="9"/><feColorMatrix values="0 0 0 0 .16 0 0 0 0 .08 0 0 0 0 .1 0 0 0 -.85 .85"/><feComposite in2="s" operator="in" result="b"/><feMerge><feMergeNode in="c"/><feMergeNode in="b"/></feMerge></filter>
</defs>'''

def rayons(cx,cy,R,a,b,n=22):
    s=f'<rect x="-3000" y="-3000" width="8000" height="8000" fill="{a}"/>'
    for k in range(n):
        t=2*math.pi*k/n;u=t+math.pi/n
        s+=f'<path d="M{cx} {cy} L{cx+R*math.cos(t)} {cy+R*math.sin(t)} L{cx+R*math.cos(u)} {cy+R*math.sin(u)}Z" fill="{b}"/>'
    return s
_n=0
def titre(txt,cx,cy,size,arc=0,larg=1200,prof=16,font='chango',sp=0):
    """Lettrage en relief, posé sur un arc."""
    global _n;_n+=1
    p=f'M{cx-larg/2} {cy} Q{cx} {cy-arc*2} {cx+larg/2} {cy}'
    t=lambda dx,dy,st:f'<text transform="translate({dx},{dy})" font-family="{font}" font-size="{size}" letter-spacing="{sp}" text-anchor="middle" style="{st}"><textPath href="#arc{_n}" startOffset="50%">{txt}</textPath></text>'
    o=f'<path id="arc{_n}" d="{p}" fill="none"/>'
    lw=size*.13
    for k in range(prof,0,-1): o+=t(k*.8,k,f'fill:{INK};stroke:{INK};stroke-width:{lw};stroke-linejoin:round')
    for k in range(max(prof-5,1),0,-1): o+=t(k*.8,k,f'fill:#8c2219;stroke:#8c2219;stroke-width:{lw*.62};stroke-linejoin:round')
    o+=t(0,0,f'fill:{INK};stroke:{INK};stroke-width:{lw};stroke-linejoin:round')+t(0,0,f'fill:{RED};stroke:{RED};stroke-width:{lw*.6};stroke-linejoin:round')
    o+=t(0,0,'fill:url(#lettre)')
    return f'<g filter="url(#encre)">{o}</g>'
def ruban(cx,cy,w,h,txt,size,font='lobster',col=TEAL):
    a=cx-w/2;b=cx+w/2
    return f'''<g filter="url(#encre)"><path d="M{a-50} {cy+h*.75} L{a-20} {cy+h*.25} L{a-50} {cy-h*.25} L{a+60} {cy-h*.25} L{a+60} {cy+h*.75}Z M{b+50} {cy+h*.75} L{b+20} {cy+h*.25} L{b+50} {cy-h*.25} L{b-60} {cy-h*.25} L{b-60} {cy+h*.75}Z" fill="{DTEAL}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
<rect x="{a}" y="{cy-h/2}" width="{w}" height="{h}" rx="6" fill="{col}" stroke="{INK}" stroke-width="7"/><path d="M{a+14} {cy-h/2+12} H{b-14} M{a+14} {cy+h/2-12} H{b-14}" stroke="{CREAM}" stroke-width="2.5" opacity=".7"/>
<text x="{cx}" y="{cy+size*.34}" font-family="{font}" font-size="{size}" text-anchor="middle" fill="{CREAM}">{txt}</text></g>'''
def rendre(nom,w,h,corps,fond=None,vb=None):
    vb=vb or f'0 0 {w} {h}'
    open(nom+'.html','w').write(f'<meta charset=utf8><style>{CSS}*{{margin:0}}body{{background:{fond or "transparent"}}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">{DEFS}{corps}</svg>')
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--default-background-color=00000000','--virtual-time-budget=3000',f'--window-size={w},{h}',f'--screenshot={nom}.png',f'file://{os.path.abspath(nom)}.html'],capture_output=True,timeout=50)
