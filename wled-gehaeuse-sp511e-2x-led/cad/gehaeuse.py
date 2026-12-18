# SP511E-Gehäuse, 2 LED-Ausgänge: Unterteil + Deckel mit schwarzer Einlage (Weihnachtsmann-Kopf + 2 Milchkannen-Laternen).
# Koordinaten (Montagelage): x Breite -50..50, y Höhe 0..110 (y=0 unten), z ab Wand (Rückwand außen z=0).
# Aufruf: python gehaeuse.py <ausgabeordner>   (braucht manifold3d, numpy)
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manifold3d import Manifold, CrossSection, JoinType
from santa_kopf import santa_kopf
from laterne import laterne
R = JoinType.Round
SEG = 48

# ---------------- Parameter ----------------
W, H, D = 100, 110, 35        # Außenmaße mit Deckel (ohne Tropfkante)
t = 3.0                       # Wand und Boden
LT = 3.0                      # Deckelstärke
B = D - LT                    # Höhe Unterteil = 32
corner_r = 4
ledge_w, ledge_h = 2.0, 4.0   # Innenkante oben verbreitert (für die Nut)
groove_c, groove_w, groove_d = 2.5, 2.4, 3.0     # Nut für 2-mm-Silikonschnur (Mitte ab Außenkante)
tongue_w, tongue_h = 1.2, 1.5                     # Feder am Deckel
skirt_t, skirt_h, lid_clr = 1.6, 3.0, 0.4         # Tropfkante
bc = 9.0                                          # Dommitte ab Außenkante
boss_d, boss_len = 8.5, 9.0
insert_hole, insert_depth = 4.0, 7.5              # ruthex RX-M3x5.7
lid_hole, lid_pad, pad_d = 3.4, 3.0, 7.6         # Deckel unter den Schrauben 3 + 3 = 6 mm, Polster Ø7.6
cb_d, cb_depth = 6.2, 3.2                         # Ansenkung für M3-Zylinderkopf (ISO 4762, Kopf Ø5.5 x 3) bündig
xc, yc, zc0 = -13.0, 24.0, 6.0                    # Controller-Mitte, Unterseite Controller (Boden 3 + Steg 3)
ctrl = (60.0, 30.0, 14.0); ctrl_clr = 0.5
gr_d, gr_pocket_d, gr_panel = 16.0, 22.0, 2.5     # Membrantülle 16 mm (B16, C21, D2.5)
gz = 13.0                                         # Tüllenmitte (z) = Buchsenmitte
led_x = 26.0                                      # LED-Tülle unten
screw = (0.0, 55.0); screw_d, screw_head = 4.5, 8.5
pegs = [(-28.0, 78.0), (6.0, 78.0)]; peg_r, peg_top = 4.0, 25.0
motif_depth = 0.6
kopf_scale, kopf_pos = 0.58, (-2.0, 68.0)          # Weihnachtsmann-Kopf (Gesichtsmitte), Linien 1 mm
lat_scale, lat_x, lat_y = 0.80, 29.0, 22.0       # Laternen bei ±lat_x, Fuß auf lat_y

def rr(x0, y0, x1, y1, r):
    return CrossSection.square([x1 - x0 - 2 * r, y1 - y0 - 2 * r]).translate([x0 + r, y0 + r]).offset(r, R, 2.0, SEG)
def ext(cs, z0, z1): return Manifold.extrude(cs, z1 - z0).translate([0, 0, z0])
def box(x0, x1, y0, y1, z0, z1): return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def zcyl(r, x, y, z0, z1, r2=None, n=SEG): return Manifold.cylinder(z1 - z0, r, r if r2 is None else r2, n).translate([x, y, z0])
def xcyl(r, x0, x1, y, z): return Manifold.cylinder(x1 - x0, r, r, SEG).rotate([0, 90, 0]).translate([x0, y, z])
def ycyl(r, y0, y1, x, z): return Manifold.cylinder(y1 - y0, r, r, SEG).rotate([-90, 0, 0]).translate([x, y0, z])

