# python3 pick.py v "s1a1=1 s2a1=2 s4b1=s4a1_1 ..." THUMBVARIANT
import sys,os
from PIL import Image,ImageFilter
v,L,th=sys.argv[1:4]; R=f'/root/{v}/raw/'
for a in L.split():
    k,x=a.split('='); src=f'{k}_{x}' if x.isdigit() else x
    Image.open(R+src+'.webp').convert('RGB').save(f'/root/{v}/pick/{k}.jpg',quality=96)
im=Image.open(R+f'T1_{th}.webp').convert('RGB'); im=im.resize((1290,720),Image.LANCZOS).crop((5,0,1285,720)).filter(ImageFilter.UnsharpMask(1.4,60,2))
lg=Image.open(f'/root/{v}/logo.png').convert('RGBA'); w=170; lg=lg.resize((w,int(lg.height*w/lg.width)),Image.LANCZOS); im.paste(lg,(1280-w-16,720-lg.height-14),lg); im.save(f'/root/{v}/th/Thumbnail_1.jpg',quality=95); print(v,'ok')
