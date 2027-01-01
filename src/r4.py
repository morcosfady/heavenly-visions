from pc import *
X=[]
SK='light olive skin'
# 4.1 prodigal: warm painterly
FARM=PSTY("Warm painterly animated film look with golden countryside light, visible soft brush strokes, rich greens, straw gold and sky blue, Pixar-like faces")
SON="THE YOUNG SON (a young man about twenty, light olive skin, wavy light-brown hair, no beard, a red tunic)"
FA="THE FATHER (a kind old man about sixty-five, light olive skin, white hair and a long white beard, a blue robe with a gold belt)"
X+=save('g41',[SH_("two people, the son twice, once in a clean red tunic and once in a dirty torn brown tunic",SON,FA),
("s1a1","A",f"In a muddy pig yard: {SON} now with a dirty torn brown tunic and messy hair sits in the mud between five fat pink pigs and looks hungry at their food, a funny sad face. {O1}"),
("s2a1","-","A wonderful big farm in golden morning light: a large white stone house with flowers, green fields, cows, sheep and olive trees. No people."),
("s3a1","A",f"In the yard of the farm: {SON} holds out his open hand with an impatient face, {FA} holds a full leather money bag and looks very sad. {O2}"),
("s4a1","A",f"In a colorful city at evening with lanterns: {SON} in fancy new purple clothes dances and laughs at a long table with fruit and cakes, four friends with light olive skin laugh around him. {FV}"),
("s5a1","A",f"On an empty grey street: {SON} turns his leather bag upside down and one single dust cloud falls out, a shocked face. {O1}"),
("s6a1","A",f"At a wooden fence of a pig yard at evening: {SON} in a dirty torn brown tunic sits alone with his head in his hands and a tear, one small pig looks at him kindly. {O1}"),
("s7a1","A",f"On a long country road at sunrise: {SON} in a dirty torn brown tunic walks barefoot home with a hopeful face, the small light of the sun before him. {O1}"),
("s8a1","A",f"On the flat roof of the white farm house: {FA} stands alone and looks far down the long empty road, his hand over his eyes, evening light. {O1}"),
("s9a1","A",f"On the road: {FA} runs with flying robe and wide open arms and hugs {SON} in a dirty torn brown tunic tight, tears of joy, golden light. {O2}"),
("s10a1","A",f"In the yard of the farm with lanterns and a long table full of food: {SON} wears a beautiful white and gold robe and laughs, {FA} lifts both arms for joy, happy people dance. {FV}"),
("s11a1","-",f"On a green path in golden light: {JE} kneels with wide open arms and smiles, a small boy of six with light olive skin and brown hair in a blue shirt runs toward Him, a little space between them. {O2}"),
("s13a1","-",BIB("a golden ring, a pair of small new leather sandals")),
("s14a1","-","In a bedroom at evening with a warm lamp: a boy of six with light olive skin and brown hair in a blue pajama kneels beside the bed with folded hands and closed eyes and prays. "+O1)],
[("T1","A",f"{EP} On the RIGHT half {SON} in a dirty torn brown tunic with mud on his face, very big close view, sits between two fat pink pigs with a giant shocked face. The LEFT half is a bright golden-green farm sky. Exactly one person. "+tt("STUCK WITH","THE PIGS?!",L_,"Mud style: very huge thick letters with small mud drops, first line white, second line bright pink, thick dark-brown outline."))],FARM)
# 4.2 John: desert graphic
DES=PSTY("Bold modern picture-book look with big simple shapes, sun-baked orange desert, turquoise river, strong light and shadow, soft grain texture, sweet expressive faces")
X+=save('g42',[SH_("one man",JB),
("s1a1","A",f"Close view in the desert: {JB} looks with a big funny smile at one green grasshopper that sits on his open hand, a honeycomb in the other hand. {O1}"),
("s2a1","A",f"In the orange desert with rocks: {JB} sits before a small cave and eats golden honey from a honeycomb, bees fly around. {O1}"),
("s3a1","A",f"In the desert at the river: {JB} stands on a rock and speaks with an open hand, a long line of people with light olive skin, families and children, walks through the sand to him. {FV}"),
("s4a1","-","In an old city street: happy people with light olive skin sweep the street with brooms, carry stones away and hang flowers over the road, sunny day. "+FV),
("s5a1","A",f"Close view: {JB} points with one finger to his own heart and looks with loving serious eyes, desert and river behind him. {O1}"),
("s6a1","-","A road in the desert with a fork: a boy of six with light olive skin and brown hair in a green tunic stops and turns around from a dark road full of thorns to a bright road with flowers and golden light. "+O1),
("s7a1","A",f"In the turquoise river: {JB} pours water with his hand over the head of a young man with light olive skin and brown hair in a white tunic, who has closed eyes and a happy smile. {O2}"),
("s8a1","A",f"At the river: {JB} shakes his head humbly with one hand on his heart, men with light olive skin and beards ask him with open hands. {FV}"),
("s9a1","A",f"At the river: {JB} points with a shining happy face to {JE}, who walks toward him in golden light with a calm smile. {O2}"),
("s10a1","-","In a bedroom at evening: a girl of six with light olive skin and long black hair in a purple pajama sits on her bed and thinks with a finger on her cheek, a small warm heart-shaped lamp glows next to her. "+O1),
("s11a1","-","In a bedroom at Saturday evening: a clean white shirt and a small blue dress hang on the wardrobe, two pairs of clean little shoes stand below, through the window a church dome with a cross in the sunset. No people."),
("s13a1","-",BIB("a small honey jar with a wooden spoon, a small wooden cross")),
("s14a1","-","In a bedroom at evening: a girl of six with light olive skin and long black hair in a purple pajama kneels beside the bed with folded hands and closed eyes and prays. "+O1)],
[("T1","A",f"SCENE: a funny bold picture-book cover for children. On the RIGHT half {JB}, very big close view, holds one big green grasshopper before his wide open mouth and looks at the viewer with funny big eyes. The LEFT half is a bright orange desert sky. Exactly one person. "+tt("BUGS FOR","BREAKFAST?!",L_,"Crunchy style: very huge bold letters, first line white, second line lime green, thick dark-brown outline."))],DES)
# 4.3 baptism: soft watercolor pastel
PAS=PSTY("Soft glowing pastel storybook look like fine colored pencil and watercolor, white, gold, light blue and a deep red accent, tender light, sweet expressive faces")
MK="MARK (a boy of six, light olive skin, curly dark-brown hair, a white shirt with blue trousers)"
MA2="MOM (a young woman about thirty, light olive skin, long black hair, a light-blue dress)"
BY="BABY YOUSTINA (a small baby with light olive skin and a little dark hair, wrapped in a white blanket)"
X+=save('g43',[SH_("three people",MK,MA2+" with "+BY,ABO),
("s1a1","-",f"Close view: {BY} sleeps peacefully in a white basket, one ray of golden morning light. {O1}"),
("s2a1","A",f"On a path to a small white Coptic church with a dome and a cross in the morning sun: {MK} runs ahead and waves, {MA2} carries the baby, a father with light olive skin and short black beard and a grandma with white hair walk behind. {FV}"),
("s3a1","A",f"In a church baptism room: {ABO} prays with a wooden cross in his hand over a big deep round stone basin full of clear water, golden light in the water. {O1}"),
("s4a1","A",f"In the baptism room: {MA2} holds the baby on her left arm and lifts her right hand, like stop, with a strong serious face toward a dark corner. {FV}"),
("s5a1","A",f"In the baptism room at a window with sunrise light: {MA2} holds the baby on her left arm and lifts her right hand with a shining happy face, {MK} stands beside her and lifts his right hand too. {FV}"),
("s6a1","A",f"In the baptism room: {ABO} holds the baby gently with both hands over the clear water of the big stone basin, water drops shine. {FV}"),
("s7a1","-","Close view: a small wet baby with light olive skin and wet dark hair in a big white towel cries with an open mouth, golden light and tiny water drops around. "+O1),
("s8a1","A",f"Close view: {ABO} makes a small cross with holy oil with his thumb on the forehead of the baby in a white towel, a small golden oil bottle beside. {FV}"),
("s9a1","-","The small baby in white lies calm and looks up with big bright eyes, a white dove flies high above in a soft golden light. "+O1),
("s10a1","A",f"In {CHI}: {MA2} holds the baby in a long white dress with a red ribbon across the chest, {MK} jumps for joy, the family around them smiles. {FV}"),
("s11a1","A",f"On the sofa at home: {MA2} and {MK} look together at a photo album with a picture of a small baby in white with a red ribbon, both smile. {O2}"),
("s13a1","-",BIB("a tiny white baby dress with a red ribbon, a small golden oil bottle")),
("s14a1","A",f"In a bedroom at evening: {MK} in a white pajama kneels beside the bed with folded hands and closed eyes and prays. {O1}")],
[("T1","-",f"SCENE: a tender glowing storybook cover for children. On the RIGHT half a cute small baby with light olive skin in a white dress with a red ribbon across the chest, very big close view, looks with giant bright surprised eyes at the viewer, shining water drops and golden light around. The LEFT half is a soft light-blue water background. Exactly one person. "+tt("BORN","AGAIN?!",L_,"Water style: very huge soft letters with water drops, first line white, second line golden yellow, thick dark-blue outline."))],PAS)
# 4.4 backpack: Pixar
AN4="ANDREW (a boy of six, light olive skin, short dark-blond hair, a blue hoodie, grey trousers, a huge dark-green backpack)"
X+=save('g44',[SH_("two people",AN4,ABO),
("s1a1","A",f"On a path in a park: {AN4} bends under his giant heavy backpack full of grey stones and sweats, some stones stick out on top. {O1}"),
("s2a1","A",f"In a bathroom: {AN4} without the backpack hides a dry toothbrush behind his back and smiles guilty, one grey stone falls out of the air into the open backpack on the floor. {O1}"),
("s3a1","A",f"In a living room: {AN4} hides a chocolate bar behind his back, chocolate around his mouth, a girl of four with light olive skin and blond pigtails in a pink dress looks for it on the table. {O2}"),
("s4a1","A",f"In a grey rainy park: {AN4} sits alone on a bench beside his giant backpack full of stones with a sad face. {O1}"),
("s5a1","A",f"In a quiet church corner with warm light: {ABO} and {AN4} without backpack sit side by side on two chairs, the boy talks with his hand on his heart, the big backpack stands on the floor, the priest listens with love. {O2}"),
("s6a1","A",f"In the church corner: {ABO} holds one finger before his lips like a secret and smiles warm at {AN4}. {O2}"),
("s7a1","A",f"In the church corner: {ABO} holds a small wooden cross above the bowed head of {AN4}, a soft ray of golden light from above. {O2}"),
("s8a1","A",f"On a sunny green hill: {AN4} jumps very high with open arms and laughs, his backpack is open and empty and white feathers and light fly out of it. {O1}"),
("s9a1","-","On a green hill at sunrise: one big simple empty wooden cross in golden light, at its foot lies a pile of grey stones and white flowers grow between them. No people."),
("s10a1","A",f"In a bedroom at night: {AN4} without backpack in a blue pajama sits on the bed and looks up at the stars through the window and talks to Jesus with a hand on his heart. {O1}"),
("s11a1","A",f"In the bathroom: {AN4} without backpack brushes his teeth with lots of white foam and laughs at the mirror. {O1}"),
("s13a1","-",BIB("one smooth grey stone and a white feather")),
("s14a1","A",f"In a bedroom at evening: {AN4} without backpack in a blue pajama kneels beside the bed with folded hands and closed eyes and prays. {O1}")],
[("T1","A",f"{EP} On the RIGHT half {AN4}, very big close view, falls almost over under a giant backpack full of grey stones with a funny tired shocked face. The LEFT half is a bright sky-blue background. Exactly one person. "+tt("WHY SO","HEAVY?!",L_,"Stone style: very huge letters made of cracked grey stone, first line white, second line bright orange, thick dark-blue outline."))])
# 4.5 Foufou: felt/wool again? use fluffy 3D night
FLU=PSTY("Super fluffy cozy 3D animated look with very soft detailed wool, wide green hills, warm lantern light and deep blue night sky, tender cinematic light, Pixar-like faces")
MC="MARCOS (a kind young shepherd about thirty, light olive skin, curly brown hair and a short brown beard, a green tunic with a brown cloak, a wooden staff)"
FO="FOUFOU (a very small fluffy white lamb with a little pink nose and a small light-blue ribbon around the neck)"
X+=save('g45',[SH_("one shepherd and one lamb",MC,FO),
("s1a1","-","In a big wooden barn at evening many fluffy white sheep stand close together, in the middle one small empty place with a small light-blue blanket in lantern light. No people."),
("s2a1","A",f"On a green hill in the sun: {MC} sits in the grass and laughs, many fluffy white sheep around him, {FO} sits on his knees. {O1}"),
("s3a1","A",f"At a clear blue stream with flowers: many fluffy sheep drink and jump, {MC} stands near with his staff and watches with love. {O1}"),
("s4a1","A",f"Behind a bush: a cheeky grey sheep with a tricky smile whispers to {FO}, who looks back unsure, far behind the flock. No people."),
("s5a1","A",f"On a dry empty stony place: {FO} stands all alone and looks around with big scared eyes, far away a grey sheep runs away. No people."),
("s6a1","A",f"At night in moonlight: {FO} sits beside a big dark rock and cries with one tear, all alone. No people."),
("s7a1","A",f"At the door of the barn at night: {MC} lifts a shining lantern and runs out into the dark with a worried face, the other sheep look after him. {O1}"),
("s8a1","A",f"Between thorn bushes on a dark hill: {MC} holds his lantern high, puts one hand to his ear and listens. {O1}"),
("s9a1","A",f"At night under stars: {MC} carries {FO} on his shoulders and laughs for joy, the lamb closes its eyes happily, warm lantern light. {O1}"),
("s10a1","-",f"On a green hill in sunrise light: {JE} as a shepherd with a wooden staff carries a small white lamb on His arms and looks at it with great love, sheep around Him. {O1}"),
("s11a1","-","On a green hill in the sun: a girl of six with light olive skin and a short brown bob in a yellow dress sits between fluffy sheep and hugs a small lamb with closed eyes and a big smile. "+O1),
("s13a1","-",BIB("a small fluffy toy lamb with a light-blue ribbon, a wooden shepherd staff")),
("s14a1","-","In a bedroom at night with a warm lamp: a girl of six with light olive skin and a short brown bob in a yellow pajama kneels beside the bed with folded hands and closed eyes and prays, a toy lamb beside her. "+O1)],
[("T1","A",f"{EP} On the RIGHT half the very small fluffy white lamb with a pink nose and a light-blue ribbon, very big close view, sits alone in the dark blue night with giant wet scared eyes. The LEFT half is a dark-blue night sky with stars. No people. "+tt("WHERE IS","NUMBER 100?!",L_,"Wool style: very huge fluffy letters, first line white, second line golden yellow, thick dark-blue outline."))],FLU)
# 4.6 Monica: mosaic/byzantine? luminous oil
ROM=PSTY("Luminous ancient Roman storybook look with soft oil-paint texture, sea-blue, terracotta and olive-green colors, candle glow and Mediterranean light, sweet expressive faces")
MO2="SAINT MONICA (a gentle woman about fifty, light olive skin, dark hair with grey under a soft cream veil, a deep-blue dress)"
AU="AUGUSTINE (a young man about thirty, light olive skin, short curly brown hair and a short brown beard, a white tunic with a terracotta-red cloak)"
X+=save('g46',[SH_("two people",MO2,AU),
("s1a1","A",f"In an old stone church at dusk: {MO2} kneels on the floor with folded hands, a shining tear on her cheek, one single small candle beside her. {O1}"),
("s2a1","A",f"In a sunny Roman courtyard: {AU} stands proud with scrolls in his arms, {MO2} looks at him with a hopeful worried face. {O2}"),
("s3a1","A",f"On a street at evening: {AU} laughs with three wild young men with light olive skin who carry stolen pears, far behind his mother stands alone at a door. {FV}"),
("s4a1","A",f"Close view at a window in morning light: {MO2} lifts her open hands and prays with closed eyes and a strong calm face. {O1}"),
("s5a1","-","Three times the same small window of an old house side by side: in spring with blossoms, in summer with green leaves, in winter with snow, in every window a small burning oil lamp. No people."),
("s6a1","A",f"On a beach at sunrise: {MO2} stands alone with one hand stretched toward a ship with white sails that sails away on the sea. {O1}"),
("s7a1","-",f"In a stone hall: an old wise bishop about sixty with light olive skin, grey hair with nothing on his head and a long grey beard in one plain black robe speaks kindly to SAINT MONICA (a gentle woman about fifty in a soft cream veil and a deep-blue dress), who has tears on her cheeks. {O2}"),
("s8a1","A",f"In a garden under a fig tree: {AU} sits with his head in his hands and cries, sunlight falls through the leaves. {O1}"),
("s9a1","A",f"In the garden: {AU} holds an open book with blank pages and looks at it with giant shining eyes, warm golden light shines from the book on his face. {O1}"),
("s10a1","A",f"In the garden: {AU} and {MO2} hug each other with tears of joy, golden light. {O2}"),
("s11a1","-","At a window at night: a girl of six with light olive skin and long wavy brown hair in a light-green pajama looks at the stars with folded hands and a hopeful face. "+O1),
("s13a1","-",BIB("a small burning oil lamp and a few green figs with leaves")),
("s14a1","-","In a bedroom at evening: a girl of six with light olive skin and long wavy brown hair in a light-green pajama kneels beside the bed with folded hands and closed eyes and prays. "+O1)],
[("T1","A",f"SCENE: a luminous painted movie poster for children. On the RIGHT half {MO2}, very big close view, looks up to heaven with big shining eyes, one glittering tear and folded hands, golden light on her face. The LEFT half is a deep sea-blue background. Exactly one person. "+tt("SHE NEVER","GAVE UP!",L_,"Classic style: very huge noble letters, first line white, second line gold, thick dark-blue outline."))],ROM)
for x in X: x['p']=x['p'].replace('light olive skin','fair light-olive skin').replace('for very young children','for children')
dump('gk4',X)