outer = rr(-W / 2, 0, W / 2, H, corner_r)
inner = outer.offset(-t, R, 2.0, SEG)
bosses = [(-W / 2 + bc, bc), (W / 2 - bc, bc), (-W / 2 + bc, H - bc), (W / 2 - bc, H - bc)]

# ---------------- Unterteil ----------------
base = ext(outer, 0, B) - ext(inner, t, B + 1)
# Innenkante oben: 4 mm hoch, darunter 45°-Treppe (0,5 mm) -> druckbar ohne Stützen
base += ext(inner - inner.offset(-ledge_w, R, 2.0, SEG), B - ledge_h, B)
for i in range(4):
    w = ledge_w * (i + 1) / 5
    base += ext(inner - inner.offset(-w, R, 2.0, SEG), B - ledge_h - ledge_w + i * 0.5, B - ledge_h - ledge_w + (i + 1) * 0.5)
# Nut für die Silikonschnur
base -= ext(outer.offset(-(groove_c - groove_w / 2), R, 2.0, SEG) - outer.offset(-(groove_c + groove_w / 2), R, 2.0, SEG), B - groove_d, B + 1)
# Dome mit 45°-Kegel, 1 mm unter Rand (Deckelpolster), Bohrung für Gewindeeinsatz
for x, y in bosses:
    top = B - lid_pad
    base += zcyl(boss_d / 2, x, y, top - boss_len, top)
    # 45°-Stütze bis an beide Wände (ein freier Kegel würde in der Luft beginnen: „schwebende Regionen“)
    zb, drop = top - boss_len, 11.0
    wx = -W / 2 + t if x < 0 else W / 2 - t; wy = t if y < H / 2 else H - t
    sx, sy = (1 if x < 0 else -1), (1 if y < H / 2 else -1)
    reach = abs(x - wx) + boss_d / 2
    strip_x = box(min(wx - 0.5 * sx, wx + 0.01 * sx), max(wx - 0.5 * sx, wx + 0.01 * sx), min(wy, wy + sy * reach), max(wy, wy + sy * reach), zb - drop, zb - drop + 0.01)
    strip_y = box(min(wx, wx + sx * reach), max(wx, wx + sx * reach), min(wy - 0.5 * sy, wy + 0.01 * sy), max(wy - 0.5 * sy, wy + 0.01 * sy), zb - drop, zb - drop + 0.01)
    disc = zcyl(boss_d / 2, x, y, zb - 0.01, zb + 0.01)
    base += (disc + strip_x).hull() + (disc + strip_y).hull()
    base -= zcyl(pad_d / 2 + 0.4, x, y, top, B + 1)
    base -= zcyl(insert_hole / 2, x, y, top - insert_depth, top + 0.1, n=32)
# Tüllen 16 mm: links vor der Hohlbuchse, unten für beide LED-Kabel; innen auf 2,5 mm ausgedünnt (+ Platz für Flansch)
base -= xcyl(gr_d / 2, -W / 2 - 1, -W / 2 + t + 1, yc, gz)
base -= xcyl(gr_pocket_d / 2, -W / 2 + gr_panel, -W / 2 + t + 4, yc, gz)
base -= ycyl(gr_d / 2, -1, t + 1, led_x, gz)
base -= ycyl(gr_pocket_d / 2, gr_panel, t + 4, led_x, gz)
# Controller: zwei Auflagestege, zwei federnde Clips mit Nase
cw, ch, cd = ctrl
for dx in (-22, 22): base += box(xc + dx - 2, xc + dx + 2, yc - 17, yc + 17, t - 0.01, zc0)
for s in (1, -1):
    y0 = yc + s * (ch / 2 + ctrl_clr / 2); y1 = y0 + s * 1.6
    base += box(xc - 12, xc + 12, min(y0, y1), max(y0, y1), t - 0.01, zc0 + cd + 1.6)
    yn = y0 - s * 0.8
    base += box(xc - 12, xc + 12, min(y0, yn), max(y0, yn), zc0 + cd + 0.4, zc0 + cd + 1.6)
