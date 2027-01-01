import sys; sys.path.insert(0,'/root/pk')
from importlib.util import spec_from_file_location as _s, module_from_spec as _m
_x=_s('pcp','/root/pk/pc.py'); _p=_m(_x); _x.loader.exec_module(_p); globals().update({k:v for k,v in vars(_p).items() if not k.startswith('__')})
ST=ST.replace('very young children','children aged six').replace('bright cheerful colors','rich colors')
SMU="SAINT MARY (a gentle young woman, light olive skin, a long blue veil over her hair, a dark-red dress under the blue mantle, no halo)"
SJO="SAINT JOSEPH (a kind man about fifty, light olive skin, grey-brown hair and beard, a brown robe)"
ANG="a beautiful young angel with fair skin, wavy golden-brown shoulder-length hair, big soft white feather wings, a long shining white robe with a gold belt, gentle smile, no halo and no ring"
BIB=lambda x: f"A beautiful calm still life: an old closed Bible with a simple gold cross on the cover, {x}. No people, no writing."
SH_=lambda n,*c: ("sheetA","-",f"Character reference sheet on a plain soft cream background, full body, front view, {n} side by side with space between them: "+"; ".join(c)+". Nobody wears a hat.")
CHI="a beautiful Coptic Orthodox church interior with a big carved wooden icon screen with Coptic-style icons and a closed dark-red curtain with a golden cross"
PR=lambda who,extra="": f"In a bedroom at evening with a warm lamp: {who} kneels beside the bed with folded hands and closed eyes and prays{extra}. {O1}"
ABO="FATHER DANIEL (a kind Coptic Orthodox priest about fifty, light olive skin, short neat salt-and-pepper hair with nothing on his head, a very long full wavy grey-black beard, one plain loose long black robe, plain round black neckline, nothing white at the neck)"
PSTY=lambda s: s+", natural human skin colors, sweet expressive faces, 16:9 wide frame, no text, no letters, no words, no watermark."

def save(v,P,T,st=ST,av=AV): return _p.save(v,P,T,st,av)
S3=f"three shepherds with light olive skin and their own visible hair and nothing on their heads: OLD SHEPHERD (white beard, white hair, grey robe), BIG SHEPHERD (a man about forty, wavy brown hair and a brown beard, a simple brown robe), YOUNG SHEPHERD (a boy about twelve, curly dark hair, sand-colored robe)"
JB="JOHN THE BAPTIST (a strong man about thirty, light olive skin, long wild dark-brown hair and beard, a rough brown camel-hair tunic with a leather belt)"
