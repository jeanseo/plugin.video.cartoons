"""Grain, papier, trame et taches : l'aspect d'une vieille impression."""
import numpy as np
from PIL import Image,ImageFilter
def bruit(w,h,ech,g):
    a=g.integers(0,256,(max(2,h//ech),max(2,w//ech)),dtype=np.uint8)
    return np.asarray(Image.fromarray(a).resize((w,h),Image.BICUBIC),np.float32)/255-.5
def vieillir(im,force=1,vign=.5,trame=.05,graine=3,rayures=True,decalage=True):
    g=np.random.default_rng(graine);im=im.convert('RGB');w,h=im.size
    a=np.asarray(im,np.float32)
    # encrage décalé : rouge et bleu ne tombent pas exactement au même endroit
    if decalage: a=np.dstack([np.roll(a[...,0],(1,2),(0,1)),a[...,1],np.roll(a[...,2],(-1,-1),(0,1))])
    # aquarelle, fibres, grain
    a*=(1+force*(.16*bruit(w,h,170,g)+.12*bruit(w,h,48,g)+.07*bruit(w,h,7,g)))[...,None]
    a+=(g.normal(0,8*force,(h,w)).astype(np.float32))[...,None]
    y,x=np.mgrid[0:h,0:w].astype(np.float32)
    a*=(1-trame*(np.sin((x+y)*1.05)*np.sin((x-y)*1.05)))[...,None]
    r=np.hypot((x-w/2)/(w/2),(y-h/2)/(h/2)); v=np.clip((r-.55)/.9,0,1)**1.6*vign
    a=a*(1-v[...,None])+np.array([46,26,20],np.float32)*v[...,None]
    # noirs délavés, blancs jaunis
    a=np.clip(a,0,255)/255; a=np.array([.085,.055,.05])+a*(np.array([.985,.945,.83])-np.array([.085,.055,.05]))
    if rayures:
        for _ in range(int(w*h/60000*force)):
            X,Y=g.integers(0,w),g.integers(0,h);c=g.choice([.92,.12]);l=int(g.integers(1,3));L=int(g.integers(1,4))
            if g.random()<.06:l=1;L=int(g.integers(20,h//5))
            a[Y:Y+L,X:X+l]=a[Y:Y+L,X:X+l]*.5+c*.5
    return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
