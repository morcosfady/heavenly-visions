import sys; sys.path.insert(0,'/root/g1'); from kit2 import *
D={}
D['g21']=dict(name='G1 2.1 Not Even One Fish',font='bowlby',fs=0.86,paper='wood',ink=WH,deep=(6,44,80),edge=(255,214,110),tcol='blue',grad=((255,255,255),(210,244,255),(90,200,255)),tc=[(10,90,140),(255,170,60),(190,236,246)],tr4=['drip','bubbles','zoom','curt'],trs={7:'blobs',10:'sunray'},seed=2101,
 shots=R11,ititle=('Not Even One Fish?!','Jesus calls the fishermen'),otitle=('At Your Word, Lord','Try one more time'),ibg='s2a1',obg='s10a1',
 labels={'ne':('An empty net','🕸️','blue'),'pe':('Simon Peter','😩','navy'),'je':('Jesus is here!','✨','orange'),'ch':('A church on the water','⛵','teal',50),'de':('Go to the deep!','🌊','blue'),'no':('Now?!','🤔','purple'),'fi':('So many fish!','🐟','teal'),'he':('Help!','⛵','red'),'kn':('Do not be afraid','❤️','orange'),'fo':('They followed Jesus','👣','green',54),'da':('David, 6','🚲','red')},
 bubs={'b1':('Because You say so, I will!','blue',50,'l'),'b2':('Do not be afraid!','orange',54,'r'),'b3':('Jesus, help me!','red',56,'l')},
 q=('Why did Peter let down the net again?','🐟',62),qw='Why',opts=[('He was hungry','😋','hungry'),('It was fun','🎉','fun'),('Jesus said so','✨','so')],ok='Jesus said so!',
 verse='Ask, and it will be given to you. Seek, and you will find.',vref='Matthew 7:7',vrw='Matthew',vsky=((6,44,80),(20,130,170),(255,206,130)),vemo=('🐟','⛵','🌊','🙏'),hot=['ask','seek','find'],cap=CAPS['navy'],
 gfx="""
    T(1,'ne','Look'); K(1,'wet','WET!','It',size=170,s='waterdrop'); K(1,'heavy','HEAVY!','And',size=160,s='thud'); K(1,'empty','EMPTY!','Not',size=190,s='mystery'); K(1,'Not','NOT ONE FISH!','And',size=130,s='sadnote')
    T(2,'pe'); K(2,'tired','SO TIRED','He',size=140,s='crickets'); K(2,'hungry','SO HUNGRY','He',size=140,s='rumble'); K(2,'sleep','ZZZ...',size=170,s='lullaby')
    T(3,'je'); K(3,'Jesus','JESUS!','And',size=190,s='voicebell'); K(3,'word','THE WORD OF GOD',size=116,s='harp')
    T(4,'ch'); K(4,'boat','A BOAT?','And',size=150,s='knock'); K(4,'church','A LITTLE CHURCH!',size=116,s='churchbell')
    T(5,'de'); K(5,'deep','GO DEEP!','He',size=150,s='sea'); K(5,'let','LET DOWN YOUR NETS',size=100,s='splash')
    T(6,'no'); K(6,'Now','NOW?!','In',size=190,s='boing'); K(6,'night','AT NIGHT!','Master',size=150,s='crickets'); K(6,'nothing','NOTHING!','But',size=160,s='sadnote'); B(6,'because','b1',cx=0.25,cy=0.22,s='chime')
    T(7,'fi'); K(7,'Splash','SPLASH!','Down',size=200,s='splash'); K(7,'pull','PULL!','It',size=180,s='thud'); K(7,'Pull','PULL! PULL!','It',n=1,size=170,s='thud'); K(7,'fish','FISH! FISH! FISH!','that',size=116,s='fanfare')
    T(8,'he'); K(8,'Help','HELP!','His',size=200,s='crowd'); K(8,'two','TWO BOATS!','They',size=140,s='ding'); K(8,'under','ALMOST UNDER!',size=126,s='splash')
    T(9,'kn'); K(9,'knees','ON HIS KNEES','Lord',size=124,s='harp'); B(9,'Do','b2','From',cx=0.45,cy=0.12,s='chime'); K(9,'people','CATCH PEOPLE!',size=130,s='fanfare')
    T(10,'fo'); K(10,'all','THEY LEFT IT ALL','And',size=110,s='sail'); K(10,'first','HIS FIRST DISCIPLES!',size=96,s='fanfare')
    T(11,'da'); K(11,'nine','9 TIMES!','I',size=170,s='crash'); B(11,'Jesus','b3','And',cx=0.28,cy=0.22,s='chime'); K(11,'one','ONE MORE TIME...','And',size=110,s='tick'); K(11,'go','LOOK AT HIM GO!',size=116,s='fanfare')""")
