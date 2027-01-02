import sys; sys.path.insert(0,'/root/g1'); from kit2 import *
D={}
D['g41']=dict(name='G1 4.1S Stuck With the Pigs',font='chewy',fs=1.1,paper='wood',ink=WH,deep=(90,50,20),edge=(255,214,110),tcol='brown',grad=((255,255,255),(255,236,170),(255,190,70)),tc=[(120,76,36),(246,150,170),(120,180,80)],tr4=['blobs','leafs','zoom','curt'],trs={9:'sunray',4:'dots',11:'heart'},seed=4101,
 shots=R11,ititle=('Stuck With the Pigs?!','The son who came home'),otitle=('Come Back Home','His arms are open'),ibg='s2a1',obg='s9a1',
 labels={'oi':('Oink, oink!','🐷','pink'),'fa':('The big farm','🏡','green'),'mo':('Give me my money!','💰','red',52),'ci':('The faraway city','🎉','purple',54),'em':('Empty!','👜','navy'),'pi':('Feeding the pigs','🐖','brown',54),'go':('I will go home','👣','orange'),'wa':('Waiting...','👀','blue'),'ru':('He ran!','🏃','orange'),'pa':("Let's have a party!",'🎊','purple',52),'go2':('God is our Father','❤️','red',54)},
 bubs={'b1':('I am so sorry.','brown',58,'l')},
 q=('What did the father do?','❤️'),qw='What',opts=[('He shouted','😠','shouted'),('He closed the door','🚪','door'),('He ran and hugged him','🤗','ran')],ok='Ran and hugged him!',
 verse='I will arise, and go to my father.',vref='Luke 15:18',vrw='Luke',vsky=((60,90,130),(200,150,80),(255,230,160)),vemo=('❤️','🏡','🐷','💍'),hot=['arise','father'],cap=CAPS['sand'],
 gfx="""
    T(1,'oi'); K(1,'Oink','OINK, OINK!','Its',size=150,s='oink'); K(1,'muddy','MUDDY!','Its',size=170,s='splash'); K(1,'stinky','STINKY!','And',size=170,s='boing'); K(1,'food','EAT THEIR FOOD?!','How',size=108,s='rumble')
    T(2,'fa'); K(2,'food','GOOD FOOD','soft',size=140,s='pop'); K(2,'beds','SOFT BEDS','and',size=140,s='lullaby'); K(2,'love','SO MUCH LOVE!',size=124,s='harp')
    T(3,'mo'); K(3,'Now','NOW!','I',size=210,s='thud'); K(3,'away','GO AWAY?','The',size=150,s='mystery'); K(3,'sad','VERY SAD','But',size=150,s='sadnote')
    T(4,'ci'); K(4,'clothes','NEW CLOTHES!','Big',size=130,s='chime'); K(4,'parties','BIG PARTIES!','Ice',size=130,s='crowd'); K(4,'Ice','ICE CREAM!','Yoohoo',size=150,s='pop'); K(4,'Yoohoo','YOO-HOO!','He',size=170,s='boing'); K(4,'never','HE NEVER CALLED',size=108,s='sadnote')
    T(5,'em'); K(5,'Empty','EMPTY!','The',size=200,s='mystery'); K(5,'gone','NO MONEY!','And',size=150,s='coins'); K(5,'gone','NO FRIENDS!','And',n=1,size=140,s='sadnote'); K(5,'food','NO FOOD!',size=160,s='rumble')
    T(6,'pi'); K(6,'pigs','OINK?','He',size=180,s='oink'); K(6,'cried','HE CRIED','Even',size=150,s='waterdrop'); K(6,'bread','BREAD AT HOME...',size=108,s='harp')
    T(7,'go'); K(7,'wrong','I WAS WRONG','I',size=130,s='sadnote'); K(7,'up','GET UP!','and',size=170,s='ding'); B(7,'Father','b1','And',cx=0.24,cy=0.22,s='chime'); K(7,'walk','GOING HOME!',size=130,s='steps')
    T(8,'wa'); K(8,'Somebody','WHO IS IT?','Every',size=140,s='mystery'); K(8,'day','EVERY SINGLE DAY','Waiting',size=102,s='tick'); K(8,'Waiting','WAITING...','And',size=150,s='tick'); K(8,'waiting','AND WAITING...',n=1,size=124,s='harp')
    T(9,'ru'); K(9,'Far','FAR AWAY!','And',size=150,s='mystery'); K(9,'ran','HE RAN!','He',size=190,s='run'); K(9,'hugged','A BIG HUG!','mud',size=150,s='fanfare'); K(9,'mud','MUD AND ALL!',size=130,s='splash')
    T(10,'pa'); K(10,'robe','THE BEST ROBE!','A',size=116,s='shawl'); K(10,'ring','A RING!','New',size=170,s='chime'); K(10,'shoes','NEW SHOES!','My',size=140,s='pop'); K(10,'found','FOUND!','Lets',size=190,s='fanfare'); K(10,'party','PARTY!',size=200,s='crowd'); CFT(10,'party',cy=0.85)
    T(11,'go2'); K(11,'God','HE IS GOD!','When',size=150,s='voicebell'); K(11,'back','COME BACK','and',size=150,s='harp'); K(11,'running','HE IS RUNNING TO YOU!',size=84,s='fanfare')""")
