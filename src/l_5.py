import sys; sys.path.insert(0,'/root/g1'); from kit2 import *
D={}
D['g51']=dict(name='G1 5.1 73 Books in One',font='carter',fs=1.0,paper='scroll',lbl=(255,244,214),ink=(20,70,46),deep=(12,54,38),edge=(255,214,110),tcol='green',grad=((255,255,255),(255,240,180),(250,196,70)),tc=[(20,90,62),(250,200,90),(150,90,40)],tr4=['leafs','star','flip','curt'],trs={4:'dots',8:'sunray',10:'bloom'},seed=5101,
 shots=R11,ititle=('73 Books in One?!','The parts of the Bible'),otitle=('Open the Book','God is talking to you'),ibg='s2a1',obg='s11a1',
 labels={'ha':('A secret trick','🖐️','orange'),'li':('A whole library!','📚','green'),'tw':('Two big parts','📖','blue'),'la':('1. The Law','⛰️','brown'),'hi':('2. History','👑','purple'),'po':('3. Poetry','🎵','blue'),'pr':('4 and 5. Prophets','⭐','navy',54),'go':('The four Gospels','✨','orange',54),'le':('Acts and letters','✉️','red',54),'re':('Revelation','☁️','blue'),'lm':('Like a lamp','🪔','orange')},
 bubs={'b1':('Somebody wonderful is coming!','brown',46,'r')},
 bar=['⛰️','👑','🎻','⭐','⭐'],barc='green',
 q=('What is the Bible like?','📚'),qw='What',opts=[('One small story','📄','One'),('A phone book','☎️','phone'),('A whole library','📚','library')],ok='A whole library!',
 verse='Your word is a lamp to my feet, and a light to my path.',vref='Psalm 119:105',vrw='Psalm',vsky=((12,54,38),(60,120,80),(255,220,140)),vemo=('📖','🪔','⭐','🖐️'),hot=['word','lamp','light'],cap=CAPS['forest'],
 gfx="""
    T(1,'ha'); K(1,'Five','5 FINGERS!','Did',size=150,s='pop'); K(1,'Bible','THE WHOLE BIBLE!','Watch',size=108,s='harp'); K(1,'trick','A SECRET TRICK!',size=110,s='mystery')
    T(2,'li'); K(2,'not','NOT ONE BOOK!','It',size=124,s='pop'); K(2,'library','A LIBRARY!','Seventythree',size=150,s='fanfare'); K(2,'Seventythree','73 BOOKS!','And',size=160,s='pageturn'); K(2,'story','ONE BIG STORY','The',size=124,s='voicebell')
    T(3,'tw'); K(3,'Old','THE OLD TESTAMENT','It',size=92,s='bell',cx=0.5); K(3,'before','BEFORE JESUS','The',size=124,s='tick'); K(3,'New','THE NEW TESTAMENT','Jesus',size=92,s='bell'); K(3,'Jesus','JESUS IS HERE!',n=1,size=124,s='fanfare')
    T(4,'la'); BAR(4,1,'one'); K(4,'Law','THE LAW!','Moses',size=170,s='thud'); K(4,'world','THE WORLD','and',size=140,s='chime'); K(4,'Ten','10 COMMANDMENTS',size=104,s='bell')
    T(5,'hi'); BAR(5,2,'two'); K(5,'Kings','KINGS!','and',size=160,s='fanfare'); K(5,'heroes','HEROES!','and',size=150,s='fanfare'); K(5,'battles','BATTLES!','Here',size=140,s='gallop'); K(5,'David','DAVID AND GOLIATH','and',size=90,s='thud'); K(5,'brave','QUEEN ESTHER!',size=116,s='chime')
    T(6,'po'); BAR(6,3,'three'); K(6,'Songs','SONGS!','and',size=170,s='harp'); K(6,'wise','WISE WORDS','King',size=136,s='ding'); K(6,'psalms','THE PSALMS!','We',size=136,s='harp'); K(6,'today','TODAY!',size=170,s='fanfare')
    T(7,'pr'); BAR(7,5,'prophets'); K(7,'prophets','THE PROPHETS!','They',size=124,s='bell'); B(7,'Somebody','b1','Long',cx=0.58,cy=0.085,s='mystery'); K(7,'Long','LONG, LONG BEFORE!',size=92,s='tick')
    T(8,'go'); K(8,'Matthew','MATTHEW','Mark',size=150,s='pop'); K(8,'Mark','MARK','Luke',size=170,s='pop'); K(8,'Luke','LUKE','and',size=170,s='pop'); K(8,'John','AND JOHN!','They',size=150,s='pop'); K(8,'Jesus','ALL ABOUT JESUS!',size=104,s='voicebell')
    T(9,'le'); K(9,'began','THE CHURCH BEGAN!','Then',size=96,s='churchbell'); K(9,'letters','LETTERS!','Saint',size=150,s='ink'); K(9,'you','FOR YOU, TOO!',size=130,s='ding')
    T(10,'re'); K(10,'Revelation','REVELATION','Saint',size=130,s='bell'); K(10,'heaven','HE SAW HEAVEN!','And',size=116,s='shimmer'); K(10,'back','JESUS IS COMING BACK!',size=82,s='fanfare')
    T(11,'lm'); K(11,'lamp','LIKE A LAMP!','When',size=130,s='chime'); K(11,'open','OPEN IT!','Ask',size=160,s='pageturn'); K(11,'night','EVERY NIGHT!',size=136,s='lullaby')""")
