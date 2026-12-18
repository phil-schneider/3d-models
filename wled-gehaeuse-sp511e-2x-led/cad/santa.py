# Weihnachtsmann-Motiv (eigene, einfache Zeichnung) als 2D-Flächen: rot und schwarz, Weiß = Deckel.
# Koordinaten in mm, Ursprung = Motivmitte, v nach oben.
import math
from manifold3d import CrossSection, JoinType
R=JoinType.Round
def poly(pts): return CrossSection([pts])
def circ(cx,cy,r,n=64): return CrossSection.circle(r,n).translate([cx,cy])
def ell(cx,cy,rx,ry,a=0,n=64):
    pts=[]
    for i in range(n):
        t=2*math.pi*i/n; x,y=rx*math.cos(t),ry*math.sin(t)
        c,s=math.cos(a),math.sin(a); pts.append((cx+x*c-y*s,cy+x*s+y*c))
    return poly(pts)
def rrect(x0,y0,x1,y1,r): return CrossSection.square([x1-x0-2*r,y1-y0-2*r]).translate([x0+r,y0+r]).offset(r,R,2.0,32)
def ring(shape,w): return shape.offset(w/2,R,2.0,32)-shape.offset(-w/2,R,2.0,32)
def outline_out(shape,w): return shape.offset(w,R,2.0,32)-shape

def santa(scale=1.0, line=1.2):
    # Mütze (rot), Spitze nach rechts gekippt, weißer Bommel
    hat=poly([(-15,49),(15,49),(13,57),(9,64),(16,70),(20,70),(19,65),(12,60),(2,72),(-6,70),(-12,62)])
    hat=poly([(-15,49),(15,49),(12,58),(17,66),(21,69),(16,71),(6,72),(-4,70),(-11,62)])
    pom=circ(22,70,4.2)
    brim=rrect(-18,44,18,51,3)
    face=ell(0,37,11.5,10)
    beard=(ell(0,25,15,15)+ell(-10,31,6,7)+ell(10,31,6,7)+ell(-6,15,6,6)+ell(6,15,6,6)+ell(0,12,6,6))-poly([(-30,36),(30,36),(30,60),(-30,60)])
    must=ell(-4.5,32,4.6,2.4,0.25)+ell(4.5,32,4.6,2.4,-0.25)
    body=poly([(-24,-26),(24,-26),(19,24),(-19,24)]).offset(2,R,2.0,24)
    armL=ell(-23,8,6,13,-0.35); armR=ell(23,8,6,13,0.35)
    mitL=circ(-28,-4,4.5); mitR=circ(28,-4,4.5)
    trim=rrect(-27,-31,27,-24,3)
    belt=poly([(-25,-12),(25,-12),(25,-5),(-25,-5)])
    buckle=rrect(-5,-13.5,5,-3.5,1); buckle_in=rrect(-2.5,-11,2.5,-6,0.5)
    bootL=rrect(-17,-40,-3,-31,2.5); bootR=rrect(3,-40,17,-31,2.5)
    stripe=poly([(-2,-24),(2,-24),(2,10),(-2,10)])
    eyes=circ(-4.5,39.5,1.7)+circ(4.5,39.5,1.7)
    nose=circ(0,35.5,2.4)
    white = pom + brim + face + beard + trim + must + (buckle-buckle_in) + (stripe^body)
    redraw = hat + body + armL + armR
    black = (ring(pom,line)+ring(brim,line)+ring(face+beard,line)+ring(must,line)+ring(trim,line)
             + (belt-buckle) + buckle_in + ring(buckle,line) + mitL + mitR + bootL + bootR + eyes + ring((stripe^body),line))
    black = black - nose
    red = (redraw - white - black) + nose
    red = red - (black)
    s=scale
    return red.scale([s,s]), black.scale([s,s]), (white).scale([s,s])
