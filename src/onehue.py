# onehue.py folder pick out-of-polys: list of (poly in 900px coords, hue 0-179, sat mult, sat cap)
import cv2, numpy as np
def onehue(p,regs,W=900,blur=3,keep=None):
    im=cv2.imread(p); h,w=im.shape[:2]; k=w/W; out=im.astype(np.float32)
    for poly,hue,sat in regs:
        m=np.zeros((h,w),np.float32); cv2.fillPoly(m,[np.array([(int(x*k),int(y*k)) for x,y in poly])],1)
        for kp in keep or []: cv2.fillPoly(m,[np.array([(int(x*k),int(y*k)) for x,y in kp])],0)
        m=cv2.GaussianBlur(m,(0,0),blur)[...,None]
        L=cv2.cvtColor(out.astype('uint8'),cv2.COLOR_BGR2GRAY).astype(np.float32)
        hsv=np.dstack([np.full((h,w),hue,np.uint8),np.full((h,w),sat,np.uint8),np.full((h,w),255,np.uint8)])
        c=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR).astype(np.float32); g=(c*[.114,.587,.299]).sum(2,keepdims=True)
        t=np.clip(L[...,None]*c/g,0,255); out=out*(1-m)+t*m
    cv2.imwrite(p,out.astype('uint8'),[1,96])
