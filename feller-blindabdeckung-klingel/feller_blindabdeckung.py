"""Feller EDIZIOdue Blindabdeckung 60 x 60 mm mit Motiv "Klingel / links" und Doppellinie.

Erzeugt die druckfertigen Teile (CadQuery):
  stl/platte_weiss.stl    Einsatz 59,8 x 59,8 mm mit Schraubensitz und 4 Zapfen
  stl/motiv_schwarz.stl   0,4 mm Einlage (Text, Pfeil, Glocke, Doppellinie), bündig in der Sichtseite
  stl/sitzprobe.stl       24 x 24 mm Probestück mit identischem Schraubensitz

Koordinaten: Sichtseite liegt auf z = 0 (Druckbett), Rückseite zeigt nach +z.

Aufruf:  python3 feller_blindabdeckung.py
Benötigt: pip install cadquery  sowie die Schrift Inter Bold (Pfad unten in FONT).
"""
import math
import os

import cadquery as cq

# ---------------------------------------------------------------- Parameter
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"

S = 59.8        # Kantenlänge Einsatz (Feller-Massbild 60, 0,2 Druckspiel)
T = 2.0         # Plattenstärke (Feller-Massbild)
R_EDGE = 1.0    # Eckenradius
CHAMFER = 0.3   # Fase an der Sichtkante

# Schraubensitz, passend zur Original-Kunststoffschraube (aus Foto vermessen):
# Kopf Ø12,2 x 1,1 / Kegel 12,2 -> 7,7 auf 1,6 / Hals Ø6,5 / Schnappring Ø10,3 / Gewinde ca. Ø8,3, Steigung 1,1
REC_R = 6.3                                    # Vertiefung für die Kopfscheibe
REC_Z = 1.15                                   # Tiefe der Vertiefung
CONE_SLOPE = 1.43                              # dr/dz des Schraubenkegels (ca. 55°)
HOLE_R = 4.75                                  # Durchgang Ø9,5: Gewinde geht durch, Schnappring rastet
CONE_Z = REC_Z + (REC_R - HOLE_R) / CONE_SLOPE
BOSS_D = 18.0                                  # Nabe hinten
BOSS_Z = 3.5                                   # Nabenende, dahinter rastet der Schnappring ein

# Zapfen auf der Rückseite (wie Original)
PIN_POS = 24.0
PIN_D = 2.8
PIN_H = 3.5

# Motiv
D = 0.4         # Tiefe der schwarzen Einlage (2 Lagen à 0,2 mm)
K = 0.92        # Skalierung des Motivs, damit die Doppellinie Platz hat


# ---------------------------------------------------------------- Grundkörper
def schraubensitz(body):
    body = body.union(cq.Workplane("XY").circle(BOSS_D / 2).extrude(BOSS_Z).faces(">Z").edges().chamfer(0.4))
    body = body.cut(cq.Workplane("XY").circle(REC_R).extrude(REC_Z))
    body = body.cut(cq.Workplane(obj=cq.Solid.makeCone(REC_R, HOLE_R, CONE_Z - REC_Z, cq.Vector(0, 0, REC_Z))))
    body = body.cut(cq.Workplane("XY").circle(HOLE_R).extrude(BOSS_Z + 1))
    return body


def zapfen(body):
    for sx in (1, -1):
        for sy in (1, -1):
            body = body.union(
                cq.Workplane("XY", origin=(sx * PIN_POS, sy * PIN_POS, T))
                .circle(PIN_D / 2).extrude(PIN_H).faces(">Z").edges().chamfer(0.4))
    return body


def platte(size, radius):
    return (cq.Workplane("XY").rect(size, size).extrude(T)
            .edges("|Z").fillet(radius).faces("<Z").edges().chamfer(CHAMFER))


# ---------------------------------------------------------------- Motiv-Hilfen
def bb(w):
    return cq.Compound.makeCompound(w.vals()).BoundingBox()


def move(w, x, y):
    """Mitte der Bounding-Box auf (x, y) setzen."""
    b = bb(w)
    return w.translate((x - (b.xmin + b.xmax) / 2, y - (b.ymin + b.ymax) / 2, 0))


def text(t, size):
    return cq.Workplane("XY").text(t, size, D, fontPath=FONT, combine=True)


def textzeile(t, size, y):
    """Text waagrecht zentriert, vertikal an der Grossbuchstabenhöhe ausgerichtet."""
    w = text(t, size)
    b = bb(w)
    h = bb(text("H", size))
    return w.translate((-(b.xmin + b.xmax) / 2, y - (h.ymin + h.ymax) / 2, 0))


def pfeil_links(length, head_h, stem):
    hl = head_h * 0.62
    pts = [(0, 0), (hl, head_h / 2), (hl, stem / 2), (length, stem / 2),
           (length, -stem / 2), (hl, -stem / 2), (hl, -head_h / 2)]
    return cq.Workplane("XY").polyline(pts).close().extrude(D)


def glocke(h):
    k = h / 20
    b = (cq.Workplane("XY").moveTo(-8.5 * k, 4 * k).lineTo(8.5 * k, 4 * k).lineTo(8.5 * k, 5.4 * k)
         .threePointArc((6.4 * k, 8 * k), (6 * k, 11 * k))
         .threePointArc((0, 17.4 * k), (-6 * k, 11 * k))
         .threePointArc((-6.4 * k, 8 * k), (-8.5 * k, 5.4 * k)).close().extrude(D))
    b = b.union(cq.Workplane("XY").center(0, 17.9 * k).circle(1.9 * k).extrude(D))
    kloeppel = (cq.Workplane("XY").center(0, 2.9 * k).circle(2.7 * k).extrude(D)
                .cut(cq.Workplane("XY").rect(20 * k, 10 * k, centered=(True, False)).extrude(D)
                     .translate((0, 2.9 * k, 0))))
    return b.union(kloeppel)


def rundrechteck(half, r):
    return cq.Workplane("XY").rect(2 * half, 2 * half).extrude(D).edges("|Z").fillet(r)


def ring(outer, r_out, inner, r_in):
    return rundrechteck(outer, r_out).cut(rundrechteck(inner, r_in))


def motiv():
    m = (textzeile("Klingel", 13 * K, 19.3 * K)
         .union(textzeile("links", 13 * K, -19.3 * K))
         .union(move(pfeil_links(17.5 * K, 14 * K, 6 * K), -17.6 * K, 0))
         .union(move(glocke(15.5 * K), 17.6 * K, 0)))
    doppellinie = ring(31, 1, 28.3, 1.0).union(ring(27.2, 2.2, 26.4, 1.4))  # Kante 1,6 mm + Linie 0,8 mm
    # in die Sichtseite legen: um die x-Achse drehen (nicht spiegeln), damit es von vorne lesbar ist
    return m.union(doppellinie).translate((0, 0, -D)).rotate((0, 0, 0), (1, 0, 0), 180)


# ---------------------------------------------------------------- Aufbau
def build():
    einsatz = zapfen(schraubensitz(platte(S, R_EDGE)))
    schwarz = motiv().intersect(einsatz)
    weiss = einsatz.cut(schwarz)
    probe = schraubensitz(platte(24, 2))
    return weiss, schwarz, probe


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(here, "stl"), exist_ok=True)
    weiss, schwarz, probe = build()
    for name, obj in (("platte_weiss", weiss), ("motiv_schwarz", schwarz), ("sitzprobe", probe)):
        path = os.path.join(here, "stl", name + ".stl")
        cq.exporters.export(obj, path, tolerance=0.01, angularTolerance=0.05)
        print(path, round(obj.val().Volume(), 1), "mm³")
