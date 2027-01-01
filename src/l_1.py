import sys; sys.path.insert(0,'/root/g1'); from kit2 import *
D={}
D['g11']=dict(name='G1 1.1S Nayrouz',font='lilita',fs=1.04,paper='ribbon',ink=WH,deep=(84,10,26),edge=(255,214,110),tcol='red',grad=((255,255,255),(255,232,170),(240,176,60)),tc=[(170,24,46),(255,206,110),(255,246,228)],tr4=['curt','sunray','star','leafs'],trs={10:'bloom'},seed=1101,
 shots=R11,ititle=('The Secret of the Date','The Feast of Nayrouz'),otitle=('Love Jesus With All Your Heart','Like Saint Abanoub'),ibg='s2a1',obg='s10a1',
 labels={'da':('A little red date','🌴','red'),'na':('Happy New Year!','🎉','orange'),'ma':('The martyrs','🌿','green'),'ab':('Saint Abanoub','👦','blue'),'ch':('In church','⛪','purple'),'gi':('He gave it all','🧺','brown'),'mi':('Archangel Michael','👼','orange',52),'br':('So brave!','🦁','red'),'pr':('God was with him','🙏','navy',52),'cr':('A shining crown','👑','orange'),'se':('The secret','🌴','red')},
 bubs={'b1':('Jesus is enough!','brown',58,'l'),'b2':('Do not be afraid!','orange',56,'r'),'b3':('I love Jesus!','red',64,'l')},
 q=('What does the hard seed tell us about?','🌴',62),qw='What',opts=[('Their big houses','🏠','houses'),('Their new shoes','👟','shoes'),('Their strong faith','💪','faith')],ok='Strong faith!',
 verse='You shall love the Lord your God with all your heart,',vref='Deuteronomy 6:5',vrw='Deuteronomy',vsky=((84,10,26),(190,60,50),(255,206,130)),vemo=('❤️','🌴','👑','🌿'),hot=['love','heart'],cap=CAPS['wine'],
 gfx="""
    T(1,'da','Look'); K(1,'red','RED OUTSIDE','White',n=1,size=130,s='pop'); K(1,'White','WHITE INSIDE','And',size=130,s='pop'); K(1,'hard','A HARD SEED!','This',size=140,s='knock'); K(1,'secret','A SECRET STORY!',size=120,s='mystery')
    T(2,'na'); K(2,'Nayrouz','NAYROUZ!','It',size=180,s='fanfare'); K(2,'Happy','HAPPY NEW YEAR!','in',size=124,s='crowd'); CFT(2,'Happy',cy=0.8)
    T(3,'ma'); K(3,'loved','THEY LOVED JESUS','that',size=116,s='voicebell'); K(3,'whole','THEIR WHOLE LIFE',size=116,s='harp')
    T(4,'ab'); K(4,'twelve','ONLY 12!','His',size=170,s='pop'); K(4,'God','GOD WAS WITH HIM',size=110,s='voicebell')
    T(5,'ch'); K(5,'stay','STAY STRONG!',size=140,s='bell')
    T(6,'gi'); K(6,'All','ALL OF IT!','I',size=160,s='coins'); B(6,'I','b1',cx=0.16,cy=0.22,s='chime')
    T(7,'mi'); K(7,'somebody','WHO IS IT?','Archangel',size=150,s='mystery'); B(7,'Do','b2',cx=0.34,cy=0.22,s='wings')
    T(8,'br'); K(8,'big','BIG...','Abanoub',size=150,s='thud'); K(8,'small','SMALL...','But',size=110,s='pop'); B(8,'I','b3','And',cx=0.34,cy=0.22,s='fanfare')
    T(9,'pr'); K(9,'God','GOD HEALED HIM!','And',size=120,s='harp'); K(9,'brave','WE CAN BE BRAVE!',n=1,size=116,s='fanfare')
    T(10,'cr'); K(10,'heaven','IN HEAVEN!','With',size=150,s='voicebell'); K(10,'smile','SO HAPPY!',size=160,s='fanfare')
    T(11,'se'); K(11,'Red','RED = LOVE','White',size=140,s='ding'); K(11,'White','WHITE = A CLEAN HEART','And',size=96,s='ding'); K(11,'hard','THE SEED = ?','That',size=130,s='mystery'); K(11,'strong','STRONG FAITH!',size=136,s='fanfare')""")