D['g22']=dict(name='G1 2.2 One Lunch for 5000',font='bubblegumsan',fs=1.12,paper='puff',ink=(40,70,110),deep=(90,48,10),edge=(255,230,150),tcol='orange',grad=((255,255,255),(255,236,160),(255,176,50)),tc=[(210,120,30),(90,170,70),(255,236,190)],tr4=['leafs','dots','cloud','heart'],trs={8:'bloom',10:'blocks'},seed=2202,
 shots=R11,ititle=('One Lunch for 5000?!','Five loaves and two fish'),otitle=('Little Is Enough','When you give it to Jesus'),ibg='s2a1',obg='s11a1',
 labels={'lu':('One lunch','🧺','orange'),'hi':('On the green hill','🌿','green'),'hu':('Grrr!','😩','red'),'yo':('You give them!','🍞','blue'),'bo':('A boy with a lunch','🐟','teal',54),'he':('He gave it all','❤️','red'),'bl':('Jesus blessed it','✨','orange'),'mo':('More and more!','🥖','brown'),'fu':('So full!','😋','green'),'tw':('12 baskets!','🧺','purple'),'li':('A little is a lot','💛','orange')},
 bubs={'b1':('You give them something!','orange',50,'l'),'b2':('Here, Jesus!','blue',60,'l'),'b3':("I'm so full!",'green',58,'l')},
 bar=['🍞','🍞','🍞','🍞','🍞','🐟','🐟'],barc='orange',
 q=('Who made it enough for everybody?','🍞',66),qw='Who',opts=[('The baker','👨‍🍳','baker'),('The fisherman','🎣','fisherman'),('Jesus','✨','Jesus')],ok='Jesus!',
 verse='Give, and it will be given to you.',vref='Luke 6:38',vrw='Luke',vsky=((110,60,14),(230,140,40),(255,236,170)),vemo=('🍞','🐟','🧺','💛'),hot=['give','given'],cap=CAPS['cream'],
 gfx="""
    T(1,'lu'); K(1,'One','1','Two',size=230,s='pop'); K(1,'Two','2','Three',size=230,s='pop'); K(1,'Three','3','Four',size=230,s='pop'); K(1,'Four','4','Five',size=230,s='pop'); K(1,'Five','5 LOAVES','And',size=150,s='ding'); K(1,'two','2 FISH','This',n=1,size=150,s='waterdrop'); K(1,'five','FOR 5000?!',n=1,size=150,s='mystery')
    T(2,'hi'); K(2,'many','SO MANY PEOPLE!','Men',size=116,s='crowd'); K(2,'day','ALL DAY LONG',n=1,size=124,s='birds')
    T(3,'hu'); K(3,'Grrr','GRRR!','Whats',size=210,s='rumble'); K(3,'tummy','A HUNGRY TUMMY!','And',size=110,s='boing'); K(3,'grass','ONLY GRASS!',size=136,s='crickets')
    T(4,'yo'); B(4,'You','b1','Us',cx=0.52,cy=0.09,s='chime'); K(4,'Us','US?!','But',size=200,s='boing'); K(4,'nothing','WE HAVE NOTHING!',size=112,s='sadnote')
    T(5,'bo'); K(5,'five','5 + 2','But',size=170,s='ding'); K(5,'many','FOR SO MANY?',size=130,s='mystery')
    T(6,'he'); K(6,'hide','HIDE IT?','He',size=150,s='mystery'); K(6,'fast','EAT IT?','But',size=160,s='crunch'); B(6,'Here','b2','It',cx=0.18,cy=0.24,s='voicebell'); K(6,'You','IT IS FOR YOU',size=124,s='harp')
    T(7,'bl'); K(7,'sit','SIT DOWN','said',size=140,s='pop'); K(7,'thanks','THANK YOU, FATHER','He',size=100,s='voicebell'); K(7,'broke','HE BROKE IT',size=136,s='harp')
    T(8,'mo'); K(8,'happened','WOW!','The',size=190,s='found'); K(8,'gave','GIVE... GIVE... GIVE...','And',size=92,s='steps'); K(8,'never','NEVER EMPTY!','Bread',size=136,s='fanfare'); K(8,'Bread','BREAD FOR YOU!','Fish',size=116,s='pop'); K(8,'Fish','FISH FOR YOU!',size=124,s='splash')
    T(9,'fu'); K(9,'ate','EVERYBODY ATE!','Five',size=116,s='crunch'); B(9,'Im','b3',cx=0.24,cy=0.22,s='boing')
    T(10,'tw'); K(10,'One','1 BASKET','Two',size=150,s='pop'); K(10,'Two','2 BASKETS','Twelve',size=150,s='pop'); K(10,'Twelve','12 BASKETS!','Much',size=150,s='fanfare')
    T(11,'li'); K(11,'little','LITTLE','He',size=130,s='ding'); K(11,'lot','A LOT!','A',size=180,s='fanfare'); K(11,'kindness','KINDNESS','A',size=140,s='chime'); K(11,'time','YOUR TIME','Half',size=140,s='tick'); K(11,'Half','HALF A SANDWICH','In',size=110,s='crunch'); K(11,'never','NEVER TOO LITTLE!',size=108,s='voicebell')""")
D['g23']=dict(name='G1 2.3 Who Lives Inside Me',font='dynapuff',fs=0.94,paper='halfmoon',ink=WH,deep=(50,20,100),edge=(255,214,120),tcol='purple',grad=((255,255,255),(255,240,190),(255,200,90)),tc=[(90,40,150),(255,190,80),(190,230,246)],tr4=['wings','star','swirl','cloud'],trs={4:'blobs',6:'sunray',10:'heart'},seed=2303,
 shots=R11,ititle=('Who Lives Inside Me?!','The Holy Spirit'),otitle=('Yes, Lord!','My heart is Your home'),ibg='s1a1',obg='s10a1',
 labels={'pr':('The best present','🎁','purple'),'sa':('Who will help us?','🌅','navy',54),'he':('A Helper!','🕊️','orange'),'fi':('Whoosh!','🔥','red'),'br':('Not afraid anymore','💪','blue',54),'go':('One God','☀️','orange'),'oi':('His house','💧','teal'),'yo':('Youssef, 6','🍪','teal'),'pa':('He helps us','🙏','blue'),'ho':('Keep it clean!','🏠','red'),'ye':('Yes, Lord!','💛','orange')},
 bubs={'b1':('I will not leave you alone.','orange',48,'l'),'b2':('Share it!','purple',64,'l'),'b3':('Yes, Lord!','orange',64,'l')},
 q=('Where does the Holy Spirit live?','🕊️',68),qw='Where',opts=[('In a box','📦','box'),('On the moon','🌙','moon'),('In your heart','❤️','heart')],ok='In your heart!',
 verse='You are the temple of God, and the Spirit of God dwells in you.',vref='1 Corinthians 3:16',vrw='First',vsky=((50,20,100),(130,70,180),(255,214,150)),vemo=('🕊️','🔥','❤️','🏠'),hot=['temple','spirit','dwells'],cap=CAPS['plum'],
 gfx="""
    T(1,'pr'); K(1,'see',"CAN'T SEE IT",'You',size=124,s='mystery'); K(1,'touch',"CAN'T TOUCH IT",'But',size=116,s='mystery'); K(1,'best','THE BEST PRESENT!','And',size=108,s='fanfare'); K(1,'inside','INSIDE YOU!','Who',size=140,s='shimmer'); K(1,'Who','WHO IS HE?',size=150,s='mystery')
    T(2,'sa'); K(2,'sad','SO SAD','Who',size=150,s='sadnote'); B(2,'I','b1',cx=0.20,cy=0.22,s='voicebell')
    T(3,'he'); K(3,'Helper','A HELPER!','The',size=160,s='chime'); K(3,'Holy','THE HOLY SPIRIT!','He',size=116,s='voicebell'); K(3,'forever','FOREVER!',size=170,s='fanfare')
    T(4,'fi'); K(4,'Whoosh','WHOOSH!','It',size=200,s='coldwind2'); K(4,'flames','LITTLE FLAMES!',size=124,s='flames')
    T(5,'br'); K(5,'not','NOT AFRAID!','They',size=140,s='fanfare'); K(5,'door','OPEN THE DOOR!','and',size=116,s='creak'); K(5,'Jesus','JESUS IS ALIVE!',size=116,s='crowd')
    T(6,'go'); K(6,'Father','THE FATHER','and',size=130,s='bell'); K(6,'Son','THE SON','and',size=140,s='bell'); K(6,'Holy','THE HOLY SPIRIT','One',n=1,size=116,s='bell'); K(6,'One','ONE GOD!',size=170,s='voicebell')
    T(7,'oi'); K(7,'oil','HOLY OIL','And',size=150,s='waterdrop'); K(7,'live','HE LIVES IN YOU!','Your',size=112,s='shimmer'); K(7,'house','HIS HOUSE!',size=150,s='fanfare')
    T(8,'yo','Youssef'); K(8,'do','WHAT DOES HE DO?','Youssef',size=104,s='mystery'); K(8,'cookie','THE LAST COOKIE!','But',size=110,s='boing'); B(8,'Share','b2','That',cx=0.44,cy=0.12,s='chime'); K(8,'helping','HE IS HELPING!',size=120,s='voicebell')
    T(9,'pa'); K(9,'pray','HE HELPS US PRAY','when',size=104,s='harp'); K(9,'understand','HE TEACHES US','And',size=116,s='pageturn'); K(9,'comforts','HE HUGS OUR HEART',size=100,s='lullaby')
    T(10,'ho'); K(10,'lies','NO LIES!','No',size=160,s='pop'); K(10,'mean','NO MEAN WORDS!','Lets',size=116,s='pop'); K(10,'love','LOVE','and',size=170,s='chime'); K(10,'joy','JOY','and',size=180,s='chime'); K(10,'kindness','KINDNESS!',size=160,s='fanfare')
    T(11,'ye'); K(11,'voice','A QUIET VOICE...','that',size=110,s='shh'); K(11,'wait',"DON'T WAIT!",'Say',size=140,s='tick'); B(11,'Yes','b3',cx=0.44,cy=0.12,s='fanfare')""")