D['g42']=dict(name='G1 4.2 Bugs for Breakfast',font='ranchers',fs=1.1,paper='comic',lbl=(255,246,214),ink=(110,50,10),deep=(110,50,10),edge=(200,240,90),tcol='orange',grad=((255,255,255),(246,255,190),(190,230,60)),tc=[(230,120,40),(30,170,180),(170,210,60)],tr4=['zoom','drip','flip','dots'],trs={7:'bubbles',9:'sunray',11:'cloud'},seed=4202,
 shots=R11,ititle=('Bugs for Breakfast?!','John the Baptist'),otitle=('Get Your Heart Ready','Turn back to God'),ibg='s3a1',obg='s9a1',
 labels={'cr':('Crunch!','🦗','green'),'jo':('John the Baptist','🏜️','brown',54),'wh':('A message!','📣','red'),'ki':('The king is coming','👑','purple',52),'he':('Your heart!','❤️','red'),'tu':('Turn around','↩️','orange'),'ri':('In the river','💧','blue'),'no':('Not me!','✋','brown'),'la':('There He is!','✨','orange'),'ni':('Every night','🌙','navy'),'su':('Ready for Sunday','⛪','green',54)},
 bubs={'b1':('There He is!','brown',60,'l')},
 q=('What does repent mean?','❤️'),qw='What',opts=[('Run fast','🏃','Run'),('Eat honey','🍯','honey'),('Turn back to God','↩️','stop')],ok='Turn back to God!',
 verse='Repent, for the kingdom of heaven is at hand!',vref='Matthew 3:2',vrw='Matthew',vsky=((110,50,10),(230,130,50),(255,236,150)),vemo=('🦗','🍯','💧','❤️'),hot=['repent','kingdom','heaven'],cap=CAPS['cream'],
 gfx="""
    T(1,'cr'); K(1,'Crunch','CRUNCH!','Would',size=200,s='crunch'); K(1,'bug','A BUG?!','One',size=180,s='boing'); K(1,'day','EVERY DAY!','And',size=150,s='crunch'); K(1,'message','A MESSAGE!',size=150,s='bell')
    T(2,'jo'); K(2,'desert','IN THE DESERT','His',size=116,s='coldwind'); K(2,'Itchy','ITCHY!','And',size=180,s='scribble'); K(2,'honey','WILD HONEY!',size=130,s='chime')
    T(3,'wh'); K(3,'hot','SO HOT!','just',size=150,s='flames'); K(3,'message','FROM GOD!','A',size=150,s='voicebell'); K(3,'King','A KING IS COMING!',size=100,s='fanfare')
    T(4,'ki'); K(4,'streets','CLEAN!','You',size=170,s='scribble'); K(4,'road','FIX THE ROAD!','You',size=124,s='knock'); K(4,'stones','NO STONES!',size=140,s='thud')
    T(5,'he'); K(5,'hearts','YOUR HEARTS!','he',size=130,s='voicebell'); K(5,'Repent','REPENT!','For',size=180,s='bell'); K(5,'near','IT IS NEAR!',size=140,s='fanfare')
    T(6,'tu'); K(6,'stop','STOP!','And',size=210,s='toot'); K(6,'around','TURN AROUND!','If',size=124,s='zip'); K(6,'wrong','THE WRONG WAY','you',size=112,s='mystery'); K(6,'God','WALK TO GOD!',size=130,s='fanfare')
    T(7,'ri'); K(7,'sorry','SORRY, GOD','And',size=140,s='harp'); K(7,'Splash','SPLASH!','They',size=200,s='splash'); K(7,'clean','CLEAN!','and',size=170,s='sparkle'); K(7,'new','AND NEW!',size=170,s='chime')
    T(8,'no'); K(8,'King','THE KING?','No',size=150,s='mystery'); K(8,'No','NO!','said',size=210,s='pop'); K(8,'greater','SOMEBODY GREATER!','I',size=96,s='fanfare'); K(8,'shoes','NOT EVEN HIS SHOES',size=92,s='harp')
    T(9,'la'); B(9,'Look','b1','The',cx=0.50,cy=0.16,s='bell'); K(9,'Lamb','THE LAMB OF GOD!','It',size=102,s='voicebell'); K(9,'Jesus','JESUS!',size=200,s='fanfare')
    T(10,'ni'); K(10,'kind','WAS I KIND?','Did',size=130,s='chime'); K(10,'truth','DID I TELL THE TRUTH?','And',size=82,s='ding'); K(10,'sorry','SORRY','and',size=160,s='harp'); K(10,'thank','THANK YOU!',size=150,s='voicebell')
    T(11,'su'); K(11,'pray','WE PRAY','We',size=150,s='churchbell'); K(11,'bath','A BATH!','and',size=160,s='splash'); K(11,'clothes','NICE CLOTHES!','And',size=120,s='zip'); K(11,'hearts','AND OUR HEARTS!',size=108,s='fanfare')""")
