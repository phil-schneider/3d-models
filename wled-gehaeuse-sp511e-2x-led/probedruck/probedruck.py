# Probedruck SP511E-Gehäuse: dünner Boden, niedriger Rand, volle Höhe nur an den Tüllen.
# Koordinaten wie im Viewer: x Breite (-50..50), y Höhe (0..110), z ab Wand (Boden außen z=0).
import numpy as np, sys
from manifold3d import Manifold
W,H=100,110; t=3; base=0.4; rim=2; rw=1.0; low=3
xc=-13; yc=24; zc0=6           # Controller-Rückseite 6 mm über der Wand (wie Gehäuse: Boden 3 + Steg 3)
gz=13                  # Mitte Tülle/Buchse
def box(x0,x1,y0,y1,z0,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def zcyl(r,x,y,z0,z1,n=64): return Manifold.cylinder(z1-z0,r,r,n).translate([x,y,z0])
def xcyl(r,x0,x1,y,z,n=64): return Manifold.cylinder(x1-x0,r,r,n).rotate([0,90,0]).translate([x0,y,z])
def ycyl(r,y0,y1,x,z,n=64): return Manifold.cylinder(y1-y0,r,r,n).rotate([-90,0,0]).translate([x,y0,z])
m=box(-W/2,W/2,0,H,0,base)
# niedriger Rand rundum
m+=box(-W/2,W/2,0,H,0,rim)-box(-W/2+rw,W/2-rw,rw,H-rw,-1,rim+1)
# Wandstück links mit Strom-Tülle (volle Höhe bis Unterkante Nut-Rand)
hz=9    # Wandstück nur 9 mm hoch: unterer Lochbogen (Loch 5..21)
m+=box(-W/2,-W/2+t,yc-11,yc+11,0,hz)
# Wandstück unten mit LED-Tülle
gx=28
m+=box(gx-11,gx+11,0,t,0,hz)
# Löcher 16 mm + innen auf 2,5 mm ausgedünnt (Ø 22)
m-=xcyl(8,-W/2-1,-W/2+t+1,yc,gz)
m-=xcyl(11,-W/2+2.5,-W/2+t+1,yc,gz)
m-=ycyl(8,-1,t+1,gx,gz)
m-=ycyl(11,2.5,t+1,gx,gz)
# Auflagestege unter dem Controller
for x in (-22,22): m+=box(xc+x-2,xc+x+2,yc-17,yc+17,0,low)
# Clips oben/unten (1,6 mm, federnd) mit 1-mm-Nase
cl=15.25
for s in (1,-1):
    y0=yc+s*cl; y1=y0+s*1.6
    m+=box(xc-12,xc+12,min(y0,y1),max(y0,y1),0,low)
# Wickelstege Ø8 mit Kragen Ø12
for x in (-28,6):
    m+=zcyl(4,x,78,0,low)
# Halter JST-Kupplungen und IR-Clip
m+=box(43,46,71,101,0,low)
m+=box(32,44,50.5,53.5,0,low)
# Testdom für den Gewindeeinsatz (unten rechts), Bohrung 4,0 x 7,5
bx,by=W/2-9,9

# Wandschraube hinter dem Controller
m-=Manifold.cylinder(2.5,2.25,4.5,40).translate([0,yc,-0.01]) if False else Manifold()
mesh=m.to_mesh()
v=np.array(mesh.vert_properties)[:,:3]; f=np.array(mesh.tri_verts)
tri=v[f]; n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
out=sys.argv[1]
with open(out,'wb') as fh:
    fh.write(b'SP511E Probedruck'.ljust(80,b' ')); fh.write(np.uint32(len(f)).tobytes())
    rec=np.zeros(len(f),dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]); rec['n']=n; rec['v']=tri; fh.write(rec.tobytes())
print(len(f),'Dreiecke', v.min(0), v.max(0), 'Volumen cm3', m.volume()/1000)
