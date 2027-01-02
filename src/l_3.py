import sys; sys.path.insert(0,'/root/g1'); from kit2 import *
D={}
D['g31']=dict(name='G1 3.1S Jonah Try Again',font='slackey',fs=0.84,paper='comic',lbl=(255,250,232),ink=(10,70,80),deep=(6,60,72),edge=(255,214,90),tcol='teal',grad=((255,255,255),(255,246,190),(255,204,60)),tc=[(10,120,130),(255,120,90),(255,226,120)],tr4=['drip','zoom','bubbles','flip'],trs={8:'sunray',6:'cloud',11:'dots'},seed=3101,
 shots=R11,ititle=('Jonah, Try Again!','The Fast of Nineveh'),otitle=('Thank You for Second Chances','God forgives'),ibg='s4a1',obg='s8a1',
 labels={'sp':('Splash!','🐋','teal'),'jo':('Jonah','🏃','blue'),'se':('A second chance','✌️','orange'),'ni':('Nineveh','🏙️','purple'),'fo':('Forty days!','📣','red'),'so':('We are sorry!','🙏','brown'),'ki':('Even the king!','👑','purple'),'sa':('Saved!','🎉','orange'),'fa':('The Fast of Nineveh','🐋','teal',54),'cu':('Why do we fast?','🥤','blue'),'yo':('A little fast','🍬','pink')},
 bubs={'b1':('We are so sorry!','brown',54,'l'),'b2':('God, please forgive us!','purple',50,'l')},
 q=('What did the people of Nineveh do?','🐋',64),qw='What',opts=[('They laughed','😂','laughed'),('They went to sleep','😴','sleep'),('They fasted and prayed','🙏','fasted')],ok='Fasted and prayed!',
 verse='So the people of Nineveh believed God, and proclaimed a fast.',vref='Jonah 3:5',vrw='Jonah',vsky=((6,60,72),(30,150,150),(255,206,140)),vemo=('🐋','🙏','🌊','👑'),hot=['believed','god','fast'],cap=CAPS['teal'],
 gfx="""
    T(1,'sp'); K(1,'Splash','SPLASH!','A',size=210,s='splash'); K(1,'wet','WET!','He',size=170,s='waterdrop'); K(1,'stinky','STINKY!','And',size=170,s='boing'); K(1,'listen','I WILL LISTEN!',size=116,s='ding')
    T(2,'jo'); K(2,'ran','HE RAN AWAY!','and',size=130,s='run'); K(2,'three','3 DAYS...','Yuck',size=150,s='tick'); K(2,'Yuck','YUCK!',size=200,s='boing')
    T(3,'se'); K(3,'again','AGAIN!','Jonah',size=160,s='bell'); K(3,'second','A SECOND CHANCE!','And',size=104,s='fanfare'); K(3,'yes','YES!',size=200,s='ding')
    T(4,'ni'); K(4,'huge','HUGE!','You',size=190,s='thud'); K(4,'three','3 DAYS TO WALK IT!','But',size=98,s='steps'); K(4,'forgot','THEY FORGOT GOD',size=106,s='sadnote')
    T(5,'fo'); K(5,'Forty','40 DAYS!','Only',size=170,s='bell'); K(5,'fall','CRASH!','Uhoh',size=180,s='crash'); K(5,'Uhoh','UH-OH!','Will',size=170,s='mystery')
    T(6,'so'); K(6,'believed','THEY BELIEVED GOD!','We',size=84,s='voicebell',dy=44); B(6,'We','b1','they',cx=0.50,cy=0.10,s='chime'); K(6,'fast','FAST...','and',size=100,s='bell',dy=44); K(6,'pray','AND PRAY!',size=100,s='voicebell',dy=44)
    T(7,'ki'); K(7,'throne','NO THRONE','He',size=136,s='thud'); K(7,'robe','NO ROYAL ROBE','and',size=110,s='shawl'); B(7,'God','b2',cx=0.24,cy=0.22,s='harp')
    T(8,'sa'); K(8,'hearts','GOD SAW THEIR HEARTS','He',size=86,s='harp'); K(8,'forgave','FORGIVEN!','all',size=150,s='voicebell'); K(8,'saved','SAVED!',size=190,s='fanfare'); CFT(8,'saved',cy=0.85)
    T(9,'fa'); K(9,'special','A SPECIAL FAST','every',size=112,s='churchbell'); K(9,'three','ONLY 3 DAYS!','Just',size=124,s='tick'); K(9,'Jonah','LIKE JONAH!',size=130,s='splash')
    T(10,'cu'); K(10,'stones','FULL OF STONES','there',size=96,s='thud',dy=44); K(10,'no','NO ROOM!','When',size=110,s='knock',dy=44); K(10,'room','ROOM FOR GOD!',n=1,size=100,s='waterdrop',dy=44)
    T(11,'yo'); K(11,'candy','NO CANDY?','Or',size=140,s='crunch'); K(11,'games','NO GAMES?','And',size=140,s='pop'); K(11,'pray','PRAY','and',size=170,s='bell'); K(11,'kind','AND BE KIND!',size=130,s='chime')""")
