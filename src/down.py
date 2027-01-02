# down.py file frac : move picture down by frac (top filled by stretching the top strip)
import cv2,sys
p=sys.argv[1]; f=float(sys.argv[2]); im=cv2.imread(p); h,w=im.shape[:2]; d=int(h*f); s=int(h*float(sys.argv[3]) if len(sys.argv)>3 else h*.04)
top=cv2.resize(im[:s],(w,s+d),interpolation=cv2.INTER_CUBIC); import numpy as np
cv2.imwrite(p,np.vstack([top,im[s:h-d]]),[1,96])