D['g24']=dict(name='G1 2.4 Can You Count It',font='chango',fs=0.84,paper='clay',ink=WH,deep=(70,40,20),edge=(255,214,140),tcol='brown',grad=((255,255,255),(255,232,180),(246,180,80)),tc=[(150,90,50),(40,60,130),(250,220,160)],tr4=['dots','curt','star','blobs'],trs={4:'zoom',8:'heart',10:'swirl'},seed=2404,
 shots=R11,ititle=('Can You Count It?!','God keeps His promise'),otitle=('God Never Forgets','Always at the right time'),ibg='s4a1',obg='s9a1',
 labels={'sa':('A handful of sand','🏖️','orange',54),'ab':('Abraham and Sarah','⛺','brown',54),'go':('Go!','🐪','red'),'st':('Count the stars!','🌟','navy'),'wa':('Waiting...','⏳','purple'),'ol':('Older and older','🧓','blue'),'vi':('Three visitors','🌳','green'),'ba':('A baby boy!','👶','red'),'is':('Laughter!','😂','orange'),'je':('The same family','✨','navy'),'pr':('God keeps promises','🤝','green',54)},
 bubs={'b1':("Me? A mommy? I'm ninety!",'pink',50,'l')},
 bar=['⏳','⏳','⏳'],barc='purple',
 q=('How long did Abraham wait?','⏳'),qw='How',opts=[('Two days','📅','days'),('One week','🗓️','week'),('25 years','⏳','twentyfive')],ok='25 years!',
 verse='I will bless you, and make your name great.',vref='Genesis 12:2',vrw='Genesis',vsky=((20,24,70),(90,70,120),(250,200,130)),vemo=('🌟','🐪','⛺','👶'),hot=['bless','name','great'],cap=CAPS['sand'],
 gfx="""
    T(1,'sa'); K(1,'count','COUNT IT!','One',size=150,s='pop'); K(1,'One','1, 2, 3...','Oh',size=160,s='tick'); K(1,'many','TOO MANY!','God',size=150,s='boing'); K(1,'promise','A PROMISE!','and',size=150,s='found')
    T(2,'ab'); K(2,'loved','THEY LOVED GOD','and',size=112,s='harp'); K(2,'quiet','SO QUIET...','They',size=136,s='crickets'); K(2,'children','NO CHILDREN',size=124,s='sadnote')
    T(3,'go'); K(3,'leave','LEAVE YOUR HOME','and',size=104,s='ding'); K(3,'he','HE WENT!','He',n=0,size=150,s='donkey'); K(3,'trusted','HE TRUSTED GOD!',size=110,s='fanfare')
    T(4,'st'); K(4,'up','LOOK UP!','Can',size=160,s='mystery'); K(4,'stars','THAT MANY CHILDREN!',size=94,s='sparkle')
    T(5,'wa','Then'); K(5,'One','1 YEAR...','Five',size=150,s='tick'); K(5,'Five','5 YEARS...','Ten',size=150,s='tick'); K(5,'Ten','10 YEARS...','And',size=150,s='tick'); K(5,'no','NO BABY',size=150,s='sadnote')
    T(6,'ol'); K(6,'gray','GRAY...','Then',size=150,s='tick'); K(6,'white','WHITE!','Sarah',size=160,s='pop'); K(6,'forget','DID GOD FORGET?','No',size=110,s='mystery'); K(6,'never','NEVER!',size=190,s='voicebell')
    T(7,'vi'); K(7,'son','A SON!','Sarah',size=170,s='chime'); K(7,'laughed','HA HA!','Me',size=170,s='boing'); B(7,'Me','b1',cx=0.48,cy=0.10,s='pop')
    T(8,'ba'); K(8,'twentyfive','25 YEARS!','at',size=150,s='tick'); K(8,'Waah','WAAH!','It',size=200,s='found'); K(8,'boy','A BOY!',size=180,s='fanfare')
    T(9,'is'); K(9,'laughter','ISAAC = LAUGHTER','And',size=100,s='chime'); K(9,'laughing','HA HA HA!','What',size=150,s='crowd'); K(9,'happy','SO HAPPY!',size=150,s='fanfare')
    T(10,'je'); K(10,'later','MANY YEARS LATER...','in',size=92,s='tick'); K(10,'special','SOMEBODY SPECIAL!','Jesus',size=98,s='mystery'); K(10,'Jesus','JESUS!',size=200,s='voicebell')
    T(11,'pr'); K(11,'promises','HE KEEPS HIS PROMISES','Maybe',size=86,s='bell'); K(11,'today','NOT TODAY?','Maybe',size=136,s='tick'); K(11,'tomorrow','NOT TOMORROW?','But',size=116,s='tick'); K(11,'right','THE RIGHT TIME!','And',size=110,s='fanfare')""")
