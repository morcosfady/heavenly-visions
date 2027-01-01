import json,os,shutil,sys
sys.path.insert(0,'/root/g1')
L=__import__(sys.argv[1]).L; SAY=[('Nayrouz','Nay-rooz'),('Abanoub','Abba-noob'),('Seraphim','Serra-fim'),('Cherubim','Cherra-bim'),('Bethlehem','Bethle-hem'),('Abraam','Abraham'),('Mokattam','Moh-kattam'),('Myron','My-ron'),('Mordecai','Morda-kye'),('Haman','Hay-man'),('Maximos','Maxi-mos'),('Domatius','Doe-may-shus'),('Nineveh','Ninna-vuh'),('Dathan','Day-than'),('Korah','Kor-ah'),('Tabitha','Tabby-tha'),('Pachomius','Pa-koh-me-us'),('Korban','Kor-baan'),('korban','kor-baan'),('Demetrius','De-mee-tree-us'),('Darius','Da-rye-us'),('Abishai','Abby-shy'),('Demiana','Demi-ana'),('Youstina','You-steena'),('Augustine','Awgus-teen'),('Foufou','Foo-foo'),('Philistine','Fillis-teen'),('Girgis','Gur-giss'),('Zacchaeus','Zak-kee-us'),('Youssef','You-seff'),('Verena','Veh-ree-na'),('Cana','Cay-na')]
for k,v in L.items():
    d=f'/root/{k}'; os.makedirs(d,exist_ok=True)
    for x in ('fonts','logo.png','slow.py','words.py','voice.py','qc.py','sfx.py','mix.py'):
        s=f'/root/v43/{x}'; t=f'{d}/{x}'
        if os.path.exists(t): continue
        shutil.copytree(s,t) if os.path.isdir(s) else shutil.copy(s,t)
    for x in ('voice','build','mus','pick','th','raw','chk'): os.makedirs(f'{d}/{x}',exist_ok=True)
    shutil.copy('/root/v43/voice/ref.wav',d+'/voice/ref.wav'); S=[]
    for i,(e,t) in enumerate(v,1):
        o=dict(id=i,ex=e,text=t); y=t
        for a,b in SAY: y=y.replace(a,b)
        if y!=t: o['say']=y
        S.append(o)
    json.dump(S,open(d+'/scenes.json','w'),indent=0); print(k,len(S),sum(len(x['text'].split()) for x in S))