D['g52']=dict(name='G1 5.2 It Did Not Burn',font='lilita',fs=1.04,paper='ribbon',ink=WH,deep=(70,34,10),edge=(255,214,120),tcol='brown',grad=((255,255,255),(255,232,160),(255,160,50)),tc=[(140,70,24),(255,170,60),(250,232,196)],tr4=['drip','wings','crayon','zoom'],trs={4:'sunray',7:'swirl',9:'cloud'},seed=5202,
 shots=R11,ititle=('It Did Not Burn?!','The word of God'),otitle=('One Little Story Every Night','Open your Bible'),ibg='s4a1',obg='s8a1',
 labels={'fo':('40 authors','✍️','brown'),'fe':('With a feather','🪶','navy'),'wh':('Where did they write?','⛺','brown',50),'ho':('The Holy Spirit','🕊️','orange',54),'lu':('Every word is true','✨','blue',54),'or':('One song','🎻','purple'),'fi':('Into the fire!','🔥','red'),'po':('It has power!','💪','red'),'to':('Tony and Grandpa','👴','blue',54),'go':('The Gospel','⛪','orange'),'sh':("Don't let it sleep!",'🛏️','purple',52)},
 bubs={'b1':('The Lord is my light.','brown',54,'r')},
 q=('Who told the authors what to write?','✍️',62),qw='Who',opts=[('A teacher','🍎','teacher'),('An angel','👼','angel'),('The Holy Spirit','🕊️','Holy')],ok='The Holy Spirit!',
 verse='All Scripture is given by inspiration of God.',vref='2 Timothy 3:16',vrw='Second',vsky=((70,34,10),(170,90,40),(255,220,150)),vemo=('📖','🔥','🕊️','🪶'),hot=['scripture','inspiration','god'],cap=CAPS['sand'],
 gfx="""
    T(1,'fo'); K(1,'forty','40 AUTHORS!','A',size=150,s='ink'); K(1,'king','A KING','A',size=150,s='fanfare'); K(1,'shepherd','A SHEPHERD','A',size=130,s='baa'); K(1,'fisherman','A FISHERMAN','A',size=124,s='splash'); K(1,'doctor','A DOCTOR','They',size=140,s='pop'); K(1,'never','THEY NEVER MET!','But',size=110,s='mystery'); K(1,'one','ONE STORY!','How',size=140,s='fanfare')
    T(2,'fe'); K(2,'thousand','1000 YEARS!','No',size=150,s='tick'); K(2,'computers','NO COMPUTERS','No',size=116,s='pop'); K(2,'pencils','NO PENCILS','They',size=130,s='pop'); K(2,'feather','A FEATHER!','on',size=140,s='ink')
    T(3,'wh'); K(3,'desert','IN THE DESERT','David',size=116,s='coldwind'); K(3,'stars','UNDER THE STARS','Saint',size=104,s='crickets'); K(3,'prison','IN PRISON!','with',size=140,s='click')
    T(4,'ho'); K(4,'who','WHO TOLD THEM?','The',size=112,s='mystery'); K(4,'Holy','THE HOLY SPIRIT!','He',size=106,s='shimmer'); K(4,'God','THE WORD OF GOD',size=106,s='voicebell')
    T(5,'lu'); K(5,'robot','NOT LIKE A ROBOT!','He',size=98,s='boing'); K(5,'sing','DAVID SANG','and',size=130,s='harp'); K(5,'doctor','LUKE, THE DOCTOR','But',size=98,s='ink'); K(5,'true','EVERY WORD IS TRUE!',size=88,s='voicebell')
    T(6,'or'); K(6,'violin','A VIOLIN','One',size=140,s='harp'); K(6,'trumpet','A TRUMPET','But',size=136,s='toot'); K(6,'conductor','ONE CONDUCTOR','and',size=108,s='ding'); K(6,'song','ONE BEAUTIFUL SONG!',size=86,s='fanfare')
    T(7,'fi'); K(7,'burn','BURN IT?!','They',size=150,s='mystery'); K(7,'fire','INTO THE FIRE!','But',size=120,s='flames'); K(7,'nobody','NOBODY COULD STOP IT!','Today',size=82,s='fanfare'); K(7,'house','IN EVERY HOUSE!',size=110,s='chime')
    T(8,'po'); K(8,'power','POWER!','When',size=180,s='thunder'); K(8,'brave','BRAVE!','When',size=170,s='fanfare'); K(8,'hug','A HUG!','When',size=170,s='harp'); K(8,'way','THE WAY BACK',size=124,s='chime')
    T(9,'to'); K(9,'dream','A BAD DREAM!','He',size=124,s='mystery'); B(9,'The','b1','Whom',cx=0.56,cy=0.11,s='pageturn'); K(9,'smiled','TONY SMILED',size=130,s='lullaby')
    T(10,'go'); K(10,'stands','WE STAND UP','We',size=96,s='bell',cx=0.35); K(10,'quiet','SO QUIET...','because',size=100,s='shh',cx=0.35); K(10,'talking','GOD IS TALKING TO US!',size=62,s='voicebell',cx=0.35)
    T(11,'sh'); K(11,'where','WHERE IS IT?','Dont',size=130,s='mystery'); K(11,'sleep','ZZZ...','Put',size=170,s='lullaby'); K(11,'bed','NEXT TO YOUR BED!','One',size=98,s='ding'); K(11,'night','EVERY NIGHT!',size=136,s='pageturn')""")
