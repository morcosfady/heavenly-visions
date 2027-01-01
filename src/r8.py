import json
U='/home/claude/ut/'
P={}
for f in ('gk1','gk2','gk3','gk4','gk5'):
    for x in json.load(open(U+f+'.json')): P[x['k']]=x
Y=[]
def R(k,a=None,b=None,sheet=None):
    x=dict(P[k]); 
    if a: assert a in x['p'],(k,a); x['p']=x['p'].replace(a,b)
    if sheet is not None: x['s']=sheet
    Y.append(x)
import sys
for k in sys.argv[1:]: print(k,P[k]['s'],P[k]['p'][:420],'\n')
DAY=("warm lantern light and deep blue night sky, tender cinematic light","bright warm afternoon sunlight and a light blue sky")
R('g45|s5a1',*DAY); R('g45|s11a1',*DAY)
R('g45|s6a1')
R('g42|s10a1'); Y[-1]['p']=Y[-1]['p'].replace("sun-baked orange desert, turquoise river, ","").replace('In a bedroom at evening','In a cozy modern bedroom indoors at evening with a window with stars')
R('g35|s4a1'); Y[-1]['p']=Y[-1]['p'].replace("turquoise water made of shiny fabric, ","").replace("In the desert at night:","In a dry sandy desert at night without any water:")
for k in ('g14|s11a1','g14|s14a1'):
    R(k); p=Y[-1]['p'].replace('SANDRA (a girl of six, light olive skin, curly dark-brown hair to her shoulders, purple pajamas with white dots)','a girl of six with very fair light skin and long straight brown hair, purple pajamas with white dots').replace('a blanket over','a plain light-blue blanket over'); Y[-1]['p']=p; Y[-1]['s']='-'
R('g39|T1'); Y[-1]['p']=Y[-1]['p'].replace('SCENE: a funny bright miniature toy-town movie poster for children.','SCENE: an epic funny Pixar/DreamWorks 3D animated movie poster for children, 3D cartoon characters, not a photo.').replace('a boy of six','a cute 3D cartoon boy of six with big cartoon eyes')
R('g62|s7a1'); Y[-1]['p']=Y[-1]['p'].replace('In the crowd on the square: people from many countries with light olive and fair skin in different colorful clothes','On an old stone square in ancient Jerusalem: a crowd of men and women with fair skin in different colorful ancient robes')
for y in Y: y['p']=y['p'].replace('for very young children','for children')
A=Y+json.load(open(U+'gk6.json'))+json.load(open(U+'gk7.json')); json.dump(A,open(U+'gk8.json','w')); print(len(A))
