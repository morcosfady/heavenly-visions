from pc import *
X=[]
# 5.1 library: magical library Pixar
LIB=PSTY("Magical library look with warm golden lamp light, giant wooden shelves, floating dust and glowing pages, deep green and amber colors, Pixar-like faces, rich detail")
EL="ELIAS (a boy of six, light olive skin, wavy brown hair, round glasses, a dark-green sweater, brown trousers)"
X+=save('g51',[SH_("one boy twice, front and side",EL),
("s1a1","A",f"Close view: {EL} holds up one open hand with exactly five fingers and looks at it with big curious eyes, soft golden glow around the fingers. {O1}"),
("s2a1","A",f"{EL} stands very small in front of a gigantic round wooden library with endless shelves full of books and looks up amazed, golden light. {O1}"),
("s3a1","-","A big open book lies on a wooden table with blank pages: out of the left page rises a small glowing scene of desert, tents and a mountain, out of the right page rises a small glowing scene of a stable with a bright star. No people, no writing."),
("s4a1","-","Out of a glowing open book rises a small magical paper scene: a mountain with two smooth stone tablets without writing, above it sun, moon, earth and trees. No people."),
("s5a1","-","Out of a glowing open book rises a small magical paper scene: a castle with flags, a golden crown, a sling with five stones and a royal green dress on a stand. No people."),
("s6a1","-","Out of a glowing open book rises a small magical paper scene: a golden harp with light waves and white birds over green hills with sheep. No people."),
("s7a1","-","Out of a glowing open book rises a small magical scene: an old prophet with light olive skin and a long white beard in a brown robe stands on a rock and points to one very bright star in the night sky. "+O1),
("s8a1","-",f"Out of a glowing open book rises a small magical scene: {JE} walks over a green hill with open arms and children with light olive skin run to Him happily. {FV}"),
("s9a1","-","In a stone room at a wooden table: an apostle about fifty with light olive skin, a bald front, brown hair at the sides and a long brown beard in a white tunic with a red cloak writes with a feather on a long paper scroll without visible text by the light of one oil lamp. "+O1),
("s10a1","-",f"On an island cliff over the blue sea: an old man about eighty with light olive skin and long white hair and beard in a white robe kneels and looks up amazed at the sky that opens with golden light and clouds like a shining city. {O1}"),
("s11a1","A",f"In a dark bedroom: {EL} sits on his bed and opens a big book, warm golden light shines out of the book like a lamp and lights the whole room and a path on the floor. {O1}"),
("s13a1","-",BIB("a small shining oil lamp and round glasses")),
("s14a1","A",f"In a bedroom at evening with a warm lamp: {EL} in a green pajama kneels beside the bed with folded hands and closed eyes and prays, a book on the bed. {O1}")],
[("T1","A",f"{EP} On the RIGHT half {EL}, very big close view, looks with a giant amazed open mouth at a glowing open book in his hands, golden light and small sparks fly out of it. The LEFT half is a dark-green library wall, blurry. Exactly one person. "+tt("73 BOOKS","IN ONE?!",L_,"Book style: very huge golden embossed letters, first line white, second line bright gold, thick dark-green outline."))],LIB)
# 5.2 authors: ink/parchment illuminated
PAR=PSTY("Beautiful illuminated old-manuscript storybook look on warm parchment tones with gold details, ink lines and watercolor, glowing light, sweet expressive faces")
TO="TONY (a boy of six, light olive skin, short dark hair, a striped blue pajama)"
GP="GRANDPA (a kind man about seventy, light olive skin, white hair, a short white beard, glasses, a brown cardigan)"
X+=save('g52',[SH_("two people",TO,GP),
("s1a1","-","Four men with light olive skin side by side with space between them: a young king with a golden crown and a harp, a shepherd with a staff, a fisherman with a net, a doctor with a small bag and a scroll. Exactly four people. "+FV),
("s2a1","-","Close view: a hand with light olive skin writes with a white feather on a long old parchment without visible text, a small clay oil lamp and an ink pot on a wooden table. No face, no letters."),
("s3a1","-","Three scenes side by side with soft borders: an old man with a white beard writes in front of a tent in the desert, a young shepherd boy with red-brown hair writes under stars beside sheep, a man with a brown beard writes in a prison cell with a small window. "+O3),
("s4a1","-","A white dove made of golden light flies over an open parchment with a feather, soft rays fall on the page, no writing. No people."),
("s5a1","-","A man about forty with light olive skin and short brown hair and beard in a blue robe writes at a table with a happy thoughtful face, a soft golden glow falls on his heart and his hand from above. "+O1),
("s6a1","-","A small orchestra on a stage with people with light olive skin: a woman with a violin, a man with a trumpet, a man with a drum, a conductor in the middle from behind with lifted hands, golden music waves. "+FV),
("s7a1","-","A big old closed book with a golden cross lies in the middle of an open fire and does not burn at all, it shines bright golden, dark background. No people, no writing."),
("s8a1","-","A girl of six with light olive skin and long black hair in a red dress hugs a big closed book with a golden cross with both arms and closed eyes and smiles, soft warm light around her. "+O1),
("s9a1","A",f"In an armchair beside a lamp at night: {GP} reads from a big old open book, {TO} sits beside him under a blanket and smiles calm. {O2}"),
("s10a1","-",f"In {CHI}: {ABO} holds up a big golden closed book with a cross high with both hands, families with light olive skin stand and look at it quietly. {FV}"),
("s11a1","-","On a small night table next to a child bed: a closed book with a golden cross, a small lamp and a toy bear, moonlight through the window. No people, no writing."),
("s13a1","-",BIB("a white feather pen and a small ink pot")),
("s14a1","A",f"In a bedroom at evening: {TO} kneels beside the bed with folded hands and closed eyes and prays. {O1}")],
[("T1","-",f"SCENE: an epic illuminated storybook cover for children. On the RIGHT half a big old closed book with a golden cross stands in the middle of giant flames and does not burn, it shines bright golden. The LEFT half is a dark-blue background with small sparks. No people. "+tt("IT DID NOT","BURN?!",L_,"Fire style: very huge letters with a burning glow, first line white, second line bright orange-yellow, thick dark-brown outline."))],PAR)
# 5.3 sower: macro nature
MAC=PSTY("Charming macro nature 3D look from very close to the ground, big seeds and plants, morning dew and sun rays, rich earth brown, fresh green and sky blue, Pixar-like faces")
FM="THE FARMER (a friendly man about forty-five, light olive skin, curly brown hair and a brown beard, a sand-colored tunic, a brown bag with seeds)"
MR="MARINA (a girl of six, light olive skin, short curly light-brown hair, a yellow rain jacket)"
X+=save('g53',[SH_("two people",FM,MR),
("s1a1","-","Extreme close view: one tiny golden-brown seed lies on an open child hand with light olive skin, inside the seed a tiny green plant glows like a secret. No face."),
("s2a1","-",f"At a lake shore: {JE} sits in a wooden boat and tells a story with open hands, many people with light olive skin sit on the beach and listen. {FV}"),
("s3a1","A",f"On a field: {FM} throws golden seeds with a big swing of his arm, seeds fly in the sun, on a hard stony road in front two funny fat birds pick up seeds. {O1}"),
("s4a1","-","Close to the ground: one small plant with yellow dry hanging leaves grows between hard grey rocks under a big hot sun, a sad look without a face. No people."),
("s5a1","-","Close to the ground: one small light-green plant is trapped between big dark thorn branches, little light from above. No people."),
("s6a1","A",f"In a giant golden wheat field: {FM} stands with wide open arms and laughs for joy, every ear of wheat is full and big. {O1}"),
("s7a1","-",f"Under a big tree: {JE} sits with four friends, men with light olive skin and beards, and points to His heart, they listen with open mouths. {FV}"),
("s8a1","-","On a sofa: a boy of six with light olive skin and brown hair in an orange T-shirt looks dreaming to the side at a small flying toy car of his imagination, his mother with light olive skin and brown hair in a blue sweater reads from a book beside him. "+O2),
("s9a1","-","A boy of six with light olive skin and brown hair in an orange T-shirt sits in front of a shining tablet in a dark room, soft dark thorn branches grow around the chair. "+O1),
("s10a1","A",f"In the rain on a street: {MR} gives her red umbrella to an old lady with white hair and light olive skin in a grey coat and laughs while rain falls on her. {O2}"),
("s11a1","A",f"In a sunny garden: {MR} kneels beside a small green plant with a red strawberry and waters it with a small watering can, happy. {O1}"),
("s13a1","-",BIB("a small heap of seeds and three ears of wheat")),
("s14a1","A",f"In a bedroom at evening: {MR} but now in a yellow pajama kneels beside the bed with folded hands and closed eyes and prays, a small plant pot at the window. {O1}")],
[("T1","-",f"{EP} On the RIGHT half a cute small green plant with two leaves breaks out of the brown earth in giant close view, before it one hungry funny fat black bird with big eyes looks at it, sun rays. The LEFT half is a bright sky-blue morning sky. No people. "+tt("WHY DIDN'T","IT GROW?!",L_,"Garden style: very huge letters with small leaves, first line white, second line bright green, thick dark-brown outline."))],MAC)
# 5.4 golden rule: sunny beach playground + mount
GLD=PSTY("Bright sunny modern animated look with golden light, clean shapes, warm yellow, sky blue and coral colors, soft shadows, Pixar-like faces")
KY="KYRILLOS (a boy of six, light olive skin, short black hair, a coral-red T-shirt, blue shorts)"
NB="THE NEW BOY (a boy of six, fair skin, light-blond hair, a green T-shirt, grey shorts)"
X+=save('g54',[SH_("two boys",KY,NB),
("s1a1","-","A shining golden wooden ruler without any writing and without numbers floats in golden light over a playground, around it small sparks. No people, no writing."),
("s2a1","-",f"On a green mountain over a blue lake: {JE} sits on a rock and teaches, a very big crowd of people with light olive skin sits in the grass and listens. {FV}"),
("s3a1","-",f"Close view on the mountain: {JE} speaks with an open hand and a loving smile, two children with light olive skin sit before Him and look up. {O3}"),
("s4a1","-","On a green hill: small colorful birds fly and sit on a branch full of red berries, white lilies bloom, sunny sky. No people."),
("s5a1","-",f"On the mountain in golden evening light: {JE} holds both open hands forward and smiles, sun rays behind Him. {O1}"),
("s6a1","-","In a park: a girl of six with light olive skin and brown hair in a yellow dress gives half of her big cookie to a girl of six with light olive skin and black hair in a blue dress, both smile. "+O2),
("s7a1","A",f"At a big sandbox: {KY} builds a big sand castle and holds a red shovel, far behind {NB} sits all alone on a bench and looks down. {O2}"),
("s8a1","A",f"At the sandbox: {KY} holds out the red shovel to {NB}, who smiles from ear to ear. {O2}"),
("s9a1","A",f"{KY} waves friendly to a grumpy boy of seven with light olive skin and brown hair in a grey hoodie who has crossed arms, space between them. {O2}"),
("s10a1","-","An old golden treasure map without any writing lies on green grass, a dotted path on it leads over hills to a small shining heart, a compass lies next to it. No people, no writing."),
("s11a1","A",f"On a sidewalk: {KY} carries a heavy grocery bag for a grandma with white hair and light olive skin in a flower dress, both smile. {O2}"),
("s13a1","-",BIB("a small golden heart and a red toy shovel")),
("s14a1","A",f"In a bedroom at evening: {KY} but now in a red pajama kneels beside the bed with folded hands and closed eyes and prays. {O1}")],
[("T1","A",f"{EP} On the RIGHT half {KY}, very big close view, holds up a shining golden star-shaped medal without writing and looks with a giant excited smile. The LEFT half is a bright coral-red background with soft rays. Exactly one person. "+tt("THE GOLDEN","RULE?!",L_,"Gold style: very huge shiny letters, first line white, second line shining gold, thick dark-blue outline."))],GLD)
# 6.1 Paul: dramatic light
DRA=PSTY("Dramatic cinematic animated film look with very strong golden light against stormy dark blue and dusty road colors, long shadows, rich detail, Pixar-like faces")
SP="SAUL (a strong man about thirty-five, light olive skin, dark-brown hair and a pointed dark-brown beard, a dark-red cloak over a grey tunic)"
AA="ANANIAS (a gentle old man about sixty, light olive skin, grey hair and beard, a light-blue robe)"
X+=save('g61',[SH_("two men",SP,AA),
("s1a1","A",f"On a desert road: {SP} falls from a rearing brown horse, a gigantic blinding white-golden light breaks out of the sky, dust. {O1}"),
("s2a1","A",f"Close view in a stone hall: {SP} looks very angry and holds a closed scroll in his fist. {O1}"),
("s3a1","-","Behind a wooden door in a dark house: a Christian family with light olive skin, father, mother and two children, hold each other scared and one puts a finger to his lips, a thin line of light from the door. "+FV),
("s4a1","A",f"{SP} rides a fast brown horse on a dusty road toward a white city on the horizon, a hard face, dark clouds gather. {O1}"),
("s5a1","A",f"On the road: {SP} kneels on the ground in the giant golden light and covers his eyes with one arm and looks up. {O1}"),
("s6a1","-",f"High in the clouds: {JE} appears in wonderful golden light and looks down with sad loving eyes and one open hand. {O1}"),
("s7a1","A",f"On the road to the city: {SP} with closed eyes walks carefully and stretches out one hand, a young man with light olive skin and brown hair in a green tunic leads him by the other hand. {O2}"),
("s8a1","A",f"In a dark simple room: {SP} sits with closed eyes on the floor beside a small window and prays with folded hands, one tear, a full plate and a cup stand untouched beside him. {O1}"),
("s9a1","A",f"In the room: {AA} puts his hand on the head of {SP}, who kneels with closed eyes, warm golden light fills the dark room. {O2}"),
("s10a1","A",f"On a sunny hill over a city: {SP} but now with a bright happy face in a white tunic with a red cloak stands with wide open arms and speaks to many people with light olive skin. {FV}"),
("s11a1","-","On a playground: a grumpy boy of seven with light olive skin and dark hair in a black T-shirt slowly begins to smile, because a small girl with light olive skin and blond hair in a white dress gives him a yellow flower. "+O2),
("s13a1","-",BIB("a sandal with road dust and a small golden light ray")),
("s14a1","-","In a bedroom at evening: a girl of six with light olive skin and blond hair in a white pajama kneels beside the bed with folded hands and closed eyes and prays. "+O1)],
[("T1","A",f"{EP} On the RIGHT half {SP}, very big close view, kneels and holds one arm before his face, a giant blinding golden light shines on his shocked face. The LEFT half is a dark stormy blue sky with light rays. Exactly one person. "+tt("BLINDED BY","THE LIGHT?!",L_,"Light style: very huge glowing letters, first line white, second line bright yellow, thick dark-blue outline."))],DRA)
# 6.2 apostles: fresco-ish flat icon modern
MOZ=PSTY("Beautiful modern storybook look inspired by colorful stained paper and mosaic tiles, clear bold shapes with thin golden lines, deep blue, red and gold colors, glowing light, sweet expressive faces")
TWL="a group of twelve apostles, men with light olive skin and different hair and beards in simple colorful robes"
PE2="SAINT PETER (a strong man about fifty-five, light olive skin, short grey curly hair and beard, a blue robe with a yellow cloak)"
X+=save('g62',[SH_("one man twice, front and side",PE2),
("s1a1","-",f"In a dark upper room with a closed wooden door with a big bolt: {TWL} sit close together and look scared at the door, one single oil lamp. {FV}"),
("s2a1","-",f"On a beach beside a boat and nets: {TWL} stand together and smile friendly. {FV}"),
("s3a1","-",f"On a green mountain: {JE} rises up to heaven in a bright golden cloud with lifted blessing hands, below {TWL} look up. {FV}"),
("s4a1","-",f"In the upper room: {TWL} and {SMU} in the middle kneel and pray with folded hands, morning light. {FV}"),
("s5a1","-",f"In the upper room: {TWL} and {SMU} in the middle look up amazed, over every head floats one small golden flame, strong wind moves the curtains, golden light. {FV}"),
("s6a1","A",f"In front of a big open door: {PE2} stands on the steps with wide open arms and speaks loud and happy to a giant crowd in the sun. {FV}"),
("s7a1","-","In the crowd on the square: people from many countries with light olive and fair skin in different colorful clothes put their hands on their ears and hearts and look totally amazed and happy. "+FV),
("s8a1","A",f"At a river: {PE2} pours water over the head of a young man with light olive skin in white, behind a very long line of happy people waits. {FV}"),
("s9a1","-","A man about forty-five with light olive skin, short brown hair and a brown beard in a green robe walks with a wooden staff and a closed book on a path to the pyramids and palm trees of Egypt at sunrise, the sea behind him. "+O1),
("s10a1","-","A white dove of golden light flies over the silhouettes of walking men on twelve different roads that go from one small white church out into the whole world, seen from high above."),
("s11a1","-","At a church gate: a girl of six with light olive skin and two black pigtails in a red dress holds out her hand in invitation to a shy girl of six with light olive skin and brown hair in a purple dress. "+O2),
("s13a1","-",BIB("a small white dove made of paper and a small globe without writing")),
("s14a1","-","In a bedroom at evening: a girl of six with light olive skin and two black pigtails in a red pajama kneels beside the bed with folded hands and closed eyes and prays. "+O1)],
[("T1","A",f"SCENE: a colorful glowing mosaic-style storybook cover for children. On the RIGHT half {PE2}, very big close view, looks up with a giant amazed open mouth, over his head floats one small golden flame, wind in his hair. The LEFT half is a deep blue background with golden lines of wind. Exactly one person. "+tt("FIRE ON","HIS HEAD?!",L_,"Flame style: very huge letters, first line white, second line orange-yellow, thick dark-blue outline."))],MOZ)
for x in X: x['p']=x['p'].replace('light olive skin','fair light-olive skin').replace('for very young children','for children')
dump('gk5',X)