D['g32']=dict(name='G1 3.2 Who Does What',font='rammetto',fs=0.82,paper='ribbon',ink=WH,deep=(90,14,30),edge=(255,214,120),tcol='red',grad=((255,255,255),(255,236,180),(240,190,80)),tc=[(140,24,44),(240,190,90),(255,246,226)],tr4=['curt','wings','star','leafs'],trs={3:'flip',8:'sunray',10:'heart'},seed=3202,
 shots=R11,ititle=('Who Does What?!','The people who serve the church'),otitle=('God Needs Every One of Us','You have a job, too'),ibg='s6a1',obg='s10a1',
 labels={'sh':('Everybody has a job','⛵','blue',50),'ch':('The chanters','🎶','orange'),'re':('The readers','📖','green'),'de':('The deacon','🕯️','red'),'an':('Like the angels','👼','blue'),'ab':('Abouna','❤️','red'),'vi':('He visits you','🏠','green'),'bi':('The bishop','🐑','purple'),'ho':('How?','🕊️','orange'),'yo':('And you!','🫵','blue'),'pr':('Say hello!','👋','orange')},
 bubs={'b1':('Hello!','red',70,'l')},
 bar=['🔔','📖','🕯️','✝️','🐑'],barc='red',
 q=('Who takes care of many churches?','⛪',66),qw='Who',opts=[('The chanter','🎶','chanter'),('The reader','📖','reader'),('The bishop','🐑','bishop')],ok='The bishop!',
 verse='Likewise, deacons must be reverent.',vref='1 Timothy 3:8',vrw='First',vsky=((90,14,30),(180,80,60),(255,220,150)),vemo=('⛪','🕯️','📖','❤️'),hot=['deacons','reverent'],cap=CAPS['wine'],
 gfx="""
    T(1,'sh'); K(1,'captain','THE CAPTAIN','One',size=124,s='bell'); K(1,'sails','THE SAILS','And',size=136,s='sail'); K(1,'ropes','THE ROPES','Everybody',size=136,s='creak'); K(1,'church','OUR CHURCH, TOO!',size=104,s='churchbell')
    T(2,'ch'); BAR(2,1,'chanters'); K(2,'boys','BOYS IN WHITE','near',size=116,s='chime'); K(2,'happy','LA LA LA!','They',size=150,s='harp'); K(2,'chanters','THE CHANTERS!',size=116,s='ding')
    T(3,'re'); BAR(3,2,'readers'); K(3,'book','THE BIG BOOK','and',size=124,s='pageturn'); K(3,'word','THE WORD OF GOD','to',size=104,s='voicebell'); K(3,'practice','PRACTICE!',size=140,s='tick')
    T(4,'de'); BAR(4,3,'deacon'); K(4,'altar','AT THE ALTAR','The',size=124,s='bell'); K(4,'poor','FOOD FOR THE POOR','And',size=96,s='pop'); K(4,'Saint','SAINT STEPHEN!',size=116,s='fanfare')
    T(5,'an'); K(5,'White','WHITE!','And',size=170,s='shimmer'); K(5,'ribbon','A RED RIBBON','like',size=120,s='shawl'); K(5,'wings','LIKE WINGS!','They',size=130,s='wings'); K(5,'angels','LIKE THE ANGELS!',n=1,size=104,s='harp')
    T(6,'ab'); BAR(6,4,'priest'); K(6,'Abouna','ABOUNA','That',size=170,s='bell'); K(6,'our','OUR FATHER!','He',size=130,s='harp'); K(6,'prays','HE PRAYS FOR US','he',size=104,s='voicebell'); K(6,'baptizes','HE BAPTIZES BABIES','and',size=90,s='waterdrop'); K(6,'Communion','COMMUNION',size=130,s='churchbell')
    T(7,'vi'); K(7,'sick','SICK?','he',size=170,s='sadnote'); K(7,'sad','SAD?','he',size=170,s='sadnote'); K(7,'noisy','EVEN THE NOISY ONES!',size=86,s='boing')
    T(8,'bi'); BAR(8,5,'bishop'); K(8,'many','MANY, MANY CHURCHES!','like',size=86,s='churchbell'); K(8,'shepherd','LIKE A SHEPHERD','He',size=104,s='baa'); K(8,'life','HIS WHOLE LIFE',size=116,s='voicebell')
    T(9,'ho'); K(9,'cant',"HE CAN'T JUST SAY IT",'The',size=88,s='pop'); K(9,'hand','HIS HAND...','and',size=130,s='harp'); K(9,'Holy','THE HOLY SPIRIT COMES!',size=82,s='shimmer')
    T(10,'yo'); K(10,'you','YOU, TOO!','You',size=160,s='fanfare'); K(10,'sing','SING','You',size=170,s='chime'); K(10,'help','HELP','You',size=170,s='pop'); K(10,'welcome','WELCOME A FRIEND!','God',size=100,s='ding'); K(10,'every','EVERY ONE OF US!',size=104,s='voicebell')
    T(11,'pr'); B(11,'hello','b1','Listen',cx=0.66,cy=0.12,s='pop'); K(11,'Listen','LISTEN','and',size=160,s='bell'); K(11,'pray','PRAY FOR HIM','He',size=124,s='harp'); K(11,'day','EVERY DAY!',size=150,s='voicebell')""")