D['g25']=dict(name="G1 2.5 Don't Go In, Esther",font='lemon',fs=0.84,paper='glass',ink=WH,deep=(8,56,40),edge=(255,214,100),tcol='green',grad=((255,255,255),(255,236,160),(236,184,60)),tc=[(12,90,64),(236,184,70),(110,50,150)],tr4=['curt','star','wings','heart'],trs={9:'sunray',6:'flip',11:'dots'},seed=2505,
 shots=R11,ititle=("Don't Go In, Esther!",'The brave queen'),otitle=('Every Family Is a Gift','Thank You, God'),ibg='s4a1',obg='s11a1',
 labels={'do':('The golden doors','🚪','orange'),'es':('Little Esther','🥀','green'),'mo':('Cousin Mordecai','🤗','blue'),'qu':('The new queen!','👑','purple'),'ha':('Mean Haman','😠','red'),'tr':('A mean trick','🤫','purple'),'me':('A message','✉️','blue'),'pr':('Fast and pray','🙏','navy'),'wa':('She walked in','👣','green'),'hi':('Him!','👉','red'),'fa':('Every family','👨‍👩‍👧','orange')},
 bubs={'b1':('You are my daughter now.','blue',50,'l'),'b2':('I bow down only to God!','blue',50,'r'),'b3':('What do you want, my queen?','purple',46,'r'),'b4':('Him! Haman!','green',62,'l')},
 q=('What did Esther do before she went?','👑',62),qw='What',opts=[('She ran away','🏃','ran'),('She cried all day','😭','cried'),('She fasted and prayed','🙏','fasted')],ok='Fasted and prayed!',
 verse='Mordecai took her as his own daughter.',vref='Esther 2:7',vrw='Esther',vsky=((8,56,40),(40,130,90),(250,216,120)),vemo=('👑','❤️','🙏','🚪'),hot=['own','daughter'],cap=CAPS['forest'],
 gfx="""
    T(1,'do'); K(1,'closed','CLOSED!','If',size=170,s='knock'); K(1,'life','DANGER!','But',size=170,s='thunder'); K(1,'breath','A DEEP BREATH...','And',size=104,s='tick'); K(1,'walks','SHE WALKS IN!',size=124,s='creak')
    T(2,'es'); K(2,'little','SO LITTLE','her',size=130,s='chime'); K(2,'alone','ALL ALONE','But',size=140,s='sadnote'); K(2,'long','NOT FOR LONG!',size=120,s='ding')
    T(3,'mo'); B(3,'You','b1','He',cx=0.52,cy=0.10,s='chime'); K(3,'pray','HE TAUGHT HER TO PRAY','God',size=84,s='harp'); K(3,'family','A FAMILY!',size=160,s='fanfare')
    T(4,'qu'); K(4,'kind','BEAUTIFUL AND KIND','And',size=92,s='chime'); K(4,'queen','A QUEEN!',size=170,s='fanfare'); CFT(4,'queen',cy=0.8)
    T(5,'ha'); K(5,'mean','SO MEAN!','called',size=150,s='mystery'); K(5,'bow','BOW DOWN!','But',size=150,s='thud'); B(5,'I','b2',cx=0.62,cy=0.10,s='bell')
    T(6,'tr'); K(6,'angry','GRRR!','He',size=190,s='rumble'); K(6,'tricked','A TRICK!','O',size=160,s='mystery'); K(6,'rid','OH NO!','He',size=180,s='thunder'); K(6,'queen','THE QUEEN, TOO?!',size=108,s='mystery')
    T(7,'me'); K(7,'talk','TALK TO THE KING!','Maybe',size=100,s='tick'); K(7,'day','JUST FOR THIS DAY',size=100,s='voicebell')
    T(8,'pr'); K(8,'afraid','SHE WAS AFRAID','But',size=110,s='sadnote'); K(8,'fast','FAST...','and',size=150,s='bell'); K(8,'pray','AND PRAY!','for',size=150,s='voicebell'); K(8,'three','3 DAYS','Then',size=170,s='tick'); K(8,'go','THEN, I WILL GO',size=110,s='harp')
    T(9,'wa'); K(9,'silent','SHH...','And',size=180,s='shh'); K(9,'smiled','HE SMILED!','He',size=140,s='fanfare'); B(9,'What','b3',cx=0.47,cy=0.10,s='chime')
    T(10,'hi'); K(10,'save','SAVE MY PEOPLE!','Who',size=108,s='harp'); K(10,'Who','WHO?!','asked',size=180,s='mystery'); B(10,'Him','b4',cx=0.52,cy=0.10,s='thunder')
    T(11,'fa'); K(11,'saved','SAVED!','Every',size=180,s='fanfare'); K(11,'different','ALL DIFFERENT','A',size=116,s='pop'); K(11,'dad','MOM AND DAD','A',size=124,s='pop'); K(11,'grandma','GRANDMA','A',size=140,s='pop'); K(11,'cousin','A COUSIN','like',size=136,s='pop'); K(11,'church','OUR CHURCH!','too',size=130,s='churchbell'); K(11,'gift','A GIFT FROM GOD',size=108,s='voicebell')""")
D['g26']=dict(name='G1 2.6 No Palace, No Gold',font='ranchers',fs=1.1,paper='stone',lbl=(255,240,214),ink=(90,40,10),deep=(80,30,20),edge=(255,200,90),tcol='orange',grad=((255,255,255),(255,226,150),(250,160,50)),tc=[(180,80,30),(40,70,140),(255,214,140)],tr4=['zoom','leafs','flip','blocks'],trs={6:'drip',9:'sunray',11:'dots'},seed=2606,
 shots=R11,ititle=('No Palace?! No Gold?!','Saints Maximos and Domatius'),otitle=('Two Are Better Than One','Pray together'),ibg='s4a1',obg='s9a1',
 labels={'cl':('One hand?','👏','orange'),'pr':('Two princes','🤴','blue'),'re':('They loved Jesus','📖','red'),'go':("Let's go!",'🌅','orange'),'sa':('Making sails','⛵','blue'),'sh':('A name on a sail','⛵','teal',54),'mo':('Mother','💜','purple'),'de':('The desert','🏜️','brown'),'li':('A light like fire','🔥','red',54),'he':('Two are better','🤝','green'),'br':('My brother','🧸','blue')},
 bubs={'b1':('Me, too!','red',64,'l'),'b2':('We belong to God.','blue',54,'l')},
 q=('What did the brothers do together?','🤝',66),qw='What',opts=[('They fought','🥊','fought'),('They hid gold','💰','hid'),('They prayed','🙏','prayed')],ok='They prayed!',
 verse='He who loves God must love his brother also.',vref='1 John 4:21',vrw='First',vsky=((80,30,20),(200,100,50),(255,216,140)),vemo=('🤝','🔥','⛵','❤️'),hot=['loves','love','brother'],cap=CAPS['black'],
 gfx="""
    T(1,'cl'); K(1,'one','ONE HAND?','You',size=140,s='mystery'); K(1,'cant',"YOU CAN'T!",'Two',size=140,s='boing'); K(1,'Two','TWO ARE BETTER!','than',size=112,s='claps'); K(1,'secret','THE SECRET!',size=136,s='found')
    T(2,'pr'); K(2,'princes','PRINCES!','Their',size=160,s='fanfare'); K(2,'palace','A PALACE','and',size=140,s='ding'); K(2,'horses','HORSES','and',size=150,s='gallop'); K(2,'gold','GOLD!','and',size=180,s='coins')
    T(3,'re'); K(3,'Jesus','JESUS!','They',size=180,s='voicebell'); K(3,'prayed','THEY PRAYED','They',size=130,s='harp'); K(3,'read','THEY READ','Every',size=140,s='pageturn'); K(3,'day','EVERY DAY!',size=140,s='ding')
    T(4,'go'); K(4,'whole','MY WHOLE LIFE','Me',size=120,s='harp'); B(4,'Me','b1','Then',cx=0.60,cy=0.10,s='pop'); K(4,'together','TOGETHER!',size=160,s='fanfare')
    T(5,'sa'); K(5,'left','BYE, PALACE!','and',size=130,s='run'); K(5,'sails','THEY MADE SAILS','And',size=112,s='sail'); K(5,'poor','FOR THE POOR!',size=124,s='coins')
    T(6,'sh'); K(6,'healed','GOD HEALED MANY!','by',size=106,s='harp'); K(6,'names','THEIR NAMES!','Maximos',size=130,s='ink'); K(6,'emperor','UH-OH! THE EMPEROR!',size=92,s='mystery')
    T(7,'mo'); K(7,'home','COME HOME!','They',size=140,s='sadnote'); B(7,'we','b2',cx=0.52,cy=0.10,s='voicebell')
    T(8,'de'); K(8,'far','FAR, FAR AWAY','to',size=120,s='coldwind'); K(8,'Saint','SAINT MACARIUS','He',size=112,s='bell'); K(8,'cave','A LITTLE CAVE','and',size=116,s='knock'); K(8,'bread','AND SOME BREAD',size=110,s='pop')
    T(9,'li'); K(9,'amazing','AMAZING!','The',size=160,s='mystery'); K(9,'side','SIDE BY SIDE','And',size=130,s='harp'); K(9,'fire','A LIGHT LIKE FIRE!','all',size=100,s='flames'); K(9,'heaven','ALL THE WAY TO HEAVEN!',size=84,s='fanfare')
    T(10,'he'); K(10,'tired','TIRED?','the',size=150,s='sadnote'); K(10,'helped','I HELP YOU!','When',size=136,s='chime'); K(10,'sad','SAD?','the',size=160,s='sadnote'); K(10,'prayed','I PRAY FOR YOU!','Two',size=110,s='chime'); K(10,'Two','TWO ARE BETTER!',size=112,s='fanfare')
    T(11,'br'); K(11,'toys','MINE! NO, MINE!','You',size=110,s='boing'); K(11,'pray','PRAY TOGETHER','and',size=116,s='voicebell'); K(11,'help','HELP EACH OTHER','go',size=104,s='chime')""")
