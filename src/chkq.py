import re,glob,runpy,sys
T={}
for f in sorted(glob.glob('/root/g1/t[0-9]*.py')): g={};exec(open(f).read(),g);T.update(g['L'])
n_=lambda x:re.sub(r'[^a-z0-9]','',x.lower())
for f in sorted(glob.glob('/root/g1/l_[0-9].py')):
    g={}; exec(open(f).read().replace('run(D)',''),g)
    for v,d in g['D'].items():
        N=[n_(x) for x in T[v][11][1].split()]; P=[]; y=N.index('yes')
        for o in d['opts']:
            w=n_(o[2]); P.append(N.index(w) if w in N else -1)
        q=N.index(n_(d['qw'])) if n_(d['qw']) in N else -1
        if not(q<P[0]<P[1]<P[2]<y) or q<0: print('QUIZ',v,d['qw'],[o[2] for o in d['opts']],q,P,y,T[v][11][1])
        V=[n_(x) for x in T[v][12][1].split()]
        if n_(d['vrw']) not in V: print('VREF',v,d['vrw'])
        vw=[n_(x) for x in d['verse'].split()]
        k=[i for i in range(len(V)-3) if V[i:i+3]==vw[:3]]
        if not k: print('VERSE start',v,d['verse'][:40],'|',T[v][12][1])
        for w in d['hot']:
            if n_(w) not in vw: print('HOT',v,w)