D['g53']=dict(name="G1 5.3 Why Didn't It Grow",font='baloo',fs=1.02,paper='leaf',ink=(40,90,30),deep=(40,80,24),edge=(216,246,140),tcol='green',grad=((255,255,255),(236,255,190),(160,220,80)),tc=[(70,140,50),(150,96,50),(255,214,110)],tr4=['leafs','blobs','dots','heart'],trs={6:'sunray',9:'flip',10:'drip'},seed=5303,
 shots=R11,ititle=("Why Didn't It Grow?!",'The farmer and the seeds'),otitle=('Be a Good Ground','Listen, keep it, do it'),ibg='s6a1',obg='s11a1',
 labels={'se':('A tiny seed','🌱','green'),'bo':('A story from the boat','⛵','blue',50),'ro':('The hard road','🐦','brown'),'rk':('The rocks','🪨','navy'),'th':('The thorns','🌵','green'),'go':('The good ground','🌾','orange',54),'mc':('The secret','🤫','purple'),'ea':('In and out!','👂','red'),'gi':('Too busy','📱','navy'),'ma':('Marina','☂️','red'),'fr':('That is fruit!','🍓','red')},
 bar=['🐦','🪨','🌵','🌾'],barc='green',bubs={'b1':('Yes, Jesus!','orange',60,'r')},
 q=('Where did the seeds grow best?','🌱',68),qw='Where',opts=[('On the road','🛣️','road'),('On the rocks','🪨','rocks'),('In the good ground','🌾','ground')],ok='In the good ground!',
 verse='He who has ears to hear, let him hear!',vref='Luke 8:8',vrw='Luke',vsky=((40,80,24),(110,170,70),(250,246,180)),vemo=('🌱','👂','🌾','☀️'),hot=['ears','hear'],cap=CAPS['mint'],
 gfx="""
    T(1,'se'); K(1,'tiny','SO TINY!','It',size=160,s='pop'); K(1,'plant','A WHOLE PLANT!','So',size=116,s='found'); K(1,'why',"WHY DIDN'T THEY GROW?",'Lets',size=80,s='mystery')
    T(2,'bo'); K(2,'boat','IN A BOAT','and',size=150,s='sea'); K(2,'story','A STORY!','A',size=160,s='ding'); K(2,'farmer','A FARMER',size=150,s='steps')
    T(3,'ro'); K(3,'Whoosh','WHOOSH!','Some',size=130,s='rustle',cx=0.70,dy=-300); K(3,'road','THE HARD ROAD','Peck',size=84,s='knock',cx=0.70,dy=-300); BAR(3,1,'road'); K(3,'Peck','PECK! PECK! PECK!','The',size=84,s='click',cx=0.70,dy=-300); K(3,'up','ALL GONE!',size=130,s='birds',cx=0.70,dy=-300)
    T(4,'rk'); BAR(4,2,'rocks'); K(4,'fast','SO FAST!','But',size=160,s='boing'); K(4,'roots','NO ROOTS!','And',size=150,s='mystery'); K(4,'dried','DRY!','Oh',size=180,s='flames'); K(4,'Oh','OH, NO!',size=180,s='sadnote')
    T(5,'th'); BAR(5,3,'thorns'); K(5,'grow','IT TRIED TO GROW','But',size=100,s='creak'); K(5,'faster','FASTER!','and',size=160,s='rustle'); K(5,'breathe','NO AIR!',size=170,s='sadnote')
    T(6,'go'); BAR(6,4,'ground'); K(6,'grew','THEY GREW!','And',size=150,s='chime'); K(6,'grew','AND GREW!','One',n=1,size=160,s='chime'); K(6,'hundred','100!','The',size=220,s='fanfare'); K(6,'happy','SO HAPPY!',size=150,s='crowd')
    T(7,'mc'); K(7,'secret','THE SECRET!','The',size=136,s='mystery'); K(7,'word','SEED = THE WORD OF GOD','And',size=78,s='voicebell'); K(7,'heart','GROUND = YOUR HEART',size=86,s='harp')
    T(8,'ea'); K(8,'one','IN ONE EAR...','and',size=124,s='whoosh'); K(8,'out','OUT THE OTHER!','Somebody',size=112,s='boing'); K(8,'toys','MY TOYS!',size=160,s='toot')
    T(9,'gi'); B(9,'Yes','b1','But',cx=0.60,cy=0.12,s='pop'); K(9,'give','I GIVE UP','And',size=150,s='sadnote'); K(9,'busy','SO BUSY!','with',size=150,s='tick'); K(9,'games','GAMES! SCREENS!','that',size=104,s='click'); K(9,'forget','I FORGET HIM',size=124,s='sadnote')
    T(10,'ma'); K(10,'listens','IT LISTENS','It',size=140,s='bell'); K(10,'remembers','IT REMEMBERS','And',size=116,s='ding'); K(10,'does','IT DOES IT!','Marina',size=140,s='fanfare'); K(10,'umbrella','HER UMBRELLA!',size=116,s='rain')
    T(11,'fr'); K(11,'fruit','FRUIT!','So',size=190,s='fanfare'); K(11,'Listen','LISTEN','keep',size=160,s='bell'); K(11,'keep','KEEP IT','and',size=160,s='harp'); K(11,'do','DO IT!',size=190,s='fanfare')""")
