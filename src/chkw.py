# proofread: shows which words each sticker lands on and where it ends; flags missing words  (python3 chkw.py g12 g13)
import sys,ast,re,glob
T={}
for f in sorted(glob.glob('/root/g1/t[0-9]*.py')): g={};exec(open(f).read(),g);T.update(g['L'])
n_=lambda x:re.sub(r'[^a-z0-9]','',x.lower())
import runpy
src={}
for f in sorted(glob.glob('/root/g1/l_*.py')):
    t=open(f).read()
    for m in re.finditer(r"D\['(\w+)'\]=dict\(.*?gfx=\"\"\"(.*?)\"\"\"",t,re.S): src[m[1]]=m[2]
for v in sys.argv[1:]:
    print('==',v); 
    for call in re.findall(r"\b([KBT]|BAR|CFT)\((.*?)\)(?=;|\n|$|\s)",src[v]):
        try: c=ast.parse(f"f({call[1]})").body[0].value
        except Exception as e: print('PARSE',call); continue
        A=[ast.literal_eval(a) for a in c.args]; K={k.arg:ast.literal_eval(k.value) for k in c.keywords}
        i=A[0]; W=T[v][i-1][1].split(); N=[n_(x) for x in W]; N=[x for x in N]
        if call[0]=='T': w=A[2] if len(A)>2 else None; txt='LABEL '+str(A[1]); end=None; n=0
        elif call[0]=='BAR': w=A[2] if len(A)>2 else None; txt='BAR'; end=None; n=0; 
        elif call[0]=='CFT': w=A[1]; txt='CFT'; end=None; n=K.get('n',0)
        else: w=A[1]; txt=A[2]; end=A[3] if len(A)>3 else K.get('end'); n=K.get('n',0)
        if w is None or w=='quiz': continue
        ix=[j for j,x in enumerate(N) if x==n_(w)]
        if len(ix)<=n: print('!! MISSING',i,w,txt); continue
        j=ix[n]; e=None
        if end: 
            ee=[q for q,x in enumerate(N) if x==n_(end) and q>j]; e=ee[0] if ee else None
            if e is None: print('!! END MISSING',i,end,txt); continue
        d=(e-j) if e else len(W)-j
        fl=' <<SHORT' if d<3 and not re.search(r'[.!?,]',' '.join(W[j:j+max(1,d)])) else ''
        if len(ix)>1 and 'n' not in K and call[0] in 'KB': fl+=' <<REPEATS'
        if not fl: continue
        print(f"{i} {txt:24.24s} | {' '.join(W[max(0,j-3):j])} [{W[j]}] {' '.join(W[j+1:j+4])} -> {W[e] if e else 'END'} ({d}){fl}")
