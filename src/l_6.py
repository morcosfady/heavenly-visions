import sys; sys.path.insert(0,'/root/g1'); from kit2 import *
D={}
D['g63']=dict(name='G1 6.3 It Was Just Water',font='dynapuff',fs=0.96,paper='scallop',ink=(110,24,50),deep=(84,16,40),edge=(255,220,130),tcol='red',grad=((255,255,255),(255,240,190),(255,200,80)),tc=[(130,30,60),(255,214,120),(110,130,60)],tr4=['curt','drip','flip','dots'],trs={4:'heart',7:'swirl',9:'sunray'},seed=6301,
 shots=R11,ititle=('It Was Just Water?!','The wedding in Cana'),otitle=('Do What He Says','Tell Jesus when you are empty'),ibg='s2a1',obg='s9a1',
 labels={'ja':('Six stone jars','🏺','brown'),'we':('The wedding','💍','red'),'em':('Oh no!','😟','purple'),'ma':('Saint Mary sees','💙','blue'),'do':('Do it!','👉','orange'),'fi':('To the top!','💧','blue'),'wa':('What? Water?!','😳','green'),'be':('The best wine!','🍷','red'),'mi':('The first miracle','✨','orange',54),'bl':('The greatest gift','❤️','red',54),'te':('Tell Jesus','🙏','blue')},
 bubs={'b1':('They have no wine.','blue',54,'r'),'b2':('Mmm!','purple',70,'r')},
 q=('What did Jesus put into the cups?','🏺',64),qw='What',opts=[('Milk','🥛','Milk'),('Apple juice','🧃','Apple'),('The best wine','🍷','wine')],ok='The best wine!',
 verse='This is My body which is given for you; do this in remembrance of Me.',vref='Luke 22:19',vrw='Luke',vsky=((84,16,40),(170,70,70),(255,226,160)),vemo=('🏺','🍷','❤️','✨'),hot=['body','given','remembrance'],cap=CAPS['wine'],
 gfx="""
    T(1,'ja'); K(1,'water','JUST WATER!','But',size=136,s='waterdrop'); K(1,'impossible','IMPOSSIBLE!','Can',size=136,s='mystery'); K(1,'smell','SNIFF! SNIFF!','Its',size=124,s='pop'); K(1,'not','NOT WATER ANYMORE!',size=90,s='fanfare')
    T(2,'we'); K(2,'music','MUSIC!','and',size=160,s='harp'); K(2,'dancing','DANCING!','and',size=150,s='claps'); K(2,'food','SO MUCH FOOD!','And',size=116,s='pop'); K(2,'Jesus','JESUS IS HERE!',size=124,s='voicebell')
    T(3,'em'); K(3,'worried','OH, NO!','Oh',size=180,s='sadnote'); K(3,'finished','NO MORE WINE!','The',size=120,s='mystery'); K(3,'empty','EMPTY!','What',size=180,s='clink')
    T(4,'ma'); K(4,'first','WHO SAW IT FIRST?','Saint',size=94,s='mystery'); K(4,'Mary','SAINT MARY!','She',size=136,s='harp'); B(4,'They','b1',cx=0.45,cy=0.10,s='shh')
    T(5,'do'); K(5,'wonderful','LISTEN!','Whatever',size=160,s='bell'); K(5,'Whatever','WHATEVER HE SAYS...','do',size=88,s='ding'); K(5,'do','DO IT!',size=210,s='fanfare')
    T(6,'fi'); K(6,'six','SIX BIG JARS','made',size=124,s='thud'); K(6,'Splash','SPLASH!','They',size=180,s='splash'); K(6,'top','TO THE TOP!',size=136,s='chime')
    T(7,'wa'); K(7,'What','WHAT?','Water',size=200,s='boing'); K(7,'Water','WATER?!','But',size=180,s='waterdrop'); K(7,'obeyed','THEY OBEYED','They',size=124,s='ding'); K(7,'shaking','SHAKING HANDS',size=108,s='mystery')
    T(8,'be'); K(8,'sip','A SIP...','And',size=160,s='waterdrop'); B(8,'Mmm','b2','This',cx=0.45,cy=0.12,s='pop'); K(8,'best','THE BEST WINE!','Where',size=116,s='fanfare')
    T(9,'mi'); K(9,'knew','THEY KNEW!','Jesus',size=140,s='found'); K(9,'Jesus','JESUS DID IT!','miracle',size=130,s='voicebell'); K(9,'first','HIS FIRST MIRACLE!',size=94,s='fanfare')
    T(10,'bl'); K(10,'cup','THE CUP','This',size=150,s='clink'); K(10,'blood','THIS IS MY BLOOD','He',size=100,s='voicebell'); K(10,'liturgy','EVERY LITURGY','He',size=112,s='churchbell'); K(10,'Himself','HIMSELF!',size=170,s='harp')
    T(11,'te'); K(11,'empty','EMPTY?','when',size=170,s='sadnote'); K(11,'friend','NO FRIEND?','or',size=136,s='mystery'); K(11,'joy','NO JOY?','do',size=150,s='sadnote'); K(11,'Tell','TELL JESUS!','And',size=136,s='bell'); K(11,'says','DO WHAT HE SAYS',size=100,s='fanfare')""")
