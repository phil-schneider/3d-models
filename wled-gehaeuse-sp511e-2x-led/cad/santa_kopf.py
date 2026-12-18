# Weihnachtsmann-Kopf (eigene Zeichnung), nur Schwarz auf Weiß, Scherenschnitt mit Konturen.
# mm, Ursprung = Gesichtsmitte.
import math, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manifold3d import JoinType, CrossSection
from santa import poly, circ, ell
R = JoinType.Round
def grow(s, d): return s.offset(d, R, 2.0, 48)

class Painter:
    def __init__(s, lw): s.b = CrossSection(); s.lw = lw
    def black(s, sh): s.b = s.b + sh
    def white(s, sh, lw=None):
        lw = s.lw if lw is None else lw
        g = grow(sh, lw); s.b = (s.b - g) + (g - sh)

def cloud(pts, r):
    c = CrossSection()
    for x, y, rr in pts: c = c + circ(x, y, rr * r)
    return c

def santa_kopf(lw=1.2):
    p = Painter(lw)
    # Mütze: fällt nach rechts über
    hat = poly([(-21, 12), (21, 12), (25, 18), (28, 9), (31, 5), (34, 8), (31, 18), (25, 28), (14, 35), (0, 37), (-12, 33), (-19, 24)])
    p.black(grow(grow(hat, -1.5), 1.5))
    # Bart: Wolke
    beard = ell(0, -12, 17, 16)
    for i in range(13):
        t = math.pi * (1.05 + 0.9 * i / 12)  # unten herum
        beard = beard + circ(16 * math.cos(t), -10 + 18 * math.sin(t), 5.5)
    beard = beard + circ(-15, -2, 5.5) + circ(15, -2, 5.5)
    p.white(beard)
    # Gesicht
    p.white(ell(0, 1, 12.5, 10))
    # Pelzrand + Bommel
    brim = cloud([(x, 12, 1) for x in (-19, -13, -6.5, 0, 6.5, 13, 19)], 4.6) + poly([(-19, 9), (19, 9), (19, 15), (-19, 15)])
    p.white(brim)
    p.white(cloud([(32, 5, 1), (29.5, 7.5, .7), (34.5, 7.5, .7), (29.5, 2.5, .7), (34.5, 2.5, .7)], 4.2))
    # Augenbrauen, Augen
    p.white(ell(-5.5, 6.6, 4.2, 1.6, -0.12)); p.white(ell(5.5, 6.6, 4.2, 1.6, 0.12))
    p.black(ell(-5, 1.2, 1.4, 1.9)); p.black(ell(5, 1.2, 1.4, 1.9))
    # Mund
    p.black(ell(0, -12.5, 3.2, 2.2))
    # Schnurrbart mit eingerollten Enden
    must = ell(-6, -7.5, 7, 3.4, 0.3) + ell(6, -7.5, 7, 3.4, -0.3) + circ(-12.5, -5, 2.4) + circ(12.5, -5, 2.4)
    p.white(must)
    # Nase
    p.white(circ(0, -3.2, 3.0))
    # Bartstruktur: ein paar Striche
    for x0 in (-8, 0, 8):
        p.black(ell(x0, -21 - (2 if x0 == 0 else 0), 0.6, 3.5, 0.0))
    return p.b