D['g33']=dict(name="G1 3.3 Shh Don't Wake Him",font='sniglet',fs=0.96,paper='stone',lbl=(226,234,255),ink=(26,34,90),deep=(16,20,66),edge=(210,226,255),tcol='navy',grad=((255,255,255),(226,236,255),(160,190,255)),tc=[(24,32,96),(255,206,90),(180,200,246)],tr4=['cloud','star','curt','swirl'],trs={2:'sunray',9:'zoom',11:'heart'},seed=3303,
 shots=R11,ititle=("Shh! Don't Wake Him!",'David and King Saul'),otitle=('Wait for God','He has the right time'),ibg='s4a1',obg='s9a1',
 labels={'sh':('Tiptoe...','🤫','navy'),'da':('David','🏺','orange'),'sa':('So jealous!','😠','red'),'ca':('Who will come?','⛺','blue'),'sl':('Snore!','😴','purple'),'ch':('Now?','❗','red'),'no':('No!','✋','green'),'ta':('Only two things','🏺','orange'),'wa':('Wake up!','📣','blue'),'un':('I was wrong','💧','purple'),'me':('When somebody is mean','🛝','green',46)},
 bubs={'b1':('I will!','orange',68,'l'),'b2':('Now is your chance!','orange',52,'l'),'b3':('I will never hurt him.','green',52,'l'),'b4':('Wake up, Abner!','green',58,'l')},
 q=('What did David take from the king?','🌙',64),qw='What',opts=[('His crown','👑','crown'),('His shoes','👞','shoes'),('His spear and water jug','🏺','spear')],ok='Spear and water jug!',
 verse="Who can stretch out his hand against the Lord's anointed?",vref='1 Samuel 26:9',vrw='First',vsky=((16,20,66),(50,60,140),(190,206,255)),vemo=('🌙','🏺','⭐','🤫'),hot=['hand','lords','anointed'],cap=CAPS['navy'],
 gfx="""
    T(1,'sh'); K(1,'Shh','SHH!','Tiptoe',size=200,s='shh'); K(1,'Tiptoe','TIPTOE...','It',size=150,s='steps'); K(1,'Three','3000 SOLDIERS!','And',size=116,s='mystery'); K(1,'What','WHAT?!',size=180,s='boing')
    T(2,'da'); K(2,'king','THE NEXT KING!','Samuel',size=116,s='fanfare'); K(2,'oil','OIL ON HIS HEAD','That',size=106,s='waterdrop'); K(2,'God','HE BELONGS TO GOD!',n=1,size=94,s='voicebell')
    T(3,'sa'); K(3,'jealous','SO JEALOUS!','I',size=140,s='rumble'); K(3,'chased','HE CHASED HIM!','over',size=116,s='run'); K(3,'cave','INTO EVERY CAVE',size=110,s='mystery')
    T(4,'ca'); K(4,'Who','WHO WILL COME?','he',size=112,s='mystery'); B(4,'I','b1',cx=0.50,cy=0.12,s='pop')
    T(5,'sl'); K(5,'quietly','SO QUIET...','Snore',size=130,s='shh'); K(5,'Snore','SNORE!','Nobody',size=190,s='rumble'); K(5,'deeply','A DEEP SLEEP','And',size=124,s='lullaby'); K(5,'King','KING SAUL!',size=150,s='mystery')
    T(6,'ch'); K(6,'spear','HIS SPEAR!','next',size=140,s='click'); B(6,'Now','b2','One',cx=0.46,cy=0.10,s='mystery'); K(6,'king','YOU WILL BE KING!',size=100,s='mystery')
    T(7,'no'); K(7,'No','NO.','he',size=210,s='bell'); B(7,'I','b3','God',cx=0.24,cy=0.22,s='chime'); K(7,'right','THE RIGHT TIME',size=116,s='voicebell')
    T(8,'ta'); K(8,'spear','THE SPEAR','and',size=140,s='click'); K(8,'jug','THE WATER JUG','And',size=116,s='waterdrop'); K(8,'toes','TIPTOE...','Nobody',size=150,s='steps'); K(8,'Nobody','NOBODY HEARD!',size=120,s='shh')
    T(9,'wa'); B(9,'Wake','b4','Why',cx=0.24,cy=0.22,s='bell'); K(9,'spear','WHERE IS HIS SPEAR?','Where',size=88,s='mystery'); K(9,'water','WHERE IS HIS WATER?',size=88,s='waterdrop')
    T(10,'un'); K(10,'gone','GONE!','And',size=190,s='mystery'); K(10,'didnt',"HE DIDN'T!",'My',size=140,s='harp'); K(10,'wrong','I WAS WRONG',size=130,s='sadnote')
    T(11,'me'); K(11,'mean','OUCH!','And',size=170,s='sadnote'); K(11,'choose','YOU CAN CHOOSE!','Wait',size=104,s='ding'); K(11,'Wait','WAIT...','and',size=160,s='tick'); K(11,'God','LET GOD TAKE CARE',size=96,s='voicebell')""")
