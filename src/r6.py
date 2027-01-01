from pc import *
X=[]
BED=lambda who,ex="": f"In a bedroom at evening with a warm lamp: {who} kneels beside the bed with folded hands and closed eyes and prays{ex}. {O1}"
FAM="light olive skin"
# 6.3 Cana: festive warm oil painting
CAN=PSTY("Festive warm painterly storybook look with soft brush strokes, hanging lights and flowers, wine red, olive green and honey gold colors, sweet round faces")
SV="THE SERVANT (a young man about twenty, light olive skin, short curly brown hair, a simple green tunic with a brown belt)"
X+=save('g63',[SH_("two people",SV,SMU),
("s1a1","-","In a stone kitchen yard: six big stone jars stand in a row, full of clear water to the top, golden evening light sparkles on the water. No people."),
("s2a1","-",f"At a wedding feast in a village courtyard at evening with hanging lights and flowers: {JE} and {SMU} sit at a long table with friends, men with light olive skin and beards, all smile. {FV}"),
("s3a1","A",f"In the kitchen: {SV} turns an empty clay jug upside down and looks very worried, empty cups on the table. {O1}"),
("s4a1","-",f"At the wedding: {SMU} stands close to {JE} and speaks softly to Him with a caring face. {O2}"),
("s5a1","A",f"In the yard: {SMU} points kindly with an open hand to the side and smiles at {SV}, who listens with big eyes. {O2}"),
("s6a1","A",f"In the yard: {SV} pours clear water from a bucket into a big stone jar, water splashes up to the top, five more stone jars beside him. {O1}"),
("s7a1","A",f"{SV} walks very carefully with a tray with one golden cup through the evening courtyard, a nervous look. {O1}"),
("s8a1","-","At the head of the feast table: a round jolly man about fifty with light olive skin, grey hair and beard in a purple robe holds a golden cup with dark red wine and opens his eyes wide with joy. "+O1),
("s9a1","-",f"In the yard: {JE} stands beside six big stone jars full of dark red wine and smiles lovingly, warm light on Him. {O1}"),
("s10a1","-",f"At the table of the Last Supper with soft light: {JE} holds a golden cup with both hands and looks up, bread on the table, around Him friends, men with light olive skin and beards. {FV}"),
("s11a1","-","In a modern living room: a girl of six with light olive skin and a brown braid in a blue dress sits at a window, looks up and talks to God with open hands, a small icon-like cross on the wall, morning sun. "+O1),
("s13a1","-",BIB("a small stone jar and a golden cup")),
("s14a1","-",BED("a girl of six with light olive skin and a brown braid in a blue pajama"))],
[("T1","A",f"{EP} On the RIGHT half {SV}, very big close view, looks with giant shocked eyes into a golden cup from which dark red wine sparkles. The LEFT half is a dark wine-red wedding evening with soft lights. Exactly one person. "+tt("IT WAS","JUST WATER?!",L_,"Wedding style: very huge rounded letters, first line white, second line bright gold, thick dark-red outline."))],CAN)
# 6.4 Red Sea: epic blue cinematic
SEA=PSTY("Epic cinematic 3D animated adventure look with gigantic turquoise water, golden light, mist, tiny people and huge scale, Pixar-like faces")
MO="MOSES (an old strong man about eighty, light olive skin, long white hair and a long white beard, a dark-red robe over a cream tunic, a wooden staff)"
X+=save('g64',[SH_("one man twice, front and side",MO),
("s1a1","-","Seen from above and behind: a long line of many people walks on a dry path through the open sea between two gigantic standing walls of turquoise water, golden light at the end. "+FV),
("s2a1","-","In old Egypt in the sun: tired working people with light olive skin in simple tunics carry clay bricks, pyramids far behind. "+FV),
("s3a1","A",f"At night with a big moon: {MO} walks in front of a long happy line of families with light olive skin, grandmothers, babies, sheep and goats out of an Egyptian city gate. {FV}"),
("s4a1","-","In the desert at night: a tall bright pillar of warm golden fire stands before a camp of many tents and lights everything. No people."),
("s5a1","-","Many Egyptian war chariots with running horses race through the desert in a big cloud of dust, in the first chariot an angry king with light olive skin and a golden crown. "+FV),
("s6a1","-","At the shore of a deep dark blue sea: many scared people with light olive skin look back over their shoulders at a dust cloud far away. "+FV),
("s7a1","A",f"Close view: {MO} stands calm with a strong kind look and lifts one open hand, wind in his beard, the sea behind him. {O1}"),
("s8a1","A",f"On a rock above the sea: {MO} lifts his wooden staff high, the sea splits in the middle with two giant walls of water, storm clouds and golden light. {O1}"),
("s9a1","-","On the dry sea floor: a little girl of six with light olive skin and two brown braids in a yellow dress looks up amazed at a giant wall of turquoise water in which colorful fish and a turtle swim. "+O1),
("s10a1","-","The giant sea walls fall together with a huge splash of white foam, on the safe beach in front people with light olive skin seen from behind throw up their arms in joy. "+FV),
("s11a1","-","On the beach at sunrise: happy women and girls with light olive skin in colorful dresses dance and play tambourines, men clap. "+FV),
("s13a1","-",BIB("a wooden staff and a white sea shell")),
("s14a1","-",BED("a girl of six with light olive skin and two brown braids in a yellow pajama"))],
[("T1","A",f"{EP} On the RIGHT half {MO}, very big close view, lifts his staff with a powerful look, behind him two gigantic walls of turquoise water with fish. The LEFT half is a giant turquoise water wall, blurry. Exactly one person. "+tt("WALLS OF","WATER?!",L_,"Water style: very huge glossy wet letters, first line white, second line bright yellow, thick dark-blue outline."))],SEA)
# 6.5 David: bold comic 3D
COM=PSTY("Bold energetic 3D cartoon adventure look with strong shapes, funny exaggerated size contrast, hot orange valley, blue sky and dust, Pixar-like faces")
DV="DAVID (a boy about thirteen, light olive skin, curly red-brown hair, a cream tunic, a brown shepherd bag and a sling)"
GO_="GOLIATH (a gigantic very tall soldier, light olive skin, a big black beard, a shiny bronze helmet, bronze armor, a huge spear)"
X+=save('g65',[SH_("a small boy and a giant",DV,GO_),
("s1a1","A",f"Seen from low: {GO_} towers like a house over the small {DV}, who stands before him in a dusty valley and looks up without fear. {O2}"),
("s2a1","A",f"In the valley: {GO_} laughs loud with a wide open mouth and holds up his spear. {O1}"),
("s3a1","-","Three frightened soldiers with light olive skin and brown beards with helmets peek out from behind a tent, only heads visible, funny. "+O3),
("s4a1","A",f"On a path to the army camp: {DV} carries a basket with bread and cheese and walks happily, tents behind. {O1}"),
("s5a1","A",f"In the camp: {DV} points far away with a strong serious look, two older soldiers with light olive skin and beards look at him surprised. {O3}"),
("s6a1","A",f"In a night field: {DV} stands bravely with his shepherd staff before a big lion, sheep hide behind him, stars. {O1}"),
("s7a1","A",f"In a royal tent: {DV} wears a much too big heavy bronze armor and a giant helmet that slides over his forehead, his face visible, very funny, a king about fifty with light olive skin, a brown beard and a golden crown watches. {O2}"),
("s8a1","A",f"At a small river: {DV} kneels and holds five smooth round stones in his open hand. {O1}"),
("s9a1","A",f"In the valley: {DV} stands tall with one hand lifted to the sky, golden light on him, far before him the giant shadow of a soldier. {O1}"),
("s10a1","A",f"In the valley: {DV} runs and swings the sling in a big circle over his head, dust and motion lines, a brave look. {O1}"),
("s11a1","-","In a dark child bedroom: a small boy of six with light olive skin and brown hair in a green pajama stands brave on his bed with hands on his hips, on the wall behind him a giant funny shadow. "+O1),
("s13a1","-",BIB("a leather sling and five smooth stones")),
("s14a1","-",BED("a boy of six with light olive skin and brown hair in a green pajama"))],
[("T1","A",f"{EP} On the RIGHT half {DV}, big close view, holds up one small round stone and looks brave, behind him the gigantic angry face of {GO_} fills the background. The LEFT half is hot orange dust, blurry. "+tt("ONE SMALL","STONE?!",L_,"Giant style: very huge heavy 3D letters, first line white, second line yellow-orange, thick dark-brown outline."))],COM)
# 6.6 Pachomius: soft egypt pastel gouache
PAG=PSTY("Gentle gouache picture-book look with visible paper texture, sand, sage green and sky blue colors, soft night lamps, sweet expressive faces")
PK="PACHOMIUS (a young man about twenty, light olive skin, short black hair, a short black beard, a simple sand-colored tunic)"
CW="THE KIND WOMAN (a woman about forty, light olive skin, brown hair in a bun, a sage-green dress)"
X+=save('g66',[SH_("two people",PK,CW),
("s1a1","-","Close view through a prison window with bars: two hands with light olive skin give a warm round bread loaf to two other hands, warm light meets dark. No faces."),
("s2a1","A",f"On the bank of the Nile with palm trees and boats in old Egypt: {PK} walks and looks at the river. {O1}"),
("s3a1","A",f"On a wooden Nile boat: {PK} sits sad between other young men with light olive skin, two soldiers with helmets stand behind. {FV}"),
("s4a1","A",f"In a dark stone prison: {PK} sits on the floor and hugs his knees, very sad and cold, moonlight through a small window. {O1}"),
("s5a1","-",f"The prison door is open with warm light: {CW} and a man about fifty with light olive skin and a grey beard in a brown robe come in with baskets of bread and a water jug and smile. {O2}"),
("s6a1","A",f"In the prison: {CW} gives a warm bread to {PK}, who looks at her with giant amazed eyes. {O2}"),
("s7a1","-",f"On a green hill: {JE} spreads His arms and speaks with love to people with light olive skin. {FV}"),
("s8a1","A",f"In the prison at night: {PK} kneels in the moonlight with folded hands and looks up with hope. {O1}"),
("s9a1","A",f"Outside in the morning sun: {PK} runs free and happy with open arms on a road between palm trees. {O1}"),
("s10a1","-","In a desert monastery with small domes: an older monk about sixty with light olive skin, short grey hair and a long grey beard in a plain black robe works with other bearded monks in plain black robes in a vegetable garden. "+FV),
("s11a1","-","On a playground bench: a boy of six with light olive skin and brown hair in a blue T-shirt holds out half of his sandwich to a grumpy boy of seven with light olive skin and black hair in a red hoodie. "+O2),
("s13a1","-",BIB("a warm round bread loaf and a clay jug")),
("s14a1","-",BED("a boy of six with light olive skin and brown hair in a blue pajama"))],
[("T1","A",f"{EP} On the RIGHT half {PK}, very big close view behind dark prison bars, looks with giant amazed eyes at a warm glowing bread loaf that two hands hold out to him. The LEFT half is a dark-blue prison wall. "+tt("BREAD FOR","MY ENEMY?!",L_,"Warm style: very huge rounded letters, first line white, second line golden orange, thick dark-blue outline."))],PAG)
# 7.1 feasts: paper collage layered
COL=PSTY("Beautiful layered paper-cut diorama look with many paper layers, soft shadows and glowing light from behind, deep violet, gold and cream colors, sweet paper faces")
X+=save('g71',[
("s1a1","-","A big round golden calendar wheel without any writing and without numbers stands in violet space with small glowing pictures around it: a lamb, wheat, a dove, a star. No people, no writing."),
("s2a1","-","Families with light olive skin in ancient robes sit at a long table under a big tent with lamps and laugh and sing. "+FV),
("s3a1","-","An angry Egyptian king with light olive skin and a golden crown sits on a throne and points to the door, an old man with a long white beard in a red robe stands before him with a staff. "+O2),
("s4a1","-","At night: a small clay house with a warm light in the window and a red painted wooden door frame, a white lamb stands before it, far in the sky a soft beam of silver light passes by. No people."),
("s5a1","-","In a small old house at a low table with flat breads: a father with light olive skin and a brown beard tells a story with open hands, mother and two children listen with big eyes. "+FV),
("s6a1","-",f"On a green hill at sunrise: {JE} carries a white lamb in His arms, behind Him stands a simple empty wooden cross in golden light. {O1}"),
("s7a1","-",f"On an altar with a white cloth with a golden cross: a golden chalice and a round bread on a golden plate, soft rays of light from above. No people, no writing."),
("s8a1","-","In a golden wheat field: a woman with light olive skin and brown hair in a cream dress and a man with a brown beard in a green robe each carry one big warm loaf of bread and smile. "+O2),
("s9a1","-",f"In an upper room: apostles, men with light olive skin and beards, and {SMU} look up, over every head floats one small golden flame, golden wind swirls. {FV}"),
("s10a1","-",f"A long golden glowing path of light leads from a lamb, over wheat and a tent far to {JE}, who stands in the light with open arms. {O1}"),
("s11a1","-","At a house door: a boy of six with light olive skin and brown hair in a white shirt gives a plate with cookies to an old lady with white hair and light olive skin in a violet dress, both smile. "+O2),
("s13a1","-",BIB("a small white lamb figure and three ears of wheat")),
("s14a1","-",BED("a boy of six with light olive skin and brown hair in a violet pajama"))],
[("T1","-",f"{EP} On the RIGHT half a cute white lamb with big sweet eyes stands in a glowing red wooden door frame of a small clay house at night, big close view. The LEFT half is a deep violet night sky with stars. No people. "+tt("WHY A","LAMB?!",L_,"Paper style: very huge cut-paper letters with soft shadows, first line white, second line gold, thick dark-violet outline."))],COL)
# 7.2 withered hand: clay look
CLA=PSTY("Charming handmade clay stop-motion look with visible soft fingerprints, warm stone, terracotta and teal colors, soft studio light, big expressive eyes")
MH="THE MAN (a shy man about thirty-five, light olive skin, brown hair and a short brown beard, a teal tunic with a grey coat)"
X+=save('g72',[SH_("one man twice, front and side",MH),
("s1a1","A",f"Close view: {MH} looks sadly down at his right hand that hangs closed and weak. {O1}"),
("s2a1","-","A small beautiful garden world under a golden sun with trees, animals and a calm lake, everything rests, a lamb sleeps beside a lion. No people."),
("s3a1","-","In a stone hall: three strict older men with light olive skin and long grey beards in dark robes lift their fingers and frown. "+O3),
("s4a1","A",f"In the back of an old stone hall: {MH} sits alone on a bench and hides his hand under his coat. {O1}"),
("s5a1","-","Behind a stone column: three strict older men with light olive skin and grey beards in dark robes peek out and whisper. "+O3),
("s6a1","A",f"In the hall: {JE} holds out an open hand and invites {MH} to come to the middle. {O2}"),
("s7a1","-",f"{JE} stands in the middle of the stone hall with a serious loving look and one open hand, strict men with grey beards look down at the floor. {FV}"),
("s8a1","A",f"Close view: {JE} looks with great love at {MH}, soft light between them. {O2}"),
("s9a1","A",f"{MH} holds up his open healthy hand with five fingers in golden light and looks at it with a giant happy smile. {O1}"),
("s10a1","A",f"At home at evening: {MH} laughs and swings his little daughter of four with light olive skin and brown curls in a yellow dress in the air. {O2}"),
("s11a1","-","On Sunday in a cozy living room: a girl of six with light olive skin and black hair in a teal dress brings flowers to her grandmother with white hair in an armchair. "+O2),
("s13a1","-",BIB("a small heart made of clay and a yellow flower")),
("s14a1","-",BED("a girl of six with light olive skin and black hair in a teal pajama"))],
[("T1","A",f"SCENE: a funny warm clay stop-motion movie poster for children. On the RIGHT half {MH}, very big close view, looks with giant amazed eyes at his own open hand that glows golden. The LEFT half is a dark teal wall. Exactly one person. "+tt("HIS HAND","MOVED?!",L_,"Clay style: very huge soft clay letters, first line white, second line yellow, thick dark-teal outline."))],CLA)
for x in X: x['p']=x['p'].replace('light olive skin','fair light-olive skin').replace('for very young children','for children').replace('a small icon-like cross','a small wooden cross')
dump('gk6',X)
