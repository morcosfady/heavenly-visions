import cv2,numpy as np
def rd(p): 
    from PIL import Image; return cv2.cvtColor(np.array(Image.open(p).convert('RGB')),cv2.COLOR_RGB2BGR)
def box(H,W,b): 
    m=np.zeros((H,W),np.uint8); m[int(b[2]*H):int(b[3]*H),int(b[0]*W):int(b[1]*W)]=1; return m
def app(im,m,n,s=1.5): a=cv2.GaussianBlur((m>0).astype(np.float32),(0,0),s)[...,None]; return (im*(1-a)+n*a).clip(0,255).astype(np.uint8)
def skin(im,boxes,sat=.62,gain=1.35,lift=12,h=(3,20),s=(70,215),v=(45,240),k=7):
    H,W=im.shape[:2]; q=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); M=np.zeros((H,W),np.uint8)
    for b in boxes: M|=box(H,W,b)
    m=((q[...,0]>=h[0])&(q[...,0]<=h[1])&(q[...,1]>=s[0])&(q[...,1]<=s[1])&(q[...,2]>=v[0])&(q[...,2]<=v[1])).astype(np.uint8)&M
    K=np.ones((k,k),np.uint8); m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,K),cv2.MORPH_CLOSE,K)
    o=q.astype(np.float32); o[...,1]*=sat; o[...,2]=255*np.power(np.clip(o[...,2]*1.0/255,0,1),1/gain)+lift*0; n=cv2.cvtColor(o.clip(0,252).astype(np.uint8),cv2.COLOR_HSV2BGR); return app(im,m,n.astype(np.float32),2.2)