D['g54']=dict(name='G1 5.4 The Golden Rule',font='luckiest',fs=0.96,paper='puff',ink=(150,50,30),deep=(150,50,40),edge=(255,232,130),tcol='red',grad=((255,255,255),(255,246,170),(255,206,40)),tc=[(240,110,90),(255,214,70),(90,180,230)],tr4=['dots','sunray','blocks','bubbles'],trs={3:'heart',5:'star',8:'swirl'},seed=5404,
 shots=R11,ititle=('The Golden Rule?!','Jesus on the mountain'),otitle=('Be Kind First','Today is your mission'),ibg='s2a1',obg='s8a1',
 labels={'ru':('One rule','📏','orange'),'mo':('On the mountain','⛰️','green',54),'bl':('Blessed are...','💛','orange'),'bi':('Look at the birds!','🐦','blue',54),'go':('The golden rule','⭐','orange',54),'ho':('How does it work?','🍪','purple',54),'ky':('Kyrillos','🏖️','red'),'hi':('Hi!','👋','green'),'fi':('Be nice first!','😊','blue'),'ma':('Like a map','🗺️','brown'),'mi':('Your mission','🎯','red')},
 bubs={'b1':('Do you want to build with me?','red',48,'l')},
 q=('What is the golden rule?','⭐'),qw='What',opts=[('Win every game','🏆','Win'),('Find some gold','💰','Find'),('Treat others like you want','😊','treat')],ok='Yes! Treat others well!',
 verse='Whatever you want men to do to you, do also to them.',vref='Matthew 7:12',vrw='Matthew',vsky=((150,50,40),(240,130,90),(255,236,160)),vemo=('⭐','💛','🐦','🤝'),hot=['want','do','them'],cap=CAPS['cream'],
 gfx="""
    T(1,'ru'); K(1,'one','ONE RULE!','that',size=150,s='ding'); K(1,'stop','STOP EVERY FIGHT?!','At',size=92,s='mystery'); K(1,'Golden','THE GOLDEN RULE!','Do',size=98,s='fanfare')
    T(2,'mo'); K(2,'big','A BIG CROWD!','So',size=124,s='crowd'); K(2,'mountain','UP THE MOUNTAIN','and',size=100,s='steps'); K(2,'listen','TO LISTEN',size=150,s='bell')
    T(3,'bl'); K(3,'kind','BLESSED ARE THE KIND','Blessed',size=82,s='harp'); K(3,'peace','PEACE!','They',size=180,s='voicebell'); K(3,'children','CHILDREN OF GOD!',size=100,s='fanfare')
    T(4,'bi'); K(4,'birds','THE BIRDS!','They',size=150,s='birds'); K(4,'worry',"THEY DON'T WORRY",'But',size=98,s='birds'); K(4,'feeds','GOD FEEDS THEM','And',size=108,s='harp'); K(4,'more','YOU ARE WORTH MORE!',size=86,s='voicebell')
    T(5,'go'); K(5,'golden','THE GOLDEN RULE','Whatever',size=100,s='found'); K(5,'want','WHAT YOU WANT...','do',size=104,s='ding'); K(5,'that','DO THAT TO THEM!','Simple',size=102,s='fanfare'); K(5,'strong','VERY STRONG!',size=136,s='thud')
    T(6,'ho'); K(6,'shares','SHARING?','Yes',size=150,s='pop'); K(6,'Yes','YES!','Then',size=210,s='ding'); K(6,'share','I SHARE!','Do',size=160,s='fanfare'); K(6,'laughs','LAUGHING AT ME?','No',size=102,s='mystery'); K(6,'No','NO!','Then',size=210,s='thud'); K(6,'laugh',"I DON'T LAUGH!",size=116,s='harp')
    T(7,'ky'); K(7,'castle','A SAND CASTLE!','It',size=116,s='dig'); K(7,'turn','HIS TURN!','And',size=150,s='ding'); K(7,'alone','ALL ALONE...',size=140,s='sadnote')
    T(8,'hi'); K(8,'want','WHAT WOULD I WANT?','And',size=90,s='mystery'); B(8,'Hi','b1','And',cx=0.45,cy=0.10,s='pop'); K(8,'ear','FROM EAR TO EAR!',size=104,s='fanfare')
    T(9,'fi'); K(9,'not','NOT KIND TO ME?','Do',size=102,s='sadnote'); K(9,'anyway','DO IT ANYWAY!','Jesus',size=124,s='bell'); K(9,'first','BE NICE FIRST!',size=124,s='fanfare')
    T(10,'ma'); K(10,'map','LIKE A MAP!','When',size=150,s='pageturn'); K(10,'follow','FOLLOW IT','And',size=150,s='steps'); K(10,'never','NEVER LOST!',size=136,s='voicebell')
    T(11,'mi'); K(11,'mission','YOUR MISSION!','Do',size=130,s='fanfare'); K(11,'one','ONE THING','that',size=150,s='ding'); K(11,'bag','CARRY A BAG','Give',size=130,s='pop'); K(11,'hug','GIVE A HUG','Say',size=136,s='harp'); K(11,'good','GOOD JOB!',size=150,s='crowd')""")
