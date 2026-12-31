# vyrovnanie bielej a jasu fliaš
from PIL import Image
import numpy as np
for n in ['kalk','bad','kjol','fett']:
    a=np.array(Image.open(f'flaska_{n}.png').convert('RGBA')).astype(float)
    ref=a[1360:1400,150:350]; w=np.median(ref[ref[...,3]>200][:,:3],axis=0)
    c=a[...,:3]*(w.mean()/w)
    L=np.percentile(c[a[...,3]>200],97); c=np.clip(c/L,0,None); c=255*np.where(c<.8,c**.62,0)+255*np.where(c>=.8,np.minimum(.8**.62+(c-.8)*.5,1),0)
    a[...,:3]=c
    im=Image.fromarray(a.astype('uint8')); im=im.crop(im.getchannel('A').point(lambda v:255*(v>40)).getbbox()); im.save(f'f_{n}.png'); print(n,im.size,w)
