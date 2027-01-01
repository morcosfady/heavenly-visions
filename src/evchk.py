# check every sound name before a render
import json,sys,os,inspect
for v in sys.argv[1:]:
    os.chdir('/root/'+v); sys.path.insert(0,'/root/'+v); sys.modules.pop('sfx',None); import sfx as X
    b=[k for k in {k for k,t in json.load(open('build/events.json'))} if k not in('whoosh','chime','confetti') and (not hasattr(X,k) or any(p.default is p.empty for p in inspect.signature(getattr(X,k)).parameters.values()))]; print(v,'bad sounds:',b); sys.path.pop(0)