D['g61']=dict(name='G1 6.1S Blinded by the Light',font='titan',fs=0.9,paper='stone',lbl=(255,246,214),ink=(90,24,24),deep=(40,14,40),edge=(255,226,110),tcol='red',grad=((255,255,255),(255,248,190),(255,220,60)),tc=[(120,30,40),(255,220,90),(50,60,120)],tr4=['zoom','curt','swirl','blobs'],trs={5:'bloom',9:'sunray',10:'star'},seed=6101,
 shots=R11,ititle=('Blinded by the Light?!','Saul becomes Saint Paul'),otitle=('Jesus Can Change Anybody','God is not finished yet'),ibg='s4a1',obg='s10a1',
 labels={'fl':('Flash!','⚡','orange'),'sa':('Who is Saul?','❓','red'),'hi':('Hide!','🚪','navy'),'ro':('On the road','🐎','brown'),'vo':('A voice!','☀️','orange'),'je':('I am Jesus','✨','blue'),'bl':('So dark','🖤','purple'),'th':('Three days','🙏','blue'),'an':('Brother Saul!','🤲','orange'),'pa':('Saint Paul!','✝️','red'),'ch':('Anybody can change','🌼','green',50)},
 bubs={'b1':('Who are You, Lord?','red',54,'l')},
 q=('What new name did Saul get?','✨',68),qw='What',opts=[('Peter','🎣','Peter'),('John','📖','John'),('Paul','✝️','Paul')],ok='Saint Paul!',
 verse='I am Jesus, whom you are persecuting.',vref='Acts 9:5',vrw='Acts',vsky=((40,14,40),(130,50,60),(255,226,130)),vemo=('⚡','❤️','✝️','🐎'),hot=['jesus'],cap=CAPS['wine'],
 gfx="""
    T(1,'fl'); K(1,'Flash','FLASH!','A',size=230,s='thunder'); K(1,'sun','BRIGHTER THAN THE SUN!','A',size=78,s='shimmer'); K(1,'see',"HE CAN'T SEE!",'And',size=124,s='mystery'); K(1,'Saul','SAUL! SAUL!',size=150,s='voicebell')
    T(2,'sa'); K(2,'Saul','WHO IS SAUL?','He',size=130,s='mystery'); K(2,'smart','VERY SMART','But',size=140,s='ding'); K(2,'angry','SO ANGRY!','He',size=150,s='rumble')
    T(3,'hi'); K(3,'house','HOUSE TO HOUSE!','and',size=104,s='knock'); K(3,'prison','TO PRISON!','Everybody',size=136,s='click'); K(3,'Hide','HIDE!',size=210,s='run')
    T(4,'ro'); K(4,'riding','GALLOP!','Damascus',size=170,s='gallop'); K(4,'flash','FLASH!','The',size=220,s='thunder'); K(4,'fell','HE FELL!',size=170,s='thud')
    T(5,'vo'); K(5,'Saul','SAUL, SAUL...','why',size=130,s='voicebell'); B(5,'Who','b1','he',cx=0.24,cy=0.22,s='mystery'); K(5,'Jesus','I AM JESUS.',size=136,s='voicebell')
    T(6,'je'); K(6,'alive','HE IS ALIVE!','And',size=140,s='fanfare'); K(6,'Him','IT HURTS HIM, TOO','Saul',size=98,s='harp'); K(6,'shaking','HE WAS SHAKING','Lord',size=104,s='mystery'); K(6,'do','WHAT SHALL I DO?',size=102,s='harp')
    T(7,'bl'); K(7,'dark','DARK!','He',size=190,s='mystery'); K(7,'blind','BLIND!','So',size=180,s='sadnote'); K(7,'hand','HAND IN HAND',size=124,s='steps')
    T(8,'th'); K(8,'three','3 DAYS','he',size=170,s='tick'); K(8,'eat','NO FOOD','and',size=150,s='pop'); K(8,'drink','NO WATER','He',size=140,s='waterdrop'); K(8,'prayed','HE PRAYED','He',size=150,s='harp'); K(8,'sorry','SO SORRY',size=150,s='sadnote')
    T(9,'an'); K(9,'dangerous','DANGEROUS?!','But',size=124,s='thunder'); K(9,'obeyed','HE OBEYED','He',size=140,s='ding'); K(9,'Brother','BROTHER SAUL!',size=116,s='voicebell')
    T(10,'pa'); K(10,'see','HE COULD SEE!','Saul',size=124,s='shimmer'); K(10,'name','A NEW NAME!','Saint',size=136,s='mystery'); K(10,'Paul','SAINT PAUL!','And',size=150,s='fanfare'); K(10,'world','THE WHOLE WORLD!',size=102,s='crowd')
    T(11,'ch'); K(11,'anybody','ANYBODY!','The',size=160,s='fanfare'); K(11,'boy','THE ANGRY BOY','The',size=116,s='pop'); K(11,'girl','THE MEAN GIRL','So',size=116,s='pop'); K(11,'Pray','PRAY FOR HIM!','God',size=124,s='bell'); K(11,'finished','GOD IS NOT FINISHED!',size=84,s='voicebell')""")
