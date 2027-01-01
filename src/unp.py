import struct,json,sys,os,glob
from PIL import Image,ImageDraw,ImageFont
for v in sys.argv[1:]:
    os.makedirs(f'/root/{v}/raw',exist_ok=True); os.makedirs(f'/root/{v}/chk',exist_ok=True)
    for fn in sorted(glob.glob(f'/mnt/user-data/uploads/**/Grade 1/_source/packs/{v}_*.bin',recursive=True),key=os.path.getmtime):
        b=open(fn,'rb').read(); n=struct.unpack('<I',b[:4])[0]; I=json.loads(b[4:4+n]); o=4+n
        for k,s in I: open(f'/root/{v}/raw/{k[len(v)+1:]}.webp','wb').write(b[o:o+s]); o+=s
    F=sorted(glob.glob(f'/root/{v}/raw/*.webp'),key=lambda p:(os.path.basename(p)[0]=='T',int(''.join(c for c in os.path.basename(p).split('a')[0] if c.isdigit()) or 0),p))
    c=6; W=430; H=250; r=-(-len(F)//c); im=Image.new('RGB',(c*W,r*H),'black'); d=ImageDraw.Draw(im); f=ImageFont.truetype('/root/k4/f/grandstander.ttf',26)
    for i,p in enumerate(F): a=Image.open(p).convert('RGB').resize((W-4,H-8)); im.paste(a,(i%c*W,i//c*H)); d.text((i%c*W+6,i//c*H+4),os.path.basename(p)[:-5],font=f,fill='yellow',stroke_width=3,stroke_fill='black')
    im.save(f'/root/{v}/chk/cs.jpg',quality=84); print(v,len(F))
