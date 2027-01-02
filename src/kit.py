# Pre-K kit: every lesson = own colors, font, label shape, 4 transitions, own graphics and music
import sys; sys.path.insert(0,'/root/k4'); from common import *
PAP={
'puff':'''def paper(im, w, h, col, r=12, lines=True):  # puffy cloud label
    d = ImageDraw.Draw(im); n = max(3, int(w/(h*0.42))); rr = h*0.36
    for cc, g in ((col, 0), (LBL, 7)):
        for k in range(n + 1):
            x = 6 + rr + (w - 2*rr)*k/n
            for y in (6 + rr*0.92, h + 6 - rr*0.92): d.ellipse((x - rr + g, y - rr + g, x + rr - g, y + rr - g), fill=cc)
        d.rounded_rectangle((6 + rr*0.5 + g, 6 + rr*0.45 + g, w + 6 - rr*0.5 - g, h + 6 - rr*0.45 - g), int(rr*0.6), fill=cc)
    return d
''',
'clay':'''def paper(im, w, h, col, r=12, lines=True):  # soft clay slab with finger dents
    d = ImageDraw.Draw(im); rad = min(h, 120)//2; dk = tuple(int(c*0.72) for c in col[:3]) + (255,); lt = tuple(min(255, int(c*1.0 + 60)) for c in col[:3]) + (255,)
    d.rounded_rectangle((6, 10, w + 5, h + 6), rad, fill=dk); d.rounded_rectangle((6, 4, w + 5, h - 2), rad, fill=col[:3] + (255,)); d.arc((14, 10, 14 + 2*rad - 12, 10 + 2*rad - 12), 180, 270, fill=lt, width=7); d.line((rad + 8, 12, w - rad, 12), fill=lt, width=7)
    for k in range(3): x = w - 30 - k*24; d.ellipse((x, h - 24 - k*3, x + 13, h - 13 - k*3), fill=dk)
    return d
''',
'crayon':'''def paper(im, w, h, col, r=12, lines=True):  # white card with a hand-drawn crayon frame
    d = ImageDraw.Draw(im); rg = np.random.default_rng(w + h); d.rounded_rectangle((8, 8, w + 3, h + 3), 24, fill=LBL)
    for k in range(4):
        j = lambda: int(rg.integers(-4, 5)); q = 9 + k*2; d.line([(q + 14, q + j()), (w*0.5, q + j()), (w - q - 4, q + j()), (w + 9 - q + j(), q + 18), (w + 9 - q + j(), h*0.5), (w + 9 - q + j(), h - q - 6), (w - q - 8, h + 9 - q + j()), (w*0.5, h + 9 - q + j()), (q + 16, h + 9 - q + j()), (q + j(), h - q - 6), (q + j(), h*0.5), (q + j(), q + 16), (q + 14, q + j())], fill=col[:3] + (225,), width=5, joint='curve')
    return d
''',
'balloon':'''def paper(im, w, h, col, r=12, lines=True):  # shiny foil balloon
    d = ImageDraw.Draw(im); rad = min(h, 130)//2; lt = tuple(min(255, int(c + 70)) for c in col[:3]) + (255,); d.rounded_rectangle((6, 6, w + 5, h + 5), rad, fill=col[:3] + (255,)); d.rounded_rectangle((11, 11, w, h), rad - 5, outline=(255, 255, 255, 200), width=4)
    d.rounded_rectangle((rad*0.7, 14, w*0.55, 14 + h*0.16), int(h*0.08), fill=lt); d.ellipse((w*0.58, 14, w*0.58 + h*0.16, 14 + h*0.16), fill=lt); return d
''',
'gift':'''def paper(im, w, h, col, r=12, lines=True):  # gift tag with a ribbon stripe and stitches
    d = ImageDraw.Draw(im); c = 26; P_ = [(6 + c, 6), (w + 5 - c, 6), (w + 5, 6 + c), (w + 5, h + 5 - c), (w + 5 - c, h + 5), (6 + c, h + 5), (6, h + 5 - c), (6, 6 + c)]; d.polygon(P_, fill=LBL); d.line(P_ + P_[:2], fill=col, width=8, joint='curve')
    for x in range(40, w - 34, 26): d.line((x, h - 9, x + 13, h - 9), fill=col, width=3); d.line((x, 19, x + 13, 19), fill=col, width=3)
    return d
''',
'halfmoon':'''def paper(im, w, h, col, r=12, lines=True):  # night label with a glowing edge and tiny stars
    d = ImageDraw.Draw(im); rad = min(h, 110)//2; rg = np.random.default_rng(w); d.rounded_rectangle((6, 6, w + 5, h + 5), rad, fill=col[:3] + (250,)); d.rounded_rectangle((9, 9, w + 2, h + 2), rad - 3, outline=EDGE, width=5)
    for _ in range(int(w/60)): x, y = int(rg.integers(20, max(21, w - 14))), int(rg.integers(14, max(15, h - 8))); s = int(rg.integers(2, 5)); d.ellipse((x - s, y - s, x + s, y + s), fill=EDGE[:3] + (150,))
    return d
''',
'scallop':'''def paper(im, w, h, col, r=12, lines=True):  # cookie edge badge
    d = ImageDraw.Draw(im); s = 26
    for x in np.linspace(6 + s/2, w + 5 - s/2, max(3, int(w/20))): d.ellipse((x - s/2, 4, x + s/2, 4 + s), fill=col); d.ellipse((x - s/2, h + 7 - s, x + s/2, h + 7), fill=col)
    for y in np.linspace(6 + s/2, h + 5 - s/2, max(3, int(h/20))): d.ellipse((4, y - s/2, 4 + s, y + s/2), fill=col); d.ellipse((w + 7 - s, y - s/2, w + 7, y + s/2), fill=col)
    d.rounded_rectangle((14, 14, w - 3, h - 3), 18, fill=LBL); return d
''',
'leaf':'''def paper(im, w, h, col, r=12, lines=True):  # leaf shaped label
    d = ImageDraw.Draw(im); rad = min(h - 4, 120); d.rounded_rectangle((6, 6, w + 5, h + 5), rad//2, fill=col, corners=(True, False, True, False)); d.rounded_rectangle((13, 13, w - 2, h - 2), rad//2 - 7, fill=LBL, corners=(True, False, True, False)); d.line((26, h - 11, w - 30, h - 11), fill=col[:3] + (120,), width=3); return d
'''}
TRS='''_cr = np.random.default_rng(SEED_); _cc = _cr.uniform(0, 1, (15, 3)); _dl = [np.hypot(_lx - W*(0.04 + 0.92*a), _ly - H*(0.04 + 0.92*b))/(430 + 160*c) for a, b, c in _cc]; _bd = np.min(_dl, 0); _bi = np.argmin(_dl, 0) % 3; _bd = _bd/_bd.max(); _TCA = np.array(TC, np.uint8); del _dl
_ang = np.arctan2(_ly - H/2, _lx - W/2); _rad = np.hypot(_lx - W/2, _ly - H/2)
_gx, _gy = (_lx//240).astype(int), (_ly//216).astype(int); _gd = _cr.permutation(40).reshape(5, 8)[_gy, _gx]/39.0
def _put(B, A, m): return np.where(m[..., None], B, A)
def _ring(o, m, c): o[m] = c; return o
def blend(A, B, tr, p, tt):
    q = ease(p)
    if tr == 'blobs':
        if p < 0.5: m = _bd < ease(p*2)*1.04; return _put(_TCA[_bi], A, m).astype(np.uint8)
        m = _bd < 1.04*(1 - ease(p*2 - 1)); return _put(_TCA[_bi], B, m).astype(np.uint8)
    if tr == 'bubbles':
        e = q*1.06; o = _put(B, A, _bd < e).copy(); return _ring(o, np.abs(_bd - e) < 0.014, (255, 255, 255))
    if tr == 'star':
        r = _rad/(1 + 0.34*np.cos(5*(_ang + math.pi/2 + 0.9*q))); R0 = 1750*q**1.4; o = _put(B, A, r < R0).copy(); o = _ring(o, (r >= R0) & (r < R0 + 34*min(1, p*6)), TC[0]); return _ring(o, (r >= R0 + 34*min(1, p*6)) & (r < R0 + 58*min(1, p*6)), (255, 255, 255))
    if tr == 'heart':
        s = 30 + 1650*q**1.5; x = (_lx - W/2)/s; y = -(_ly - H*0.56)/s; f = lambda k: ((x/k)**2 + (y/k)**2 - 1)**3 - (x/k)**2*(y/k)**3 < 0; a = f(1.0); b = f(1.0 + 46/s); o = _put(B, A, a).copy(); return _ring(o, b & ~a, TC[1])
    if tr == 'cloud':
        e = W*(1.5*q - 0.25); bp = 95*np.abs(np.sin(_ly*0.0105 + 0.6)) + 40*np.abs(np.sin(_ly*0.027)); d = _lx - e; o = _put(B, A, d < 0).astype(np.float32); m = (d > -190 - bp) & (d < 60 + bp); sh = np.clip(0.90 + 0.10*np.sin(_ly*0.021 + _lx*0.01), 0, 1); o[m] = (np.array((255, 252, 246), np.float32)[None]*sh[m][:, None]); return o.astype(np.uint8)
    if tr == 'blocks':
        k = np.clip((p*1.75 - _gd)/0.55, 0, 1); o = np.where((k > 0.62)[..., None], B, A); m = (k > 0.02) & (k <= 0.62); o = o.copy(); o[m] = _TCA[(_gx + _gy) % 3][m]; ed = (np.minimum(_lx % 240, 240 - _lx % 240) < 7) | (np.minimum(_ly % 216, 216 - _ly % 216) < 7); o[m & ed] = (255, 255, 255); return o
    if tr == 'crayon':
        u = _lx*0.34 + _ly; b = (u//92).astype(int); al = np.where(b % 2 == 0, _lx/W, 1 - _lx/W); n = int((W*0.34 + H)//92) + 1; loc = q*(n + 1.3) - b; e = np.clip(loc, 0, 1.3) + 0.035*_nz; m = al < e; o = _put(B, A, m).copy(); g = (al < e + 0.10) & (al >= e) & (loc > 0); o[g] = _TCA[b % 3][g]; return o
    if tr == 'curt':
        k = ease(min(1, p*2)) if p < 0.5 else 1 - ease(p*2 - 1); s = A if p < 0.5 else B; e = k*(W/2 + 40); d = np.minimum(_lx, W - _lx); m = d < e + 26*np.sin(_ly*0.006 + 1); o = s.astype(np.float32); f = 0.74 + 0.26*np.sin(d*0.055*(1.6 - 0.6*k) + 0.4*np.sin(_ly*0.004)); c = np.array(TC[0], np.float32); o[m] = c[None]*f[m][:, None]; tr_ = m & (_ly > H - 46); o[tr_] = np.array(TC[1], np.float32); return np.clip(o, 0, 255).astype(np.uint8)
    if tr == 'wings':
        x = np.abs(_lx - W/2)/(W/2); e = q*1.5 - 0.16*np.cos((_ly/H - 0.4)*3.0) - 0.05*np.abs(np.sin(_ly*0.03)); o = _put(B, A, x < e).astype(np.float32); g = np.exp(-((x - e)/0.05)**2)*min(1, p*5, (1 - p)*5); return np.clip(o + g[..., None]*np.array((235, 246, 255), np.float32), 0, 255).astype(np.uint8)
    if tr == 'swirl':
        s = A if p < 0.5 else B; k = math.sin(p*math.pi); a = _ang + (3.4*k*np.exp(-_rad/520))*(1 if p < 0.5 else -1); r = _rad*(1 - 0.35*k); o = cv2.remap(s, (W/2 + r*np.cos(a)).astype(np.float32), (H/2 + r*np.sin(a)).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); w_ = max(0, 1 - abs(p - 0.5)/0.09); return cv2.addWeighted(o, 1 - 0.85*w_, np.full_like(o, TC[0]), 0.85*w_, 0)
    if tr == 'dots':
        g = 96; ox = (_lx + (np.floor(_ly/g) % 2)*g/2) % g - g/2; oy = _ly % g - g/2; loc = np.clip(p*1.9 - _lx/W*0.9, 0, 1); rr = loc*g*0.80; d = np.hypot(ox, oy); o = _put(B, A, d < rr).copy(); return _ring(o, (d >= rr) & (d < rr + 5) & (loc > 0.02) & (loc < 0.97), TC[0])
    if tr == 'drip':
        nx = 120*np.sin(_lx*0.009) + 80*np.sin(_lx*0.021 + 2) + 40*np.sin(_lx*0.047); e = H*(1.62*q - 0.32) + nx; o = _put(B, A, _ly < e - 90).copy(); m = (_ly >= e - 90) & (_ly < e); o[m] = TC[0]; m2 = (_ly >= e - 78) & (_ly < e - 64); o[m2] = (255, 255, 255); return o
    if tr == 'flip':
        k = abs(math.cos(p*math.pi)); s = A if p < 0.5 else B; w_ = max(2, int(W*k)); h_ = H - int(90*(1 - k)); im = cv2.resize(s, (w_, h_)); o = np.full_like(A, TC[1]); st_ = 60; o[((_lx + _ly)//st_ % 2 == 0)] = TC[2]; x0 = (W - w_)//2; y0 = (H - h_)//2; o[y0:y0 + h_, x0:x0 + w_] = (im.astype(np.float32)*(0.55 + 0.45*k)).astype(np.uint8); return o
    if tr == 'zoom':
        s = A if p < 0.5 else B; z = 1 + 1.5*(p*2)**2 if p < 0.5 else 1 + 0.6*(2 - p*2)**2; M_ = cv2.getRotationMatrix2D((W/2, H/2), (10 if p < 0.5 else -8)*(p*2 if p < 0.5 else 2 - p*2), z); o = cv2.warpAffine(s, M_, (W, H), borderMode=cv2.BORDER_REFLECT); k = max(0, 1 - abs(p - 0.5)/0.16); K_ = int(3 + 60*k) | 1; o = cv2.blur(o, (K_, K_)); return cv2.addWeighted(o, 1 - 0.55*k, np.full_like(o, (255, 255, 255)), 0.55*k, 0)
    if tr == 'sunray':
        a = (_ang*7/math.pi + 1.1*p) % 1.0; e = np.clip(q*1.5 - 0.5*(1 - _rad/1110), 0, 1); o = _put(B, A, a < e).copy(); return _ring(o, (a >= e) & (a < e + 0.05) & (e > 0.01) & (e < 0.95), TC[0])
    if tr == 'leafs':
        v = _nz*0.55 + (_lx/W + _ly/H)*0.9; v = (v - v.min())/(v.max() - v.min()); e = q*1.25 - 0.1; o = _put(B, A, v < e).copy(); m = (v >= e) & (v < e + 0.10); vn = np.abs(np.sin(_lx*0.05 + _ly*0.03)) > 0.93; o[m] = TC[0]; o[m & vn] = TC[1]; return o
'''
FXS='''TC = %s
SEED_ = %d
'''
STK='''_SK = {}
def sticker(em, size):
    if (em, size) not in _SK:
        e = emoji_img(em, size); p_ = 26; im = Image.new('RGBA', (e.width + 2*p_, e.height + 2*p_), (0, 0, 0, 0)); al = Image.new('L', im.size, 0); al.paste(e.split()[3], (p_, p_)); al = al.filter(ImageFilter.MaxFilter(19)).filter(ImageFilter.GaussianBlur(1.5)); im.paste((255, 255, 255, 255), (0, 0), al); im.alpha_composite(e, (p_, p_)); _SK[(em, size)] = small(shadowed(im, 12))
    return _SK[(em, size)]
def bar_lay(ems, n, col):
    s = 92; w = 26 + len(ems)*(s + 10); im = Image.new('RGBA', (w, s + 36), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, s + 35), 40, fill=(255, 255, 255, 236), outline=col, width=8)
    for k, e_ in enumerate(ems):
        x = 18 + k*(s + 10); d.ellipse((x, 18, x + s, 18 + s), fill=col[:3] + (255,) if k < n else (222, 226, 232, 255))
        if k < n: e = emoji_img(e_, 66); im.alpha_composite(e, (int(x + (s - e.width)/2), int(18 + (s - e.height)/2)))
        else: d.text((x + s/2, 18 + s/2 + 2), '?', font=tfont(50), fill=(160, 168, 180, 255), anchor='mm')
    return small(shadowed(im, 10))
'''
DS2='''    def SK(i, w, em, end=None, n=0, en=0, cx=0.5, cy=0.5, size=200, o=-0.1, s='pop', spin=0, sc=1.0):  # big emoji sticker
        def f(fr, t, dt, k): return paste(fr, sticker(em, size), W*cx, H*cy + 9*math.sin(t*3 + cx*9), k, sc*(0.3 + 0.7*eob(dt/0.45))*(1 + 0.03*math.sin(t*4)))
        F(i, w, f, end, n, en, o)
        if s: A(s, i, w, n, o)
    def BAR(i, n, w=0.35, end=None, wn=0, en=0, tf=None, tn=0):  # collector bar, top right
        t0 = _x(i, w, wn, 0); tl = t0 + 0.45 if tf is None else _x(i, tf, tn, 0)
        F(i, w, lambda fr, t, dt, k: paste(fr, OV['br%d' % (n if t >= tl else max(0, n - 1))], W - 22 - OV['br0'][0].shape[1]*0.39 + 60*(1 - eout(dt/0.4)), 96, k, 0.78*(1 + (0.10*math.exp(-(t - tl)*5) if t >= tl else 0))), end, wn, en); SFX.append(('found', tl)) if n else None
'''
SFXA='''
t_blobs=lambda: np.concatenate([pop(330)*1.0, np.zeros((1200,2)), pop(440), np.zeros((900,2)), pop(560), np.zeros((900,2)), pop(700)])*0.9
t_bubbles=lambda: np.concatenate([pop(f)*0.7 for f in (620,760,540,880,700,980,820,1100)])
def t_star(): return arp([880,1108.7,1318.5,1760],0.06,1.5,0.24)
def t_heart(): return arp([523.25,659.25,783.99],0.12,1.6,0.26)
def t_cloud():
    n=int(1.5*SR); t=np.arange(n)/SR; return _st(_bp(n,200,1500)*np.sin(np.pi*t/1.5)**2,0.24)
def t_blocks():
    n=int(1.4*SR); o=np.zeros(n)
    for k in range(9): i=int((0.05+k*0.11)*SR); m=int(0.07*SR); tt=np.arange(m)/SR; o[i:i+m]+=(np.sin(2*np.pi*(420+rng.uniform(-90,160))*tt)+0.5*np.sin(2*np.pi*1150*tt))*np.exp(-tt*70)
    return _st(o,0.26)
def t_crayon(): return scribble()
def t_curt(): return curtain()
def t_wings(): return wings()
def t_swirl():
    n=int(1.2*SR); t=np.arange(n)/SR; f=300+900*np.sin(np.pi*t/1.2)**2; return _st((np.sin(2*np.pi*np.cumsum(f)/SR)*0.35+0.6*_bp(n,500,3500)/3)*np.sin(np.pi*t/1.2)**1.5,0.20)
def t_dots(): return arp([1046.5,1174.7,1318.5,1396.9,1568,1760],0.05,1.0,0.18)
def t_drip(): return np.concatenate([waterdrop()[:int(0.35*SR)],waterdrop()])*0.9
def t_flip(): return pageturn()
def t_zoom(): return whoosh(0.9)
def t_sunray(): return swell(1.6)*0.8
def t_leafs(): return rustle()
def boing():
    n=int(0.7*SR); t=np.arange(n)/SR; f=180+140*np.exp(-t*5)*np.sin(2*np.pi*11*t)+60*t; return _st(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5),0.30)
def woof():
    n=int(0.62*SR); o=np.zeros(n)
    for a in (0,0.30): m=int(0.17*SR); i=int(a*SR); tt=np.arange(m)/SR; o[i:i+m]+=(np.sin(2*np.pi*np.cumsum(420-900*tt)/SR)+0.6*_bp(m,300,1800)/3)*np.sin(np.pi*tt/0.17)**0.6
    return _st(o,0.20)
def crash():
    n=int(1.5*SR); o=np.zeros(n)
    for k in range(20): i=int(rng.uniform(0,0.7)*SR); m=int(0.08*SR); tt=np.arange(m)/SR; o[i:i+m]+=(np.sin(2*np.pi*rng.uniform(260,900)*tt)+0.6*rng.standard_normal(m)*np.exp(-tt*80))*np.exp(-tt*50)
    return _st(o,0.34)
def lullaby(): return arp([783.99,659.25,783.99,1046.5,783.99],0.24,2.6,0.16)
def baa():
    n=int(0.8*SR); t=np.arange(n)/SR; f=430+16*np.sin(2*np.pi*9*t); x=np.cumsum(f)/SR; o=(np.sin(2*np.pi*x)+0.6*np.sin(4*np.pi*x)+0.4*np.sin(6*np.pi*x))*(0.65+0.35*np.sin(2*np.pi*9*t))*np.sin(np.pi*t/0.8)**0.5; return _st(o,0.12)
'''
COL=dict(red=(214,52,60),orange=(236,120,30),yellow=(220,150,10),green=(40,140,70),teal=(14,124,132),blue=(38,104,200),navy=(30,48,110),purple=(112,66,180),pink=(222,72,130),brown=(136,82,40),white=(255,255,255),sky=(40,150,220),lime=(98,160,30))
def hexs(c): return repr(tuple(COL[c])+(252,)) if isinstance(c,str) else repr(tuple(c)+(252,))
def wrap3(w):  # split a verse in balanced rows
    n=len(w); L=sum(len(x)+1 for x in w); r=1 if L<20 else (2 if L<38 else 3); best=None
    import itertools
    for cuts in itertools.combinations(range(1,n),r-1):
        b=[0]+list(cuts)+[n]; m=max(sum(len(x)+1 for x in w[b[i]:b[i+1]]) for i in range(r))
        if best is None or m<best[0]: best=(m,[list(range(b[i],b[i+1])) for i in range(r)])
    return best[1],best[0]