D['g34']=dict(name='G1 3.4 A Stick With Flowers',font='modak',fs=1.06,paper='leaf',ink=(120,40,80),deep=(70,40,20),edge=(255,190,210),tcol='pink',grad=((255,255,255),(255,226,236),(250,160,190)),tc=[(170,110,50),(246,150,180),(120,170,90)],tr4=['leafs','crayon','curt','heart'],trs={6:'zoom',9:'bloom',10:'sunray'},seed=3404,
 shots=R11,ititle=('A Stick With Flowers?!','God chose Aaron'),otitle=('We Listen and Obey','God chose our priests'),ibg='s8a1',obg='s10a1',
 labels={'st':('A dry old stick','🪵','brown'),'mo':('Moses and Aaron','⛺','blue'),'ko':('Angry Korah','😠','red'),'pr':('Moses prayed','🙏','blue'),'in':('The ground shook','💨','brown',54),'go':('So afraid','😨','purple'),'tw':('12 sticks','🪵','orange'),'ni':('A long night','🌙','navy'),'fl':('Look!','🌸','pink'),'ch':('God chose Aaron','✨','orange',54),'we':('We listen','👂','green')},
 bubs={'b1':('Why you, Moses?','orange',54,'l')},
 q=("What grew on Aaron's stick?",'🌸',68),qw='What',opts=[('Bananas','🍌','Bananas'),('Feathers','🪶','Feathers'),('Flowers and almonds','🌸','Flowers')],ok='Flowers and almonds!',
 verse='Obey those who rule over you, for they watch out for your souls.',vref='Hebrews 13:17',vrw='Hebrews',vsky=((70,40,20),(190,120,70),(255,206,220)),vemo=('🌸','🪵','⛺','❤️'),hot=['obey','watch','souls'],cap=CAPS['rose'],
 gfx="""
    T(1,'st'); K(1,'flowers','FLOWERS?!','in',size=150,s='mystery'); K(1,'water','NO WATER','No',size=140,s='pop'); K(1,'roots','NO ROOTS','No',size=140,s='pop'); K(1,'sun','NO SUN','Impossible',size=150,s='pop'); K(1,'Impossible','IMPOSSIBLE?','Wait',size=130,s='mystery')
    T(2,'mo'); K(2,'leader','THE LEADER','And',size=136,s='ding'); K(2,'high','THE HIGH PRIEST','God',size=108,s='bell'); K(2,'both','GOD CHOSE THEM!',size=110,s='voicebell')
    T(3,'ko'); K(3,'angry','SO ANGRY!','He',size=150,s='rumble'); B(3,'Why','b1','We',cx=0.50,cy=0.10,s='pop'); K(3,'need',"WE DON'T NEED YOU!",size=94,s='thunder')
    T(4,'pr'); K(4,'sad','VERY SAD','He',size=150,s='sadnote'); K(4,'Tomorrow','TOMORROW...','he',size=140,s='tick')
    T(5,'in'); K(5,'incense','WITH INCENSE','like',size=124,s='flames'); K(5,'choose',"GOD DIDN'T CHOOSE THEM",'And',size=78,s='bell'); K(5,'shake','RUMBLE!',size=190,s='rumble')
    T(6,'go'); K(6,'opened','THE GROUND OPENED!','and',size=94,s='thunder'); K(6,'afraid','SO AFRAID','It',size=150,s='mystery')
    T(7,'tw'); K(7,'twelve','12 STICKS','One',size=150,s='knock'); K(7,'name','A NAME ON EACH ONE','The',size=92,s='ink'); K(7,'bloom','IT WILL BLOOM!',size=116,s='chime')
    T(8,'ni'); K(8,'tent',"GOD'S TENT",'And',size=140,s='harp'); K(8,'bed','GOOD NIGHT!','It',size=130,s='lullaby'); K(8,'long','A LONG, LONG NIGHT',size=94,s='crickets')
    T(9,'fl'); K(9,'Eleven','11 DRY STICKS','But',size=120,s='knock'); K(9,'leaves','LEAVES!','And',size=170,s='pop'); K(9,'flowers','FLOWERS!','And',size=160,s='chime'); K(9,'almonds','ALMONDS!',size=160,s='fanfare')
    T(10,'ch'); K(10,'Aaron','GOD CHOSE AARON!','And',size=100,s='voicebell'); K(10,'still','GOD STILL CHOOSES','He',size=98,s='bell'); K(10,'bishops','OUR BISHOPS','and',size=124,s='ding'); K(10,'priests','OUR PRIESTS','to',size=130,s='ding')
    T(11,'we'); K(11,'listen','WE LISTEN','When',size=150,s='bell'); K(11,'stand','WE STAND UP','And',size=130,s='pop'); K(11,'obey','WE OBEY','God',size=160,s='ding'); K(11,'happy','GOD IS HAPPY!',size=124,s='fanfare')""")
D['g35']=dict(name='G1 3.5 Water From a Rock',font='fredoka',fs=1.04,paper='clay',ink=WH,deep=(110,54,10),edge=(140,236,236),tcol='teal',grad=((255,255,255),(210,250,250),(90,214,224)),tc=[(20,150,160),(255,170,70),(250,226,170)],tr4=['blobs','drip','dots','cloud'],trs={9:'bubbles',6:'star',10:'sunray'},seed=3505,
 shots=R11,ititle=('Water From a Rock?!','Moses in the desert'),otitle=('Just Trust God','He can do everything'),ibg='s2a1',obg='s9a1',
 labels={'ho':('So hot!','☀️','orange'),'wa':('No map!','🗺️','brown'),'cl':('The cloud','☁️','blue'),'fi':('The fire','🔥','red'),'th':('So thirsty!','🏺','brown'),'pr':('Moses prayed','🙏','blue'),'ro':('Go to the rock','🪨','purple'),'hi':('One, two, three...','🪨','orange',54),'wh':('Water!','💧','teal'),'go':('Only God can','☝️','orange'),'yo':('Your hard rock','🌼','green')},
 bubs={'b1':('Lord, what shall I do?','blue',52,'l')},
 q=('Where did the water come from?','💧',66),qw='Where',opts=[('From a cloud','☁️','cloud'),('From a store','🏪','store'),('From a rock','🪨','rock')],ok='From a rock!',
 verse='By this you shall know that the Lord has sent me.',vref='Numbers 16:28',vrw='Numbers',vsky=((20,90,110),(60,180,190),(255,226,160)),vemo=('💧','🪨','☀️','🐑'),hot=['know','lord','sent'],cap=CAPS['sand'],
 gfx="""
    T(1,'ho'); K(1,'hot','SO HOT!','Sand',size=170,s='flames'); K(1,'Sand','SAND... SAND...','Your',size=116,s='rustle'); K(1,'rock','ONE BIG ROCK','Can',size=124,s='thud'); K(1,'drink','DRINK A ROCK?!','Today',size=116,s='boing')
    T(2,'wa'); K(2,'map','NO MAP!','and',size=160,s='pop'); K(2,'signs','NO SIGNS!','So',size=150,s='pop'); K(2,'where','WHERE TO GO?',size=124,s='mystery')
    T(3,'cl'); K(3,'cloud','A GIANT CLOUD!','Follow',size=92,s='wings',dy=50); K(3,'Follow','FOLLOW IT!','It',size=100,s='steps',dy=50); K(3,'umbrella','LIKE AN UMBRELLA',size=86,s='pop',dy=50)
    T(4,'fi'); K(4,'fire','A PILLAR OF FIRE!','It',size=74,s='flames',cx=0.34,dy=40); K(4,'nightlight','A NIGHT-LIGHT!','so',size=74,s='chime',cx=0.34,dy=40); K(4,'never','GOD NEVER LEFT THEM','Not',size=74,s='voicebell',cx=0.34,dy=40)
    T(5,'th'); K(5,'drop','NOT ONE DROP!','We',size=124,s='waterdrop'); K(5,'thirsty','SO THIRSTY!','they',size=136,s='sadnote'); K(5,'angry','ANGRY!','Why',size=170,s='rumble')
    T(6,'pr'); K(6,'shout',"HE DIDN'T SHOUT",'He',size=104,s='shh'); B(6,'Lord','b1','That',cx=0.50,cy=0.10,s='harp'); K(6,'know','TALK TO GOD!',size=124,s='voicebell')
    T(7,'ro'); K(7,'staff','YOUR STAFF','and',size=130,s='knock'); K(7,'Hit','HIT THE ROCK','and',size=124,s='thud'); K(7,'Water','WATER?!','From',n=1,size=180,s='mystery')
    T(8,'hi'); K(8,'One','1...','Two',size=200,s='tick'); K(8,'Two','2...','Three',size=200,s='tick'); K(8,'Three','3...','Crack',size=200,s='tick'); K(8,'Crack','CRACK!',size=220,s='thunder')
    T(9,'wh'); K(9,'Whoosh','WHOOSH!','Water',size=200,s='splash'); K(9,'river','LIKE A RIVER!','The',size=124,s='sea'); K(9,'jumped','SPLASH!','The',size=180,s='splash'); K(9,'sheep','BAA! YUM!',size=150,s='baa')
    T(10,'go'); K(10,'cant',"MOSES CAN'T",'Only',size=124,s='pop'); K(10,'Only','ONLY GOD CAN!','But',size=130,s='voicebell'); K(10,'trusted','HE TRUSTED GOD!',size=110,s='harp')
    T(11,'yo'); K(11,'day','A HARD DAY?','A',size=130,s='sadnote'); K(11,'test','A HARD TEST?','God',size=124,s='tick'); K(11,'good','SOMETHING GOOD!','even',size=108,s='chime'); K(11,'trust','TRUST HIM!','and',size=150,s='voicebell'); K(11,'ask','ASK HIM!',size=160,s='fanfare')""")