D['g12']=dict(name='G1 1.2 He Only Spoke',font='paytone',fs=0.94,paper='glass',ink=WH,deep=(14,26,80),edge=(255,220,120),tcol='navy',grad=((255,255,255),(255,240,160),(255,190,40)),tc=[(20,40,110),(255,200,60),(50,180,190)],tr4=['blocks','wings','swirl','cloud'],trs={3:'sunray',8:'flip'},seed=1202,
 shots=R11,ititle=('He Only Spoke!','The creation of the world'),otitle=('Praise You, God!','You made it all'),ibg='s10a1',obg='s11a1',
 labels={'dk':('In the beginning','🌑','navy'),'pl':('God had a plan','✨','orange'),'d1':('Day 1','💡','orange'),'d2':('Day 2','☁️','blue'),'d3':('Day 3','🌴','green'),'d4':('Day 4','🌞','orange'),'d5':('Day 5','🐬','teal'),'d6':('Day 6','🦁','brown'),'pp':('Day 6','❤️','pink'),'d7':('Day 7','😌','purple'),'ps':('Praise God!','🙌','red')},
 bar=['💡','☁️','🌴','🌞','🐬','🦁','😌'],barc='orange',
 q=('How did God make the light?','💡'),qw='How',opts=[('With a match','🔥','match'),('With a battery','🔋','battery'),('With His word','✨','word')],ok='With His word!',
 verse='In the beginning, God created the heavens and the earth.',vref='Genesis 1:1',vrw='Genesis',vsky=((14,26,80),(30,120,180),(255,214,120)),vemo=('🌍','🌞','🐬','🌴'),hot=['God','created'],cap=CAPS['navy'],
 gfx="""
    T(1,'dk'); K(1,'dark','ALL DARK...','No',size=150,s='mystery'); K(1,'sun','NO SUN','No',size=130,s='pop'); K(1,'trees','NO TREES','No',size=130,s='pop'); K(1,'you','NO YOU!',n=1,size=170,s='boing')
    T(2,'pl'); K(2,'always','GOD WAS THERE','And',size=126,s='voicebell'); K(2,'hammer','NO HAMMER','He',size=130,s='knock'); K(2,'paint','NO PAINT','He',size=130,s='pop'); K(2,'spoke','HE ONLY SPOKE!',size=126,s='fanfare')
    T(3,'d1','That'); K(3,'light','LET THERE BE LIGHT!','And',size=104,s='mystery'); K(3,'light','LIGHT!','God',n=1,size=220,s='fanfare'); K(3,'day','DAY',size=160,s='ding',cx=0.25); K(3,'night','NIGHT',size=160,s='chime',cx=0.75); BAR(3,1,'That',tf='one')
    T(4,'d2'); K(4,'up','WATER UP!','and',size=140,s='coldwind2',dy=-420); K(4,'down','WATER DOWN!',size=130,s='sea'); BAR(4,2)
    T(5,'d3'); BAR(5,3); K(5,'Dry','DRY LAND!','Then',size=150,s='rumble'); K(5,'mountains','MOUNTAINS','flowers',size=130,s='thud'); K(5,'flowers','FLOWERS','tall',size=130,s='pop'); K(5,'tall','TALL, TALL TREES!',size=110,s='boing')
    T(6,'d4'); BAR(6,4); K(6,'sun','THE SUN!','And',size=150,s='chime',cx=0.26); K(6,'moon','THE MOON!','with',size=130,s='shh',cx=0.74); K(6,'stars','CAN YOU COUNT THEM?',size=92,s='sparkle')
    T(7,'d5','day'); BAR(7,5,'day',tf='splash'); K(7,'splash','SPLASH!','Dolphins',size=190,s='splash'); K(7,'tweet','TWEET, TWEET!','Birds',size=140,s='birds')
    T(8,'d6'); BAR(8,6); K(8,'Elephants','LONG NOSES!','Turtles',size=130,s='toot'); K(8,'Monkeys','MONKEYS!','And',size=150,s='boing'); K(8,'roar','ROAR!',size=220,s='thunder')
    T(9,'pp'); K(9,'special','VERY SPECIAL!','God',size=130,s='mystery'); K(9,'image','IN HIS IMAGE','And',size=130,s='voicebell'); K(9,'world','THE WHOLE WORLD!',size=116,s='harp')
    T(10,'d7'); K(10,'good','VERY GOOD!','And',size=160,s='fanfare'); K(10,'rested','GOD RESTED',size=140,s='lullaby'); BAR(10,7,'seven')
    T(11,'ps'); K(11,'wow','WOW!','We',size=180,s='pop'); K(11,'Praise','PRAISE YOU, GOD!','That',size=116,s='fanfare'); CFT(11,'Praise',cy=0.9); K(11,'praise','PRAISE!',n=1,size=180,s='crowd')""")