def make(v,s):
    """s: name,font,fs,paper,lbl,edge,ink,deep,grad,tc(3 RGB),trs{scene:tr},shots{scene:[(pic,word/None,n)]},ititle,osub.. ,labels,pills,bubs,bar,q,opts,verse,vref,vsky,gfx,cap,qbg,ibg,obg,seed"""
    ns=len(json.load(open(f'/root/{v}/scenes.json'))); qz,vs,pr=ns-2,ns-1,ns
    pal=f"# {s['name']}\nEM = {hexs('green')}; GOLD = {hexs('yellow')}; RUBY = {hexs('red')}; TEAL = {hexs('teal')}\nPLUM = {hexs('purple')}; SUN = {hexs('orange')}; DEEP = {tuple(s['deep'])+(255,)}; CREAM = (255, 253, 244, 255)\nLBL = {tuple(s.get('lbl',(255,255,255)))+(252,)}; EDGE = {tuple(s.get('edge',(255,226,140)))+(255,)}\n"
    dark=s['paper'] in ('clay','balloon','halfmoon'); ink='(255, 255, 255, 255)' if dark else repr(tuple(s['ink'])+(255,))
    ov=f"    OV['ititle'] = title_lay({s['ititle'][0]!r}, {s['ititle'][1]!r})\n    OV['otitle'] = title_lay({s['otitle'][0]!r}, {s['otitle'][1]!r}, box=False)\n"
    lb=dict(s['labels']); lb.update(quiz=('Quiz time!','🎯','red'),verse=('Memory verse','📖','blue'),pray=("Let's pray",'🙏','purple'))
    for k,x in lb.items(): ov+=f"    OV['p_{k}'] = pill({x[0]!r}, {x[1]!r}, {hexs(x[2])}, size={x[3] if len(x)>3 else 56})\n"
    for k,x in s.get('pills',{}).items(): ov+=f"    OV['{k}'] = pill({x[0]!r}, {x[1]!r}, {hexs(x[2])}, size={x[3] if len(x)>3 else 62})\n"
    for k,x in s.get('bubs',{}).items(): ov+=f"    OV['{k}'] = bubble({x[0]!r}, {hexs(x[1])}, {x[2]}, {x[3]!r})\n"
    ov+=f"    OV['q'] = card([({s['q'][0]!r}, {s['q'][2] if len(s['q'])>2 else 78}, INK)], emo={s['q'][1]!r}, fill={hexs(s.get('qc','blue'))}, width=1300)\n"
    for j,o in enumerate(s['opts']): ov+=f"    OV['o{j}'] = pill({o[0]!r}, {o[1]!r}, {hexs(('purple','orange','green')[j])}, size=76)\n"
    ov+=f"    OV['o2ok'] = pill({s['ok']!r}, '✅', {hexs('green')}, size=76)\n"
    if s.get('bar'): ov+=f"    for k in range({len(s['bar'])} + 1): OV['br%d' % k] = bar_lay({s['bar']!r}, k, {hexs(s.get('barc','blue'))})\n"
    sh='SHOTS = {'; 
    for i,x in s['shots'].items():
        sh+=f"{i}: ["+', '.join(f"('{a[0]}', 0)" if len(a)<2 else f"('{a[0]}', c({i}, {a[1]!r}{', '+str(a[2]) if len(a)>2 else ''}))" for a in x)+'], '
    sh+=f"{qz}: [('QUIZ', 0)], {vs}: [('s{vs}a1', 0)], {pr}: [('s{pr}a1', 0)]}}\n"
    tr={1:'cut'}; cyc=s['tr4']; 
    for i in range(2,ns+1): tr[i]=s.get('trs',{}).get(i,cyc[(i-2)%len(cyc)])
    used=sorted({x for x in tr.values() if x not in('cut','bloom','dissolve')}); sh+='TR = '+repr(tr)+'\n'
    bgr=[tuple(int(z) for z in (COL[c] if isinstance(c,str) else c))[::-1] for c in s['tc']]
    w=s['verse'].split(); rows,mx=wrap3(w); vf=136 if mx<=22 else (118 if mx<=26 else 104); vf=min(vf,102) if len(rows)==3 else vf
    gf='def scene_items():\n'+DS2+s['gfx'].rstrip()+f"\n    T({qz}, 'quiz'); QUIZ({qz}, {s['qw']!r}, {[(o[2],o[3] if len(o)>3 else 0) for o in s['opts']]!r}{', qn='+str(s['qn']) if s.get('qn') else ''})\n    T({vs}, 'verse'); M({vs}, k=0.7); VERSE_({vs}, {w[0].strip(',.;:')!r}, {s['vrw']!r}, fn={s.get('vfn',0)})\n    T({pr}, 'pray'); M({pr}); K({pr}, 'Amen', 'AMEN!', size=140, s='chime')\n"
    cp=s['cap']; G=repr(s['grad'])
    C=dict(name=s['name'],ident=ident(pal,s['font'],ink,PAP[s['paper']]),font=s['font'],fs=s.get('fs',0.95),grad=G,shots=sh,slow="('cloud', 'blobs', 'curt', 'crayon', 'drip')",qbg=s.get('qbg',f's{vs}a1'),ibg=s['ibg'],obg=s.get('obg',f's{vs}a1'),seed=s['seed'],tr=FXS%(repr(bgr),s['seed'])+TRS,bloom='(236, 244, 255)',ov=ov,fx=STK+s.get('fx',''),dots=s.get('dots','((255, 236, 150), (255, 200, 210), (190, 240, 255))'),
    title=title(f"        paper(im, w - 12, h - 18, {hexs(s['tcol'])}); d = ImageDraw.Draw(im)",G,repr(tuple(s['deep'])+(255,)),f"INK if box else CREAM",f"((255, 255, 255, 255) if INK[0] < 200 else DEEP) if box else DEEP",18),
    verse=s['verse'],vsky=repr(tuple(tuple(z) for z in s['vsky'])),vline=repr(tuple(s.get('edge',(255,226,140)))+(255,)),vemo=repr(tuple(s['vemo'])[:2] if len(rows)==3 else tuple(s['vemo'])),vrows=repr(rows),vrows_n=[1]*len(rows),vhot=repr(tuple(x.lower() for x in s['hot'])+('zzz',)),vref=s['vref'],vf=vf,vsz=int(vf*0.88),vdy=5,vgap=114,motes=s.get('motes','((255, 240, 160), (255, 255, 245), (190, 236, 255))'),
    cap=f"{cp.get('r',40)}, fill={cp['bg']}, outline={cp['line']}, width=6)",capcol=f"{cp['hot']} if j == wi_ else ({cp['txt']} if wi_ is None or j > wi_ else {cp['past']})",caphot=cp['hot'],nocap='{%d, %d}'%(qz,vs),gfx=gf,trn=repr(tuple(used)+('zz',)))
    build(v,C); _r=open(f'/root/{v}/render.py').read().replace('H/2 - 100 + r*','H/2 - 80 + r*').replace("        ims = [glow_text(w, size) for w in words]; _KC[key]","        z_ = size; ims = [glow_text(w, z_) for w in words]\n        while sum(i_.width - 14 for i_ in ims) > W - 150: z_ = int(z_*0.94); ims = [glow_text(w, z_) for w in words]\n        _KC[key]").replace("tot = sum(ws); x = cx - tot/2","tot = sum(ws); x = min(max(cx - tot/2, 40), W - 40 - tot)"); _r=_r.replace("def B(i, w, key, end=None, n=0, en=0, cx=0.5, cy=0.14, o=-0.1, s='pop'):\n    t0 = _x(i, w, n, o)","def B(i, w, key, end=None, n=0, en=0, cx=0.5, cy=0.14, o=-0.1, s='pop'):\n    t0 = max(_x(i, w, n, o), S(i) + 0.5)"); _r=_r.replace("t1 = _e(i, end, en)","t1 = _e2(i, end, en, t0)").replace("def T(i, key,","KL_ = []\ndef _e2(i, end, en, t0):\n    t1 = None\n    while t1 is None:\n        try: t1 = _e(i, end, en)\n        except Exception:\n            print('NOEND', i, end, en); en -= 1\n            if en < 0: end = None\n    while t1 < t0 + 0.12:\n        en += 1\n        try: t1 = _e(i, end, en)\n        except Exception: t1 = _e(i, None, 0); break\n        if en > 9: t1 = _e(i, None, 0); break\n    return t1\ndef T(i, key,",1).replace("W_ = words.split(' '); ITEMS","W_ = words.split(' ')\n    if t1 - t0 < 0.8: t0 = min(t0, max([t0 - (0.8 - (t1 - t0)), S(i) + 0.3] + [k_[1] + 0.06 for k_ in KL_ if k_[2] == i and k_[4] == dy and k_[0] < t0]))\n    KL_.append((t0, t1, i, words, dy)); ITEMS"); _hm=__import__('re').search(r"strip\('\.,'\) in (\([^)]*\)): im = glow_text\(w, (\d+)\)",_r); assert _hm and "wl = [d0.textlength(w, font=f) for w in VERSE]" in _r; _r=_r.replace("wl = [d0.textlength(w, font=f) for w in VERSE]","wl = [max(d0.textlength(w, font=f), glow_text(w, "+_hm.group(2)+").width - 46) if w.lower().strip('.,') in "+_hm.group(1)+" else d0.textlength(w, font=f) for w in VERSE]"); _r=_r.replace('ws = [l[0].shape[1] - 14 for l in L]','ws = [l[0].shape[1] - 14 + int(l[0].shape[0]*.07) for l in L]').replace('i_.width - 14 for i_ in ims','i_.width - 14 + int(i_.height*.07) for i_ in ims'); open(f'/root/{v}/render.py','w').write(_r)
    q=open(f'/root/{v}/sfx.py').read()
    if 't_blobs' not in q: open(f'/root/{v}/sfx.py','a').write(SFXA)
    print('built',v,used)
