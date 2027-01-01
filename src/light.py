# light.py v key x0,x1,y0,y1 : soft lighten brown skin in a box -> raw/<key>k.webp
import sys,cv2,numpy as np
from PIL import Image
v,key,b=sys.argv[1:4]; VM=float(sys.argv[4]) if len(sys.argv)>4 else 215
im=np.array(Image.open(f'/root/{v}/raw/{key}.webp').convert('RGB')); H,W=im.shape[:2]; x0,x1,y0,y1=[int(float(a)*q) for a,q in zip(b.split(','),(W,W,H,H))]
hsv=cv2.cvtColor(im,cv2.COLOR_RGB2HSV); r=hsv[y0:y1,x0:x1]; m=np.zeros((H,W),np.float32)
k=((r[...,0]>=5)&(r[...,0]<=20)&(r[...,1]>=70)&(r[...,1]<=175)&(r[...,2]>100)&(r[...,2]<VM)).astype(np.uint8)
k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); m[y0:y1,x0:x1]=k; m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]
o=hsv.astype(np.float32).copy(); o[...,1]=o[...,1]*0.66; o[...,2]=np.clip(o[...,2]*1.28+10,0,250); n=cv2.cvtColor(o.astype(np.uint8),cv2.COLOR_HSV2RGB)
out=(im*(1-m)+n*m).astype(np.uint8); Image.fromarray(out).save(f'/root/{v}/raw/{key}k.webp',quality=94); Image.fromarray(out[y0:y1,x0:x1]).resize((2*(x1-x0)//2,2*(y1-y0)//2)).save('/tmp/l.jpg')