D['g13']=dict(name='G1 1.3 Teach Us To Pray',font='baloo',fs=1.02,paper='scroll',lbl=(255,246,222),ink=(40,40,96),deep=(20,30,90),edge=(255,220,130),tcol='blue',grad=((255,255,255),(255,240,180),(255,204,80)),tc=[(40,60,140),(255,210,110),(140,190,240)],tr4=['cloud','heart','wings','curt'],trs={7:'sunray',10:'drip'},seed=1303,
 shots=R11,ititle=('Teach Us to Pray!',"The Lord's Prayer"),otitle=('Our Father Is Listening','Talk to Him every day'),ibg='s1a1',obg='s7a1',
 labels={'mo':('On the mountain','🌙','navy'),'wa':('They were watching','👀','green',54),'as':('A treasure','🎁','orange'),'fa':('Our Father','❤️','red'),'ou':('One big family','👨‍👩‍👧‍👦','green'),'ho':('Hallowed be Your name','✨','orange',46),'ki':('Your kingdom come','☁️','blue',50),'br':('Our daily bread','🍞','brown'),'fo':('Forgive us','🤝','pink'),'de':('Deliver us','🛡️','navy'),'wh':('When do we pray?','⏰','purple',54)},
 bubs={'b1':("I'm sorry.",'green',60,'l'),'b2':('I forgive you!','red',56,'r'),'b3':('Father, help me!','blue',56,'l')},
 q=('Who taught us to say "Our Father"?','🙏',66),qw='Who',opts=[('A king','🤴','king'),('A teacher','🍎','teacher'),('Jesus','✨','Jesus')],ok='Jesus!',
 verse='Lord, teach us to pray.',vref='Luke 11:1',vrw='Luke',vsky=((20,30,90),(70,100,190),(255,214,140)),vemo=('🙏','🌙','⭐','🍞'),hot=['teach','pray'],cap=CAPS['cream'],
 gfx="""
    T(1,'mo'); K(1,'alone','ALL ALONE','He',size=140,s='crickets'); K(1,'Who','WHO IS HE TALKING TO?',size=84,s='mystery')
    T(2,'wa'); K(2,'peace','SO MUCH PEACE','I',size=120,s='harp'); K(2,'what','WHAT DO WE SAY?',size=116,s='mystery')
    T(3,'as'); K(3,'teach','TEACH US TO PRAY!','And',size=110,s='bell'); K(3,'treasure','A TREASURE!','A',size=150,s='found')
    T(4,'fa'); K(4,'Father','OUR FATHER','Wow',size=150,s='voicebell'); K(4,'stars','HE MADE THE STARS','Call',size=100,s='sparkle'); K(4,'loves','HE LOVES YOU!',size=136,s='harp')
    T(5,'ou'); K(5,'my','NOT "MY FATHER"','It',size=104,s='pop'); K(5,'our','"OUR FATHER!"','Because',size=130,s='ding'); K(5,'family','ONE BIG FAMILY!',size=120,s='crowd')
    T(6,'ho'); K(6,'holy','YOUR NAME IS HOLY','When',size=104,s='bell'); K(6,'share','SHARE','and',size=150,s='pop'); K(6,'kindly','BE KIND','people',size=150,s='chime'); K(6,'good','HE IS SO GOOD!',size=126,s='fanfare')
    T(7,'ki'); K(7,'want','I WANT WHAT YOU WANT','And',size=90,s='harp'); K(7,'heaven','IN HEAVEN!',size=160,s='voicebell')
    T(8,'br'); K(8,'hungry','GRRR! HUNGRY!','So',size=130,s='rumble'); K(8,'worry',"DON'T WORRY!",'We',size=136,s='pop'); K(8,'day','EVERY DAY',n=1,size=150,s='ding')
    T(9,'fo'); K(9,'Crash','CRASH!','He',size=200,s='crash'); B(9,'Im','b1','And',cx=0.45,cy=0.12,s='chime'); B(9,'I','b2','Thats',cx=0.62,cy=0.10,s='voicebell')
    T(10,'de'); K(10,'bad','WATCH OUT!','we',size=150,s='mystery',cx=0.32); B(10,'Father','b3','And',cx=0.30,cy=0.22,s='chime'); K(10,'holds','HE HOLDS US TIGHT!',size=100,s='harp',cx=0.36)
    T(11,'wh'); K(11,'morning','MORNING','Before',size=130,s='birds',cx=0.25,dy=-330); K(11,'Before','BEFORE WE EAT','In',size=84,s='ding',cx=0.25); K(11,'church','CHURCH','And',size=130,s='churchbell',cx=0.75,dy=-330); K(11,'bedtime','BEDTIME','Our',size=130,s='lullaby',cx=0.75); K(11,'always','HE IS ALWAYS LISTENING',size=86,s='voicebell')""")
