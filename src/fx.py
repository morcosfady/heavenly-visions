import sys,re
# fx.py file lesson  (stdin: lines "old => new")
f,v=sys.argv[1:3]; s=open(f).read(); i=s.index(f"D['{v}']="); j=s.find("\nD['",i+5); j=len(s) if j<0 else j; b=s[i:j]
for l in sys.stdin.read().splitlines():
    if '=>' not in l: continue
    x,y=[q.strip() for q in l.split('=>',1)]
    if x not in b: print('MISSING',v,x); continue
    b=b.replace(x,y)
open(f,'w').write(s[:i]+b+s[j:])