D['g36']=dict(name='G1 3.6 But Mom Said No',font='mochiypop',fs=0.94,paper='crayon',lbl=(255,252,232),ink=(40,60,110),deep=(30,60,110),edge=(255,214,70),tcol='orange',grad=((255,255,255),(255,246,180),(255,210,50)),tc=[(60,130,210),(255,206,60),(246,110,110)],tr4=['crayon','dots','blocks','heart'],trs={3:'zoom',8:'sunray',10:'cloud'},seed=3606,
 shots=R11,ititle=('But Mom Said No!','Honor your father and mother'),otitle=('Yes, Right Away!','With a happy heart'),ibg='s1a1',obg='s9a1',
 labels={'ga':('The open gate','🚪','green'),'tr':('A new trampoline!','🤸','blue',54),'un':("It's not fair!",'😤','red'),'bo':('Boing! Boing!','🤸','purple'),'wh':('Where is she?','😨','red'),'hu':('The door opened','🤗','orange',54),'so':("I'm so sorry",'💛','blue'),'te':('Ten rules','⛰️','orange'),'ho':('You are precious','💎','purple',54),'je':('Jesus helped, too','🪵','brown',52),'ge':('A game!','🏃','green')},
 bubs={'b1':('Can I go? Please?','orange',52,'l'),'b2':('Go home.','red',60,'l'),'b3':('I forgive you!','green',56,'r'),'b4':('Yes, right away!','orange',54,'l')},
 q=('Why did Mom say no?','🚪'),qw='Why',opts=[('She was mean','😠','mean'),('She was sleepy','😴','sleepy'),('She loves her','❤️','loves')],ok='She loves her!',
 verse='Children, obey your parents in the Lord, for this is right.',vref='Ephesians 6:1',vrw='Ephesians',vsky=((30,60,110),(90,150,220),(255,226,140)),vemo=('❤️','🏠','🌼','👨‍👩‍👧'),hot=['children','obey','parents'],cap=CAPS['white'],
 gfx="""
    T(1,'ga'); K(1,'open','JUST A LITTLE...','Demiana',size=106,s='creak'); K(1,'no','MOM SAID NO','But',size=130,s='thud'); K(1,'nobody','NOBODY IS WATCHING...','What',size=82,s='mystery'); K(1,'What','WHAT WILL SHE DO?',size=96,s='mystery')
    T(2,'tr'); K(2,'trampoline','BOING!','Mom',size=180,s='boing'); B(2,'can','b1','But',cx=0.50,cy=0.10,s='pop'); K(2,'Not','NOT TODAY','I',size=136,s='thud'); K(2,'know',"I DON'T KNOW THEM YET",size=80,s='harp')
    T(3,'un'); K(3,'fair',"IT'S NOT FAIR!",'thought',size=116,s='rumble'); K(3,'squeak','SQUEAK!','and',size=170,s='creak'); K(3,'ran','RUN!',size=190,s='run')
    T(4,'bo'); K(4,'Boing','BOING! BOING!','Jumping',size=130,s='boing'); K(4,'wrong','SOMETHING IS WRONG','It',size=90,s='mystery'); K(4,'heart','HER HEART','It',size=150,s='voicebell'); B(4,'Go','b2',cx=0.24,cy=0.22,s='chime')
    T(5,'wh'); K(5,'No','NOT IN THE YARD!','She',size=100,s='mystery'); K(5,'No','NOT IN HER ROOM!','Demiana',n=1,size=100,s='mystery'); K(5,'Where','WHERE ARE YOU?!','Mom',size=106,s='thunder'); K(5,'scared','SO SCARED',size=150,s='sadnote')
    T(6,'hu'); K(6,'slowly','SLOWLY...','Mom',size=150,s='creak'); K(6,'hugged','A BIG HUG!','She',size=150,s='harp'); K(6,'tears','TEARS',size=160,s='waterdrop')
    T(7,'so'); K(7,'sorry',"I'M SORRY!",'I',size=150,s='chime'); K(7,'forgive','I FORGIVE YOU!','I',size=124,s='voicebell'); K(7,'love','BECAUSE I LOVE YOU',size=94,s='harp')
    T(8,'te'); K(8,'ten','10 RULES!','And',size=160,s='bell'); K(8,'honor','HONOR YOUR FATHER','and',size=94,s='voicebell'); K(8,'mother','AND YOUR MOTHER!',size=98,s='voicebell')
    T(9,'ho'); K(9,'precious','YOU ARE PRECIOUS!','So',size=100,s='chime'); K(9,'shout','NO SHOUTING','I',size=124,s='shh'); K(9,'roll','NO EYE ROLLING','I',size=112,s='boing'); K(9,'first','THE FIRST TIME!',size=110,s='fanfare')
    T(10,'je'); K(10,'Jesus','EVEN JESUS!','When',size=140,s='voicebell'); K(10,'listened','HE LISTENED','and',size=130,s='harp'); K(10,'helped','HE HELPED AT HOME!',size=92,s='knock')
    T(11,'ge'); K(11,'game','A GAME!','When',size=170,s='fanfare'); B(11,'Yes','b4','And',cx=0.64,cy=0.12,s='pop'); K(11,'run','RUN!','Then',size=190,s='run'); K(11,'smile','WATCH THEM SMILE!',size=98,s='chime')""")