D['g14']=dict(name='G1 1.4 Wake Up, Jesus!',font='luckiest',fs=0.98,paper='comic',lbl=(240,252,255),ink=(8,50,70),deep=(4,34,52),edge=(255,226,70),tcol='teal',grad=((255,255,255),(255,246,150),(255,214,20)),tc=[(8,84,96),(255,220,40),(200,240,246)],tr4=['drip','swirl','zoom','bubbles'],trs={8:'bloom',9:'cloud',11:'flip'},seed=1404,
 shots=R11,ititle=('Wake Up, Jesus!','The storm on the lake'),otitle=('Peace, Be Still','Jesus is in your boat'),ibg='s4a1',obg='s8a1',
 labels={'st':('A giant storm!','🌊','teal'),'ev':('A quiet evening','🌅','orange'),'sl':('Jesus was tired','😴','brown'),'wi':('Whoosh!','💨','blue'),'wa':('Water in the boat!','🪣','red',54),'wh':('Where is Jesus?','❓','red'),'pe':('Jesus stood up','✋','teal'),'qu':('So quiet...','⭐','navy'),'as':('Why so afraid?','❤️','orange'),'wo':('Who is this?','😮','green'),'sa':('Sandra, 6','🧸','purple')},
 bubs={'b1':('Teacher! Wake up!','blue',56,'l'),'b2':("Don't you trust Me?",'orange',56,'l'),'b3':('Jesus, please stay with me.','purple',46,'l')},
 q=('What did Jesus say to the storm?','🌊',68),qw='What',opts=[('Go faster!','🏎️','faster'),('Good night!','😴','night'),('Peace, be still!','✋','peace')],ok='Peace, be still!',
 verse='Who can this be, that even the wind and the sea obey Him!',vref='Mark 4:41',vrw='Mark',vsky=((4,34,52),(20,110,130),(190,236,220)),vemo=('🌊','⛵','💨','⭐'),hot=['wind','sea','obey'],cap=CAPS['teal'],
 gfx="""
    T(1,'st'); K(1,'Boom','BOOM!','Crash',size=220,s='thunder'); K(1,'Crash','CRASH!','A',size=220,s='crash'); K(1,'house','AS TALL AS A HOUSE!','And',size=92,s='wave'); K(1,'sleeping','SOMEBODY IS SLEEPING?!',size=84,s='mystery')
    T(2,'ev'); K(2,'quiet','SO QUIET','Jesus',size=150,s='gulls'); K(2,'other','TO THE OTHER SIDE!',size=104,s='ding')
    T(3,'sl'); K(3,'tired','VERY TIRED','He',size=140,s='lullaby'); K(3,'asleep','ZZZ...',size=170,s='shh')
    T(4,'wi'); K(4,'whoosh','WHOOSH!','The',size=200,s='coldwind'); K(4,'Stronger','STRONGER!','And',size=150,s='coldwind2'); K(4,'stronger','STRONGER!','The',n=1,size=190,s='coldwind2'); K(4,'up','UP!','and',size=180,s='wave',dy=-420); K(4,'down','DOWN!','and',size=180,s='wave'); K(4,'up','UP!','and',n=1,en=3,size=180,s='wave',dy=-420); K(4,'down','DOWN!',n=1,size=180,s='splash')
    T(5,'wa'); K(5,'Splash','SPLASH!','Water',size=200,s='splash'); K(5,'Get','GET IT OUT!','they',size=150,s='crowd'); K(5,'scared','REALLY SCARED!',size=130,s='thunder')
    T(6,'wh'); K(6,'sleeping','STILL SLEEPING?!','Teacher',size=116,s='mystery'); B(6,'Teacher','b1','Dont',cx=0.24,cy=0.22,s='boing'); K(6,'drown','HELP!',size=200,s='thunder')
    T(7,'pe'); K(7,'Peace','PEACE.','Be',size=200,s='voicebell'); K(7,'Be','BE STILL.',size=180,s='harp')
    T(8,'qu'); K(8,'No','NO WIND','No',size=140,s='shh'); K(8,'No','NO WAVES','Shh',n=1,size=140,s='shh'); K(8,'Shh','SHH...','Only',size=190,s='shh')
    T(9,'as'); B(9,'Dont','b2',cx=0.27,cy=0.22,s='chime')
    T(10,'wo'); K(10,'wide','WOW!','Who',size=200,s='pop'); K(10,'wind','WIND AND SEA!','listen',size=124,s='coldwind2'); K(10,'listen','THEY LISTEN TO HIM!',size=96,s='fanfare')
    T(11,'sa'); K(11,'Boom','BOOM!','She',size=190,s='thunder',cx=0.25); B(11,'Jesus','b3','And',cx=0.30,cy=0.22,s='chime'); K(11,'quiet','A QUIET HEART',size=110,s='harp',cx=0.30)""")
