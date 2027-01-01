# auto-extend too-short stickers to the start of the next sentence (python3 fixs.py l_2.py)
import re,sys,ast,glob
T={}
for f in sorted(glob.glob('/root/g1/t[0-9]*.py')): g={};exec(open(f).read(),g);T.update(g['L'])
n_=lambda x:re.sub(r'[^a-z0-9]','',x.lower()); fn=sys.argv[1]; s=open(fn).read(); cnt=0
for m in re.finditer(r"D\['(\w+)'\]=dict\(.*?gfx=\"\"\"(.*?)\"\"\"",s,re.S):
    v=m[1]; G=m[2]; new=G
    for c0 in re.findall(r"\b[KB]\(.*?\)(?=;|\n|$|\s)",G):
        try: c=ast.parse(c0).body[0].value
        except Exception: continue
        A=[ast.literal_eval(a) for a in c.args]; K={k.arg:ast.literal_eval(k.value) for k in c.keywords}
        if len(A)<4: continue
        i,w,t,end=A[:4]; n=K.get('n',0); W=T[v][i-1][1].split(); N=[n_(x) for x in W]; ix=[j for j,x in enumerate(N) if x==n_(w)]
        if len(ix)<=n: print('MISSING',v,c0); continue
        j=ix[n]; ee=[q for q in range(j+1,len(W)) if N[q]==n_(end)]
        if not ee: print('END?',v,c0); continue
        e=ee[0]
        if e-j<3 and not re.search(r'[.!?,]',' '.join(W[j:e])):
            q=e
            while q<len(W) and not re.search(r'[.!?,]["”]?$',W[q-1]): q+=1
            if q>=len(W): r=c0.replace(f",'{end}'","",1) if f",'{end}'" in c0 else c0
            else: r=c0.replace(f"'{end}'",f"'{re.sub(chr(39),'',re.sub(r'[^A-Za-z0-9]','',W[q]))}'",1)
            new=new.replace(c0,r,1); cnt+=1
    s=s.replace(G,new)
open(fn,'w').write(s); print('fixed',cnt)