D['g43']=dict(name='G1 4.3 Born Again',font='dynapuff',fs=0.94,paper='scallop',ink=(30,70,120),deep=(30,80,130),edge=(255,226,150),tcol='blue',grad=((255,255,255),(226,244,255),(150,206,250)),tc=[(120,180,226),(255,255,255),(200,50,60)],tr4=['bubbles','wings','heart','cloud'],trs={5:'sunray',6:'drip',10:'star'},seed=4303,
 shots=R11,ititle=('Born Again?!','The day of baptism'),otitle=('You Are a Child of God','Thank You for my baptism'),ibg='s2a1',obg='s10a1',
 labels={'ba':('Baby Youstina','👶','pink'),'fa':('Sunday morning','☀️','orange'),'wa':('The holy water','💧','blue'),'no':('No!','✋','red'),'ye':('Yes!','☀️','orange'),'on':('One, two, three!','💦','teal',54),'ne':('Brand new!','✨','blue'),'oi':('The holy oil','💛','orange'),'ey':('Eyes, ears, hands','👀','green',54),'wh':('White as snow','🤍','red'),'yo':('You, too!','📷','purple')},
 bubs={'b1':('I believe, too!','blue',56,'r')},
 bar=['☁️','✝️','🕊️'],barc='blue',
 q=('How many times in the water?','💧',68),qw='How',opts=[('One time','1️⃣','One'),('Ten times','🔟','Ten'),('Three times','3️⃣','three')],ok='Three times!',
 verse='Arise and be baptized, and wash away your sins.',vref='Acts 22:16',vrw='Acts',vsky=((30,80,130),(110,180,230),(246,250,255)),vemo=('💧','👶','🕊️','❤️'),hot=['baptized','wash'],cap=CAPS['white'],
 gfx="""
    T(1,'ba'); K(1,'Shh','SHH!','A',size=200,s='shh'); K(1,'biggest','THE BIGGEST DAY!','Today',n=0,size=108,s='fanfare'); K(1,'Born','BORN AGAIN?!','How',size=140,s='mystery')
    T(2,'fa'); K(2,'family','THE WHOLE FAMILY!','Grandma',size=98,s='chime'); K(2,'excited','SO EXCITED!',size=136,s='boing')
    T(3,'wa'); K(3,'basin','A BIG, DEEP BASIN','It',size=96,s='waterdrop'); K(3,'warm','WARM WATER','And',size=140,s='splash'); K(3,'holy','HOLY WATER!',size=136,s='voicebell')
    T(4,'no'); K(4,'Satan','NO!','No',size=220,s='thud'); K(4,'bad','NO TO ALL BAD!','And',size=116,s='thud'); K(4,'around','TURN AROUND!',size=120,s='zip')
    T(5,'ye'); K(5,'sun','TO THE EAST!','And',size=124,s='chime'); K(5,'Yes','YES!','I',size=220,s='fanfare'); K(5,'believe','I BELIEVE!','And',size=150,s='voicebell'); B(5,'I','b1',n=1,cx=0.62,cy=0.12,s='chime')
    T(6,'on'); K(6,'One','ONE!','In',size=200,s='splash'); BAR(6,1,'One'); K(6,'Father','THE FATHER','Two',size=124,s='bell'); K(6,'Two','TWO!','And',size=200,s='splash'); BAR(6,2,'Two'); K(6,'Son','THE SON','Three',size=140,s='bell'); K(6,'Three','THREE!','And',size=200,s='splash'); BAR(6,3,'Three'); K(6,'Holy','THE HOLY SPIRIT!',size=104,s='voicebell')
    T(7,'ne'); K(7,'Waah','WAAH!','She',size=200,s='found'); K(7,'wet','ALL WET!','But',size=150,s='splash'); K(7,'new','BRAND NEW!','All',size=140,s='sparkle'); K(7,'child','A CHILD OF GOD!',size=108,s='fanfare')
    T(8,'oi'); K(8,'Myron','THE MYRON','He',size=140,s='waterdrop'); K(8,'cross','A LITTLE CROSS','Thirtysix',size=112,s='bell'); K(8,'Thirtysix','36 TIMES!',size=160,s='fanfare')
    T(9,'ey'); K(9,'eyes','HER EYES','Her',size=150,s='pop'); K(9,'ears','HER EARS','Her',size=150,s='pop'); K(9,'hands','HER HANDS','And',size=150,s='pop'); K(9,'Holy','THE HOLY SPIRIT!',size=104,s='shimmer')
    T(10,'wh'); K(10,'white','WHITE AS SNOW!','And',size=112,s='shimmer'); K(10,'red','A RED RIBBON','And',size=120,s='shawl'); K(10,'sings','LA LA LA!','And',size=150,s='crowd'); K(10,'first','HER FIRST COMMUNION!',size=84,s='churchbell')
    T(11,'yo'); K(11,'you','YOU, TOO!','You',size=160,s='fanfare'); K(11,'small','SO SMALL!','you',size=150,s='pop'); K(11,'God','GOD REMEMBERS!','So',size=112,s='voicebell'); K(11,'pictures','LOOK AT THE PICTURES!',size=80,s='click')""")
