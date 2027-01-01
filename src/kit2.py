# Grade 1 kit = Pre-K engine + new label shapes
import sys; sys.path.insert(0,'/root/pk'); import kit; from kit import *
kit.PAP.update({
'ribbon':'''def paper(im, w, h, col, r=12, lines=True):  # satin ribbon banner with folded ends
    d = ImageDraw.Draw(im); dk = tuple(int(c*0.62) for c in col[:3]) + (255,); lt = tuple(min(255, int(c + 46)) for c in col[:3]) + (255,); t = 20
    d.polygon([(6, 22), (40, 22), (40, h + 5), (6, h + 5), (22, h*0.5 + 13)], fill=dk); d.polygon([(w + 5, 22), (w - 29, 22), (w - 29, h + 5), (w + 5, h + 5), (w - 11, h*0.5 + 13)], fill=dk)
    d.rectangle((26, 6, w - 15, h - 8), fill=col[:3] + (255,)); d.rectangle((26, 11, w - 15, 15), fill=lt); d.rectangle((26, h - 17, w - 15, h - 13), fill=lt); return d
''',
'scroll':'''def paper(im, w, h, col, r=12, lines=True):  # old parchment scroll with rolled ends
    d = ImageDraw.Draw(im); d.rectangle((24, 12, w - 13, h - 1), fill=LBL); rg = np.random.default_rng(w)
    for _ in range(int(w/26)): x, y = int(rg.integers(34, max(35, w - 26))), int(rg.integers(16, max(17, h - 6))); d.ellipse((x, y, x + 5, y + 3), fill=(214, 184, 130, 120))
    d.line((24, 16, w - 13, 16), fill=col[:3] + (255,), width=5); d.line((24, h - 5, w - 13, h - 5), fill=col[:3] + (255,), width=5)
    for x0 in (6, w - 25): d.rounded_rectangle((x0, 6, x0 + 30, h + 5), 14, fill=(226, 196, 142, 255), outline=(150, 104, 56, 255), width=4); d.line((x0 + 10, 16, x0 + 10, h - 6), fill=(190, 150, 96, 255), width=4)
    return d
''',
'wood':'''def paper(im, w, h, col, r=12, lines=True):  # painted wooden sign with grain and nails
    d = ImageDraw.Draw(im); dk = tuple(int(c*0.66) for c in col[:3]) + (255,); rg = np.random.default_rng(w*3); d.rounded_rectangle((6, 9, w + 5, h + 6), 16, fill=dk); d.rounded_rectangle((6, 4, w + 5, h - 1), 16, fill=col[:3] + (255,))
    for k in range(4): y = 14 + k*(h - 26)/3.4; d.line([(x, y + 4*math.sin(x*0.018 + k*2)) for x in range(18, w - 6, 22)], fill=dk[:3] + (110,), width=3)
    for x, y in ((18, 15), (w - 16, 15), (18, h - 19), (w - 16, h - 19)): d.ellipse((x, y, x + 10, y + 10), fill=(250, 232, 190, 255), outline=dk, width=2)
    return d
''',
'comic':'''def paper(im, w, h, col, r=12, lines=True):  # comic slab with a slanted edge and dots
    d = ImageDraw.Draw(im); s = 20; P_ = [(6 + s, 6), (w + 5, 6), (w + 5 - s, h + 5), (6, h + 5)]; d.polygon([(x + 5, y + 6) for x, y in P_[:0]] or P_, fill=LBL)
    for y in range(14, h, 15):
        for x in range(w - 130, w - 16, 15):
            if x < w - s*y/h - 6: q = 1.2 + 3.6*(x - (w - 130))/120; d.ellipse((x - q, y - q, x + q, y + q), fill=col[:3] + (90,))
    d.line(P_ + P_[:2], fill=col[:3] + (255,), width=8, joint='curve'); return d
''',
'glass':'''def paper(im, w, h, col, r=12, lines=True):  # shiny jewel glass plate
    d = ImageDraw.Draw(im); lt = tuple(min(255, int(c + 60)) for c in col[:3]) + (235,); d.rounded_rectangle((6, 6, w + 5, h + 5), 26, fill=col[:3] + (238,)); d.rounded_rectangle((14, 12, w - 3, h*0.44), 20, fill=lt); d.rounded_rectangle((6, 6, w + 5, h + 5), 26, outline=EDGE, width=6); return d
''',
'stone':'''def paper(im, w, h, col, r=12, lines=True):  # carved stone tablet
    d = ImageDraw.Draw(im); rg = np.random.default_rng(w + 7); c = 14; P_ = [(6 + c, 6), (w*0.4, 9), (w + 5 - c, 6), (w + 5, 6 + c), (w + 2, h*0.6), (w + 5, h + 5 - c), (w + 5 - c, h + 5), (w*0.55, h + 2), (6 + c, h + 5), (6, h + 5 - c), (9, h*0.4), (6, 6 + c)]; d.polygon(P_, fill=LBL); d.line(P_ + P_[:2], fill=col[:3] + (255,), width=7, joint='curve')
    for _ in range(int(w/20)): x, y = int(rg.integers(16, max(17, w - 12))), int(rg.integers(14, max(15, h - 8))); d.ellipse((x, y, x + 4, y + 3), fill=(150, 140, 126, 130))
    return d
'''})
CAPS.update({
'wine':dict(bg='(92, 16, 34, 244)',line='(255, 206, 110, 255)',txt='(255, 255, 255, 255)',past='(222, 160, 168, 255)',hot='(255, 214, 92, 255)'),
'forest':dict(bg='(14, 64, 44, 244)',line='(188, 232, 120, 255)',txt='(255, 255, 255, 255)',past='(150, 196, 170, 255)',hot='(255, 220, 100, 255)'),
'black':dict(bg='(18, 20, 30, 240)',line='(255, 160, 50, 255)',txt='(255, 255, 255, 255)',past='(150, 156, 172, 255)',hot='(255, 176, 60, 255)'),
'sand':dict(bg='(255, 240, 210, 248)',line='(176, 110, 50, 255)',txt='(74, 40, 16, 255)',past='(188, 160, 128, 255)',hot='(206, 60, 20, 255)')})
WH=(255,255,255)
R11={i:[(f's{i}a1',)] for i in range(1,12)}
def run(D):
    for v in (sys.argv[1:] or D): make(v,D[v])