D['g15']=dict(name="G1 1.5 Why Didn't They Bite?!",font='carter',fs=1.0,paper='stone',lbl=(240,228,204),ink=(60,34,10),deep=(20,30,34),edge=(255,180,70),tcol='brown',grad=((255,255,255),(255,226,160),(255,150,30)),tc=[(24,60,66),(240,140,30),(250,226,180)],tr4=['zoom','flip','curt','sunray'],trs={2:'bubbles',9:'bloom',10:'blobs'},seed=1505,
 shots=R11,ititle=("Why Didn't They Bite?!","Daniel in the lions' den"),otitle=('God Is With You','Even in the dark'),ibg='s2a1',obg='s9a1',
 labels={'sh':('Shh...','🦁','navy'),'da':('Daniel','📜','teal'),'le':('A good man','🏅','orange'),'je':('So jealous!','😠','green'),'pl':('A mean plan','🤫','purple'),'ru':('A new rule','📜','red'),'pr':('He prayed!','🙏','teal'),'sa':('The king was sad','😢','purple',54),'an':("God's angel",'👼','orange'),'ru2':('The king ran!','🏃','red'),'al':('Not one scratch!','🎉','green')},
 bubs={'b1':('Pray only to YOU, O king!','orange',48,'l'),'b2':('May your God save you!','red',50,'l'),'b3':('God kept me safe!','teal',56,'l')},
 q=('Who closed the mouths of the lions?','🦁',66),qw='Who',opts=[('The king','🤴','king'),('A zoo keeper','🧢','keeper'),("God's angel",'👼','angel')],ok="God's angel!",
 verse='Trust in Him at all times, you people.',vref='Psalm 62:8',vrw='Psalm',vsky=((20,40,46),(120,80,40),(255,190,90)),vemo=('🦁','🙏','👼','👑'),hot=['trust','times'],cap=CAPS['black'],
 gfx="""
    T(1,'sh'); K(1,'dark','VERY DARK...','And',size=140,s='mystery'); K(1,'Two','TWO EYES...','Four',size=130,s='click',cx=0.25); K(1,'Four','FOUR EYES...','Lions',size=120,s='click',cx=0.75); K(1,'Lions','LIONS!','And',size=210,s='thunder'); K(1,'afraid','IS HE AFRAID?',size=130,s='mystery')
    T(2,'da'); K(2,'prophet','A PROPHET','He',size=150,s='bell'); K(2,'words','THE WORDS OF GOD','And',size=108,s='harp')
    T(3,'le'); K(3,'honest','HONEST!','and',size=160,s='ding'); K(3,'leader','THE LEADER!',size=140,s='fanfare')
    T(4,'je'); K(4,'Grr','GRRR!','Lets',size=200,s='rumble'); K(4,'looked','THEY LOOKED...','and',size=120,s='tick'); K(4,'nothing','NOTHING!',size=190,s='boing')
    T(5,'pl'); K(5,'prays','HE PRAYS!','So',size=150,s='bell'); K(5,'mean','A MEAN PLAN!',size=130,s='mystery')
    T(6,'ru'); B(6,'everybody','b1','And',cx=0.34,cy=0.22,s='mystery'); K(6,'lions','TO THE LIONS!','And',size=140,s='thunder'); K(6,'signed','OH NO!',size=190,s='thud')
    T(7,'pr'); K(7,'No','NO WAY!','He',size=180,s='pop'); K(7,'prayed','HE PRAYED!','Three',size=150,s='voicebell'); K(7,'Three','3 TIMES A DAY!',size=126,s='bell')
    T(8,'sa'); K(8,'caught','CAUGHT HIM!','The',size=130,s='thud'); B(8,'may','b2',cx=0.52,cy=0.07,s='chime')
    T(9,'an'); K(9,'alone','NOT ALONE!','God',size=150,s='harp'); K(9,'angel','HIS ANGEL!','and',size=150,s='wings'); K(9,'shut','MOUTHS SHUT!',size=130,s='fanfare')
    T(10,'ru2','Early'); K(10,'eat',"HE COULDN'T EAT",'He',size=110,s='sadnote'); K(10,'sleep',"HE COULDN'T SLEEP",'Early',size=104,s='tick'); K(10,'Daniel','DANIEL!','And',size=180,s='crowd'); B(10,'O','b3',cx=0.28,cy=0.22,s='fanfare')
    T(11,'al'); K(11,'scratch','NOT ONE SCRATCH!','And',size=108,s='fanfare'); CFT(11,'scratch',cy=0.9); K(11,'living','THE LIVING GOD!',size=124,s='voicebell')""")