# Wandschraube in der Mitte: flacher Dom Ø14, Loch 4,5 mit Senkung 8,5
sx, sy = screw
base += zcyl(7, sx, sy, t - 0.01, 6)
base -= zcyl(screw_d / 2, sx, sy, -1, 7, n=32)
base -= zcyl(screw_d / 2, sx, sy, 6 - (screw_head - screw_d) / 2, 6.01, r2=screw_head / 2, n=32)
# Wickelstege Ø8 mit Kragen (45° angesetzt)
for x, y in pegs:
    base += zcyl(peg_r, x, y, t - 0.01, peg_top)
    base += zcyl(peg_r, x, y, peg_top - 2, peg_top, r2=peg_r + 2)
    base += zcyl(peg_r + 2, x, y, peg_top, peg_top + 1)
# Halter für die zwei JST-Kupplungen (Rippe parallel zur rechten Wand, 13 mm Schlitz) und IR-Clip
base += box(W / 2 - t - 13 - 1.5, W / 2 - t - 13, 74, 100, t - 0.01, 20)
base += box(33, 43, 51, 52.5, t - 0.01, 10) + box(33, 43, 58.5, 60, t - 0.01, 10)

# ---------------- Deckel ----------------
lo = outer.offset(lid_clr + skirt_t, R, 2.0, SEG)
lid = ext(lo, B, D)
lid += ext(lo - outer.offset(lid_clr, R, 2.0, SEG), B - skirt_h, B)
lid += ext(outer.offset(-(groove_c - tongue_w / 2), R, 2.0, SEG) - outer.offset(-(groove_c + tongue_w / 2), R, 2.0, SEG), B - tongue_h, B)
for x, y in bosses:
    lid += zcyl(pad_d / 2, x, y, B - lid_pad, B)
    lid -= zcyl(lid_hole / 2, x, y, B - lid_pad - 1, D + 1, n=32)
    lid -= zcyl(cb_d / 2, x, y, D - cb_depth, D + 0.01, n=48)
black2 = santa_kopf(lw=1.0 / kopf_scale).scale([kopf_scale, kopf_scale]).translate(list(kopf_pos))
_, lat = laterne(line=1.0, henkel=False)
for sx in (-1, 1): black2 = black2 + lat.scale([lat_scale, lat_scale]).translate([sx * lat_x, lat_y])
black = ext(black2, D - motif_depth, D)
lid = lid - black

def write_stl(m, path):
    mesh = m.to_mesh(); v = np.array(mesh.vert_properties)[:, :3]; f = np.array(mesh.tri_verts)
    tri = v[f]; n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    rec = np.zeros(len(f), dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]); rec['n'] = n; rec['v'] = tri
    with open(path, 'wb') as fh:
        fh.write(os.path.basename(path).encode().ljust(80, b' ')); fh.write(np.uint32(len(f)).tobytes()); fh.write(rec.tobytes())
    print(os.path.basename(path), len(f), 'Dreiecke', np.round(v.min(0), 2), np.round(v.max(0), 2), 'Vol %.1f cm3' % (m.volume() / 1000))

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
# Druckausrichtung: Unterteil liegt mit der Rückwand auf dem Bett; Deckel umgedreht (Außenseite mit Motiv unten)
flip = lambda m: m.rotate([180, 0, 0]).translate([0, 0, D])
write_stl(base, f'{out}/unterteil.stl')
write_stl(flip(lid), f'{out}/deckel.stl')
write_stl(flip(black), f'{out}/deckel_einlage_schwarz.stl')
if len(sys.argv) > 2:   # Montagelage für die 3D-Ansicht
    a = sys.argv[2]; os.makedirs(a, exist_ok=True)
    for name, m in (('unterteil', base), ('deckel', lid), ('schwarz', black)): write_stl(m, f'{a}/{name}.stl')