D['g64']=dict(name='G1 6.4 Walls of Water',font='ranchers',fs=1.06,paper='stone',lbl=(232,248,255),ink=(12,60,110),deep=(6,50,90),edge=(255,230,110),tcol='blue',grad=((255,255,255),(210,246,255),(70,200,240)),tc=[(10,90,150),(90,210,230),(255,214,120)],tr4=['zoom','bubbles','swirl','blobs'],trs={5:'blocks',8:'curt',10:'drip'},seed=6404,
 shots=R11,ititle=('Walls of Water?!','Moses and the Red Sea'),otitle=('God Can Make a Way','Do not be afraid'),ibg='s8a1',obg='s11a1',
 labels={'wa':('A wall of water!','🌊','blue',54),'sl':('Slaves in Egypt','⛓️','brown'),'go':('Free!','🐑','green'),'fi':('God goes first','🔥','orange'),'ch':('600 chariots!','🐎','red'),'no':('No way out!','😱','purple'),'mo':('Moses','🪵','red'),'op':('It opened!','✨','blue'),'dr':('Dry ground','🐠','teal'),'sa':('Saved!','🙌','orange'),'si':('We still sing it','🎵','purple')},
 bubs={'b1':('Do not be afraid!','red',56,'r')},
 q=('How did the people cross the sea?','🌊',66),qw='How',opts=[('By boat','⛵','boat'),('By bridge','🌉','bridge'),('God opened the sea','✨','God')],ok='God opened the sea!',
 verse='I will sing to the Lord, for He has triumphed gloriously!',vref='Exodus 15:1',vrw='Exodus',vsky=((6,50,90),(40,140,180),(255,234,170)),vemo=('🌊','🎵','🐠','🔥'),hot=['sing','triumphed','gloriously'],cap=CAPS['navy'],
 gfx="""
    T(1,'wa'); K(1,'sea','THE SEA STANDS UP!','like',size=92,s='wave'); K(1,'right','ON THE RIGHT!','a',size=116,s='wave'); K(1,'left','ON THE LEFT!','a',size=120,s='wave'); K(1,'How','HOW?!',size=210,s='mystery')
    T(2,'sl'); K(2,'slaves','SLAVES','They',size=170,s='thud'); K(2,'cried','THEY CRIED TO GOD','So',size=96,s='sadnote'); K(2,'Moses','GOD SENT MOSES','Let',size=108,s='bell'); K(2,'Let','LET MY PEOPLE GO!',size=98,s='thunder')
    T(3,'go'); K(3,'Go','GO!','What',size=230,s='fanfare'); K(3,'Grandmas','GRANDMAS!','babies',size=136,s='steps'); K(3,'babies','BABIES!','sheep',size=150,s='pop'); K(3,'sheep','SHEEP AND GOATS!','Everybody',size=104,s='baa'); K(3,'free','FREE!',size=210,s='crowd')
    T(4,'fi'); K(4,'cloud','IN THE DAY: A CLOUD','And',size=88,s='shimmer'); K(4,'fire','AT NIGHT: FIRE!','They',size=112,s='flames'); K(4,'never','NEVER LOST',size=140,s='harp')
    T(5,'ch'); K(5,'changed','HE CHANGED HIS MIND','Bring',size=88,s='mystery'); K(5,'hundred','600!','The',size=230,s='gallop'); K(5,'shaking','RUMBLE!',size=170,s='rumble')
    T(6,'no'); K(6,'Behind','BEHIND: SOLDIERS!','In',size=96,s='gallop'); K(6,'front','IN FRONT: THE SEA!','No',size=94,s='sea'); K(6,'No','NO WAY OUT!','Moses',size=140,s='thunder'); K(6,'What','WHAT DO WE DO?!',size=104,s='crowd')
    T(7,'mo'); B(7,'Do','b1','Stand',cx=0.45,cy=0.10,s='bell'); K(7,'Stand','STAND STILL','and',size=140,s='ding'); K(7,'fight','GOD WILL FIGHT FOR YOU!',size=78,s='voicebell')
    T(8,'op'); K(8,'rod','HE LIFTED HIS ROD','And',size=98,s='swell'); K(8,'wind','A STRONG WIND!','all',size=112,s='coldwind2'); K(8,'Whoosh','WHOOSH!','And',size=180,s='coldwind2'); K(8,'opened','IT OPENED!',size=150,s='fanfare')
    T(9,'dr'); K(9,'Step','STEP, STEP, STEP','The',size=110,s='steps'); K(9,'dry','DRY!','Maybe',size=210,s='pop'); K(9,'fish','HI, FISH!','And',size=160,s='waterdrop'); K(9,'other','THE OTHER SIDE!',size=108,s='chime')
    T(10,'sa'); K(10,'splash','SPLASH!','The',size=190,s='crash'); K(10,'saved','GOD SAVED THEM!','And',size=108,s='fanfare'); K(10,'free','FREE!',size=210,s='crowd')
    T(11,'si'); K(11,'sang','THEY SANG!','and',size=150,s='harp'); K(11,'church','IN CHURCH TODAY!','And',size=102,s='churchbell'); K(11,'problem','A BIG PROBLEM?','and',size=112,s='mystery'); K(11,'God','GOD MAKES A WAY!',size=102,s='fanfare')""")