D['g16']=dict(name='G1 1.6 The Mountain Jumped?!',font='titan',fs=0.92,paper='wood',ink=WH,deep=(70,34,10),edge=(255,206,100),tcol='brown',grad=((255,255,255),(255,232,180),(255,170,50)),tc=[(150,80,30),(20,120,80),(255,200,110)],tr4=['leafs','curt','drip','blocks'],trs={6:'bloom',9:'sunray',10:'blobs'},seed=1606,
 shots=R11,ititle=('The Mountain Jumped?!','A true miracle in Egypt'),otitle=('Nothing Is Too Hard for God','A little faith is enough'),ibg='s4a1',obg='s11a1',
 labels={'mo':('A flying mountain?!','⛰️','brown',54),'po':('Pope Abraam','✝️','navy'),'ru':('The ruler','👑','green'),'ch':('Move it!','⛰️','red'),'fa':('Three days','🙏','navy'),'ma':('Saint Mary','💙','blue'),'si':('Simon the Tanner','🏺','brown',54),'ev':('Everybody came','👥','green'),'up':('Up it went!','☀️','orange'),'th':('Three times!','😱','red'),'go':('Only for God','✨','orange')},
 bubs={'b1':('Is that true?','green',60,'l'),'b2':('Do not be afraid!','blue',56,'r'),'b3':('Your God is great!','green',56,'r')},
 q=('How did they move the mountain?','⛰️',66),qw='How',opts=[('Shovels','⛏️','shovels'),('Big trucks','🚚','trucks'),('Faith and prayer','🙏','faith')],ok='Faith and prayer!',
 verse='If you have faith as a mustard seed, nothing will be impossible for you.',vref='Matthew 17:20',vrw='Matthew',vsky=((90,44,14),(220,110,50),(255,214,140)),vemo=('⛰️','🌱','🙏','☀️'),hot=['faith','nothing','impossible'],cap=CAPS['sand'],
 gfx="""
    T(1,'mo','But'); K(1,'No','NO!','Mountains',size=200,s='pop'); K(1,'big','TOO BIG!','and',size=150,s='thud'); K(1,'heavy','TOO HEAVY!','But',size=140,s='thud'); K(1,'jumped','IT JUMPED?!',size=150,s='rumble')
    T(2,'po'); K(2,'humble','HUMBLE','and',size=150,s='harp'); K(2,'kind','AND KIND',size=150,s='chime')
    T(3,'ru'); K(3,'tiny','A TINY SEED?','you',size=130,s='pop'); K(3,'move','MOVE A MOUNTAIN?','Is',size=108,s='rumble'); B(3,'Is','b1',cx=0.47,cy=0.13,s='mystery')
    T(4,'ch'); K(4,'true','IT IS TRUE.','Then',size=140,s='bell'); K(4,'Move','MOVE THAT MOUNTAIN!','Or',size=92,s='rumble'); K(4,'trouble','BIG TROUBLE!',size=140,s='thunder')
    T(5,'fa'); K(5,'three','3 DAYS','And',size=170,s='tick'); K(5,'shovels','NO SHOVELS!','He',size=130,s='dig'); K(5,'fast','FAST...','and',size=150,s='bell'); K(5,'pray','AND PRAY!',size=160,s='voicebell')
    T(6,'ma'); B(6,'Do','b2','she',cx=0.50,cy=0.08,s='harp'); K(6,'water','A MAN WITH WATER?',size=100,s='waterdrop')
    T(7,'si'); K(7,'one','ONLY ONE EYE','He',size=124,s='pop'); K(7,'poor','POOR','He',size=150,s='shh'); K(7,'shoes','HE FIXED SHOES','And',size=116,s='knock'); K(7,'saint','A SECRET SAINT!',size=120,s='found')
    T(8,'ev'); K(8,'one','ON ONE SIDE','with',size=120,s='gallop',cx=0.30); K(8,'other','ON THE OTHER SIDE','Simon',size=84,s='crowd',cx=0.70); K(8,'pray','LET US PRAY!',size=140,s='bell',dy=-430)
    T(9,'up'); K(9,'Lord','LORD, HAVE MERCY!','And',size=108,s='voicebell'); K(9,'rumble','RUMBLE!','The',size=190,s='rumble'); K(9,'sun','THE SUN UNDER IT!',size=100,s='fanfare')
    T(10,'th'); K(10,'Up','UP!','And',size=190,s='rumble',dy=-420); K(10,'Boom','BOOM!','Three',size=210,s='thunder'); K(10,'Three','3 TIMES!','Stop',size=170,s='thud'); K(10,'Stop','STOP! STOP!','shouted',size=150,s='boing'); B(10,'Your','b3',cx=0.68,cy=0.66,s='fanfare')
    T(11,'go'); K(11,'gold','NO GOLD!','No',size=150,s='coins',cx=0.66); K(11,'churches','FIX THE CHURCHES','And',size=100,s='churchbell',cx=0.66); K(11,'gone','WHERE IS SIMON?','He',size=104,s='mystery',cx=0.66); K(11,'God','ONLY FOR GOD',size=116,s='voicebell',cx=0.66)""")