D['g37']=dict(name='G1 3.7 No Sword No Problem',font='bungee',fs=0.74,paper='comic',lbl=(255,248,220),ink=(150,40,10),deep=(20,24,40),edge=(255,170,40),tcol='orange',grad=((255,255,255),(255,232,120),(255,150,20)),tc=[(20,110,130),(255,140,30),(255,226,110)],tr4=['zoom','flip','blocks','blobs'],trs={7:'sunray',6:'dots',9:'star'},seed=3707,
 shots=R11,ititle=('No Sword?! No Problem!','Samson and the lion'),otitle=('God Is My Strength','Use your gift to help'),ibg='s4a1',obg='s7a1',
 labels={'ro':('Roar!','🦁','red'),'an':('An angel came','👼','blue'),'ha':('Never cut it!','💇','brown'),'li':('The lion!','🦁','orange'),'st':('So strong!','💪','red'),'ho':('Bzzz!','🐝','orange'),'ho2':('How?','❓','purple'),'wh':('Why?','🛡️','teal'),'gi':('Your gift','🎁','blue'),'mo':('Monica','👧','red'),'sm':('Feel small?','💛','orange')},
 bubs={'b1':('You will have a son!','blue',52,'l'),'b2':("Don't worry. I'm here.",'red',50,'l')},
 q=('Who made Samson so strong?','💪',70),qw='Who',opts=[('The spinach','🥬','spinach'),('The gym','🏋️','gym'),('God','✨','God')],ok='God!',
 verse='For God has not given us a spirit of fear, but of power, and of love.',vref='2 Timothy 1:7',vrw='Second',vsky=((20,24,40),(30,110,130),(255,180,80)),vemo=('💪','🦁','🍯','❤️'),hot=['power','love'],cap=CAPS['black'],
 gfx="""
    T(1,'ro'); K(1,'Roar','ROAR!','A',size=230,s='thunder'); K(1,'sword','NO SWORD!','He',size=150,s='click'); K(1,'stick','NO STICK!','He',size=150,s='pop'); K(1,'nothing','NOTHING!','Uhoh',size=170,s='mystery'); K(1,'Uhoh','UH-OH!',size=190,s='boing')
    T(2,'an'); K(2,'Samson','SAMSON!','Before',size=170,s='fanfare'); B(2,'You','b1','he',cx=0.50,cy=0.10,s='chime'); K(2,'save','HE WILL SAVE THEM!',size=92,s='voicebell')
    T(3,'ha'); K(3,'never','NEVER CUT IT!','said',size=124,s='click'); K(3,'God','HE BELONGS TO GOD','So',size=94,s='voicebell'); K(3,'grew','IT GREW...','and',size=130,s='tick'); K(3,'grew','AND GREW!',n=2,size=150,s='boing')
    T(4,'li'); K(4,'roar','ROAR!','The',size=220,s='thunder'); K(4,'No','NO!','The',size=200,s='ding'); K(4,'Spirit','THE SPIRIT OF THE LORD!',size=78,s='voicebell')
    T(5,'st'); K(5,'strong','SO STRONG!','he',size=150,s='thud'); K(5,'bare','WITH BARE HANDS!','The',size=100,s='fanfare'); K(5,'nothing','LA LA LA...',size=150,s='steps')
    T(6,'ho'); K(6,'Bzzz','BZZZ!','Whats',size=200,s='rustle'); K(6,'Bees','BEES!','There',size=190,s='boing'); K(6,'Mmm','MMM! HONEY!',size=150,s='chime')
    T(7,'ho2','How'); K(7,'muscles','MUSCLES?','Did',size=150,s='thud'); K(7,'spinach','SPINACH?!','No',size=150,s='crunch'); K(7,'God','IT WAS GOD!','God',size=150,s='voicebell'); K(7,'strength','GOD GAVE IT',size=140,s='fanfare')
    T(8,'wh'); K(8,'help','TO HELP THEM!','Not',size=96,s='fanfare',dy=52); K(8,'show','NOT TO SHOW OFF!',size=84,s='pop',dy=52)
    T(9,'gi'); K(9,'run','YOU RUN FAST?','Maybe',size=110,s='run'); K(9,'sing','YOU SING?','or',size=140,s='harp'); K(9,'draw','YOU DRAW?','Maybe',size=140,s='scribble'); K(9,'laugh','YOU ARE FUNNY?','That',size=104,s='boing'); K(9,'gift','A GIFT FROM GOD!',size=100,s='voicebell')
    T(10,'mo'); K(10,'tallest','THE TALLEST!','When',size=130,s='boing'); K(10,'dog','WOOF!','she',size=180,s='woof'); B(10,'Dont','b2',cx=0.28,cy=0.22,s='chime')
    T(11,'sm'); K(11,'help','SHE HELPED!','And',size=140,s='fanfare'); K(11,'small','SMALL?','remember',size=150,s='pop'); K(11,'weak','WEAK?','remember',size=160,s='sadnote'); K(11,'God','GOD IS WITH YOU!',size=104,s='voicebell')""")