D['g65']=dict(name='G1 6.5 One Small Stone',font='bowlby',fs=0.84,paper='comic',lbl=(255,244,206),ink=(150,40,10),deep=(90,30,10),edge=(255,214,70),tcol='orange',grad=((255,255,255),(255,236,140),(255,150,30)),tc=[(210,80,30),(255,200,60),(70,150,210)],tr4=['blocks','zoom','star','blobs'],trs={4:'leafs',8:'bubbles',10:'swirl'},seed=6505,
 shots=R11,ititle=('One Small Stone?!','David and Goliath'),otitle=('My God Is So Great','Be brave in His name'),ibg='s9a1',obg='s11a1',
 labels={'bo':('Boom! Boom!','👣','red'),'go':('Goliath','🗡️','brown'),'fo':('40 days','⛺','navy'),'da':('David','🧀','green'),'hi':('I will fight him!','✊','red',54),'li':('A lion and a bear','🦁','orange',52),'ar':('Too big!','🛡️','purple'),'fi':('Five stones','🪨','blue'),'na':('In His name','✨','orange'),'ru':('Run, David!','💨','red'),'yo':('Your giant','👤','navy')},
 bubs={'b1':('Ha ha ha!','brown',70,'r'),'b2':('No, thank you!','green',60,'r')},
 q=('How many stones did David need?','🪨',66),qw='How',opts=[('Five stones','🖐️','Five'),('100 stones','⛰️','hundred'),('Just one','☝️','just')],ok='Just one stone!',
 verse='But I come to you in the name of the Lord of hosts.',vref='1 Samuel 17:45',vrw='First',vsky=((90,30,10),(210,110,50),(255,230,150)),vemo=('🪨','🛡️','✨','🐑'),hot=['name','lord','hosts'],cap=CAPS['black'],
 gfx="""
    T(1,'bo'); K(1,'Boom','BOOM!','The',size=220,s='thud'); K(1,'Goliath','GOLIATH!','He',size=170,s='rumble'); K(1,'tree','TALL AS A TREE HOUSE!','And',size=82,s='creak'); K(1,'stone','WITH A STONE?!',size=116,s='mystery')
    T(2,'go'); K(2,'giant','A GIANT!','He',size=170,s='thud'); K(2,'spear','A HEAVY SPEAR','and',size=116,s='clink'); K(2,'loud','A LOUD MOUTH','Send',size=120,s='toot'); B(2,'Ha','b1',cx=0.55,cy=0.10,s='rumble')
    T(3,'fo'); K(3,'morning','EVERY MORNING','And',size=112,s='toot'); K(3,'evening','EVERY EVENING','For',size=112,s='crickets'); K(3,'forty','40 DAYS!','And',size=170,s='tick'); K(3,'hid','HIDE!',size=200,s='run')
    T(4,'da'); K(4,'shepherd','A SHEPHERD BOY','His',size=108,s='baa'); K(4,'David','DAVID!','He',size=190,s='harp'); K(4,'bread','BREAD AND CHEESE',size=100,s='pop')
    T(5,'hi'); K(5,'laughing','LAUGHING AT GOD?!','Who',size=96,s='rumble'); K(5,'Nobody','NO WAY!','I',size=180,s='thud'); K(5,'fight','I WILL FIGHT HIM!',size=102,s='fanfare')
    T(6,'li'); K(6,'boy','ONLY A BOY?','I',size=130,s='mystery'); K(6,'lion','A LION!','and',size=170,s='rumble'); K(6,'bear','A BEAR!','And',size=170,s='rumble'); K(6,'helped','GOD HELPED ME!','He',size=116,s='voicebell'); K(6,'now','AND HE WILL NOW!',size=102,s='fanfare')
    T(7,'ar'); K(7,'Clank','CLANK! CLONK!','It',size=118,s='clink'); K(7,'big','TOO BIG!','David',size=170,s='boing'); B(7,'No','b2','And',cx=0.45,cy=0.10,s='pop')
    T(8,'fi'); K(8,'five','5 STONES','One',size=170,s='click'); K(8,'sling','HIS SLING','And',size=160,s='swell'); K(8,'God','AND GOD!',size=180,s='voicebell')
    T(9,'na'); K(9,'laughed','HA! HA!','Am',size=190,s='rumble'); K(9,'tall','DAVID STOOD TALL','You',size=100,s='bell'); K(9,'sword','A SWORD? A SPEAR?','But',size=98,s='clink'); K(9,'name','IN THE NAME OF THE LORD!',size=74,s='fanfare')
    T(10,'ru'); K(10,'ran','RUN!','He',size=220,s='run'); K(10,'Round','ROUND AND ROUND!','Whoosh',size=102,s='swell'); K(10,'Whoosh','WHOOSH!','Bonk',size=180,s='coldwind2'); K(10,'Bonk','BONK!','And',size=220,s='boing'); K(10,'Boom','BOOM!',size=230,s='crash')
    T(11,'yo'); K(11,'great','HIS GOD IS GREAT!','What',size=100,s='fanfare'); K(11,'dark','THE DARK?','A',size=150,s='mystery'); K(11,'test','A TEST?','A',size=170,s='tick'); K(11,'mean','A MEAN WORD?','Say',size=124,s='sadnote'); K(11,'Say','SAY IT!','I',size=190,s='bell'); K(11,'name','IN HIS NAME!',size=136,s='fanfare')""")
