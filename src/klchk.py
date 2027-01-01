import sys,os,re
v=sys.argv[1]; os.chdir('/root/'+v); sys.path.insert(0,'.')
src=open('render.py').read(); 
i=src.rfind("\nif __name__"); i2=src.find("def main("); 
sys.argv=['render.py']; import importlib.util
sp=importlib.util.spec_from_file_location('render_x','render.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
m.scene_items(); L=sorted(m.KL_)
for a in L:
    if a[1]-a[0]<0.75: print('SHORT',a[2],a[3],round(a[1]-a[0],2))
for a,b in zip(L,L[1:]):
    if a[1]>b[0]+0.25 and a[4]==b[4]: print('OVERLAP',a[2],a[3],'|',b[3],round(a[1]-b[0],2))