D['g44']=dict(name='G1 4.4 Why So Heavy',font='paytone',fs=0.92,paper='stone',lbl=(236,238,244),ink=(40,54,84),deep=(30,50,90),edge=(255,190,80),tcol='blue',grad=((255,255,255),(236,240,250),(180,196,224)),tc=[(70,110,170),(255,170,60),(200,210,224)],tr4=['blocks','zoom','dots','swirl'],trs={8:'wings',9:'sunray',7:'heart'},seed=4404,
 shots=R11,ititle=('Why So Heavy?!','The gift of confession'),otitle=('Light as a Feather','Jesus takes it away'),ibg='s5a1',obg='s8a1',
 labels={'st':('So heavy!','🎒','green'),'li':('A little lie','🪥','blue'),'ch':('Clunk! Clunk!','🍫','brown'),'sa':('A heavy heart','💙','navy'),'gi':('Confession','🎁','red'),'se':('A secret','🤫','purple'),'cr':('Jesus forgives','✝️','orange'),'ru':('Whoosh!','🪶','teal'),'je':('He took our stones','❤️','red',54),'ni':('Every night','🌙','navy'),'re':('A new day','🪥','orange')},
 bubs={'b1':('I brushed my teeth!','blue',54,'l'),'b2':('I am sorry for this.','blue',52,'l'),'b3':("I'm sorry.",'purple',60,'l')},
 bar=['🪥','🍫','😠'],barc='red',
 q=('What happens to our stones?','🎒'),qw='What',opts=[('We hide them','🙈','hide'),('They get bigger','📈','bigger'),('Jesus takes them away','✨','Jesus')],ok='Jesus takes them!',
 verse='If we confess our sins, He is faithful and just to forgive us.',vref='1 John 1:9',vrw='First',vsky=((30,50,90),(90,130,190),(255,220,160)),vemo=('🪶','✝️','❤️','🎒'),hot=['confess','faithful','forgive'],cap=CAPS['navy'],
 gfx="""
    T(1,'st'); K(1,'books','NO BOOKS!','There',size=150,s='pop'); K(1,'stones','STONES!','One',size=180,s='thud'); K(1,'Oof','OOF!','How',size=200,s='thud'); K(1,'down','PUT IT DOWN?',size=120,s='mystery')
    T(2,'li'); B(2,'I','b1','But',cx=0.46,cy=0.10,s='pop'); K(2,'didnt',"HE DIDN'T!",'Clunk',size=140,s='mystery'); K(2,'Clunk','CLUNK!','One',size=200,s='thud'); BAR(2,1,'Clunk')
    T(3,'ch'); K(3,'chocolate','HER CHOCOLATE!','Clunk',size=110,s='crunch'); K(3,'Clunk','CLUNK!','And',size=200,s='thud'); BAR(3,2,'Clunk'); K(3,'mean','A MEAN WORD!','Clunk',size=120,s='rumble'); K(3,'Clunk','CLUNK! CLUNK!','Now',n=1,size=150,s='thud'); BAR(3,3,'mean'); K(3,'walk','TOO HEAVY!',size=140,s='thud')
    T(4,'sa'); K(4,'play','NO PLAYING...','When',size=120,s='sadnote'); K(4,'heavy','A HEAVY HEART','And',size=112,s='sadnote'); K(4,'God','GOD WANTS TO HELP!',size=92,s='harp')
    T(5,'gi'); K(5,'gift','A WONDERFUL GIFT!','It',size=98,s='found'); K(5,'confession','CONFESSION','We',size=136,s='bell'); B(5,'I','b2',cx=0.24,cy=0.22,s='chime')
    T(6,'se'); K(6,'angry','NOT ANGRY!','He',size=140,s='chime'); K(6,'never','NEVER, NEVER TELLS!','It',size=88,s='shh'); K(6,'secret','A SECRET!','between',size=150,s='shh')
    T(7,'cr'); K(7,'better','HOW TO DO BETTER','And',size=96,s='ding'); K(7,'cross','THE CROSS','And',size=140,s='bell'); K(7,'forgives','JESUS FORGIVES YOU!',size=88,s='voicebell')
    T(8,'ru'); K(8,'Whoosh','WHOOSH!','All',size=200,s='coldwind2'); K(8,'gone','ALL GONE!','Every',size=160,s='fanfare'); K(8,'feather','LIKE A FEATHER!','He',size=110,s='wings'); K(8,'run','RUN!','He',size=190,s='run'); K(8,'jump','JUMP!',size=200,s='boing')
    T(9,'je'); K(9,'cross','HE DIED FOR US','and',size=116,s='bell'); K(9,'rose','HE ROSE AGAIN!','He',size=116,s='fanfare'); K(9,'all','ALL OUR STONES',size=114,s='voicebell')
    T(10,'ni'); K(10,'six','YOU ARE 6!','Soon',size=150,s='pop'); K(10,'Soon','SOON!','And',size=170,s='ding'); K(10,'night','TELL JESUS','And',size=140,s='harp'); B(10,'Im','b3',cx=0.40,cy=0.12,s='chime')
    T(11,'re'); K(11,'new','A NEW CHOCOLATE!','He',size=100,s='chime'); K(11,'sorry','SORRY!','And',size=170,s='harp'); K(11,'really','HE REALLY DID IT!',size=98,s='scribble')""")