D['g66']=dict(name='G1 6.6 Bread for My Enemy',font='sniglet',fs=1.0,paper='halfmoon',ink=WH,deep=(34,60,70),edge=(255,222,150),tcol='teal',grad=((255,255,255),(255,240,200),(255,190,90)),tc=[(70,120,110),(240,190,110),(60,90,150)],tr4=['leafs','wings','dots','curt'],trs={5:'sunray',7:'heart',10:'flip'},seed=6606,
 shots=R11,ititle=('Bread for My Enemy?!','The story of Saint Pachomius'),otitle=('Love Your Enemies','Your love can change a life'),ibg='s2a1',obg='s9a1',
 labels={'br':('Bread for soldiers?','🍞','orange',52),'pa':('Pachomius','👤','brown'),'so':('Be a soldier!','🪖','red'),'pr':('In prison','🔒','navy'),'kn':('Knock, knock','🚪','orange'),'wh':('Who are they?','😮','teal'),'je':('Jesus said it','💛','orange'),'fi':('His first prayer','🙏','navy',54),'fr':('Free!','☀️','green'),'mo':('One family','⛪','brown'),'sh':('Share!','🥪','red')},
 bubs={'b1':('They are Christians.','green',52,'l')},
 q=('What did the Christians bring?','🍞',68),qw='What',opts=[('Big swords','⚔️','swords'),('Angry words','😠','Angry'),('Bread and love','🍞','bread')],ok='Bread and love!',
 verse='Love your enemies, and pray for those who persecute you.',vref='Matthew 5:44',vrw='Matthew',vsky=((34,60,70),(90,150,140),(255,232,180)),vemo=('🍞','❤️','🙏','🌴'),hot=['love','enemies','pray'],cap=CAPS['cream'],
 gfx="""
    T(1,'br'); K(1,'mean','SOMEBODY IS MEAN?','What',size=94,s='sadnote'); K(1,'hit','HIT BACK?','One',size=150,s='thud'); K(1,'bread','THEY GAVE BREAD!','to',size=100,s='found'); K(1,'Really','REALLY!',size=180,s='fanfare')
    T(2,'pa'); K(2,'Egypt','IN EGYPT','there',size=160,s='sea'); K(2,'Pachomius','PACHOMIUS','He',size=136,s='bell'); K(2,'never','NEVER HEARD HIS NAME',size=82,s='mystery')
    T(3,'so'); K(3,'took','THEY TOOK HIM!','You',size=116,s='run'); K(3,'fight','YOU WILL FIGHT!','And',size=112,s='thud'); K(3,'boat','ON A BOAT',size=150,s='sail')
    T(4,'pr'); K(4,'prison','A DARK PRISON','in',size=120,s='click'); K(4,'cold','COLD','They',size=180,s='coldwind'); K(4,'hungry','HUNGRY','And',size=170,s='creak'); K(4,'sad','SO SAD',size=170,s='sadnote')
    T(5,'kn'); K(5,'knock','KNOCK, KNOCK!','The',size=120,s='knock'); K(5,'bread','WARM BREAD!','and',size=130,s='chime'); K(5,'water','FRESH WATER!','They',size=124,s='splash'); K(5,'everybody','FOR EVERYBODY!',size=112,s='harp')
    T(6,'wh'); K(6,'Who','WHO ARE THEY?','They',size=120,s='mystery'); B(6,'Christians','b1',cx=0.32,cy=0.22,s='bell')
    T(7,'je'); K(7,'believe','THEY BELIEVE IN JESUS','And',size=82,s='voicebell'); K(7,'everybody','LOVE EVERYBODY!','Even',size=110,s='harp'); K(7,'enemies','EVEN ENEMIES!',size=124,s='fanfare')
    T(8,'fi'); K(8,'prayed','HE PRAYED','for',size=150,s='harp'); K(8,'help','IF YOU HELP ME...','I',size=102,s='crickets'); K(8,'serve','I WILL SERVE PEOPLE!',size=86,s='voicebell')
    T(9,'fr'); K(9,'heard','GOD HEARD HIM!','He',size=116,s='bell'); K(9,'free','FREE!','And',size=210,s='fanfare'); K(9,'baptized','BAPTIZED!','And',size=150,s='splash'); K(9,'promise','HE KEPT HIS PROMISE!',size=86,s='found')
    T(10,'mo'); K(10,'monk','A MONK','And',size=180,s='churchbell'); K(10,'house','A BIG HOUSE!','They',size=130,s='knock'); K(10,'prayed','THEY PRAYED','and',size=130,s='harp'); K(10,'family','LIKE ONE FAMILY!',size=104,s='voicebell')
    T(11,'sh'); K(11,'bread','A PIECE OF BREAD!','So',size=100,s='found'); K(11,'hit',"DON'T HIT BACK!",'Pray',size=108,s='thud'); K(11,'Pray','PRAY FOR HIM','Share',size=124,s='bell'); K(11,'Share','SHARE WITH HIM','Maybe',size=112,s='harp'); K(11,'life','CHANGE HIS LIFE!',size=104,s='fanfare')""")