D['g27']=dict(name='G1 2.7 Sorry No Room',font='mochiypop',fs=0.94,paper='gift',ink=(110,30,60),deep=(14,22,76),edge=(255,214,100),tcol='navy',grad=((255,255,255),(255,240,170),(255,196,60)),tc=[(20,34,100),(255,200,80),(200,40,60)],tr4=['star','swirl','wings','curt'],trs={5:'heart',8:'sunray',11:'blobs'},seed=2707,
 shots=R11,ititle=('Sorry, No Room!','Jesus is born'),otitle=('Room in My Heart','Come in, Jesus!'),ibg='s4a1',obg='s10a1',
 labels={'kn':('Knock, knock!','🚪','brown'),'em':('Count everybody!','📜','red'),'ro':('A long road','🫏','purple'),'be':('Bethlehem is full','🏘️','navy',54),'bo':('Jesus is born!','⭐','orange'),'sh':('On the hills','🐑','green'),'go':('Good news!','👼','orange'),'gl':('Glory to God!','🎶','blue'),'ru':('Run, run!','🏃','red'),'kn2':('They knelt down','🙇','brown'),'gi':("God's biggest gift",'🎁','red',54)},
 bubs={'b1':('No room!','red',64,'l'),'b2':('Do not be afraid!','orange',54,'r'),'b3':("Let's go and see!",'green',54,'l')},
 q=('Where was Jesus born?','⭐'),qw='Where',opts=[('In a palace','🏰','palace'),('In a hospital','🏥','hospital'),('In a stable','🐑','stable')],ok='In a stable!',
 verse='There is born to you this day a Savior, who is Christ the Lord.',vref='Luke 2:11',vrw='Luke',vsky=((14,22,76),(50,60,150),(255,214,130)),vemo=('⭐','🐑','👼','🎁'),hot=['savior','christ','lord'],cap=CAPS['navy'],
 gfx="""
    T(1,'kn'); K(1,'Knock','KNOCK, KNOCK!','Please',size=130,s='knock'); B(1,'No','b1','Knock',cx=0.55,cy=0.10,s='thud'); K(1,'Sorry','SORRY! NO ROOM!','It',size=112,s='thud'); K(1,'cold','BRRR!','And',size=170,s='coldwind2'); K(1,'baby','A SPECIAL BABY!',size=116,s='voicebell')
    T(2,'em'); K(2,'count','COUNT EVERYBODY!','Everybody',size=108,s='tick'); K(2,'write','WRITE YOUR NAME!',size=106,s='ink')
    T(3,'ro'); K(3,'long','A LONG, LONG ROAD','Up',size=98,s='steps'); K(3,'Up','UP...','and',size=150,s='steps',dy=-420); K(3,'down','DOWN...','And',size=150,s='steps'); K(3,'tired','SO TIRED',size=140,s='sadnote')
    T(4,'be'); K(4,'full','FULL!','Every',size=190,s='thud'); K(4,'house','EVERY HOUSE','Every',size=130,s='knock'); K(4,'bed','EVERY BED','There',size=140,s='knock'); K(4,'stable','ONLY A STABLE',size=124,s='donkey')
    T(5,'bo'); K(5,'Jesus','JESUS WAS BORN!','Saint',size=116,s='voicebell'); K(5,'King','THE KING OF KINGS','was',size=104,s='fanfare'); K(5,'hay','ON HAY!',size=170,s='rustle')
    T(6,'sh'); K(6,'sheep','BAA! BAA!','Suddenly',size=150,s='baa'); K(6,'light','SO BRIGHT!','An',size=150,s='shimmer'); K(6,'angel','AN ANGEL!',size=150,s='wings')
    T(7,'go'); K(7,'Do','DO NOT BE AFRAID!','I',size=100,s='chime'); K(7,'good','GOOD NEWS!','and',size=140,s='bell'); K(7,'joy','GREAT JOY!','Today',size=140,s='fanfare'); K(7,'Savior','A SAVIOR!','You',size=150,s='voicebell'); K(7,'manger','IN A MANGER!',size=130,s='ding')
    T(8,'gl'); K(8,'angels','SO MANY ANGELS!','you',size=112,s='wings'); K(8,'Glory','GLORY TO GOD!','And',size=124,s='fanfare'); K(8,'peace','PEACE!',size=180,s='harp')
    T(9,'ru'); B(9,'Lets','b3','The',cx=0.55,cy=0.09,s='pop'); K(9,'ran','RUN! RUN!','And',size=160,s='run'); K(9,'there','THERE HE IS!','Just',size=130,s='found'); K(9,'tiny','A TINY BABY',size=124,s='lullaby')
    T(10,'kn2'); K(10,'knelt','THEY KNELT','And',size=130,s='harp'); K(10,'told','THEY TOLD EVERYBODY!','And',size=90,s='crowd'); K(10,'heart','IN HER HEART',size=126,s='voicebell')
    T(11,'gi'); K(11,'toy','NOT A TOY','or',size=130,s='pop'); K(11,'gold','NOT GOLD','He',size=140,s='coins'); K(11,'Son','HIS OWN SON!','Jesus',size=130,s='voicebell'); K(11,'biggest','THE BIGGEST GIFT!','Is',size=104,s='fanfare'); K(11,'room','ROOM IN YOUR HEART?',size=92,s='harp')""")