D['g17']=dict(name='G1 1.7 Lazarus, Come Out!',font='grandstander',fs=1.04,paper='leaf',ink=(30,70,60),deep=(16,50,60),edge=(200,236,160),tcol='green',grad=((255,255,255),(255,244,200),(255,210,110)),tc=[(50,120,90),(250,220,150),(190,170,230)],tr4=['leafs','cloud','wings','bubbles'],trs={9:'sunray',10:'bloom',11:'star'},seed=1707,
 shots=R11,ititle=('Lazarus, Come Out!','The friend of Jesus'),otitle=('Jesus Has the Best Plan','He never forgets you'),ibg='s1a1',obg='s11a1',
 labels={'st':('Behind the stone','🪨','navy'),'fr':('Best friends','🏠','orange'),'si':('Very sick','🤒','red'),'wa':('He waited','⏳','purple'),'ma':('Martha','💚','green'),'re':('The life','✨','orange'),'cr':('Jesus cried','💧','blue'),'ca':('Take it away!','🪨','brown'),'cl':('A loud voice','📣','red'),'al':('Alive!','🎉','orange'),'pl':('Something bigger','💛','green',54)},
 bubs={'b1':('Lord, please come!','green',56,'l'),'b2':('Yes, Lord. I believe.','green',52,'l')},
 q=('What did Jesus say at the cave?','🪨',68),qw='What',opts=[('Good night!','😴','night'),('Go home!','🏠','home'),('Come out!','📣','come')],ok='Lazarus, come out!',
 verse='I am the resurrection and the life.',vref='John 11:25',vrw='John',vsky=((16,50,60),(90,160,140),(255,236,180)),vemo=('🌿','☀️','🕊️','🌷'),hot=['resurrection','life'],cap=CAPS['mint'],
 gfx="""
    T(1,'st'); K(1,'dark','DARK...','and',size=150,s='mystery'); K(1,'four','FOUR DAYS...','But',size=130,s='tick'); K(1,'call','A NAME!',size=170,s='mystery')
    T(2,'fr'); K(2,'Lazarus','LAZARUS','He',size=150,s='pop'); K(2,'best','A BEST FRIEND!','His',size=124,s='chime'); K(2,'Jesus','JESUS!',size=190,s='voicebell')
    T(3,'si'); K(3,'sick','VERY SICK!','His',size=140,s='sadnote'); K(3,'fast','FAST!','Lord',size=170,s='run'); B(3,'Please','b1',cx=0.40,cy=0.22,s='mystery')
    T(4,'wa'); K(4,'run','DID HE RUN?','No',size=130,s='run',cx=0.68); K(4,'No','NO.','He',size=170,s='pop',cx=0.68); K(4,'One','1 DAY...','Two',size=140,s='tick',cx=0.68); K(4,'Two','2 DAYS...','Why',size=140,s='tick',cx=0.68); K(4,'bigger','A BIGGER PLAN!',size=104,s='harp',cx=0.68)
    T(5,'ma'); K(5,'late','TOO LATE...','Lazarus',size=140,s='sadnote')
    T(6,'re'); K(6,'resurrection','THE RESURRECTION','life',size=96,s='voicebell'); K(6,'life','AND THE LIFE!','Do',size=130,s='harp'); B(6,'Yes','b2',cx=0.24,cy=0.22,s='chime')
    T(7,'cr'); K(7,'cried','HE CRIED, TOO','loved',size=124,s='waterdrop'); K(7,'loved','HE LOVED THEM SO MUCH',size=86,s='harp')
    T(8,'ca'); K(8,'Take','TAKE IT AWAY!','said',size=130,s='bell'); K(8,'four','4 DAYS?!','Still',size=160,s='mystery'); K(8,'rolled','ROLL... ROLL...',size=130,s='rumble')
    T(9,'cl'); K(9,'prayed','HE PRAYED','Then',size=140,s='harp'); K(9,'Lazarus','LAZARUS!','Come',size=170,s='voicebell'); K(9,'Come','COME OUT!',size=200,s='fanfare')
    T(10,'al'); K(10,'Step','STEP...','Step',size=130,s='thud'); K(10,'Step','STEP...','Step',n=1,en=2,size=150,s='thud'); K(10,'Step','STEP...','And',n=2,size=170,s='thud'); K(10,'alive','ALIVE!','Alive',size=180,s='fanfare'); K(10,'Alive','ALIVE!',n=1,size=230,s='crowd'); CFT(10,'Alive',n=1,cy=0.9)
    T(11,'pl'); K(11,'bigger','EVEN BIGGER!','So',size=140,s='fanfare'); K(11,'wait','WAITING?','remember',size=150,s='tick'); K(11,'forget',"HE DIDN'T FORGET YOU",'He',size=90,s='harp'); K(11,'best','THE BEST PLAN!',size=130,s='voicebell')""")