D['g71']=dict(name='G1 7.1 Why a Lamb',font='mochiypop',fs=0.9,paper='ribbon',ink=WH,deep=(44,20,80),edge=(255,220,120),tcol='purple',grad=((255,255,255),(250,236,255),(206,150,255)),tc=[(80,40,140),(255,214,120),(200,60,70)],tr4=['flip','star','curt','crayon'],trs={3:'bloom',5:'heart',8:'sunray'},seed=7101,
 shots=R11,ititle=('Why a Lamb?!',"God's holy days"),otitle=('Jesus Is Our Passover','Make every holy day a happy day'),ibg='s2a1',obg='s10a1',
 labels={'fa':("God's favorite days",'📅','purple',50),'se':('Seven big feasts','🎉','orange',54),'pa':('1. Passover','🚪','red'),'la':('A perfect lamb','🐑','blue'),'me':('The Passover meal','🫓','brown',52),'je':('The real Lamb','✝️','orange'),'co':('Communion','🏆','red'),'pe':('2. Pentecost','🌾','orange'),'fi':('Like fire!','🔥','red'),'ar':('Every feast points to...','➡️','purple',48),'yo':('And you?','🍪','green')},
 bubs={'b1':('Daddy, tell us!','purple',56,'r')},
 q=('Who is our Passover Lamb?','🐑',68),qw='Who',opts=[('A little sheep','🐑','little'),('Moses','🪵','Moses'),('Jesus','✝️','Jesus')],ok='Jesus!',
 verse='For indeed Christ, our Passover, was sacrificed for us.',vref='1 Corinthians 5:7',vrw='First',vsky=((44,20,80),(120,60,150),(255,220,160)),vemo=('🐑','✝️','🌾','🔥'),hot=['christ','passover'],cap=CAPS['plum'] if 'plum' in CAPS else CAPS['wine'],
 gfx="""
    T(1,'fa'); K(1,'birthday','YOUR BIRTHDAY?','Did',size=116,s='fanfare'); K(1,'favorite','GOD HAS DAYS, TOO!','And',n=1,size=92,s='bell'); K(1,'Never','NEVER FORGET!',size=130,s='ding')
    T(2,'se'); K(2,'holy','HOLY!','And',size=200,s='voicebell'); K(2,'seven','7 FEASTS!','They',size=160,s='fanfare'); K(2,'sang','THEY SANG!','and',size=150,s='harp'); K(2,'two','LET US VISIT TWO!',size=102,s='steps')
    T(3,'pa'); K(3,'Passover','PASSOVER!','Do',size=150,s='bell'); K(3,'No','NO!','You',size=220,s='thud'); K(3,'night','ONE NIGHT...','something',size=130,s='mystery')
    T(4,'la'); K(4,'lamb','A LAMB','A',size=180,s='baa'); K(4,'perfect','PERFECT','And',size=160,s='chime'); K(4,'door','ON THE DOOR','And',size=130,s='knock'); K(4,'passed','HE PASSED OVER!','Everybody',size=110,s='wings'); K(4,'safe','SAFE!',size=200,s='harp')
    T(5,'me'); K(5,'bread','FLAT BREAD','and',size=140,s='pop'); K(5,'lamb','ROASTED LAMB','And',size=124,s='flames'); B(5,'Daddy','b1',cx=0.50,cy=0.10,s='pop')
    T(6,'je'); K(6,'picture','ONLY A PICTURE!','Because',size=110,s='pageturn'); K(6,'Who','WHO IS HE?','Jesus',size=150,s='mystery'); K(6,'Jesus','JESUS!','He',size=200,s='fanfare'); K(6,'cross','ON THE CROSS','to',size=130,s='bell'); K(6,'save','TO SAVE US ALL',size=116,s='voicebell')
    T(7,'co'); K(7,'Communion','COMMUNION!','Jesus',size=136,s='churchbell'); K(7,'Passover','OUR PASSOVER!','He',size=120,s='harp'); K(7,'forever','FOREVER!',size=170,s='voicebell')
    T(8,'pe'); K(8,'Pentecost','PENTECOST!','It',size=136,s='bell'); K(8,'fifty','50 DAYS!','The',size=170,s='tick'); K(8,'wheat','GOLDEN WHEAT','And',size=120,s='rustle'); K(8,'loaves','TWO WARM LOAVES!',size=100,s='found')
    T(9,'fi'); K(9,'whoosh','WHOOSH!','The',size=190,s='coldwind2'); K(9,'fire','LIKE FIRE!','The',size=160,s='flames'); K(9,'church','THE CHURCH IS BORN!',size=88,s='churchbell')
    T(10,'ar'); K(10,'planned','GOD PLANNED IT!','Every',size=112,s='mystery'); K(10,'arrow','LIKE AN ARROW','and',size=120,s='swell'); K(10,'Jesus','TO JESUS!',size=170,s='fanfare')
    T(11,'yo'); K(11,'church','GO TO CHURCH','We',size=124,s='churchbell'); K(11,'thank','SAY THANK YOU','And',size=120,s='harp'); K(11,'joy','SHARE YOUR JOY!','Maybe',size=110,s='fanfare'); K(11,'cookie','A COOKIE!',size=160,s='crunch')""")