D['g28']=dict(name='G1 2.8 Where Are the Nine',font='galindo',fs=0.92,paper='comic',lbl=(255,252,230),ink=(30,80,30),deep=(20,70,40),edge=(255,226,60),tcol='green',grad=((255,255,255),(255,246,140),(255,216,20)),tc=[(40,130,60),(255,210,40),(220,244,210)],tr4=['flip','blocks','leafs','zoom'],trs={5:'bloom',9:'cloud',11:'dots'},seed=2808,
 shots=R11,ititle=('Where Are the Nine?!','The man who said thank you'),otitle=('Thank You, Jesus!','For everything'),ibg='s6a1',obg='s8a1',
 labels={'te':('Ten men','🏃','orange'),'si':('Very sick','🤕','red'),'sh':('Jesus! Master!','📣','blue'),'go':('Go!','👉','teal'),'he':('Healed!','✨','orange'),'ho':('Going home!','🏠','green'),'on':('One man stopped','✋','purple',54),'th':('Thank You!','🙏','red'),'ni':('Where are the nine?','❓','navy',54),'gi':('Gifts every day','🎁','orange'),'ga':('The five game','🖐️','blue')},
 bubs={'b1':('Look at my hand!','green',56,'l'),'b2':('Thank You!','red',64,'l'),'b3':('Where are the nine?','orange',52,'l')},
 bar=['👀','🛏️','🥣','👫'],barc='orange',
 q=('How many said thank you?','🙏',62),qw='How',opts=[('Ten','🔟','ten'),('Nine','9️⃣','nine'),('Only one','1️⃣','one')],ok='Only one!',
 verse='Rejoice always, pray without ceasing, in everything give thanks.',vref='1 Thessalonians 5:16-18',vrw='First',vsky=((20,70,40),(80,160,80),(255,236,150)),vemo=('🙏','😊','🌻','❤️'),hot=['rejoice','pray','thanks'],cap=CAPS['mint'],
 gfx="""
    T(1,'te'); K(1,'One','1, 2, 3...','four',size=150,s='tick'); K(1,'four','4, 5, 6...','seven',size=150,s='tick'); K(1,'seven','7, 8, 9...','ten',size=150,s='tick'); K(1,'ten','10!','Ten',size=230,s='ding'); K(1,'running','RUN! RUN!','But',size=160,s='run'); K(1,'Only','ONLY ONE?','Why',size=140,s='mystery'); K(1,'Why','WHY?',size=190,s='mystery')
    T(2,'si'); K(2,'hurt','OUCH!','They',size=180,s='sadnote'); K(2,'hugs','NO HUGS','No',size=150,s='pop'); K(2,'home','NO HOME','No',size=150,s='pop'); K(2,'family','NO FAMILY',size=140,s='sadnote')
    T(3,'sh'); K(3,'Jesus','JESUS IS COMING!','They',size=110,s='crowd'); K(3,'Jesus','JESUS! MASTER!','Have',n=1,size=120,s='bell'); K(3,'mercy','HAVE MERCY!',size=136,s='voicebell')
    T(4,'go'); K(4,'loved','HE LOVED THEM','Go',size=120,s='harp'); K(4,'Go','GO!','He',size=220,s='ding'); K(4,'strange','STILL SICK?!','But',size=130,s='mystery'); K(4,'obeyed','THEY OBEYED!',size=128,s='fanfare')
    T(5,'he','healed'); K(5,'Step','STEP...','Step',size=140,s='thud'); K(5,'Step','STEP...','And',n=1,size=160,s='thud'); B(5,'Look','b1','The',cx=0.24,cy=0.22,s='found'); K(5,'gone','GONE!','They',size=190,s='fanfare'); K(5,'All','ALL TEN!',size=170,s='crowd')
    T(6,'ho'); K(6,'home',"I'M GOING HOME!",'Im',size=110,s='crowd'); K(6,'Nine','NINE NEVER LOOKED BACK',size=80,s='run')
    T(7,'on'); K(7,'stopped','STOP!','He',size=200,s='ding'); K(7,'thank','SAY THANK YOU!',size=116,s='harp')
    T(8,'th'); K(8,'ran','HE RAN!','Praise',size=170,s='run'); K(8,'Praise','PRAISE GOD!','And',size=140,s='fanfare'); B(8,'Thank','b2',cx=0.20,cy=0.22,s='voicebell')
    T(9,'ni'); K(9,'ten','TEN?','He',size=170,s='mystery'); B(9,'Where','b3','Then',cx=0.52,cy=0.10,s='mystery'); K(9,'well','YOU ARE WELL!',size=120,s='harp')
    T(10,'gi'); K(10,'eyes','YOUR EYES','Your',size=140,s='pop'); BAR(10,1,'eyes'); K(10,'bed','YOUR BED','Your',size=140,s='pop'); BAR(10,2,'bed'); K(10,'breakfast','YOUR BREAKFAST','Your',size=110,s='crunch'); BAR(10,3,'breakfast'); K(10,'friend','YOUR BEST FRIEND','Did',size=106,s='pop'); BAR(10,4,'friend'); K(10,'thank','THANK YOU!',size=150,s='voicebell')
    T(11,'ga'); K(11,'game','A GAME!','Before',size=170,s='fanfare'); K(11,'count','COUNT 5 THINGS','on',size=112,s='tick'); K(11,'Thank','THANK YOU, JESUS!','Jesus',size=104,s='voicebell'); K(11,'never','NEVER RUN OUT!',size=116,s='fanfare')""")