D['g38']=dict(name='G1 3.8 Tabitha Wake Up',font='grandstander',fs=1.02,paper='scallop',ink=(60,40,110),deep=(90,40,60),edge=(255,226,160),tcol='pink',grad=((255,255,255),(255,240,214),(255,206,140)),tc=[(200,110,140),(120,160,210),(255,232,190)],tr4=['heart','cloud','crayon','star'],trs={8:'bloom',4:'curt',10:'sunray'},seed=3808,
 shots=R11,ititle=('Tabitha, Wake Up!','The lady with the needle'),otitle=('Hands That Help','Who needs you today?'),ibg='s2a1',obg='s9a1',
 labels={'sn':('Who is it for?','🧵','navy'),'ta':('Tabitha','🌊','blue'),'cl':('Clothes for the poor','🧥','red',50),'si':('Very sick','💧','purple'),'ru':('Call Saint Peter!','🏃','orange',54),'sh':('Look!','👗','pink'),'pr':('Peter prayed','🙏','blue'),'ar':('Arise!','✨','orange'),'al':('Alive!','🎉','red'),'je':('It was Jesus!','❤️','orange'),'yo':('Two hands','✋','pink')},
 bubs={'b1':('She made this for me!','pink',50,'l')},
 q=('What did Tabitha make for the poor?','🧵',62),qw='What',opts=[('Cakes','🍰','Cakes'),('Boats','⛵','Boats'),('Clothes','🧥','clothes')],ok='Clothes!',
 verse='Let us do good to all.',vref='Galatians 6:10',vrw='Galatians',vsky=((90,40,60),(200,120,150),(255,232,200)),vemo=('🧵','🧥','❤️','🌸'),hot=['good','all'],cap=CAPS['rose'],
 gfx="""
    T(1,'sn'); K(1,'Snip','SNIP, SNIP','Stitch',size=140,s='click'); K(1,'Stitch','STITCH, STITCH','It',size=110,s='weave'); K(1,'coat','A WARM COAT','But',size=130,s='shawl'); K(1,'not','NOT FOR HER!','Who',size=124,s='mystery'); K(1,'Who','WHO IS IT FOR?',size=110,s='mystery')
    T(2,'ta'); K(2,'Tabitha','TABITHA!','She',size=150,s='chime'); K(2,'sea','BY THE SEA','called',size=136,s='gulls'); K(2,'everybody','SHE LOVED EVERYBODY!',size=84,s='harp')
    T(3,'cl'); K(3,'grandma','FOR A GRANDMA','A',size=110,s='shawl'); K(3,'boy','FOR A BOY','Everybody',size=140,s='pop'); K(3,'Everybody','FOR EVERYBODY!',size=110,s='fanfare')
    T(4,'si'); K(4,'sick','VERY SICK','And',size=140,s='sadnote'); K(4,'crying','THEY CRIED','What',size=136,s='waterdrop')
    T(5,'ru'); K(5,'Peter','SAINT PETER!','Lets',size=130,s='bell'); K(5,'ran','RUN! RUN!','as',size=160,s='run'); K(5,'quickly','COME QUICKLY!',size=120,s='crowd')
    T(6,'sh'); K(6,'clothes','THE CLOTHES','Look',size=130,s='shawl'); B(6,'She','b1','And',cx=0.50,cy=0.09,s='chime'); K(6,'this','AND THIS!',n=1,size=150,s='pop')
    T(7,'pr'); K(7,'out','EVERYBODY OUT','Then',size=110,s='steps'); K(7,'knelt','HE KNELT DOWN','and',size=112,s='harp'); K(7,'quiet','SO QUIET...',size=136,s='shh')
    T(8,'ar'); K(8,'Tabitha','TABITHA...','arise',size=140,s='mystery'); K(8,'arise','ARISE!','And',size=190,s='voicebell'); K(8,'opened','HER EYES OPENED!',size=100,s='shimmer')
    T(9,'al'); K(9,'sat','SHE SAT UP!','He',size=140,s='pop'); K(9,'Come','COME AND SEE!','Tabitha',size=120,s='bell'); K(9,'alive','ALIVE!','Oh',size=200,s='fanfare'); CFT(9,'alive',cy=0.85); K(9,'danced','THEY DANCED!',size=130,s='crowd')
    T(10,'je'); K(10,'No','NO!','It',size=190,s='pop'); K(10,'Jesus','IT WAS JESUS!','working',size=130,s='voicebell'); K(10,'believed','MANY BELIEVED!',size=116,s='fanfare')
    T(11,'yo'); K(11,'needle','A NEEDLE','and',size=140,s='click'); K(11,'heart','A BIG HEART','And',size=130,s='harp'); K(11,'card','MAKE A CARD','Carry',size=130,s='scribble'); K(11,'Carry','CARRY A BAG','Do',size=124,s='pop'); K(11,'secret','ONE SECRET GOOD THING!',size=80,s='shh')""")