CAPS={'white':dict(bg='(255, 255, 255, 246)',line='(60, 120, 220, 255)',txt='(28, 36, 70, 255)',past='(150, 158, 180, 255)',hot='(232, 50, 70, 255)'),
'navy':dict(bg='(22, 30, 76, 244)',line='(255, 214, 92, 255)',txt='(255, 255, 255, 255)',past='(160, 172, 214, 255)',hot='(255, 214, 92, 255)'),
'plum':dict(bg='(66, 34, 110, 244)',line='(214, 180, 255, 255)',txt='(255, 255, 255, 255)',past='(186, 164, 220, 255)',hot='(255, 226, 120, 255)'),
'mint':dict(bg='(236, 255, 244, 248)',line='(40, 160, 110, 255)',txt='(12, 66, 50, 255)',past='(140, 178, 164, 255)',hot='(238, 88, 30, 255)'),
'cream':dict(bg='(255, 248, 226, 248)',line='(214, 120, 60, 255)',txt='(84, 44, 20, 255)',past='(190, 164, 140, 255)',hot='(212, 40, 60, 255)'),
'teal':dict(bg='(8, 74, 84, 244)',line='(140, 240, 226, 255)',txt='(255, 255, 255, 255)',past='(150, 200, 204, 255)',hot='(255, 220, 110, 255)'),
'rose':dict(bg='(255, 240, 246, 248)',line='(228, 92, 140, 255)',txt='(92, 24, 60, 255)',past='(206, 160, 182, 255)',hot='(98, 60, 200, 255)'),
'sky':dict(bg='(228, 244, 255, 248)',line='(48, 140, 220, 255)',txt='(14, 50, 100, 255)',past='(150, 178, 206, 255)',hot='(240, 90, 30, 255)')}
import json