D['g62']=dict(name='G1 6.2S Fire on His Head',font='bungee',fs=0.72,paper='glass',ink=WH,deep=(16,30,96),edge=(255,206,80),tcol='blue',grad=((255,255,255),(255,232,130),(255,140,30)),tc=[(26,50,140),(255,150,40),(190,40,50)],tr4=['star','wings','flip','blocks'],trs={5:'bloom',6:'zoom',10:'sunray'},seed=6202,
 shots=R11,ititle=('Fire on His Head?!','The twelve apostles'),otitle=('Be a Little Apostle','Tell a friend about Jesus'),ibg='s2a1',obg='s10a1',
 labels={'hi':('Locked!','🔒','navy'),'fr':('The friends of Jesus','🐟','blue',50),'go':('Wait for Him','☁️','orange'),'wa':('They prayed','🙏','purple'),'fi':('Whoosh!','🔥','red'),'pe':('No more hiding!','🚪','orange',54),'la':('My language!','🗣️','green'),'th':('3000 people!','💧','teal'),'eg':('Into the world','🌍','green'),'ne':('Never alone','🕊️','blue'),'li':('A little apostle','👋','red',54)},
 bubs={'b1':('Jesus is risen!','orange',58,'l')},
 q=('Who came to Egypt?','🌴'),qw='Who',opts=[('Saint Thomas','🐘','Thomas'),('Saint Peter','🔑','Peter'),('Saint Mark','🦁','Mark')],ok='Saint Mark!',
 verse='Go therefore, and make disciples of all the nations.',vref='Matthew 28:19',vrw='Matthew',vsky=((16,30,96),(60,90,190),(255,200,110)),vemo=('🔥','🌍','🕊️','⛪'),hot=['go','disciples','nations'],cap=CAPS['navy'],
 gfx="""
    T(1,'hi'); K(1,'Twelve','12 MEN','The',size=170,s='mystery'); K(1,'locked','LOCKED!','They',size=180,s='click'); K(1,'afraid','SO AFRAID!','But',size=150,s='mystery'); K(1,'world','THE WHOLE WORLD!','What',size=102,s='fanfare')
    T(2,'fr'); K(2,'Fishermen','FISHERMEN','and',size=136,s='splash'); K(2,'tax','A TAX MAN','Not',size=140,s='coins'); K(2,'kings','NOT KINGS','Not',size=140,s='pop'); K(2,'heroes','NOT HEROES','Just',size=136,s='pop'); K(2,'me','LIKE YOU AND ME!',size=104,s='chime')
    T(3,'go'); K(3,'heaven','UP TO HEAVEN!','But',size=124,s='shimmer'); K(3,'Wait','WAIT...','I',size=170,s='tick'); K(3,'Holy','THE HOLY SPIRIT!','And',size=104,s='voicebell'); K(3,'world','THE WHOLE WORLD!',size=102,s='fanfare')
    T(4,'wa'); K(4,'prayed','THEY PRAYED','together',size=130,s='harp'); K(4,'One','1 DAY...','Two',size=150,s='tick'); K(4,'Two','2 DAYS...','Ten',size=150,s='tick'); K(4,'Ten','10 DAYS!',size=160,s='tick')
    T(5,'fi'); K(5,'whoosh','WHOOSH!','A',size=200,s='coldwind2'); K(5,'flames','LITTLE FLAMES!','And',size=116,s='flames'); K(5,'hurt',"IT DIDN'T HURT!",'The',size=108,s='chime'); K(5,'Holy','THE HOLY SPIRIT!',size=104,s='fanfare')
    T(6,'pe'); K(6,'Click','CLICK!','Peter',size=200,s='click'); K(6,'hiding','NO MORE HIDING!','He',size=106,s='fanfare'); B(6,'Jesus','b1','He',cx=0.24,cy=0.22,s='bell'); K(6,'Lord','HE IS THE LORD!',size=110,s='crowd')
    T(7,'la'); K(7,'ears','WHAT?!','I',size=92,s='boing',cx=0.47,dy=30); K(7,'language','MY LANGUAGE!','And',size=92,s='pop',cx=0.47,dy=30); K(7,'mine','AND MINE!','And',size=92,s='pop',cx=0.47,dy=30); K(7,'miracle','A MIRACLE!',size=92,s='fanfare',cx=0.47,dy=30)
    T(8,'th'); K(8,'three','3000!','Three',size=210,s='splash'); K(8,'birthday','THE BIRTHDAY!','Happy',size=124,s='fanfare'); K(8,'Happy','HAPPY BIRTHDAY, CHURCH!',size=72,s='crowd'); CFT(8,'Happy',cy=0.85)
    T(9,'eg'); K(9,'Thomas','THOMAS: INDIA','Saint',size=112,s='sail'); K(9,'Peter','PETER: ROME','Saint',size=124,s='steps'); K(9,'Mark','MARK: EGYPT!','And',size=124,s='fanfare'); K(9,'our','OUR CHURCH!',size=136,s='churchbell')
    T(10,'ne'); K(10,'never','NEVER ALONE!','The',size=130,s='harp'); K(10,'words','HE GAVE THEM WORDS','and',size=88,s='ding'); K(10,'strong','STRONG!','And',size=170,s='thud'); K(10,'you','HE IS IN YOU!',size=130,s='voicebell')
    T(11,'li'); K(11,'Invite','COME WITH ME!','Tell',size=120,s='pop'); K(11,'story','TELL A STORY','Be',size=120,s='pageturn'); K(11,'kind','BE SO KIND!','that',size=136,s='chime'); K(11,'why','WHY?',size=200,s='fanfare')""")
run(D)