D['g29']=dict(name='G1 2.9 Who Took His Shawl',font='boogaloo',fs=1.14,paper='scroll',lbl=(252,238,208),ink=(100,20,30),deep=(70,14,24),edge=(244,206,130),tcol='red',grad=((255,255,255),(255,232,190),(240,186,110)),tc=[(130,24,40),(210,160,80),(240,220,180)],tr4=['crayon','drip','curt','cloud'],trs={8:'sunray',6:'heart',10:'bloom'},seed=2909,
 shots=R11,ititle=('Who Took His Shawl?!','Saint Abraam of Fayoum'),otitle=('Give With a Smile','You are giving to Jesus'),ibg='s1a1',obg='s9a1',
 labels={'sh':('A warm new shawl','🧣','red',54),'bo':('A boy who loved to pray','📖','brown',46),'op':('Welcome!','🚪','orange'),'pl':('The same plate','🍲','green'),'wo':('Nothing at all','📦','navy'),'ta':('Take it!','🧣','red'),'ma':('At the market','🧺','purple'),'up':('Up there!','☝️','blue'),'la':('Here it is!','😂','orange'),'mi':('He stayed humble','✝️','navy',54),'yo':('And you?','🧸','purple')},
 bubs={'b1':('This is your house!','navy',54,'r'),'b2':('I know this shawl!','brown',54,'l'),'b3':('It is with Jesus!','red',54,'r')},
 q=('Where did he say his shawl was?','🧣',66),qw='Where',opts=[('In the closet','🚪','closet'),('At the school','🏫','school'),('With Jesus','✨','Jesus')],ok='With Jesus!',
 verse='God loves a cheerful giver.',vref='2 Corinthians 9:7',vrw='Second',vsky=((70,14,24),(170,70,50),(250,214,150)),vemo=('🧣','😊','❤️','🍲'),hot=['cheerful','giver'],cap=CAPS['wine'],
 gfx="""
    T(1,'sh'); K(1,'shawl','A NEW SHAWL!','And',size=130,s='shawl'); K(1,'cold','BRRR!','But',size=180,s='coldwind2'); K(1,'gone','GONE?!','Who',size=180,s='mystery'); K(1,'Who','WHO TOOK IT?',size=136,s='mystery')
    T(2,'bo'); K(2,'Abraam','SAINT ABRAAM','the',size=126,s='bell'); K(2,'psalms','HE LOVED THE PSALMS','And',size=92,s='pageturn'); K(2,'monk','A MONK!',size=160,s='churchbell')
    T(3,'op'); K(3,'doors','OPEN DOORS!','and',size=130,s='creak'); K(3,'poor','THE POOR!','And',size=150,s='steps'); B(3,'This','b1','he',cx=0.40,cy=0.12,s='chime')
    T(4,'pl'); K(4,'same','THE SAME FOOD','One',size=120,s='pop'); K(4,'better','A BETTER PLATE?','No',size=110,s='ding'); K(4,'No','NO!','he',size=210,s='thud'); K(4,'just','JUST LIKE ME',size=130,s='harp')
    T(5,'wo'); K(5,'help','PLEASE, HELP ME','I',size=112,s='sadnote'); K(5,'empty','EMPTY!','He',size=180,s='knock'); K(5,'no','NO MONEY',size=150,s='sadnote')
    T(6,'ta'); K(6,'new','NEW!','It',size=170,s='pop'); K(6,'warm','WARM!','Take',size=170,s='pop'); K(6,'Take','TAKE THIS!','he',size=150,s='shawl'); K(6,'sell','SELL IT!',size=150,s='coins')
    T(7,'ma'); K(7,'guess','GUESS WHO?','The',size=136,s='mystery'); K(7,'same','THE SAME MAN!','Wait',size=120,s='boing'); B(7,'I','b2','So',cx=0.50,cy=0.10,s='found'); K(7,'bought','HE BOUGHT IT BACK!',size=96,s='coins')
    T(8,'up'); K(8,'Where','WHERE IS IT?','And',size=136,s='mystery'); K(8,'up','UP THERE!','my',size=150,s='chime'); B(8,'It','b3',n=1,cx=0.60,cy=0.10,s='voicebell')
    T(9,'la'); K(9,'Here','HERE IT IS!','And',size=140,s='found'); K(9,'laughed','HA HA HA!','When',size=150,s='boing'); K(9,'Jesus','WE GIVE TO JESUS','And',size=104,s='voicebell'); K(9,'God','GOD GIVES MORE!',size=108,s='fanfare')
    T(10,'mi'); K(10,'miracles','MANY MIRACLES!','People',size=120,s='harp'); K(10,'far','FROM FAR AWAY','But',size=116,s='steps'); K(10,'humble','SIMPLE, KIND, HUMBLE',size=88,s='voicebell')
    T(11,'yo'); K(11,'rich','NOT RICH? NO PROBLEM!','Share',size=82,s='pop'); K(11,'snack','SHARE A SNACK','Give',size=116,s='crunch'); K(11,'toy','GIVE A TOY','And',size=130,s='pop'); K(11,'smile','WITH A BIG SMILE!',size=104,s='fanfare')""")
D['g2a']=dict(name='G1 2.10 A Window to Heaven',font='cherrybomb',fs=1.0,paper='glass',ink=WH,deep=(70,40,8),edge=(255,224,130),tcol='orange',grad=((255,255,255),(255,240,180),(255,200,70)),tc=[(120,76,20),(255,206,90),(130,30,40)],tr4=['sunray','dots','curt','star'],trs={3:'heart',9:'swirl',11:'cloud'},seed=2010,
 shots=R11,ititle=('A Window to Heaven?!','Icons and candles'),otitle=('Shine Like a Candle','With the saints'),ibg='s2a1',obg='s9a1',
 labels={'wi':('A special window','🪟','orange',54),'ic':('Icons','🖼️','red'),'gr':("Grandma's picture",'👵','purple',54),'lo':('We worship only God','❤️','red',50),'ey':('Big eyes, big ears','👀','brown',52),'ha':('The golden circle','✨','orange',54),'ki':('Pray for me','🙏','blue'),'ca':('The candle','🕯️','orange'),'ve':('Verena, 6','👧','blue'),'st':('Every icon has a story','📖','green',46),'fa':('Your big family','👼','navy',54)},
 bubs={'b1':('Pray for me, Saint Mary.','blue',50,'l'),'b2':('Make me a light, too.','orange',52,'l')},
 q=('What is an icon like?','🖼️'),qw='What',opts=[('A toy','🧸','toy'),('A mirror','🪞','mirror'),('A window to heaven','🪟','window')],ok='A window to heaven!',
 verse='I will come into Your house in the multitude of Your mercy.',vref='Psalm 5:7',vrw='Psalm',vsky=((70,40,8),(180,110,30),(255,226,150)),vemo=('🕯️','🖼️','⛪','✨'),hot=['house','mercy'],cap=CAPS['cream'],
 gfx="""
    T(1,'wi'); K(1,'glass','NO GLASS?','When',size=150,s='mystery'); K(1,'street','NO STREET?','You',size=140,s='mystery'); K(1,'heaven','HEAVEN!','Where',size=180,s='shimmer'); K(1,'Where','WHERE IS IT?',size=140,s='mystery')
    T(2,'ic'); K(2,'church','IN CHURCH!','They',size=140,s='churchbell'); K(2,'icons','ICONS!','Icons',size=180,s='chime'); K(2,'Jesus','JESUS','and',size=170,s='voicebell'); K(2,'Saint','SAINT MARY','and',size=140,s='harp'); K(2,'saints','THE SAINTS',size=140,s='bell')
    T(3,'gr'); K(3,'grandma','GRANDMA!','When',size=150,s='chime'); K(3,'kiss','A KISS!','Are',size=160,s='pop'); K(3,'paper','THE PAPER?','No',size=140,s='mystery'); K(3,'No','NO!','You',size=200,s='boing'); K(3,'love','YOU LOVE GRANDMA!',size=104,s='harp')
    T(4,'lo'); K(4,'wood','NOT THE WOOD','or',size=120,s='knock'); K(4,'paint','NOT THE PAINT','We',size=116,s='pop'); K(4,'only','ONLY GOD!','But',size=160,s='voicebell'); K(4,'love','WE SHOW OUR LOVE',size=100,s='harp')
    T(5,'ey'); K(5,'eyes','BIG EYES','because',size=150,s='pop'); K(5,'God','THEY LOOK AT GOD','The',size=104,s='voicebell'); K(5,'ears','BIG EARS','because',size=150,s='pop'); K(5,'listen','THEY LISTEN TO HIM',size=98,s='bell')
    T(6,'ha'); K(6,'circle','A GOLDEN CIRCLE','That',size=108,s='shimmer'); K(6,'light','THE LIGHT OF HEAVEN','It',size=94,s='voicebell'); K(6,'shining','SHINING!',size=170,s='fanfare')
    T(7,'ki'); K(7,'quietly','SHH... QUIETLY','We',size=120,s='shh'); K(7,'cross','THE CROSS','Then',size=150,s='bell'); K(7,'bow','WE BOW','and',size=150,s='harp'); K(7,'kiss','WE KISS IT GENTLY','Pray',size=100,s='pop'); B(7,'Pray','b1',cx=0.20,cy=0.22,s='voicebell')
    T(8,'ca'); K(8,'light','IT GIVES LIGHT','and',n=1,size=116,s='chime'); K(8,'smaller','SMALLER...','The',size=136,s='tick'); K(8,'smaller','AND SMALLER...','The',n=1,size=100,s='tick'); K(8,'everything','THEY GAVE EVERYTHING','and',size=90,s='harp'); K(8,'world','LIGHT TO THE WORLD!',size=96,s='fanfare')
    T(9,'ve'); K(9,'carefully','CAREFULLY...','Jesus',size=130,s='shh'); B(9,'make','b2','And',cx=0.22,cy=0.22,s='chime'); K(9,'dancing','THE FLAME DANCED!',size=100,s='sparkle')
    T(10,'st'); K(10,'George','SAINT GEORGE','on',size=124,s='gallop',cx=0.30); K(10,'Gabriel','GABRIEL AND MARY','Jesus',size=92,s='wings'); K(10,'river','JESUS IN THE RIVER','Its',size=84,s='waterdrop',cx=0.64); K(10,'Bible','A BIBLE FOR YOUR EYES!',size=84,s='pageturn')
    T(11,'fa'); K(11,'run',"DON'T RUN!",'Stop',size=140,s='run'); K(11,'Stop','STOP.','Say',size=180,s='ding'); K(11,'hello','SAY HELLO!','They',size=150,s='chime'); K(11,'praying','THEY PRAY FOR YOU!',size=96,s='voicebell')""")
