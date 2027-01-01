from pc import *
X=[]
OK="light olive skin"; KID=lambda d: d
def TH(v,ref,scene,a,b,sty): return [("T1",ref,f"{EP} {scene} Exactly one person. "+tt(a,b,L_,sty))]
# 3.1 Jonah: inked cartoon
INK=PSTY("Lively hand-drawn 2D cartoon look with bold ink lines, flat bright teal, coral and sand colors, soft paper grain, funny expressive faces, modern picture book for children aged six")
JO="JONAH (a man about forty, light olive skin, messy brown hair and a short brown beard, a sea-green tunic with a sand-colored belt)"
KN="THE KING OF NINEVEH (a man about fifty, light olive skin, long curly black hair and a curled black beard, a small golden crown, a purple robe with gold)"
X+=save('g31',[SH_("two men",JO,KN),
("s1a1","A",f"On a sunny beach: a giant friendly blue whale opens its mouth wide at the edge of the sea and {JO} slides out on a splash of water, wet, seaweed on his hair, a very surprised funny face. {O1}"),
("s2a1","A",f"Cut view inside the round dark-blue belly of a giant fish: {JO} sits on small fish bones with crossed legs and a sorry face and thinks, little bubbles, one small ray of light. {O1}"),
("s3a1","A",f"On the sunny beach: {JO} stands with one hand on his heart and looks up into a warm golden ray of light from heaven and nods with a brave small smile. {O1}"),
("s4a1","-","A gigantic ancient Assyrian city Nineveh with huge blue and sand-colored walls, big towers, gates, many many houses up to the horizon, seen from a hill. No people."),
("s5a1","A",f"In a crowded market street of the ancient city: {JO} stands on a stone and shouts with both hands at his mouth, people with light olive skin around him stop and look at him surprised. {FV}"),
("s6a1","-","In the city street: many people with light olive skin, mothers, fathers, old people and children, in rough brown sackcloth clothes kneel and pray with folded hands and sorry faces. "+FV),
("s7a1","A",f"In the palace: {KN} sits on the floor in ashes in a simple brown sackcloth robe with folded hands and prays humbly, his golden throne is empty behind him, his purple robe lies on the steps. {O1}"),
("s8a1","-","The giant ancient city in a wonderful golden sunrise, sun rays from heaven shine on the walls and houses, white birds fly, happy tiny people wave on the walls."),
("s9a1","-","On a kitchen table: a simple calm fasting meal, a bowl of beans, bread, olives and a glass of water, next to it a small toy whale. No people, no writing."),
("s10a1","-","Two clear glass cups side by side on a table: the left cup is full of grey stones, the right cup is empty and fresh clear water flows into it from a jug, sunny light. No people."),
("s11a1","-","In a sunny kitchen: a boy of six with light olive skin and brown hair in a yellow T-shirt pushes away a big glass jar of colorful candy with a brave funny smile. "+O1),
("s13a1","-",BIB("a small blue wooden whale, a seashell")),
("s14a1","-","In a bedroom at evening with a warm lamp: a boy of six with light olive skin and brown hair in a blue pajama kneels beside the bed with folded hands and closed eyes and prays. "+O1)],
TH('g31','A',f"Bold hand-drawn cartoon look. On the RIGHT half {JO}, very big close view, falls out of the giant open mouth of a big blue whale with a giant surprised face and water splashes. The LEFT half is a bright coral-orange sky.","JONAH,","TRY AGAIN!","Wave style: very huge wobbly cartoon letters, first line white, second line bright yellow, thick dark-teal outline."),INK)
# 3.2 orders: Pixar church
DEA="DEACON MARK (a young man about twenty-five, light olive skin, short black hair and a short black beard, nothing on his head, a long white Coptic tunic with small golden crosses at the neck and hem and one dark-red ribbon stole crossed over the chest)"
BIS="THE BISHOP (a kind man about sixty, light olive skin, grey hair with nothing on his head, a very long full grey beard, one plain loose long black robe with round black neckline, a wooden cross in his right hand)"
CH2="two altar boys of eight with light olive skin and short brown hair in long white Coptic tunics with small golden crosses at the neck and hem and a dark-red ribbon"
X+=save('g32',[SH_("three men",DEA,ABO,BIS),
("s1a1","-","A beautiful big old wooden sailing ship on a golden sea at sunrise: a captain with light olive skin and grey beard at the wheel, one man looks up at the sails, one man pulls a rope. "+O3),
("s2a1","-",f"In {CHI}: {CH2} stand side by side and sing with open happy mouths, warm light. {O2}"),
("s3a1","-",f"In {CHI}: a young man of eighteen with light olive skin and short brown hair in a long white Coptic tunic with golden crosses and a dark-red ribbon reads aloud from a big open book on a wooden stand, the pages are blank. {O1}"),
("s4a1","A",f"In {CHI}: {DEA} stands with folded hands and a kind smile and holds one single lit thin candle. {O1}"),
("s5a1","A",f"In {CHI}: {DEA} stands in front in warm light, behind him high in the golden light a soft see-through angel with white wings and a white robe stands in the same way, no ring over anybody. {FV}"),
("s6a1","A",f"In front of {CHI}: {ABO} smiles and opens both arms in welcome, warm golden light. {O1}"),
("s7a1","A",f"In a cozy bedroom: {ABO} sits on a chair beside the bed of a sick boy of six with light olive skin and brown hair, who lies under a blanket and smiles, the priest holds a small wooden cross. {O2}"),
("s8a1","A",f"On a green hill with many small white churches with domes and crosses in the valley: {BIS} stands and looks over them with love like a shepherd, a few white sheep near him, sunrise. {O1}"),
("s9a1","A",f"In {CHI}: a man with light olive skin and short black beard in a simple white tunic kneels with bowed head, {BIS} puts his right hand on his head and prays, a soft ray of golden light from above. {O2}"),
("s10a1","-","In the sunny yard of a Coptic church: a girl of six with light olive skin and brown pigtails in a blue dress waves and welcomes a shy new girl with blond hair in a green dress, flowers. "+O2),
("s11a1","A",f"At the church door in morning sun: {ABO} bends a little and waves, a boy of six with light olive skin and curly brown hair in a red shirt waves back with a giant happy smile. {O2}"),
("s13a1","-",BIB("a folded white cloth with a small golden cross and a dark-red ribbon")),
("s14a1","-","In a bedroom at evening with a warm lamp: a girl of six with light olive skin and brown pigtails in a yellow pajama kneels beside the bed with folded hands and closed eyes and prays. "+O1)],
TH('g32','A',f"On the RIGHT half {ABO}, very big close view, smiles warm and friendly at the viewer and holds a small wooden cross, behind him warm golden church light. The LEFT half is a dark-red curtain.","WHO DOES","WHAT?!","Royal style: very huge golden letters with a soft shine, first line white, second line gold, thick dark-red outline."))
# 3.3 David & Saul: moonlit
MOON=PSTY("Dramatic moonlit animated film look, deep blue and violet night colors with silver moonlight and small orange campfire light, strong shadows, rich detail, Pixar-like faces")
DA="DAVID (a young man about twenty, light olive skin, wavy red-brown hair, no beard, a green tunic with a brown belt)"
AB="ABISHAI (a strong man about thirty, light olive skin, short black hair and a short black beard, a dark-orange tunic)"
SA="KING SAUL (a big man about fifty-five, light olive skin, long grey hair and a grey beard, a small golden crown, a dark-red robe)"
X+=save('g33',[SH_("three men",DA,AB,SA),
("s1a1","A",f"At night: {DA} and {AB} tiptoe with big careful steps and one finger at their lips between many sleeping soldiers with light olive skin and own hair who lie on the ground around small campfires. {FV}"),
("s2a1","A",f"In a warm golden room: an old prophet with light olive skin and long white hair and beard in a cream robe pours golden oil from a horn on the head of {DA}, who kneels with closed eyes and a smile. {O2}"),
("s3a1","A",f"On a rocky hill in moonlight: {SA} points with an angry face into the distance and shouts, a big purple night sky. {O1}"),
("s4a1","A",f"Behind a big rock on a hill at night: {DA} and {AB} look down at a big camp with many small campfires and tents in the valley. {O2}"),
("s5a1","A",f"In the middle of the camp at night: {SA} sleeps deeply on a blanket with a round belly and a funny open mouth, his small crown beside him, his tall spear stands in the ground next to his head, a clay water jug beside it. {O1}"),
("s6a1","A",f"At night close view: {AB} whispers into the ear of {DA} and points to a tall spear in the ground, {DA} looks worried. {O2}"),
("s7a1","A",f"At night: {DA} holds up one open hand like stop and shakes his head with a strong kind face, a ray of soft silver light on him. {O1}"),
("s8a1","A",f"At night: {DA} holds a tall spear, {AB} holds a clay water jug, both tiptoe away up the hill with happy careful faces, the big camp sleeps behind them. {O2}"),
("s9a1","A",f"On top of a far hill under a giant full moon: {DA} holds a tall spear high with one hand and shouts down into the valley with the other hand at his mouth. {O1}"),
("s10a1","A",f"In the camp in first blue morning light: {SA} sits up and looks with sad wet eyes at the empty hole in the ground next to him where his spear was, one hand on his heart. {O1}"),
("s11a1","-","On a playground in evening light: a boy of six with light olive skin and brown hair in a green T-shirt sits calm on a swing, breathes deep and smiles a little, a broken toy truck lies next to him. "+O1),
("s13a1","-",BIB("a clay water jug, a small horn with oil, moonlight from a window")),
("s14a1","-","In a bedroom at night with moonlight and a small warm lamp: a boy of six with light olive skin and brown hair in a green pajama kneels beside the bed with folded hands and closed eyes and prays. "+O1)],
[("T1","A",f"{EP} Moonlit blue night. On the RIGHT half {DA}, very big close view, holds one finger at his lips with big careful eyes and holds a tall spear. The LEFT half is a deep blue night sky with a full moon. Exactly one person. "+tt("SHH! DON'T","WAKE HIM!",L_,"Night style: very huge letters, first line white, second line bright moon-yellow, thick dark-blue outline, soft glow."))],MOON)
# 3.4 Aaron's stick: paper collage / torn paper
COL=PSTY("Beautiful handmade cut-paper and torn-paper collage look with real paper texture and little stitched threads, warm desert ochre, green and pink blossom colors, soft shadows, storybook for children aged six")
MS="MOSES (a man about eighty, light olive skin, long white hair and a long white beard, a blue-grey robe)"
AR="AARON (a man about eighty, light olive skin, shorter grey hair and a round grey beard, a white robe with a golden belt)"
KO="KORAH (a proud man about fifty, light olive skin, black curly hair and a pointed black beard, a yellow-orange robe)"
X+=save('g34',[SH_("three men",MS,AR,KO),
("s1a1","-","Close view: one dry old brown wooden stick stands alone in yellow desert sand, dark-blue evening sky with stars. No people."),
("s2a1","A",f"In the desert with many tents behind: {MS} and {AR} stand side by side with kind faces, sunny sky. {O2}"),
("s3a1","A",f"In the desert camp: {KO} points with an angry face and shouts, behind him a group of angry men with light olive skin and own hair. {FV}"),
("s4a1","A",f"In front of a tent: {MS} kneels and bows very low with his hands on the sand and prays with closed eyes. {O1}"),
("s5a1","A",f"In the desert: {KO} and three other men with light olive skin and beards hold small golden smoking incense bowls and look down scared, small cracks open in the ground before them. {FV}"),
("s6a1","-","A wide desert ground with one big dark crack after an earthquake, dust in the air, far behind a big camp of tents, grey clouds and one ray of light. No people."),
("s7a1","-","Exactly twelve dry brown wooden sticks lie side by side on a white cloth in golden light. No people, no writing."),
("s8a1","-","A beautiful big tabernacle tent with gold and dark-red curtains in the desert at night, soft golden light shines out of the door, many stars above. No people."),
("s9a1","-","Close view: one wooden stick stands and is full of fresh green leaves, pink-white almond flowers and a few almonds, golden light around it, dry brown sticks lie next to it. No people."),
("s10a1","A",f"In front of the tent: {AR} holds up his stick full of pink-white flowers and green leaves with a humble happy smile, {MS} stands next to him and smiles. {O2}"),
("s11a1","-",f"In {CHI}: {ABO} teaches with an open hand and a smile, a girl of six with light olive skin and a brown braid in a pink dress stands before him and listens. {O2}"),
("s13a1","-",BIB("a blooming almond branch with pink-white flowers, a few almonds")),
("s14a1","-","In a bedroom at evening: a girl of six with light olive skin and a brown braid in a pink pajama kneels beside the bed with folded hands and closed eyes and prays, a small vase with one blooming branch. "+O1)],
[("T1","A",f"SCENE: a wonderful handmade paper collage storybook cover for children. On the RIGHT half {AR}, very big close view, looks with a giant happy surprised open mouth at a wooden stick in his hand that is full of pink-white flowers. The LEFT half is a sunny ochre desert sky. Exactly one person. "+tt("A STICK WITH","FLOWERS?!",L_,"Paper-cut style: very huge cut-paper letters, first line white, second line pink, thick dark-green outline."))],COL)
# 3.5 rock: felt
FEL=PSTY("Adorable handmade felted-wool stop-motion look: everything is made of soft wool felt with visible fibers and tiny stitches, miniature desert set with warm sunlight, turquoise water made of shiny fabric")
X+=save('g35',[SH_("one man",MS+" with a long wooden staff"),
("s1a1","-","A hot yellow desert with a burning big sun and one giant hard grey-brown rock in the middle, heat in the air. No people."),
("s2a1","A",f"A long line of people with light olive skin, families, sheep and donkeys walks through the sand dunes behind {MS}. {FV}"),
("s3a1","-","In the desert by day: a giant tall pillar of white soft cloud stands in front of a big camp of colorful tents and makes cool shade, small happy people look up. "),
("s4a1","-","In the desert at night: a giant tall pillar of warm golden fire stands beside a big camp of tents and lights everything softly, two children look out of a tent and smile. "+FV),
("s5a1","A",f"In the hot desert: tired thirsty people with light olive skin show their empty water jars with sad and angry faces to {MS}. {FV}"),
("s6a1","A",f"Alone behind a sand dune: {MS} kneels with lifted hands and prays to heaven, a soft golden ray of light. {O1}"),
("s7a1","A",f"Seen from behind: {MS} walks with his staff toward a giant high rock in sunny light. Exactly one person."),
("s8a1","A",f"Before the giant rock: {MS} lifts his long wooden staff high with both hands, ready to hit the rock, a big strong face, people with light olive skin watch from far behind. {FV}"),
("s9a1","-","A giant rock in the desert: a wonderful big stream of clear turquoise water shoots out of a crack in the rock like a waterfall, happy children with light olive skin jump in the water, mothers fill clay jars, sheep drink. "+FV),
("s10a1","A",f"Next to the flowing water: {MS} points up to heaven with one finger and smiles humbly, golden light from above. {O1}"),
("s11a1","-","On a grey rock in a garden a small green plant with one yellow flower grows out of a crack, a boy of six with light olive skin and black hair in a blue T-shirt kneels next to it and looks at it with a hopeful smile. "+O1),
("s13a1","-",BIB("a smooth grey stone and a small clay jug with clear water")),
("s14a1","-","In a bedroom at evening: a boy of six with light olive skin and black hair in a blue pajama kneels beside the bed with folded hands and closed eyes and prays, a glass of water on the table. "+O1)],
[("T1","A",f"SCENE: an adorable felted-wool stop-motion movie poster for children. On the RIGHT half a giant grey rock with a big waterfall of turquoise water that bursts out of it, before it {MS}, big view, with a giant surprised happy open mouth and a staff. The LEFT half is a hot bright orange desert sky. Exactly one person. "+tt("WATER FROM","A ROCK?!",L_,"Wool style: very huge soft letters, first line white, second line bright turquoise, thick dark-brown outline."))],FEL)
# 3.6 Demiana: Pixar home
DM="DEMIANA (a girl of six, light olive skin, straight dark-brown hair in a high ponytail with a yellow ribbon, a yellow T-shirt, a blue jeans skirt)"
MM="MOM (a woman about thirty, light olive skin, shoulder-length brown hair, a soft green sweater, blue jeans)"
X+=save('g36',[SH_("two people",DM,MM),
("s1a1","A",f"In a green backyard: {DM} stands before a white garden gate that is a little open and looks back at the house with a tricky unsure face. {O1}"),
("s2a1","A",f"In a kitchen: {DM} asks with folded begging hands and big eyes, {MM} shakes her head kindly with a soft smile. {O2}"),
("s3a1","A",f"On a sidewalk with pretty houses and trees: {DM} runs away fast and looks back over her shoulder, the white gate is open behind her. {O1}"),
("s4a1","A",f"In a garden: {DM} stands still on a big blue trampoline and holds her hand on her heart with a worried face, a girl with blond hair in a purple dress jumps high behind her with a laugh. {O2}"),
("s5a1","A",f"In the empty backyard: {MM} looks around with a very scared face and both hands at her cheeks, a lonely ball in the grass. {O1}"),
("s6a1","A",f"At the open front door: {MM} kneels and hugs {DM} tight with a tear on her cheek, warm evening light. {O2}"),
("s7a1","A",f"On the sofa: {DM} says sorry with wet eyes and folded hands, {MM} holds her cheek with love and smiles. {O2}"),
("s8a1","-","On a mountain top in golden light: two big old stone tablets stand side by side, smooth and without any writing, clouds and sun rays behind. No people."),
("s9a1","A",f"In a living room: {DM} puts her toys into a box with a proud smile, {MM} watches from the door with a hand on her heart. {O2}"),
("s10a1","-",f"In an old workshop in Nazareth: THE BOY JESUS (a boy of ten, light olive skin, shoulder-length brown hair, a cream tunic, a thin soft golden halo ring behind His head) hands a wooden board to {SJO}, who works at a wooden table, {SMU} stands at the door and smiles. {O3}"),
("s11a1","A",f"In the kitchen: {DM} runs fast like a superhero with plates in her hands to the table, a big funny smile, {MM} laughs. {O2}"),
("s13a1","-",BIB("a small heart made of red wood, a yellow flower")),
("s14a1","A",f"In a bedroom at evening with a warm lamp: {DM} in a yellow pajama kneels beside the bed with folded hands and closed eyes and prays. {O1}")],
TH('g36','A',f"On the RIGHT half {DM}, very big close view, peeks through a white garden gate with big guilty eyes and bites her lip. The LEFT half is a sunny green garden, blurry.","BUT MOM","SAID NO!","Crayon style: very huge thick letters, first line white, second line bright red, thick dark-blue outline."))
# 3.7 Samson: comic
COM=PSTY("Dynamic animated superhero-movie look with bold lighting, strong orange and teal colors, light halftone comic texture in the shadows, big action poses, Pixar-like faces")
SM="SAMSON (a very strong young man about twenty-five, light olive skin, extremely long thick dark-brown hair in braids down to his waist, a short dark-brown beard, a brown leather tunic with a red belt)"
X+=save('g37',[SH_("one man",SM),
("s1a1","-","A huge lion with a big mane jumps out from behind green bushes with a giant roaring open mouth toward the viewer, dust and leaves fly, no blood. No people."),
("s2a1","-",f"In a field at golden hour: {ANG} speaks to a woman about thirty with light olive skin and a cream veil in a blue dress, who listens surprised with a hand on her heart, space between them. {O2}"),
("s3a1","-","Three steps of one boy from left to right in a sunny yard: a baby with a little brown hair, a boy of five with long brown hair, a boy of ten with very long brown braids to his waist, all with light olive skin and brown tunics, happy. "+FV),
("s4a1","A",f"On a path through green vineyards: {SM} stands strong with open hands before a huge roaring lion, golden light around Samson. {O1}"),
("s5a1","A",f"On the path: {SM} holds the huge lion around its neck like a wrestler, strong arms, dust, no blood, no wound. {O1}"),
("s6a1","A",f"On the path: {SM} holds a golden dripping honeycomb in one hand and licks a finger with a happy face, small bees fly around. {O1}"),
("s7a1","A",f"On a hill: {SM} kneels on one knee with folded hands and looks up into a giant warm ray of light from heaven. {O1}"),
("s8a1","A",f"At a village gate: {SM} stands strong with crossed arms in front and protects a group of happy families with light olive skin behind him. {FV}"),
("s9a1","-","In a sunny park three children with light olive skin show their gifts: a boy runs very fast, a girl sings with open arms, a boy paints a picture on a stand, space between them. "+O3),
("s10a1","-","On a sidewalk: MONICA (a tall girl of eight, light olive skin, long black ponytail, a red jacket) stands brave in front of a small boy of four with brown hair in a blue jacket, a big friendly brown dog on a leash at a fence. "+O2),
("s11a1","-","A small girl of six with light olive skin and brown short hair in a red T-shirt stands with her hands on her hips like a hero, on the wall behind her is the giant shadow of a strong man with very long hair. "+O1),
("s13a1","-",BIB("a small golden honey jar and a toy lion")),
("s14a1","-","In a bedroom at evening with a warm lamp: a boy of six with light olive skin and brown hair in a red pajama kneels beside the bed with folded hands and closed eyes and prays, a toy lion on the bed. "+O1)],
[("T1","A",f"{EP} On the RIGHT half {SM}, very big close view, looks very brave and strong, close behind him a giant roaring lion head. The LEFT half is a bright orange sky with comic rays. Exactly one person. "+tt("NO SWORD?!","NO PROBLEM!",L_,"Comic hero style: very huge bold slanted letters, first line white, second line bright yellow, thick black outline."))],COM)
# 3.8 Tabitha: embroidery/quilt
EMB=PSTY("Wonderful handmade textile storybook look: everything is made of embroidered fabric, patchwork, buttons and soft yarn with visible stitches, warm pastel rose, cream, blue and gold colors, soft light")
TB="TABITHA (a kind woman about fifty, light olive skin, grey-brown hair under a soft rose veil, a cream dress with a blue apron)"
PE="SAINT PETER (a strong man about fifty, light olive skin, short grey curly hair and beard, a blue robe)"
X+=save('g38',[SH_("two people",TB,PE),
("s1a1","A",f"At night: {TB} sits at a small table beside one single oil lamp and sews a small warm blue coat with needle and thread, a dark window with stars. {O1}"),
("s2a1","A",f"At an open window: {TB} waves with a happy face, outside a city by the blue sea with small boats. {O1}"),
("s3a1","A",f"In a street: {TB} gives a new red coat to an old grandma with white hair and a light veil, a small boy with a new green tunic jumps happy next to them. {O3}"),
("s4a1","A",f"In a quiet upper room: {TB} lies with closed eyes on a white bed with flowers around her, peaceful, three women with light olive skin and soft veils stand around and cry. {FV}"),
("s5a1","-","Two young men with light olive skin and brown hair in simple tunics run fast on a road along the sea, a city behind them. "+O2),
("s6a1","A",f"In the upper room: three women with light olive skin and soft veils hold up colorful coats and tunics and show them to {PE}, who looks at them with a sad kind face. {FV}"),
("s7a1","A",f"In the quiet upper room: {PE} kneels alone with folded hands and prays, soft light from a window. {O1}"),
("s8a1","A",f"Close view: {TB} lies on the white bed and opens her eyes wide with a small surprised smile, golden light falls on her face, flowers. {O1}"),
("s9a1","A",f"In the upper room: {TB} stands alive with open arms and a big smile, {PE} stands next to her, women with soft veils and children laugh and jump for joy around them. {FV}"),
("s10a1","-","On a square in a city by the sea: many people with light olive skin, families and children, look up to heaven with open hands and happy faces, golden sun rays. "+FV),
("s11a1","-","At a table: a girl of six with light olive skin and brown hair in two braids in a rose sweater makes a card with a red heart from paper, scissors and buttons on the table. "+O1),
("s13a1","-",BIB("a spool of red thread with a needle and a few colorful buttons")),
("s14a1","-","In a bedroom at evening: a girl of six with light olive skin and brown hair in two braids in a rose pajama kneels beside the bed with a patchwork blanket, with folded hands and closed eyes, and prays. "+O1)],
[("T1","A",f"SCENE: a wonderful handmade embroidered fabric storybook cover for children. On the RIGHT half {TB}, very big close view, opens her eyes very wide with a surprised happy smile, golden light around her. The LEFT half is a soft blue fabric sky with stitched stars. Exactly one person. "+tt("TABITHA,","WAKE UP!",L_,"Fabric style: very huge stitched patchwork letters, first line white, second line golden yellow, thick dark-blue outline."))],EMB)
# 3.9 city: toy town
TOY=PSTY("Charming miniature wooden toy-town look like a handmade model city with tiny painted details, tilt-shift soft blur, bright primary colors, sunny light, Pixar-like faces")
AD="ANDREW (a boy of six, light olive skin, short brown hair, orange swim shorts)"
X+=save('g39',[SH_("one boy",AD),
("s1a1","-","A busy funny city crossing seen from above with many colorful toy cars and buses in every direction in a big chaotic traffic jam, no traffic lights, steam clouds, nobody is hurt. No people, no writing."),
("s2a1","-","The same kind of small toy city in perfect order: cars wait at a shining red traffic light, a clean street with a crosswalk, trees and small houses. No people, no writing."),
("s3a1","-","In a kitchen: a mother with light olive skin and brown hair in a blue sweater holds a small boy of two away from a hot stove with one hand like stop, a caring face. "+O2),
("s4a1","-","In a school yard with flowers: a friendly teacher about thirty-five with light olive skin, short brown hair and a brown sweater vest holds the door open, three children with backpacks walk in calmly. "+FV),
("s5a1","-","On a street: a friendly police officer about forty with light olive skin and short brown hair in a dark-blue uniform without a hat holds up one open hand, a firefighter about thirty with light olive skin and black hair in a yellow jacket without a helmet stands next to a red fire truck. No writing. "+O2),
("s6a1","-",f"In front of a small white Coptic church with a dome and a cross: {ABO} holds a book and smiles, a young woman with light olive skin and long brown hair in a green dress waves next to him. {O2}"),
("s7a1","-","A beautiful small toy city at sunrise from above, in the middle a white church with a cross, warm golden rays from heaven shine over all houses, the school and the streets. No people, no writing."),
("s8a1","-","In a living room: a girl of six with light olive skin and a brown bob haircut in a red dress talks seriously to her mother, who kneels at her height and listens with a caring face, space between them. "+O2),
("s9a1","A",f"At a sunny blue swimming pool: a lifeguard about twenty-five with light olive skin and short brown hair in a red T-shirt blows a whistle and points out of the water, {AD} sits at the edge of the pool with a begging face. {O2}"),
("s10a1","A",f"Under a pool roof: dark storm clouds and one lightning over the empty pool, {AD} with a white towel looks with giant eyes at the rain, the lifeguard in a red T-shirt stands next to him. {O2}"),
("s11a1","-","In the toy city street: five happy children with light olive skin and different hair walk safely over a crosswalk and wave, sunny day, space between them. "+FV),
("s13a1","-",BIB("a small red toy car and a small wooden toy house")),
("s14a1","A",f"In a bedroom at evening with a warm lamp: {AD} but now in an orange pajama kneels beside the bed with folded hands and closed eyes and prays. {O1}")],
[("T1","-",f"SCENE: a funny bright miniature toy-town movie poster for children. On the RIGHT half a boy of six with light olive skin and brown hair in a yellow shirt, very big close view, holds his head with both hands and a giant shocked open mouth, behind him a funny crazy traffic jam of colorful toy cars. The LEFT half is a bright sky-blue wall. Exactly one person. "+tt("A CITY WITH","NO RULES?!",L_,"Toy style: very huge wooden block letters, first line white, second line bright red, thick dark-blue outline."))],TOY)
for x in X: x['p']=x['p'].replace('light olive skin','fair light-olive skin').replace('for very young children','for children')
dump('gk3',X)