D['g45']=dict(name='G1 4.5 Where Is Number 100',font='cherrybomb',fs=1.0,paper='puff',ink=(30,80,60),deep=(20,34,80),edge=(255,226,150),tcol='navy',grad=((255,255,255),(255,244,210),(255,210,120)),tc=[(40,60,130),(250,246,236),(120,180,90)],tr4=['cloud','dots','leafs','curt'],trs={9:'star',5:'zoom',10:'sunray'},seed=4505,
 shots=R11,ititle=('Where Is Number 100?!','The good shepherd'),otitle=('He Knows Your Name','Jesus, my shepherd'),ibg='s2a1',obg='s9a1',
 labels={'co':('97, 98, 99...','🐑','orange'),'ma':('Marcos','🧔','green'),'pl':('Green grass','🌿','green'),'na':('Psst!','🤫','purple'),'al':('All alone','😟','brown'),'ni':('So dark','🌙','navy'),'ou':('He ran out!','🏮','orange'),'li':('Listen...','👂','blue'),'fo':('He found him!','🎉','orange'),'je':('The good shepherd','✨','blue',54),'yo':('You are His','💛','pink')},
 bubs={'b1':('Come with me!','purple',58,'l'),'b2':('Foufou! Foufou!','green',58,'l')},
 q=('How many sheep did he go out to find?','🐑',58),qw='How',opts=[('One hundred','💯','hundred'),('Ninety-nine','9️⃣','ninetynine'),('Just one','1️⃣','just')],ok='Just one!',
 verse='The Lord is my shepherd. I shall not want.',vref='Psalm 23:1',vrw='Psalm',vsky=((20,34,80),(70,110,170),(255,230,170)),vemo=('🐑','🏮','🌙','💛'),hot=['lord','shepherd'],cap=CAPS['mint'],
 gfx="""
    T(1,'co'); K(1,'Ninetyseven','97...','Ninetyeight',size=190,s='tick'); K(1,'Ninetyeight','98...','Ninetynine',size=190,s='tick'); K(1,'Ninetynine','99...','Wait',size=190,s='tick'); K(1,'hundred','100?!','Somebody',size=200,s='mystery'); K(1,'missing','MISSING!','Baa',size=160,s='mystery'); K(1,'Baa','BAA...',size=170,s='baa')
    T(2,'ma'); K(2,'hundred','100 SHEEP!','and',size=150,s='baa'); K(2,'name','HE KNOWS EVERY NAME!','Snowy',size=82,s='voicebell'); K(2,'Snowy','SNOWY!','Cotton',size=170,s='pop'); K(2,'Cotton','COTTON!','And',size=160,s='pop'); K(2,'Foufou','FOUFOU!',size=170,s='boing')
    T(3,'pl'); K(3,'eat','THEY EAT','they',size=150,s='crunch'); K(3,'jump','THEY JUMP','and',size=150,s='boing'); K(3,'near','MARCOS IS NEAR',size=110,s='harp')
    T(4,'na'); B(4,'Come','b1','I',cx=0.24,cy=0.22,s='mystery'); K(4,'better','A BETTER PLACE?','Foufou',size=106,s='mystery'); K(4,'went','HE WENT...',size=150,s='steps')
    T(5,'al'); K(5,'fun','FUN!','But',size=190,s='boing'); K(5,'grass','NO GRASS','And',size=150,s='pop'); K(5,'water','NO WATER','And',size=150,s='pop'); K(5,'Byebye','BYE-BYE!','Foufou',size=160,s='run'); K(5,'alone','ALL ALONE',size=150,s='sadnote')
    T(6,'ni'); K(6,'cold','BRRR!','Baa',size=180,s='coldwind2'); K(6,'Baa','BAA!','cried',size=200,s='baa'); K(6,'nobody','NOBODY ANSWERED','He',size=102,s='crickets'); K(6,'cried','HE CRIED',n=1,size=150,s='waterdrop')
    T(7,'ou'); K(7,'Ninetynine','99!','Where',size=200,s='mystery'); K(7,'No','NO!','He',size=210,s='thud'); K(7,'lantern','HIS LANTERN!','and',size=130,s='click'); K(7,'ran','HE RAN OUT!',size=136,s='run')
    T(8,'li'); K(8,'hills','OVER THE HILLS','Through',size=112,s='steps'); K(8,'thorns','THROUGH THE THORNS','Foufou',size=90,s='rustle'); B(8,'Foufou','b2','And',cx=0.38,cy=0.22,s='bell'); K(8,'Baa','BAA.',size=170,s='baa')
    T(9,'fo'); K(9,'found','FOUND!','Marcos',size=190,s='fanfare'); K(9,'angry','NOT ANGRY!','He',size=140,s='harp'); K(9,'kissed','A KISS!','and',size=160,s='pop'); K(9,'sang','LA LA LA!','And',size=150,s='harp'); K(9,'party','A BIG PARTY!',size=136,s='crowd')
    T(10,'je'); K(10,'good','THE GOOD SHEPHERD','He',size=92,s='voicebell'); K(10,'name','HE KNOWS YOUR NAME','He',size=90,s='harp'); K(10,'find','HE WILL FIND YOU!',size=100,s='fanfare')
    T(11,'yo'); K(11,'biggest','NOT THE BIGGEST?','or',size=84,s='pop',dy=50); K(11,'smartest','NOT THE SMARTEST?','He',size=84,s='pop',dy=50); K(11,'loves','HE LOVES YOU!','because',size=84,s='harp',dy=50); K(11,'His','YOU ARE HIS.',size=84,s='voicebell',dy=50)""")