D['g2b']=dict(name='G1 2.11S The Sky Opened Up',font='chewy',fs=1.1,paper='leaf',ink=(10,70,80),deep=(6,66,84),edge=(190,246,246),tcol='teal',grad=((255,255,255),(200,250,250),(60,210,216)),tc=[(20,130,140),(250,214,110),(210,246,246)],tr4=['drip','bubbles','cloud','wings'],trs={8:'sunray',11:'heart',6:'swirl'},seed=2011,
 shots=R11,ititle=('The Sky Opened Up!','The Feast of Epiphany'),otitle=("I Am God's Child",'Father, Son, and Holy Spirit'),ibg='s3a1',obg='s8a1',
 labels={'wh':('What is happening?','🌤️','teal',54),'jo':('John the Baptist','🏜️','brown',54),'re':('Get ready!','📣','red'),'ro':('Clean your room!','🧹','orange',54),'li':('Jesus is here!','✨','blue'),'me':('You come to me?','😮','purple',54),'wa':('Into the water','💧','teal'),'do':('The dove','🕊️','blue'),'th':('The Holy Trinity','☀️','orange',54),'ep':('Epiphany','🎋','green'),'ch':("God's child",'👶','red')},
 bubs={'b1':('The Lord is coming!','brown',52,'r'),'b2':('Let it be so now.','blue',54,'r'),'b3':('You are My child!','orange',56,'l')},
 bar=['☁️','💧','🕊️'],barc='teal',
 q=('What did the Holy Spirit look like?','🕊️',64),qw='What',opts=[('A fish','🐟','fish'),('A lion','🦁','lion'),('A dove','🕊️','dove')],ok='A dove!',
 verse='This is My beloved Son, in whom I am well pleased.',vref='Matthew 3:17',vrw='Matthew',vsky=((6,66,84),(40,160,170),(240,246,200)),vemo=('🕊️','💧','☀️','🎋'),hot=['beloved','son','pleased'],cap=CAPS['teal'],
 gfx="""
    T(1,'wh'); K(1,'Splash','SPLASH!','Somebody',size=200,s='splash'); K(1,'opens','THE SKY OPENS!','Look',size=116,s='shimmer'); K(1,'dove','A DOVE!','And',size=170,s='wings'); K(1,'voice','A VOICE!','What',size=170,s='voicebell')
    T(2,'jo'); K(2,'camels',"CAMEL'S HAIR!",'and',size=120,s='pop'); K(2,'honey','HONEY...','and',size=150,s='chime'); K(2,'bugs','BUGS?!',size=190,s='crunch')
    T(3,'re'); B(3,'The','b1','Clean',cx=0.44,cy=0.09,s='bell'); K(3,'hearts','CLEAN YOUR HEARTS!','Say',size=96,s='harp'); K(3,'sorry','SAY SORRY','And',size=140,s='chime')
    T(4,'ro'); K(4,'Grandma','GRANDMA IS COMING!','you',size=94,s='knock'); K(4,'fast','FAST! FAST!','John',size=140,s='run'); K(4,'hearts','CLEAN YOUR HEART!',size=100,s='sparkle')
    T(5,'li'); K(5,'somebody','WHO IS IT?','It',size=140,s='mystery'); K(5,'Jesus','JESUS!','But',size=190,s='voicebell'); K(5,'never','NEVER DID WRONG','He',size=106,s='bell')
    T(6,'me'); K(6,'me','TO ME?!','But',size=170,s='boing'); B(6,'Let','b2','This',cx=0.50,cy=0.10,s='chime'); K(6,'right','THE RIGHT THING',size=112,s='harp')
    T(7,'wa'); K(7,'down','DOWN...','And',size=150,s='waterdrop'); K(7,'up','UP!','heaven',size=190,s='splash',dy=-400); K(7,'opened','HEAVEN OPENED!',size=116,s='fanfare')
    T(8,'do'); K(8,'dove','LIKE A DOVE','And',size=136,s='wings'); K(8,'voice','A VOICE!','This',size=150,s='voicebell'); K(8,'beloved','MY BELOVED SON','in',size=116,s='harp')
    T(9,'th'); K(9,'Father','THE FATHER SPEAKS','The',size=98,s='bell'); BAR(9,1,'Father'); K(9,'Son','THE SON IN THE WATER','And',size=88,s='waterdrop'); BAR(9,2,'Son'); K(9,'dove','THE SPIRIT, A DOVE','Three',size=94,s='wings'); BAR(9,3,'dove'); K(9,'one','ONE GOD!','We',size=170,s='voicebell'); K(9,'Trinity','THE HOLY TRINITY!',size=100,s='fanfare')
    T(10,'ep'); K(10,'Epiphany','EPIPHANY!','In',size=150,s='churchbell'); K(10,'water','HOLY WATER','and',size=140,s='waterdrop'); K(10,'sugar','SUGAR CANE! YUM!',size=106,s='crunch')
    T(11,'ch'); K(11,'you','YOU, TOO!','something',size=150,s='pop'); K(11,'arms','GOD OPENED HIS ARMS','and',size=88,s='harp'); B(11,'You','b3',n=2,cx=0.22,cy=0.22,s='fanfare')""")
run(D)
