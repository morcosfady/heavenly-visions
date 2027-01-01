# fake voice timing so stills can be checked before the real voice exists (only if not VDONE)
import json,sys,os,numpy as np,soundfile as sf
for v in sys.argv[1:]:
    d=f'/root/{v}/'
    if os.path.exists(d+'VDONE') or len([x for x in os.listdir(d+'voice') if x.startswith('raw')]): print(v,'has voice'); continue
    W={}
    for s in json.load(open(d+'scenes.json')):
        t=0.25; L=[]
        for w in s['text'].split():
            n=0.14+0.045*len(w); L.append((w,round(t,3),round(t+n,3))); t+=n+0.03
            if w.rstrip('"')[-1] in '.!?': t+=0.38
            elif w[-1]==',': t+=0.2
        W[str(s['id'])]=L; sf.write(d+f"voice/s{s['id']:02d}.wav",np.zeros(int(24000*(t+0.1))),24000)
    json.dump(W,open(d+'build/words.json','w')); print(v,round(sum(x[-1][2] for x in W.values())))
