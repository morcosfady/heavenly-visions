import re,sys
from cut import *
for n,_ in ST[:-1]:
    if n in('1.1S','1.2','1.3'): continue
    x=les(n); x=re.sub(r'Children of Light Curriculum.*?Page \d+','',x); x=re.sub(r'\n(?=[a-z])',' ',x)
    def g(a,b):
        m=re.search(a+r'(.*?)'+b,x,re.S|re.I); return re.sub(r'\s+',' ',m.group(1)).strip()[:420] if m else '??'
    print('##',n,'| GOAL',g(r'PURPOSE OF THE LESSON:','MORAL'),'| FOCUS',g(r'CHARACTER FOCUS:','MEMORY')[:60],'| VERSE',g(r'MEMORY VERSE:',r'\n\s*Lesson')[:330])