D['g72']=dict(name='G1 7.2 His Hand Moved',font='chewy',fs=1.06,paper='clay',ink=WH,deep=(14,70,76),edge=(255,226,120),tcol='teal',grad=((255,255,255),(255,244,170),(255,204,50)),tc=[(20,120,126),(220,120,80),(255,220,130)],tr4=['blobs','drip','bubbles','crayon'],trs={6:'swirl',8:'heart',9:'bloom'},seed=7202,
 shots=R11,ititle=('His Hand Moved?!',"God's special day"),otitle=("God's Day Is for Love",'Go and do something good'),ibg='s7a1',obg='s10a1',
 labels={'ha':('The sick hand','✋','teal'),'re':('A day to rest','😴','blue'),'ru':('So many rules!','📜','red'),'hi':('He hid it','🧥','brown'),'wa':('They watched Him','👀','purple',54),'up':('Stand up!','☝️','orange'),'go':('Good or bad?','❓','navy'),'st':('Stretch it out!','💛','orange',54),'mo':('It moved!','🖐️','red'),'lo':('A day for love','❤️','red'),'su':('Sunday!','☀️','orange')},
 bubs={'b1':('Stretch out your hand.','orange',50,'l')},
 q=('What did Jesus tell the man?','✋',68),qw='What',opts=[('Go home','🏠','home'),('Hide your hand','🧥','Hide'),('Stretch out your hand','🖐️','stretch')],ok='Stretch out your hand!',
 verse='Is it lawful on the Sabbath to do good or to do evil, to save life or to kill?',vref='Mark 3:4',vrw='Mark',vsky=((14,70,76),(60,150,150),(255,230,160)),vemo=('🖐️','❤️','☀️','✨'),hot=['good','save','life'],cap=CAPS['mint'],
 gfx="""
    T(1,'ha'); K(1,'move',"IT DOESN'T MOVE",'He',size=106,s='creak'); K(1,'cup','NO CUP','He',size=170,s='clink'); K(1,'hug','NO HUG','And',size=170,s='sadnote'); K(1,'Jesus','JESUS LOOKS AT HIM!',size=86,s='mystery')
    T(2,'re'); K(2,'six','SIX DAYS','And',size=170,s='tick'); K(2,'seventh','DAY SEVEN','He',size=150,s='bell'); K(2,'rested','HE RESTED','So',size=150,s='lullaby'); K(2,'rest','REST!','and',size=190,s='lullaby'); K(2,'Him','WITH HIM',size=170,s='harp')
    T(3,'ru'); K(3,'carry',"DON'T CARRY!",'Dont',size=124,s='thud'); K(3,'walk',"DON'T WALK!",'Dont',size=130,s='thud'); K(3,'do',"DON'T DO THAT!",'They',size=110,s='thud'); K(3,'love','THEY FORGOT LOVE',size=100,s='sadnote')
    T(4,'hi'); K(4,'pray','JESUS WENT TO PRAY','And',size=92,s='steps'); K(4,'back','IN THE BACK','and',size=130,s='shh'); K(4,'hid','HE HID IT',size=150,s='rustle')
    T(5,'wa'); K(5,'watching','WATCHING...','Will',size=130,s='mystery'); K(5,'Today','TODAY?!','On',size=180,s='tick'); K(5,'catch','TO CATCH JESUS!',size=110,s='mystery')
    T(6,'up'); K(6,'knew','JESUS KNEW','And',size=140,s='ding'); K(6,'Stand','STAND UP!','Come',size=150,s='bell'); K(6,'middle','IN THE MIDDLE!','Everybody',size=116,s='steps'); K(6,'quiet','SO QUIET...',size=136,s='shh')
    T(7,'go'); K(7,'good','TO DO GOOD?','Or',n=1,size=130,s='bell'); K(7,'bad','OR BAD?','And',size=170,s='thud'); K(7,'nobody','NOBODY ANSWERED','Not',size=100,s='crickets'); K(7,'one','NOT ONE WORD',size=124,s='shh')
    T(8,'st'); K(8,'hard','HARD HEARTS','And',size=130,s='sadnote'); K(8,'love','FULL OF LOVE','Stretch',size=130,s='harp'); B(8,'Stretch','b1',cx=0.34,cy=0.22,s='voicebell')
    T(9,'mo'); K(9,'couldnt',"HE COULDN'T!",'For',size=124,s='creak'); K(9,'tried','HE TRIED!','And',size=160,s='mystery'); K(9,'One','1 FINGER!','Two',size=160,s='pop'); K(9,'Two','2 FINGERS!','All',size=150,s='pop'); K(9,'five','ALL FIVE!','It',size=170,s='fanfare'); K(9,'new','NEW!',size=220,s='crowd')
    T(10,'lo'); K(10,'hand','HER LITTLE HAND','Gods',size=110,s='harp'); K(10,'love','A DAY FOR LOVE','and',size=116,s='voicebell'); K(10,'good','DO GOOD!',size=170,s='fanfare')
    T(11,'su'); K(11,'Sunday','SUNDAY!','So',size=180,s='churchbell'); K(11,'church','GO TO CHURCH','Visit',size=124,s='churchbell'); K(11,'grandma','VISIT GRANDMA','Call',size=120,s='knock'); K(11,'sick','CALL A FRIEND','That',size=120,s='pop'); K(11,'happy','JESUS IS HAPPY!',size=110,s='fanfare')""")
run(D)
