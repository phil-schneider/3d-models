# Milchkannen-Laterne (vereinfachte eigene Zeichnung): schwarze Kanne, rot leuchtendes Fenster mit Berg-/Hütten-Scherenschnitt.
# Ursprung: Mitte Kannenboden, v nach oben. Breite ca. 26 mm, Höhe ca. 48 mm (vor Skalierung).
from santa import poly, circ, ell, rrect, ring
def laterne(line=1.2, henkel=True):
    body = rrect(-10, 0, 10, 31, 2)
    shoulder = poly([(-10, 30), (10, 30), (7, 37), (-7, 37)])
    neck = rrect(-6.5, 36, 6.5, 45, 1)
    rim = rrect(-7.5, 44.5, 7.5, 47.5, 1)
    handles = ring(poly([(10.5, 25), (13.5, 25), (13.5, 41), (10.5, 41)]), 1.0) + ring(poly([(-13.5, 25), (-10.5, 25), (-10.5, 41), (-13.5, 41)]), 1.0)
    band = poly([(-10, 29.3), (10, 29.3), (10, 30.3), (-10, 30.3)])
    win = ell(0, 15, 7.6, 11.5)
    can = body + shoulder + neck + rim + (handles if henkel else poly([(0,0),(0.01,0),(0,0.01)]))
    # Scherenschnitt im Fenster (schwarz): Berge, Hütte mit Dach, Boden
    # Bergkette als Silhouette (Grat 17.5..18.7, Gipfel bis 23.5), darunter rotes Licht, Hütte auf Wiese
    mtn = poly(list(reversed([(-8, 18.7), (-5.5, 22), (-3.5, 20), (0, 23.5), (3, 20.3), (5, 22), (8, 18.7), (8, 17.5), (-8, 17.5)])))
    hut = poly([(-3.5, 7), (3.5, 7), (3.5, 11), (5, 11), (0, 14.5), (-5, 11), (-3.5, 11)])
    ground = poly([(-8, 3), (8, 3), (8, 7), (3, 7.8), (-3, 7.3), (-8, 6.5)])
    door = poly([(-0.9, 7), (0.9, 7), (0.9, 9.5), (-0.9, 9.5)])
    scene = (mtn + hut + ground) - door
    win_red = win - scene
    black = (can - win) + (scene ^ win) + band
    return win_red, black
