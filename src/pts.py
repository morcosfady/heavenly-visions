# points for the stills sheet: every bubble + 2 stickers per scene
import re,sys,glob
v=sys.argv[1]; out=[]
for f in sorted(glob.glob('/root/g1/l_*.py')):
    s=open(f).read()
    if f"D['{v}']" not in s: continue
    b=s[s.index(f"D['{v}']"):]; b=b[b.index('gfx="""')+7:]; b=b[:b.index('"""')]
    R={}
    for m in re.finditer(r"\b(K|B|BAR)\((\d+),(?:'([^']*)'|(\d+),'([^']*)')([^;\n]*)",b):
        t,i,w,_,w2,rest=m.groups(); n=re.search(r'\bn=(\d)',rest); n=n.group(1) if n else ''
        R.setdefault(int(i),[]).append((t,(w or w2)+(':'+n if n else ':')))
    for i in sorted(R):
        L=R[i]; B=[x for x in L if x[0]=='B']; K=[x for x in L if x[0]=='K']; pick=B+([K[0],K[-1]] if len(K)>1 and not B else K[:1])
        for x in pick: out.append(f'{i}:{x[1]}:0.5' if not x[1].endswith(':') else f'{i}:{x[1][:-1]}::0.5')
print(' '.join(dict.fromkeys(out)+['12:Yes::1','13:::4'] if 0 else list(dict.fromkeys(out))+['12:Yes::1']))