D['g39']=dict(name='G1 3.9 A City With No Rules',font='paytone',fs=0.92,paper='wood',ink=WH,deep=(20,50,100),edge=(255,220,80),tcol='red',grad=((255,255,255),(255,246,170),(255,210,40)),tc=[(220,50,50),(255,210,60),(40,130,210)],tr4=['blocks','flip','zoom','dots'],trs={7:'sunray',8:'curt',10:'drip'},seed=3909,
 shots=R11,ititle=('A City With No Rules?!','The people who keep us safe'),otitle=('Listen and Say Thank You','To everybody who helps'),ibg='s2a1',obg='s11a1',
 labels={'be':('What a mess!','🚗','red'),'ru':('Rules keep us safe','🚦','green',54),'ho':('Stop 1: Home','🏠','orange'),'sc':('Stop 2: School','🏫','blue'),'st':('Stop 3: The street','🚓','red',54),'ch':('Stop 4: Church','⛪','purple'),'je':('For Jesus!','❤️','orange'),'no':('You can say no!','🛑','red'),'an':('Andrew','🏊','teal'),'un':('Now he knows','⛈️','navy'),'we':('This week','👂','green')},
 bubs={'b1':('Just one more jump!','orange',50,'l'),'b2':('Thank you!','orange',60,'l')},
 bar=['🏠','🏫','🚓','⛪'],barc='blue',
 q=('Why did the lifeguard say, everybody out?','🏊',56),qw='Why',opts=[('He was angry','😠','angry'),('He was hungry','🍔','hungry'),('He saw the storm','⛈️','storm')],ok='He saw the storm!',
 verse='Remind them to obey, and to be ready for every good work.',vref='Titus 3:1',vrw='Titus',vsky=((20,50,100),(50,140,210),(255,232,140)),vemo=('🚦','🏠','⛪','❤️'),hot=['obey','ready','good'],cap=CAPS['cream'],
 gfx="""
    T(1,'be'); K(1,'Beep','BEEP! BEEP!','Imagine',size=150,s='toot'); K(1,'rules','NO RULES!','No',size=150,s='pop'); K(1,'police','NO POLICE!','Everybody',size=140,s='pop'); K(1,'Crash','CRASH!','Oh',size=210,s='crash'); K(1,'mess','WHAT A MESS!',size=124,s='boing')
    T(2,'ru'); K(2,'safe','SAFE!','And',size=180,s='ding'); K(2,'people','GOD GIVES US PEOPLE','to',size=88,s='voicebell'); K(2,'meet',"LET'S MEET THEM!",size=104,s='fanfare')
    T(3,'ho'); BAR(3,1,'home'); K(3,'touch',"DON'T TOUCH!",'And',size=124,s='flames'); K(3,'ten','10 FINGERS!',size=140,s='fanfare')
    T(4,'sc'); BAR(4,2,'school'); K(4,'Walk','WALK...','dont',size=150,s='steps'); K(4,'run',"DON'T RUN!",'The',size=136,s='run'); K(4,'learn','LEARN AND HAVE FUN!',size=86,s='chime')
    T(5,'st'); BAR(5,3,'street'); K(5,'Stop','STOP!','And',n=1,size=220,s='toot'); K(5,'Stay','STAY BACK!','They',size=140,s='bell'); K(5,'safe','SAFE!',size=180,s='ding')
    T(6,'ch'); BAR(6,4,'church'); K(6,'Jesus','ABOUT JESUS','And',size=130,s='churchbell'); K(6,'love','THEY LOVE US!',size=124,s='harp')
    T(7,'je'); K(7,'job','A BIG JOB!','So',size=140,s='bell'); K(7,'Jesus','FOR JESUS!','And',size=150,s='voicebell'); K(7,'sees','HE SEES IT!',size=136,s='shimmer')
    T(8,'no'); K(8,'important','VERY IMPORTANT!','If',size=108,s='bell'); K(8,'no','SAY NO!','And',size=180,s='thud'); K(8,'tell','TELL MOM OR DAD!',size=100,s='ding')
    T(9,'an'); K(9,'Tweet','TWEET!','Everybody',size=190,s='toot'); K(9,'Everybody','EVERYBODY OUT!','Andrew',size=108,s='crowd'); B(9,'Just','b1',cx=0.60,cy=0.20,s='mystery')
    T(10,'un'); K(10,'out','HE GOT OUT','And',size=136,s='waterdrop'); K(10,'boom','BOOM!','Thunder',size=220,s='thunder'); K(10,'clouds','DARK CLOUDS!','Thank',size=124,s='rumble'); B(10,'Thank','b2',cx=0.48,cy=0.10,s='chime')
    T(11,'we'); K(11,'listener','A GREAT LISTENER!','At',size=98,s='fanfare'); K(11,'home','HOME','At',size=160,s='pop'); K(11,'school','SCHOOL','On',size=150,s='pop'); K(11,'street','THE STREET','And',size=130,s='pop'); K(11,'church','CHURCH','And',size=150,s='churchbell'); K(11,'thank','SAY THANK YOU!',size=112,s='voicebell')""")
run(D)