D['g18']=dict(name='G1 1.8 What Is Inside You?',font='fredoka',fs=1.02,paper='halfmoon',ink=WH,deep=(20,20,64),edge=(255,206,80),tcol='navy',grad=((255,255,255),(255,240,150),(255,186,30)),tc=[(24,26,84),(255,190,50),(255,240,200)],tr4=['star','dots','zoom','bubbles'],trs={3:'sunray',10:'bloom'},seed=1808,
 shots=R11,ititle=('What Is Inside You?','You are the light!'),otitle=('Shine for Jesus!','At home and everywhere'),ibg='s2a1',obg='s10a1',
 labels={'ja':('Two jars','🫙','navy'),'li':('The light inside','💡','orange'),'je':('The light of the world','☀️','orange',46),'ba':('When you were baptized','💧','blue',46),'yo':('You are the light!','✨','purple',54),'la':('A lamp up high','🪔','brown'),'ma':('Marina, 6','👧','orange'),'pe':('Peter','👦','red'),'bo':('She helped him','📚','green'),'al':('All together','🌟','navy'),'du':('Clean again','🧽','teal')},
 bubs={'b1':('Come, sit with me!','orange',56,'l'),'b2':("It was me. I'm sorry.",'red',52,'l')},
 bar=['🪑','☕','📚'],barc='orange',
 q=('Who makes us shine?','💡'),qw='Who',opts=[('The flashlight','🔦','flashlight'),('The moon','🌙','moon'),('Jesus in us','✨','Jesus')],ok='Jesus!',
 verse='You are the light of the world.',vref='Matthew 5:14',vrw='Matthew',vsky=((16,18,64),(70,60,150),(255,196,90)),vemo=('💡','🌟','🕯️','🌍'),hot=['light','world'],cap=CAPS['plum'],
 gfx="""
    T(1,'ja'); K(1,'Click','CLICK!','One',size=180,s='click'); K(1,'dark','STILL DARK','What',size=120,s='shh',cx=0.76); K(1,'difference','WHAT IS DIFFERENT?',size=100,s='mystery')
    T(2,'li'); K(2,'light','THE LIGHT INSIDE!','And',size=108,s='chime'); K(2,'jar','YOU ARE LIKE A JAR','So',n=1,size=96,s='pop'); K(2,'what','WHAT IS INSIDE YOU?',n=1,size=92,s='mystery')
    T(3,'je'); K(3,'light','I AM THE LIGHT','Where',size=116,s='voicebell',cx=0.64); K(3,'dark','NO MORE DARK!','He',size=116,s='chime',cx=0.64); K(3,'true','THE ONE TRUE GOD',size=96,s='fanfare',cx=0.64)
    T(4,'ba'); K(4,'water','INTO THE WATER','and',size=110,s='splash'); K(4,'oil','HOLY OIL','the',size=150,s='waterdrop'); K(4,'live','HE LIVES IN YOU!',size=116,s='voicebell')
    T(5,'yo'); K(5,'God','GOD LIVES IN YOU!','And',size=108,s='harp'); K(5,'You','YOU!','Yes',n=1,size=210,s='pop'); K(5,'Yes','YES, YOU!',size=180,s='fanfare')
    T(6,'la'); K(6,'basket','UNDER A BASKET?','No',size=110,s='mystery'); K(6,'silly','SILLY!','You',size=180,s='boing'); K(6,'high','UP HIGH!',size=170,s='ding')
    T(7,'ma'); K(7,'nobody','NOBODY...','Come',size=130,s='sadnote'); B(7,'Come','b1','said',cx=0.46,cy=0.10,s='chime'); K(7,'click','CLICK!',size=190,s='click'); BAR(7,1,'And',tf='click')
    T(8,'pe'); K(8,'broke','CRACK!','Nobody',size=170,s='clink'); B(8,'It','b2','Click',cx=0.26,cy=0.22,s='chime'); K(8,'Click','CLICK!',size=190,s='click'); BAR(8,2,'Click',tf='Click')
    T(9,'bo'); K(9,'helped','SHE HELPED!','Click',size=140,s='chime'); K(9,'Click','CLICK!',size=190,s='click'); BAR(9,3,'Click',tf='Click')
    T(10,'al'); K(10,'small','ONE LIGHT IS SMALL','But',size=96,s='shh'); K(10,'run','THE DARK RUNS AWAY!','And',size=92,s='run'); K(10,'good','OUR FATHER IS GOOD!',size=92,s='fanfare')
    T(11,'du'); K(11,'dusty','A LITTLE DUSTY?','We',size=116,s='scribble'); K(11,'sorry','WE SAY SORRY','and',size=130,s='chime'); K(11,'bright','BRIGHT AGAIN!',size=130,s='shimmer')""")
run(D)