D['g46']=dict(name='G1 4.6 She Never Gave Up',font='lilita',fs=1.04,paper='scroll',lbl=(255,244,220),ink=(30,50,100),deep=(24,44,96),edge=(244,206,120),tcol='blue',grad=((255,255,255),(255,240,200),(240,190,90)),tc=[(40,80,150),(206,110,70),(240,226,190)],tr4=['drip','leafs','curt','star'],trs={9:'sunray',6:'swirl',10:'heart'},seed=4606,
 shots=R11,ititle=('She Never Gave Up!','Saint Monica and her son'),otitle=('Keep Praying','God hears you'),ibg='s6a1',obg='s10a1',
 labels={'dr':('Drip, drip, drip','💧','blue'),'mo':('Mother and son','👩‍👦','orange'),'ba':('Bad friends','🍐','red'),'pr':('She prayed!','🙏','blue'),'ye':('Year after year','📅','purple',54),'sh':('He sailed away','⛵','teal'),'bi':('A wise bishop','✝️','brown'),'ga':('In the garden','🌳','green'),'re':('He read it!','📖','orange'),'hu':('I believe!','🤗','red'),'yo':("Don't stop!",'⭐','navy')},
 bubs={'b1':("I don't need to pray.",'brown',52,'l'),'b2':('Take it, and read!','green',54,'l')},
 q=('What did Saint Monica do?','💧'),qw='What',opts=[('She gave up','😞','gave'),('She ran away','🏃','ran'),('She never stopped praying','🙏','never')],ok='Never stopped praying!',
 verse='In everything, by prayer, let your requests be made known to God.',vref='Philippians 4:6',vrw='Philippians',vsky=((24,44,96),(90,120,170),(250,214,150)),vemo=('🙏','💧','⛵','📖'),hot=['everything','prayer','god'],cap=CAPS['sand'],
 gfx="""
    T(1,'dr'); K(1,'Drip','DRIP... DRIP... DRIP','A',size=106,s='waterdrop'); K(1,'yesterday','YESTERDAY, TOO','And',size=112,s='tick'); K(1,'What','WHAT DOES SHE WANT?',size=86,s='mystery')
    T(2,'mo'); K(2,'Saint','SAINT MONICA','She',size=124,s='bell'); K(2,'smart','SO SMART!','He',size=150,s='ding'); K(2,'forgot','HE FORGOT GOD',size=112,s='sadnote')
    T(3,'ba'); K(3,'stole','THEY STOLE','and',size=140,s='mystery'); K(3,'lies','THEY LIED','and',size=150,s='rumble'); B(3,'I','b1','And',cx=0.52,cy=0.10,s='pop'); K(3,'broke','IT BROKE HER HEART',size=92,s='crash')
    T(4,'pr'); K(4,'shout','SHOUT?','She',size=170,s='rumble'); K(4,'give','GIVE UP?','But',size=150,s='sadnote'); K(4,'stronger','SOMETHING STRONGER!','She',size=86,s='mystery'); K(4,'prayed','SHE PRAYED!',size=140,s='voicebell')
    T(5,'ye'); K(5,'Monday','MONDAY','She',size=150,s='tick'); K(5,'Tuesday','TUESDAY','She',size=150,s='tick'); K(5,'one','1 YEAR...','Two',size=150,s='tick'); K(5,'Two','2 YEARS...','Five',size=150,s='tick'); K(5,'Five','5 YEARS!','And',size=150,s='tick'); K(5,'nothing','NOTHING CHANGED',size=104,s='sadnote')
    T(6,'sh'); K(6,'goodbye','NO GOODBYE!','Monica',size=130,s='sail'); K(6,'cried','SHE CRIED','But',size=140,s='waterdrop'); K(6,'up','SHE GOT UP!','and',size=140,s='ding'); K(6,'sea','OVER THE SEA!',size=124,s='sea')
    T(7,'bi'); K(7,'peace','GO IN PEACE','he',size=130,s='harp'); K(7,'never','GOD WILL NEVER FORGET',size=82,s='voicebell')
    T(8,'ga'); K(8,'empty','AN EMPTY HEART','And',size=108,s='sadnote'); K(8,'child','A CHILD SINGS...','Take',size=108,s='mystery'); B(8,'Take','b2',cx=0.50,cy=0.12,s='chime')
    T(9,'re'); K(9,'opened','HE OPENED THE BIBLE','and',size=86,s='pageturn'); K(9,'light','A LIGHT WENT ON!','He',size=106,s='shimmer'); K(9,'believe','I BELIEVE!','I',size=160,s='fanfare')
    T(10,'hu'); K(10,'hug','WHAT A HUG!','Augustine',size=136,s='harp'); K(10,'baptized','BAPTIZED!','And',size=150,s='splash'); K(10,'saint','A GREAT SAINT!','God',size=116,s='fanfare'); K(10,'answered','GOD ANSWERED!',size=116,s='voicebell')
    T(11,'yo'); K(11,'today','NOT TODAY?','dont',size=140,s='tick'); K(11,'stop',"DON'T STOP!",'Pray',size=140,s='bell'); K(11,'tomorrow','AGAIN TOMORROW!','God',size=100,s='chime'); K(11,'hears','GOD HEARS YOU','He',size=116,s='voicebell'); K(11,'working','GOD IS WORKING!',size=108,s='fanfare')""")
run(D)
